# -*- coding: utf-8 -*-
"""Mistral La Plateforme chat completions istemcisi — rakip ve tum varyantlar icin TEK istemci.

Kurallar (env/saglayici.md "Istemci kurallari"):
  * Model kimligi SABIT: ministral-8b-2512 (takma ad `-latest` kullanilmaz). Baska model reddedilir.
  * Anahtar: env/.env -> MISTRAL_API_KEY (veya ayni adli ortam degiskeni). Anahtar HICBIR dosyaya/loga yazilmaz.
  * Hiz sinirlayici (surec ici, is parcacigi guvenli): <=150 istek/dk, <=500k token/dk, istekler arasi en az
    60/150 = 0.4 sn (ani patlama yok). Olculen saglayici siniri 188 istek/dk, 625k token/dk.
  * 429 / 5xx / ag hatasi: ustel geri cekilme (2,4,8,...,60 sn, +/-%25 titreme; Retry-After varsa o) — en fazla 8
    yeniden deneme. 429 alininca TUM is parcaciklari bekler (paylasimli ceza).
  * Disk onbellegi: anahtar = sha256(uc nokta + model + mesajlar + temperature + top_p + max_tokens + random_seed).
    Ayni istek tekrar odenmez; yarida kalan kosum kaldigi yerden surer. Yalniz basarili (200, choices dolu) yanit
    saklanir. NOT: anahtar random_seed icerir -> farkli ornek isteyen varyant FARKLI seed vermelidir
    (gorevler.ornek_seed).
  * Her mantiksal cagri {RUN_DIR}/cagrilar.jsonl'e bir satir: zaman, etiket, istek_hash, id, model, usage,
    gecikme, deneme, onbellek, finish_reason, parametreler, sablon_hash (anahtar YOK).
Yalniz stdlib (urllib, sqlite3) — ek paket gerekmez.
"""
from __future__ import annotations

import hashlib
import http.client
import json
import os
import random
import sqlite3
import threading
import time
import urllib.error
import urllib.request
from collections import deque
from datetime import datetime
from pathlib import Path

MODEL = "ministral-8b-2512"
API_TABANI = "https://api.mistral.ai/v1"
SOHBET_UC = API_TABANI + "/chat/completions"
MODELLER_UC = API_TABANI + "/models"

VARSAYILAN_SICAKLIK = 0.2      # literatur-cipa M0.1 / §1.2: Chen 2021 pass@1 icin en iyi T; Mistral onerisi <0.1 (sapma beyanli)
VARSAYILAN_TOP_P = 1.0
VARSAYILAN_MAX_TOKEN = 1024
RPM_SINIRI = 150
TPM_SINIRI = 500_000
HTTP_ZAMAN_ASIMI_SN = 120
MAKS_YENIDEN_DENEME = 8
YENIDEN_DENENECEK_HTTP = {408, 409, 425, 429, 500, 502, 503, 504, 520, 521, 522, 524, 529}
KULLANICI_AJANI = "k3-11.2-deney-istemcisi/1.0 (python-urllib)"

WS = Path(__file__).resolve().parents[2]
ENV_DOSYA = WS / "env" / ".env"
ONBELLEK_VARSAYILAN = WS / "onbellek" / "llm.sqlite"


class AnahtarYok(RuntimeError):
    pass


class ApiHatasi(RuntimeError):
    pass


def _simdi():
    return datetime.now().isoformat(timespec="seconds")


def _anahtar_oku() -> str:
    k = (os.environ.get("MISTRAL_API_KEY") or "").strip()
    if k:
        return k
    if ENV_DOSYA.exists():
        for satir in ENV_DOSYA.read_text(encoding="utf-8-sig").splitlines():
            s = satir.strip()
            if not s or s.startswith("#"):
                continue
            if s.lower().startswith("export "):
                s = s[7:].strip()
            ad, esit, deger = s.partition("=")
            if not esit or ad.strip() != "MISTRAL_API_KEY":
                continue
            deger = deger.strip()
            if len(deger) >= 2 and deger[0] == deger[-1] and deger[0] in "\"'":
                deger = deger[1:-1]
            if deger.strip():
                return deger.strip()
    raise AnahtarYok("MISTRAL_API_KEY bulunamadi (env/.env veya ortam degiskeni). Anahtar degeri loglanmaz.")


def istek_anahtari(govde: dict) -> str:
    s = json.dumps(govde, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def _token_tahmini(mesajlar) -> int:
    return max(1, len(json.dumps(mesajlar, ensure_ascii=False)) // 3)


# ----------------------------------------------------------------------------- hiz sinirlayici
class HizSinirlayici:
    """Kayan 60 sn pencere: istek sayisi <= rpm, (tahmini/gercek) token toplami <= tpm; ardisik istekler
    arasinda en az pencere/rpm sn. Is parcacigi guvenli."""

    def __init__(self, rpm=RPM_SINIRI, tpm=TPM_SINIRI, pencere=60.0):
        self.rpm, self.tpm, self.pencere = int(rpm), int(tpm), float(pencere)
        self.min_aralik = self.pencere / self.rpm
        self._kayit = deque()        # [zaman, token] (degistirilebilir liste)
        self._son = -1e9
        self._kilit = threading.Lock()

    def al(self, tahmini_token: int):
        while True:
            with self._kilit:
                t = time.monotonic()
                while self._kayit and t - self._kayit[0][0] >= self.pencere:
                    self._kayit.popleft()
                bekle = self._son + self.min_aralik - t
                if len(self._kayit) >= self.rpm:
                    bekle = max(bekle, self.pencere - (t - self._kayit[0][0]))
                if self._kayit and sum(x[1] for x in self._kayit) + tahmini_token > self.tpm:
                    bekle = max(bekle, self.pencere - (t - self._kayit[0][0]))
                if bekle <= 0:
                    giris = [t, int(tahmini_token)]
                    self._kayit.append(giris)
                    self._son = t
                    return giris
            time.sleep(min(max(bekle, 0.01), 5.0))

    def duzelt(self, giris, gercek_token: int):
        with self._kilit:
            giris[1] = int(gercek_token)

    def ceza(self, sn: float):
        """429 sonrasi: hicbir is parcacigi `sn` dolmadan yeni istek baslatmaz."""
        with self._kilit:
            self._son = max(self._son, time.monotonic() + sn - self.min_aralik)


# ----------------------------------------------------------------------------- onbellek
class Onbellek:
    def __init__(self, yol: Path):
        yol = Path(yol)
        yol.parent.mkdir(parents=True, exist_ok=True)
        self.yol = yol
        self._db = sqlite3.connect(str(yol), timeout=60, check_same_thread=False, isolation_level=None)
        self._kilit = threading.Lock()
        with self._kilit:
            self._db.execute("PRAGMA journal_mode=WAL")
            self._db.execute("CREATE TABLE IF NOT EXISTS yanit (anahtar TEXT PRIMARY KEY, govde TEXT NOT NULL, "
                             "zaman TEXT NOT NULL)")

    def al(self, anahtar: str):
        with self._kilit:
            r = self._db.execute("SELECT govde FROM yanit WHERE anahtar=?", (anahtar,)).fetchone()
        return json.loads(r[0]) if r else None

    def koy(self, anahtar: str, govde: dict):
        with self._kilit:
            self._db.execute("INSERT OR IGNORE INTO yanit(anahtar, govde, zaman) VALUES (?,?,?)",
                             (anahtar, json.dumps(govde, ensure_ascii=False), _simdi()))

    def kapat(self):
        with self._kilit:
            self._db.close()


# ----------------------------------------------------------------------------- istemci
def _metin_cikar(yanit: dict):
    ch = (yanit.get("choices") or [None])[0]
    if not isinstance(ch, dict):
        raise ApiHatasi("yanitta choices yok")
    msg = ch.get("message") or {}
    c = msg.get("content")
    if isinstance(c, list):  # bazi modeller parca listesi dondurur
        c = "".join(p.get("text", "") for p in c if isinstance(p, dict))
    return (c or ""), ch.get("finish_reason")


class Istemci:
    def __init__(self, run_dir=None, sicaklik=VARSAYILAN_SICAKLIK, top_p=VARSAYILAN_TOP_P,
                 max_token=VARSAYILAN_MAX_TOKEN, rpm=RPM_SINIRI, tpm=TPM_SINIRI, onbellek_oku=True,
                 onbellek_yolu=ONBELLEK_VARSAYILAN, model=MODEL, sablon_hash=None):
        if model != MODEL:
            raise ValueError(f"model sabit '{MODEL}' olmali (verilen: {model!r}) — saglayici.md")
        self.model = model
        self._anahtar = _anahtar_oku()
        self.sicaklik, self.top_p, self.max_token = float(sicaklik), float(top_p), int(max_token)
        self.sablon_hash = sablon_hash
        self._sinir = HizSinirlayici(rpm, tpm)
        self._onbellek = Onbellek(onbellek_yolu)
        self._onbellek_oku = bool(onbellek_oku)
        self._rng = random.Random(12345)  # yalniz geri cekilme titremesi; bilimsel rastgelelikle ilgisiz
        self._kilit = threading.Lock()
        self.run_dir = Path(run_dir) if run_dir else None
        self._log = open(self.run_dir / "cagrilar.jsonl", "a", encoding="utf-8") if self.run_dir else None
        self.sayac = {"cagri": 0, "api_cagri": 0, "onbellek_isabet": 0, "token_girdi": 0, "token_cikti": 0,
                      "api_token_girdi": 0, "api_token_cikti": 0, "yeniden_deneme": 0, "basarisiz": 0,
                      "kesik_yanit": 0, "model_uyusmazlik": 0, "gecikme_toplam_sn": 0.0}

    def __repr__(self):
        return f"Istemci(model={self.model!r}, T={self.sicaklik}, max_token={self.max_token})"

    # --- HTTP
    def _http(self, yontem, url, govde=None):
        veri = None if govde is None else json.dumps(govde, ensure_ascii=False).encode("utf-8")
        basliklar = {"Authorization": "Bearer " + self._anahtar, "Accept": "application/json",
                     "User-Agent": KULLANICI_AJANI}
        if veri is not None:
            basliklar["Content-Type"] = "application/json"
        istek = urllib.request.Request(url, data=veri, method=yontem, headers=basliklar)
        with urllib.request.urlopen(istek, timeout=HTTP_ZAMAN_ASIMI_SN) as y:
            return json.loads(y.read().decode("utf-8"))

    def _bekleme(self, deneme, retry_after=None):
        if retry_after:
            try:
                return min(120.0, max(0.5, float(retry_after)))
            except ValueError:
                pass
        return min(60.0, 2.0 * (2 ** deneme)) * (0.75 + 0.5 * self._rng.random())

    def _tekrarli(self, yontem, url, govde, tahmini_token):
        deneme = 0
        while True:
            giris = self._sinir.al(tahmini_token)
            t0 = time.monotonic()
            try:
                return self._http(yontem, url, govde), time.monotonic() - t0, deneme, giris
            except urllib.error.HTTPError as e:
                try:
                    ozet = e.read().decode("utf-8", "replace")[:300]
                except Exception:
                    ozet = ""
                if e.code in YENIDEN_DENENECEK_HTTP and deneme < MAKS_YENIDEN_DENEME:
                    bek = self._bekleme(deneme, e.headers.get("Retry-After") if e.headers else None)
                    if e.code == 429:
                        self._sinir.ceza(bek)
                    with self._kilit:
                        self.sayac["yeniden_deneme"] += 1
                    print(f"[istemci] HTTP {e.code}; {bek:.1f}s sonra yeniden deneme {deneme + 1}/{MAKS_YENIDEN_DENEME}",
                          flush=True)
                    deneme += 1
                    time.sleep(bek)
                    continue
                raise ApiHatasi(f"HTTP {e.code}: {ozet}") from None
            except (urllib.error.URLError, http.client.HTTPException, TimeoutError, ConnectionError, OSError,
                    json.JSONDecodeError) as e:
                if deneme < MAKS_YENIDEN_DENEME:
                    bek = self._bekleme(deneme)
                    with self._kilit:
                        self.sayac["yeniden_deneme"] += 1
                    print(f"[istemci] ag/yanit hatasi {type(e).__name__}; {bek:.1f}s sonra yeniden deneme "
                          f"{deneme + 1}/{MAKS_YENIDEN_DENEME}", flush=True)
                    deneme += 1
                    time.sleep(bek)
                    continue
                raise ApiHatasi(f"ag hatasi: {type(e).__name__}: {str(e)[:200]}") from None

    # --- model dogrulama (kosum basinda; takma ad kaymasina karsi)
    def model_dogrula(self, yaz_yolu=None) -> dict:
        yanit, gecikme, _, _ = self._tekrarli("GET", MODELLER_UC, None, 1)
        veri = yanit.get("data") if isinstance(yanit, dict) else None
        if not isinstance(veri, list):
            raise ApiHatasi("GET /v1/models beklenmeyen bicim")
        secili = None
        for m in veri:
            if not isinstance(m, dict):
                continue
            if m.get("id") == self.model or self.model in (m.get("aliases") or []):
                secili = m
                break
        if secili is None:
            raise ApiHatasi(f"{self.model} hesapta listelenmiyor (GET /v1/models)")
        bilgi = {"dogrulama_zamani": _simdi(), "istenen_model": self.model, "gecikme_sn": round(gecikme, 3),
                 "kayit": {k: secili.get(k) for k in ("id", "name", "created", "owned_by", "aliases", "deprecation",
                                                       "max_context_length", "type", "default_model_temperature")
                           if k in secili},
                 "ilgili_kimlikler": sorted(m.get("id") for m in veri if isinstance(m, dict)
                                            and "ministral" in str(m.get("id", "")))}
        if yaz_yolu:
            Path(yaz_yolu).write_text(json.dumps(bilgi, ensure_ascii=False, indent=2), encoding="utf-8")
        return bilgi

    # --- ana cagri
    def sohbet(self, mesajlar, seed: int, etiket=None, sicaklik=None, max_token=None) -> dict:
        govde = {"model": self.model, "messages": mesajlar,
                 "temperature": float(self.sicaklik if sicaklik is None else sicaklik),
                 "top_p": self.top_p, "max_tokens": int(self.max_token if max_token is None else max_token),
                 "random_seed": int(seed), "stream": False}
        anahtar = istek_anahtari({"uc": SOHBET_UC, **govde})
        yanit = self._onbellek.al(anahtar) if self._onbellek_oku else None
        isabet = yanit is not None
        gecikme, deneme = 0.0, 0
        if not isabet:
            try:
                yanit, gecikme, deneme, giris = self._tekrarli("POST", SOHBET_UC, govde,
                                                               _token_tahmini(mesajlar) + govde["max_tokens"])
                if not isinstance(yanit, dict) or not yanit.get("choices"):
                    raise ApiHatasi("yanitta choices yok")
            except ApiHatasi as e:
                with self._kilit:
                    self.sayac["basarisiz"] += 1
                self._kaydet({"zaman": _simdi(), "etiket": etiket, "istek_hash": anahtar, "hata": str(e)[:300],
                              "parametreler": self._param(govde), "sablon_hash": self.sablon_hash})
                raise
            u = yanit.get("usage") or {}
            self._sinir.duzelt(giris, int(u.get("total_tokens") or 0))
            self._onbellek.koy(anahtar, yanit)
        metin, finish = _metin_cikar(yanit)
        u = yanit.get("usage") or {}
        with self._kilit:
            s = self.sayac
            s["cagri"] += 1
            s["token_girdi"] += int(u.get("prompt_tokens") or 0)
            s["token_cikti"] += int(u.get("completion_tokens") or 0)
            if isabet:
                s["onbellek_isabet"] += 1
            else:
                s["api_cagri"] += 1
                s["api_token_girdi"] += int(u.get("prompt_tokens") or 0)
                s["api_token_cikti"] += int(u.get("completion_tokens") or 0)
                s["gecikme_toplam_sn"] += gecikme
            if finish == "length":
                s["kesik_yanit"] += 1
            if yanit.get("model") and yanit.get("model") != self.model:
                s["model_uyusmazlik"] += 1
        self._kaydet({"zaman": _simdi(), "etiket": etiket, "istek_hash": anahtar, "id": yanit.get("id"),
                      "model_istenen": self.model, "model_yanit": yanit.get("model"), "usage": u,
                      "gecikme_sn": round(gecikme, 3), "deneme": deneme, "onbellek": isabet,
                      "finish_reason": finish, "parametreler": self._param(govde), "sablon_hash": self.sablon_hash})
        return {"metin": metin, "finish_reason": finish, "usage": u, "id": yanit.get("id"),
                "model": yanit.get("model"), "onbellek": isabet, "gecikme_sn": gecikme, "deneme": deneme,
                "istek_hash": anahtar}

    @staticmethod
    def _param(govde):
        return {k: govde[k] for k in ("temperature", "top_p", "max_tokens", "random_seed")}

    def _kaydet(self, kayit):
        if self._log is None:
            return
        with self._kilit:
            self._log.write(json.dumps(kayit, ensure_ascii=False) + "\n")
            self._log.flush()

    def kapat(self):
        if self._log:
            self._log.close()
            self._log = None
        self._onbellek.kapat()

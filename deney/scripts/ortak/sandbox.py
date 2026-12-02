# -*- coding: utf-8 -*-
"""Kod yurutme sandbox'i (sef kisiti 4) — rakip ve tum varyantlar icin TEK yurutucu.

Her cagri:
  * yeni bir gecici dizin (%TEMP%\\ksb_*; MAX_PATH icin kisa), kosucu (_kosucu.py) oraya KOPYALANIR;
  * ayri surec: `<venv python> -I -B -X utf8 kosucu.py girdi.json sonuc.jsonl`, cwd = gecici dizin, temiz ortam
    degiskenleri (TEMP/TMP = gecici dizin), stdin = DEVNULL, stdout/stderr dosyaya (bellek tasmasi yok);
  * zaman asimi (varsayilan 10 sn, surec baslatma dahil) -> surec agaci taskkill /T /F ile oldurulur;
  * kosucu icinde human-eval reliability_guard esdegeri (koruma=True).
Sonuc sinifi (ilk basarisizlik belirler — resmi tek-program anlamiyla ayni):
  pass            : tum testler gecti ('bitti' olayi)
  syntax_error    : aday kod derlenemedi (SyntaxError / IndentationError / TabError / null bayt)
  assertion_fail  : ilk basarisizlik AssertionError (tanim asamasinda ya da testte)
  runtime_error   : ilk basarisizlik baska bir istisna; `hata_turu` = istisna sinif adi (NameError, TypeError, ...);
                    surec sonuc yazmadan olduyse hata_turu = "SurecSonlandi" (ör. os._exit) -> ASLA pass sayilmaz
  timeout         : zaman asimi; `asama`/`test_idx` hangi asamada kalindigini gosterir
Yalitim siniri (beyan): Windows'ta surec duzeyi yalitim; ag ve dosya sistemi isletim sistemi duzeyinde KISITLI DEGIL
(docker/nsjail yok), bellek siniri yok. reliability_guard bir guvenlik sinirlamasi degildir (resmi docstring).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

VARSAYILAN_ZAMAN_ASIMI = 10.0
SINIFLAR = ("pass", "syntax_error", "runtime_error", "assertion_fail", "timeout")
KOSUCU = Path(__file__).resolve().with_name("_kosucu.py")
PYTHON = sys.executable
_PENCERESIZ = getattr(subprocess, "CREATE_NO_WINDOW", 0) if os.name == "nt" else 0


def _temiz_env(tmp):
    env = {"PYTHONIOENCODING": "utf-8", "TEMP": tmp, "TMP": tmp, "PYTHONDONTWRITEBYTECODE": "1"}
    for k in ("SYSTEMROOT", "SystemRoot", "WINDIR", "COMSPEC"):
        if k in os.environ:
            env[k] = os.environ[k]
    return env


def _agaci_oldur(p):
    if os.name == "nt":
        try:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True, timeout=15,
                           creationflags=_PENCERESIZ)
        except Exception:
            pass
    try:
        p.kill()
    except Exception:
        pass


def _kuyruk(yol, n):
    try:
        with open(yol, "rb") as f:
            f.seek(0, 2)
            boy = f.tell()
            f.seek(max(0, boy - n * 4))
            s = f.read().decode("utf-8", "replace")
        return s[-n:]
    except OSError:
        return ""


def _olay_oku(yol):
    olaylar = []
    try:
        with open(yol, encoding="utf-8", errors="replace") as f:
            for satir in f:
                satir = satir.strip()
                if not satir:
                    continue
                try:
                    o = json.loads(satir)
                except json.JSONDecodeError:
                    continue  # oldurme aninda yarim kalmis son satir
                if isinstance(o, dict):
                    olaylar.append(o)
    except OSError:
        pass
    return olaylar


def _siniflandir(olaylar, zaman_doldu, rc, n_test):
    r = {"sinif": None, "hata_turu": None, "hata_mesaji": "", "iz": "", "asama": None, "test_idx": None,
         "gecen": 0, "toplam": n_test, "test_sonuclari": [], "zaman_asimi": bool(zaman_doldu), "rc": rc}
    testler = [o for o in olaylar if o.get("olay") == "test"]
    r["test_sonuclari"] = [{"idx": o.get("idx"), "gecti": bool(o.get("ok")), "hata_turu": o.get("tur")} for o in testler]
    r["gecen"] = sum(1 for o in testler if o.get("ok"))
    harness = next((o for o in olaylar if o.get("olay") == "harness_hatasi"), None)
    if harness is not None:
        r.update(sinif="runtime_error", hata_turu="HarnessHatasi", asama="harness",
                 hata_mesaji=f"{harness.get('tur')}: {harness.get('mesaj')}")
        return r
    ilk = next((o for o in olaylar if o.get("olay") in ("derleme", "tanim", "kurulum", "test") and o.get("ok") is False),
               None)
    if ilk is not None:
        tur, asama = ilk.get("tur") or "?", ilk.get("olay")
        if asama == "derleme":
            sinif = "syntax_error"
        elif tur == "AssertionError":
            sinif = "assertion_fail"
        else:
            sinif = "runtime_error"
        r.update(sinif=sinif, hata_turu=tur, asama=asama, test_idx=ilk.get("idx"),
                 hata_mesaji=ilk.get("mesaj") or "", iz=ilk.get("iz") or "")
        return r
    if any(o.get("olay") == "bitti" for o in olaylar):
        r.update(sinif="pass", asama="bitti")
        return r
    # sonuc yok: ya zaman asimi ya da surec sonuc yazmadan oldu
    son = olaylar[-1] if olaylar else None
    if son is None:
        asama, idx = "baslatma", None
    elif son.get("olay") == "derleme":
        asama, idx = "tanim", None
    elif son.get("olay") == "tanim":
        asama, idx = "kurulum", None
    elif son.get("olay") == "test_basla":
        asama, idx = "test", son.get("idx")
    elif son.get("olay") in ("kurulum", "test"):
        asama, idx = "test", (son.get("idx", -1) + 1 if son.get("olay") == "test" else 0)
    else:
        asama, idx = str(son.get("olay")), None
    if zaman_doldu:
        r.update(sinif="timeout", hata_turu="Timeout", asama=asama, test_idx=idx,
                 hata_mesaji="zaman asimi (asama=%s%s)" % (asama, "" if idx is None else ", test=%s" % idx))
        if asama == "test" and idx is not None:
            r["test_sonuclari"].append({"idx": idx, "gecti": False, "hata_turu": "Timeout"})
    else:
        r.update(sinif="runtime_error", hata_turu="SurecSonlandi", asama=asama, test_idx=idx,
                 hata_mesaji="surec sonuc yazmadan sonlandi (rc=%s)" % rc)
    return r


def calistir(onek: str, testler=(), kurulum: str = "", zaman_asimi: float = VARSAYILAN_ZAMAN_ASIMI,
             koruma: bool = True, ilk_hatada_dur: bool = False) -> dict:
    """onek'i (aday program) derle+calistir, sonra kurulum'u, sonra her testi AYNI globals'ta sirayla calistir.
    testler bos olabilir (yalniz derleme + tanim hatasi sinyali; ör. gorunur testi olmayan HumanEval problemi)."""
    testler = list(testler or [])
    t0 = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="ksb_", ignore_cleanup_errors=True) as tmp:
        kosucu = os.path.join(tmp, "kosucu.py")
        shutil.copyfile(KOSUCU, kosucu)
        girdi = os.path.join(tmp, "girdi.json")
        with open(girdi, "w", encoding="utf-8") as f:
            json.dump({"onek": onek, "kurulum": kurulum or "", "testler": testler, "koruma": bool(koruma),
                       "ilk_hatada_dur": bool(ilk_hatada_dur)}, f, ensure_ascii=False)
        sonuc = os.path.join(tmp, "sonuc.jsonl")
        so, se = os.path.join(tmp, "stdout.txt"), os.path.join(tmp, "stderr.txt")
        zaman_doldu, rc = False, None
        with open(so, "wb") as fo, open(se, "wb") as fe:
            p = subprocess.Popen([PYTHON, "-I", "-B", "-X", "utf8", kosucu, girdi, sonuc], cwd=tmp,
                                 env=_temiz_env(tmp), stdin=subprocess.DEVNULL, stdout=fo, stderr=fe,
                                 creationflags=_PENCERESIZ)
            try:
                rc = p.wait(timeout=zaman_asimi)
            except subprocess.TimeoutExpired:
                zaman_doldu = True
                _agaci_oldur(p)
                try:
                    rc = p.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    rc = None
        olaylar = _olay_oku(sonuc)
        r = _siniflandir(olaylar, zaman_doldu, rc, len(testler))
        r["stdout_kuyruk"] = _kuyruk(so, 1000)
        r["stderr_kuyruk"] = _kuyruk(se, 1500)
    r["sure_sn"] = round(time.monotonic() - t0, 3)
    return r


def tek_program(program: str, zaman_asimi: float = VARSAYILAN_ZAMAN_ASIMI, koruma: bool = True) -> dict:
    """Resmi human-eval bicimi: tek birlesik program, tek exec. Esdegerlik testleri icin (test_sandbox.py)."""
    return calistir(program, [], "", zaman_asimi=zaman_asimi, koruma=koruma)


def ozet(r: dict, mesaj_n: int = 300, iz_n: int = 1500) -> dict:
    """problemler.jsonl icin kisaltilmis sonuc."""
    return {"sinif": r["sinif"], "hata_turu": r.get("hata_turu"), "hata_mesaji": (r.get("hata_mesaji") or "")[:mesaj_n],
            "iz": (r.get("iz") or "")[:iz_n], "asama": r.get("asama"), "test_idx": r.get("test_idx"),
            "gecen": r.get("gecen", 0), "toplam": r.get("toplam", 0), "sure_sn": r.get("sure_sn")}

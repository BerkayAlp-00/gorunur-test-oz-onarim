# -*- coding: utf-8 -*-
"""Makale ek betikleri icin ortak yardimcilar (deney-gelistirici, 2026-10-18; makale icin sonradan eklendi).

KOSUMSUZ: API yok, sandbox yok, yeni kosum yok. Yalniz runs/*/ ve sonuclar/* OKUNUR; ciktilar sonuclar/makale/ altina.
Kosum secimi scripts/analiz/k5_istatistik.py `kosum_bul` ile ayni kural: `*_<varyant>_s<seed>`, .done rc==0, gerekli
dosyalar mevcut; birden cok gecerli kosum varsa EN SONUNCUSU alinir ve uyari kaydedilir.
"""
from __future__ import annotations

import csv
import json
import math
import statistics as st
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
RUNS = WS / "runs"
SONUC = WS / "sonuclar"
CIKTI = SONUC / "makale"
SEEDS = [0, 1, 2, 3, 4]
# k5_istatistik.py satir 31-33 ile AYNI liste (data_manifest.md satir 69): gorunur testi cikarilamayan 35 HumanEval problemi
GORUNUR_YOK = {f"HumanEval/{i}" for i in (32, 38, 41, 50, 51, 67, 68, 76, 78, 79, 80, 81, 83, 84, 94, 105, 107, 108,
                                           112, 115, 116, 120, 122, 128, 129, 133, 141, 142, 143, 145, 147, 149, 156,
                                           160, 162)}
UYARILAR: list[str] = []


def oku_jsonl(p: Path) -> list[dict]:
    with open(p, encoding="utf-8") as f:
        return [json.loads(s) for s in f if s.strip()]


def oku_json(p: Path):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def task_no(t: str) -> int:
    return int(t.split("/")[1])


def kosum_bul(varyant: str, seed: int, gerekli=("metrics.json",)) -> Path | None:
    aday = []
    for d in sorted(RUNS.glob(f"*_{varyant}_s{seed}")):
        if not d.is_dir():
            continue
        try:
            dn = oku_json(d / ".done")
        except (OSError, json.JSONDecodeError):
            continue
        if dn.get("rc") == 0 and all((d / g).exists() for g in gerekli):
            aday.append(d)
    if len(aday) > 1:
        UYARILAR.append(f"{varyant} s{seed}: {len(aday)} gecerli kosum; en sonuncusu alindi: {aday[-1].name}")
    return aday[-1] if aday else None


def kosumlar(varyant: str, gerekli=("metrics.json",)) -> dict[int, Path]:
    out = {}
    for s in SEEDS:
        d = kosum_bul(varyant, s, gerekli)
        if d is None:
            raise SystemExit(f"EKSIK KOSUM: {varyant} s{s} (gerekli {gerekli}) — analiz yapilmaz")
        out[s] = d
    return out


def problemler(d: Path) -> dict[str, dict]:
    return {r["task_id"]: r for r in oku_jsonl(d / "problemler.jsonl") if r.get("ornek", 0) == 0}


def onek_deneme(r: dict, kol: str, onek: int | None) -> dict:
    """k5_istatistik.py ile ayni onek tanimi: repl k -> denemeler[:k+1][-1]; resample n -> denemeler[:n][-1];
    onek None -> nihai kayit (problemler.jsonl ust duzey alanlari)."""
    if onek is None or kol == "tek":
        return {"gizli_gecti": bool(r["gizli_gecti"]), "gorunur_gecti": r.get("gorunur_gecti"),
                "gizli_sinif": r["gizli"]["sinif"]}
    den = r.get("denemeler") or []
    idx = onek if kol == "repl" else onek - 1
    d = den[:idx + 1][-1]
    return {"gizli_gecti": bool(d.get("gizli_gecti")), "gorunur_gecti": d.get("gorunur_gecti"),
            "gizli_sinif": d.get("gizli_sinif")}


def ort_std(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None, None
    return st.mean(xs), (st.stdev(xs) if len(xs) > 1 else 0.0)


def f4(x, n=4):
    if x is None:
        return ""
    if isinstance(x, bool):
        return str(x)
    if isinstance(x, int):
        return str(x)
    if isinstance(x, float) and (math.isnan(x) or math.isinf(x)):
        return ""
    return f"{x:.{n}f}"


def yaz_csv(yol: Path, baslik: list[str], satirlar: list[list]) -> None:
    yol.parent.mkdir(parents=True, exist_ok=True)
    with open(yol, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(baslik)
        for s in satirlar:
            w.writerow(s)


def oku_csv(yol: Path) -> list[dict]:
    with open(yol, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class Dogrulama:
    """Cikti <-> bilinen kaynak sayi capraz kontrolleri. Durum: GECTI / KALDI / BILGI (kapi disi)."""

    def __init__(self, ad: str):
        self.ad = ad
        self.satirlar: list[dict] = []

    def kontrol(self, ad: str, olculen, beklenen, tol: float = 0.0, kaynak: str = "", bilgi: bool = False):
        try:
            if isinstance(beklenen, (list, tuple)):
                ok = len(olculen) == len(beklenen) and all(abs(float(a) - float(b)) <= tol + 1e-12
                                                         for a, b in zip(olculen, beklenen))
            elif isinstance(beklenen, str):
                ok = str(olculen) == beklenen
            else:
                ok = olculen is not None and abs(float(olculen) - float(beklenen)) <= tol + 1e-12
        except (TypeError, ValueError):
            ok = False
        durum = "BILGI" if bilgi else ("GECTI" if ok else "KALDI")
        if bilgi and not ok:
            durum = "BILGI-FARKLI"
        self.satirlar.append({"kontrol": ad, "olculen": olculen, "beklenen": beklenen, "tolerans": tol,
                              "durum": durum, "kaynak": kaynak})
        return ok

    def kontrol_yuvarlama(self, ad: str, olculen: float, kaynak_deger, seedler=None, kaynak: str = "", s0_kontrol=False):
        """Kaynagin YAZDIGI basamak sayisina gore kontrol (iade 3).
        kaynak_deger: kaynakta yazildigi gibi metin (or. "0.8077", "922", "2.34"); basamak sayisi buradan okunur.
          GECTI           : |olculen - kaynak| <= 0.5 birim (+ kayan nokta payi)
          BILGI-YUVARLAMA : birebir degil ama <= 1.5 birim, YA DA seed degerleri once kaynak basamagina yuvarlanip
                            ortalaninca kaynak degerine esit (kaynak yuvarlanmis ara degerlerden hesaplamis)
          BILGI-KAYNAK-HATASI (s0 degeri): s0_kontrol=True ve kaynak, ortalama yerine seed 0 degerine esit
          KALDI           : diger durumlar
        Her durumda seed'lerden yeniden hesaplanan beklenen degerler kayda yazilir."""
        ks = str(kaynak_deger).strip()
        nd = len(ks.split(".")[1]) if "." in ks else 0
        kv = float(ks)
        birim = 10.0 ** (-nd)
        eps = 1e-9
        fark = abs(float(olculen) - kv)
        ek = {"kaynak_basamak": nd, "fark": round(fark, nd + 3), "olculen_kaynak_basamagina": round(float(olculen), nd)}
        yuv_ort = None
        if seedler:
            ek["seedler"] = [round(float(x), 6) for x in seedler]
            yuv_ort = sum(round(float(x), nd) for x in seedler) / len(seedler)
            ek["yuvarlanmis_seedlerin_ort"] = round(yuv_ort, nd + 2)
            ek["s0"] = round(float(seedler[0]), nd + 2)
        if fark <= 0.5 * birim + eps:
            durum = "GECTI"
        elif s0_kontrol and seedler and abs(float(seedler[0]) - kv) <= 0.5 * birim + eps:
            durum = "BILGI-KAYNAK-HATASI (s0 degeri)"
        elif fark <= 1.5 * birim + eps or (yuv_ort is not None and abs(yuv_ort - kv) <= 0.5 * birim + eps):
            durum = "BILGI-YUVARLAMA"
        else:
            durum = "KALDI"
        self.satirlar.append({"kontrol": ad, "olculen": olculen, "beklenen": ks, "tolerans": 0.5 * birim,
                              "durum": durum, "kaynak": kaynak, **ek})
        return durum

    def kaldi(self) -> int:
        return sum(1 for s in self.satirlar if s["durum"] == "KALDI")

    def yaz(self) -> int:
        CIKTI.mkdir(parents=True, exist_ok=True)
        out = {"betik": self.ad, "kaldi": self.kaldi(), "toplam": len(self.satirlar),
               "uyarilar": list(UYARILAR), "kontroller": self.satirlar}
        (CIKTI / f"dogrulama_{self.ad}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str),
                                                         encoding="utf-8")
        print(f"--- dogrulama [{self.ad}]: {len(self.satirlar)} kontrol, KALDI {self.kaldi()} ---")
        for s in self.satirlar:
            if s["durum"] != "GECTI":
                print(f"  {s['durum']:<12} {s['kontrol']}: olculen={s['olculen']} beklenen={s['beklenen']} "
                      f"(tol {s['tolerans']}; {s['kaynak']})")
        for u in UYARILAR:
            print("  UYARI:", u)
        return self.kaldi()

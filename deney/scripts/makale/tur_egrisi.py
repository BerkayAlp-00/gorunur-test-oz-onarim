# -*- coding: utf-8 -*-
"""Madde 5 — Delta-vs-tur orkestrasyon egrisi (tur 0-3 + K5), makale icin sonradan eklendi.

KOSUMSUZ. Kart/ebeveyn/karar tablosu gunluk/deney-gunlugu.md tur tablosundan AYNEN alindi (yeniden yorumlanmadi);
skorlar kosum ciktilarindan yeniden hesaplanir: val metrics.json -> val_pass1; test test_kilitli.json -> test_pass1
(test H01/H02 = K5-H03/H04 kosumlarinin k1 oneki, k5_istatistik.py tanimi). Maliyet: kartin 5 tam kosumunun
metrics.json -> cagri_sayisi (mantiksal), api_cagri_sayisi (canli) ve .done -> sure_sn. Tur atamasi config.json -> kuyruk.
kumulatif_sure_sn = bu kartin son tam kosumunun bitisine kadar biten TUM kosumlarin (duman/on-ucus/referans/gecersiz dahil)
.done sure_sn toplami (kosum suresi; bosta gecen duvar saati dahil degil).
Cikti: sonuclar/makale/tur_egrisi.csv, dogrulama_tur_egrisi.json
"""
from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mk_ortak as O  # noqa: E402

KUYRUK_TUR = {"k3-baseline": "0", "tur1": "1", "tur1-k": "1", "tur1-k-tekrar": "1", "tur2-t08": "2", "tur2": "2",
              "tur3": "3", "tur3-oracle": "3", "k5-port": "K5", "k5-a": "K5", "k5-b": "K5", "k5-b-v2": "K5"}
TUR_SIRA = ["0", "1", "2", "3", "K5"]
# (tur, kume, kart, varyant, onek, hipotez, ebeveyn_kart, karar (gunluk), rol)
KARTLAR = [
    ("0", "val", "baseline", "baseline", None, "-", None, "SARI -> sef kabul (referans)", "referans"),
    ("1", "val", "baseline_resample", "baseline_resample", None, "H01 kontrol", "baseline", "kontrol (esit-cagri)", "kontrol"),
    ("1", "val", "H01", "H01_repl_k1", None, "H01", "baseline", "TUT", "aday"),
    ("1", "val", "H02", "H02_repl_k1_deger", None, "H02", "H01", "TUT", "aday"),
    ("1", "val", "baseline_resample6", "baseline_resample6", None, "H03 kontrol", "baseline_resample",
     "kontrol (esit-cagri)", "kontrol"),
    ("1", "val", "H03", "H03_repl_k5", None, "H03", "H01", "TUT (dikkat notlu)", "aday"),
    ("2", "val", "T08@6", "baseline_resample6_T08", None, "K01 (kontrol)", "baseline_resample6", "IDDIA KORUNDU (kontrol)",
     "kontrol"),
    ("2", "val", "H04", "H04_repl_k5_deger", None, "H04", "H03", "TUT (yeni sampiyon, dikkat notlu)", "aday"),
    ("2", "val", "H05", "H05_repl_k5_taze", None, "H05", "H03", "OLDUR (sonucsuz)", "aday"),
    ("3", "val", "H06", "H06_repl_k5_deger_elestiri", None, "H06", "H04", "OLDUR (etkisiz)", "aday"),
    ("3", "val", "O01", "O01_ORACLE_k5_deger", None, "O01 (ORACLE)", "H04", "GECERLI (O-a), siralama disi", "oracle"),
    ("K5", "test", "baseline", "K5-baseline", None, "-", None, "referans (test)", "referans"),
    ("K5", "test", "H01 (=H03@k1)", "K5-H03_repl_k5", 1, "H01", "baseline", "onek (ayri kosum degil)", "aday"),
    ("K5", "test", "H02 (=H04@k1)", "K5-H04_repl_k5_deger", 1, "H02", "H01 (=H03@k1)", "onek (ayri kosum degil)", "aday"),
    ("K5", "test", "H03", "K5-H03_repl_k5", None, "H03", "H01 (=H03@k1)", "test kolu", "aday"),
    ("K5", "test", "H04", "K5-H04_repl_k5_deger", None, "H04", "H03", "CIKIS B — ANLASILDI-GECEMEDI (sampiyon)", "aday"),
    ("K5", "test", "R6@6", "K5-baseline_resample6", None, "kontrol", "baseline", "kontrol (esit-cagri)", "kontrol"),
    ("K5", "test", "T08@6", "K5-baseline_resample6_T08", None, "K01 kontrol", "R6@6", "kontrol (esit-cagri)", "kontrol"),
]
TUT = {"TUT", "TUT (dikkat notlu)", "TUT (yeni sampiyon, dikkat notlu)"}
# gunluk tur tablosu / software_manifest varyant tablosu degerleri (capraz kontrol)
GUNLUK_PASS = {("val", "baseline"): (0.7292, 0.0065), ("val", "H01"): (0.7821, 0.0073), ("val", "H02"): (0.7969, 0.0075),
               ("val", "H03"): (0.8156, 0.0134), ("val", "T08@6"): (0.7875, 0.0098), ("val", "H04"): (0.8389, 0.0090),
               ("val", "H05"): (0.8109, 0.0090), ("val", "H06"): (0.8350, 0.0090), ("val", "O01"): (0.8903, 0.0089),
               ("val", "baseline_resample"): (0.7518, 0.0051), ("val", "baseline_resample6"): (0.7626, 0.0039),
               ("test", "baseline"): (0.8244, 0.0067)}
GUNLUK_DELTA = {("val", "H01", "baseline"): 5.29, ("val", "H02", "H01"): 1.48, ("val", "H03", "H01"): 3.35,
                ("val", "H04", "H03"): 2.34, ("val", "H05", "H03"): -0.47, ("val", "H06", "H04"): -0.39,
                ("val", "O01", "H04"): 5.14, ("test", "H04", "baseline"): 4.76, ("test", "H02 (=H04@k1)", "H01 (=H03@k1)"): 0.24,
                ("test", "H04", "H03"): 0.98, ("test", "H03", "H01 (=H03@k1)"): 2.32, ("test", "R6@6", "baseline"): 2.44}
BASLIK = ["tur", "kume", "kart", "varyant", "hipotez", "ebeveyn", "karar", "rol", "n_seed", "pass1_ort", "pass1_std",
          "pass1_s0_s4", "delta_vs_baseline_pp", "delta_vs_ebeveyn_pp", "en_iyi_gecerli_pass1", "en_iyi_gecerli_delta_pp",
          "kart_cagri_mantiksal", "kart_api_cagri", "kart_sure_sn", "kart_son_bitis", "kumulatif_sure_sn",
          "kumulatif_api_cagri", "tur_kosum_sayisi", "tur_gecersiz_kosum", "tur_sure_sn", "kosum_duvar_saati_sa", "kaynak",
          "not"]


def zaman(s):
    return datetime.fromisoformat(s) if s else None


def main() -> int:
    D = O.Dogrulama("tur_egrisi")
    # --- tum damgali kosumlar: tur, sure, bitis, api cagri ---
    tum = []
    for d in sorted(O.RUNS.iterdir()):
        if not d.is_dir() or not (d / ".done").exists():
            continue
        try:
            dn = O.oku_json(d / ".done")
            cf = O.oku_json(d / "config.json") if (d / "config.json").exists() else {}
        except Exception as e:  # sayilir, bastirilmaz
            O.UYARILAR.append(f"{d.name}: okunamadi ({e})")
            continue
        m = dn.get("metrics") or {}
        tum.append({"ad": d.name, "tur": KUYRUK_TUR.get(cf.get("kuyruk"), "?"), "kuyruk": cf.get("kuyruk"),
                    "rc": dn.get("rc"), "sure": float(dn.get("sure_sn") or 0.0), "bitis": zaman(dn.get("bitis")),
                    "baslangic": zaman(cf.get("baslangic")), "api": int(m.get("api_cagri_sayisi") or 0)})
    bilinmeyen = [k["ad"] for k in tum if k["tur"] == "?"]
    D.kontrol("kuyrugu bilinmeyen damgali kosum", len(bilinmeyen), 0, 0, "config.json -> kuyruk", bilgi=True)
    if bilinmeyen:
        O.UYARILAR.append("kuyrugu bilinmeyen: " + ", ".join(bilinmeyen[:20]))
    D.kontrol("damgali kosum sayisi (manifest: 213)", len(tum), 213, 0, "software_manifest Genel Bakis", bilgi=True)
    tur_ozet = {}
    for t in TUR_SIRA:
        ks = [k for k in tum if k["tur"] == t]
        # duvar saati: kuyruk basina (ilk baslangic -> son bitis) araliklarinin toplami; kuyruklar arasi bekleme
        # (or. tur 1'de tur1-k ile tur1-k-tekrar arasindaki ~13 sa) dahil DEGIL
        duvar = 0.0
        for kq in sorted({k["kuyruk"] for k in ks}, key=str):
            kk = [k for k in ks if k["kuyruk"] == kq]
            bas = [k["baslangic"] for k in kk if k["baslangic"]]
            bit = [k["bitis"] for k in kk if k["bitis"]]
            if bas and bit:
                duvar += (max(bit) - min(bas)).total_seconds()
        tur_ozet[t] = {"n": len(ks), "gecersiz": sum(1 for k in ks if k["rc"] != 0), "sure": sum(k["sure"] for k in ks),
                       "duvar": duvar if ks else None}
    duvar03 = sum(tur_ozet[t]["duvar"] or 0 for t in ("0", "1", "2", "3"))
    # BILGI (iade 4): olculen deger KOSUM duvar saatidir (kuyruk basina ilk baslangic -> son bitis). Gunlukteki
    # "~4.3 sa" sefin ajan/orkestrasyon suresini de kapsayan kaba tahmindir; ikisi ayni buyukluk degildir.
    D.kontrol(f"tur 0-3 kosum duvar saati toplami (sa) {duvar03 / 3600:.2f} [gunluk ~4.3 sa = ajan suresi dahil kaba "
              f"tahmin; ayni buyukluk degil]", round(duvar03 / 3600, 1), 4.3, 0.3,
              "deney-gunlugu.md Butce sayaci (~4.3 sa)", bilgi=True)

    # --- kart degerleri ---
    deg = {}
    for tur, kume, kart, var, onek, hip, ebe, karar, rol in KARTLAR:
        gerekli = ("metrics.json", "test_kilitli.json", "problemler.jsonl") if kume == "test" else ("metrics.json",)
        K = O.kosumlar(var, gerekli)
        if kume == "val":
            p = [O.oku_json(K[s] / "metrics.json")["val_pass1"] for s in O.SEEDS]
        elif onek is None:
            p = [O.oku_json(K[s] / "test_kilitli.json")["test_pass1"] for s in O.SEEDS]
        else:
            p = [O.oku_json(K[s] / "test_kilitli.json")[f"test_pass1_k{onek}"] for s in O.SEEDS]
        if onek is None:
            ms = [O.oku_json(K[s] / "metrics.json") for s in O.SEEDS]
            dns = [O.oku_json(K[s] / ".done") for s in O.SEEDS]
            maliyet = (sum(m.get("cagri_sayisi", 0) for m in ms), sum(m.get("api_cagri_sayisi", 0) for m in ms),
                       sum(float(x.get("sure_sn") or 0) for x in dns), max(zaman(x.get("bitis")) for x in dns))
        else:
            maliyet = None
        deg[(kume, kart)] = {"p": p, "maliyet": maliyet, "runs": [K[s].name for s in O.SEEDS]}

    satirlar = []
    en_iyi = {"val": None, "test": None}
    for tur, kume, kart, var, onek, hip, ebe, karar, rol in KARTLAR:
        v = deg[(kume, kart)]
        pm, ps = O.ort_std(v["p"])
        b = deg[(kume, "baseline")]["p"]
        d_b = 100 * O.ort_std([x - y for x, y in zip(v["p"], b)])[0]
        d_e = 100 * O.ort_std([x - y for x, y in zip(v["p"], deg[(kume, ebe)]["p"])])[0] if ebe else None
        if rol == "referans" or karar in TUT or (kume == "test" and kart == "H04"):
            if en_iyi[kume] is None or pm > en_iyi[kume]:
                en_iyi[kume] = pm
        bm = O.ort_std(b)[0]
        mal = v["maliyet"]
        if mal:
            son = mal[3]
            kum_sure = sum(k["sure"] for k in tum if k["bitis"] and k["bitis"] <= son)
            kum_api = sum(k["api"] for k in tum if k["bitis"] and k["bitis"] <= son)
        else:
            son = kum_sure = kum_api = None
        to = tur_ozet[tur]
        notu = ""
        if rol == "oracle":
            notu = "ORACLE: gizli test geri beslemesi; dagitilamaz ust sinir, en iyi gecerli seriye GIRMEZ"
        elif onek:
            notu = "test oneki: ayri kosum degil; maliyet ana kosumda"
        satirlar.append([tur, kume, kart, var, hip, ebe or "", karar, rol, len(v["p"]), O.f4(pm), O.f4(ps),
                         ";".join(O.f4(x) for x in v["p"]), O.f4(d_b, 2), O.f4(d_e, 2) if d_e is not None else "",
                         O.f4(en_iyi[kume]), O.f4(100 * (en_iyi[kume] - bm), 2),
                         mal[0] if mal else "", mal[1] if mal else "", O.f4(mal[2], 1) if mal else "",
                         son.isoformat() if son else "", O.f4(kum_sure, 1) if kum_sure is not None else "",
                         kum_api if kum_api is not None else "", to["n"], to["gecersiz"], O.f4(to["sure"], 1),
                         O.f4(to["duvar"] / 3600, 2) if to["duvar"] is not None else "",
                         "runs: " + ";".join(v["runs"]) + " | karar: gunluk/deney-gunlugu.md tur tablosu", notu])
        # capraz kontrol
        # kontroller kaynagin yazdigi basamaga gore (iade 3): GECTI / BILGI-YUVARLAMA / KALDI
        if (kume, kart) in GUNLUK_PASS:
            gm, gs = GUNLUK_PASS[(kume, kart)]
            D.kontrol_yuvarlama(f"{kume} {kart} pass1 ort", pm, f"{gm:.4f}", v["p"], "deney-gunlugu.md / manifest")
            D.kontrol_yuvarlama(f"{kume} {kart} pass1 std", ps, f"{gs:.4f}", None, "deney-gunlugu.md / manifest")
        if ebe and (kume, kart, ebe) in GUNLUK_DELTA:
            D.kontrol_yuvarlama(f"{kume} {kart} - {ebe} (pp)", d_e, f"{GUNLUK_DELTA[(kume, kart, ebe)]:.2f}",
                                [100 * (x - y) for x, y in zip(v["p"], deg[(kume, ebe)]["p"])],
                                "deney-gunlugu.md / k5-istatistik.json")
        if (kume, kart, "baseline") in GUNLUK_DELTA and ebe != "baseline":
            D.kontrol_yuvarlama(f"{kume} {kart} - baseline (pp)", d_b, f"{GUNLUK_DELTA[(kume, kart, 'baseline')]:.2f}",
                                [100 * (x - y) for x, y in zip(v["p"], b)], "deney-gunlugu.md / k5-istatistik.json")
    D.kontrol_yuvarlama("test p0 (test baseline)", O.ort_std(deg[("test", "baseline")]["p"])[0], "0.8244",
                        deg[("test", "baseline")]["p"], "karar.md §0")
    O.yaz_csv(O.CIKTI / "tur_egrisi.csv", BASLIK, satirlar)
    return D.yaz()


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)

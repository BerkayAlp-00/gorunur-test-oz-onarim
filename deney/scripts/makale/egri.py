# -*- coding: utf-8 -*-
"""Madde 2 — val ve test cagri/token egrileri (k ve n onekleri), 5 seed ort ± std (makale icin sonradan eklendi).

KOSUMSUZ. Okunan: val tam kosumlarin metrics.json'u (val_pass1_k*|n*, cagri_per_problem_k*|n*, token_per_problem_k*|n*;
tek-pas icin val_pass1 / cagri_per_problem / token_per_problem); test: K5 kosumlarinin test_kilitli.json'u (skor ve egri
sayaclari) + metrics.json (rakibin cagri/token'i). Bu sayaclar dongu_cekirdek.py:785-792'de uretildi; burada yalniz
toplanir.
Cikti: sonuclar/makale/egri_val.csv, egri_test.csv, dogrulama_egri.json.
Kullanim: env\\.venv\\Scripts\\python.exe -I -X utf8 scripts\\makale\\egri.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mk_ortak as O  # noqa: E402

# kol -> (varyant, eksen, adimlar, T, geri_besleme)
VAL = [
    ("baseline", "baseline", "tek", [1], 0.2, "-"),
    ("baseline_resample", "baseline_resample", "n", [1, 2], 0.2, "-"),
    ("R6", "baseline_resample6", "n", [1, 2, 3, 4, 5, 6], 0.2, "-"),
    ("T08", "baseline_resample6_T08", "n", [1, 2, 3, 4, 5, 6], 0.8, "-"),
    ("H01", "H01_repl_k1", "k", [1], 0.2, "iz"),
    ("H02", "H02_repl_k1_deger", "k", [1], 0.2, "deger"),
    ("H03", "H03_repl_k5", "k", [1, 2, 3, 4, 5], 0.2, "iz"),
    ("H04", "H04_repl_k5_deger", "k", [1, 2, 3, 4, 5], 0.2, "deger"),
    ("H05", "H05_repl_k5_taze", "k", [1, 2, 3, 4, 5], 0.2, "iz (taze)"),
    ("H06", "H06_repl_k5_deger_elestiri", "k", [1, 2, 3, 4, 5], 0.2, "deger+elestiri"),
]
TEST = [
    ("baseline", "K5-baseline", "tek", [1], 0.2, "-"),
    ("H03", "K5-H03_repl_k5", "k", [1, 2, 3, 4, 5], 0.2, "iz"),
    ("H04", "K5-H04_repl_k5_deger", "k", [1, 2, 3, 4, 5], 0.2, "deger"),
    ("R6", "K5-baseline_resample6", "n", [1, 2, 3, 4, 5, 6], 0.2, "-"),
    ("T08", "K5-baseline_resample6_T08", "n", [1, 2, 3, 4, 5, 6], 0.8, "-"),
]
BASLIK = ["kume", "kol", "varyant", "eksen", "adim", "T", "geri_besleme", "n_seed", "pass1_ort", "pass1_std",
          "pass1_s0", "pass1_s1", "pass1_s2", "pass1_s3", "pass1_s4", "cagri_ort", "cagri_std", "token_ort", "token_std",
          "run_ids"]
# ablasyon.csv 'ad' -> (kume, kol, adim) eslemesi (capraz kontrol icin)
ABL = {
    ("val", "baseline (tek-pas)"): ("baseline", 1), ("val", "H01 (=H03@k1)"): ("H01", 1),
    ("val", "H03@k2"): ("H03", 2), ("val", "H03@k3"): ("H03", 3), ("val", "H03@k4"): ("H03", 4),
    ("val", "H03 (k5)"): ("H03", 5), ("val", "H02 (=H04@k1)"): ("H02", 1), ("val", "H04@k2"): ("H04", 2),
    ("val", "H04@k3"): ("H04", 3), ("val", "H04@k4"): ("H04", 4), ("val", "H04 (k5; sampiyon)"): ("H04", 5),
    ("val", "resample@2"): ("baseline_resample", 2), ("val", "resample6@3"): ("R6", 3),
    ("val", "resample6@4"): ("R6", 4), ("val", "resample6@5"): ("R6", 5), ("val", "resample6@6"): ("R6", 6),
    **{("val", f"T08@{n}"): ("T08", n) for n in range(1, 7)},
    ("val", "H05 (taze baslangic; OLDUR)"): ("H05", 5), ("val", "H06 (elestirmen; OLDUR)"): ("H06", "k5+elestiri"),
    ("test", "baseline (tek-pas)"): ("baseline", 1), ("test", "H01 (=H03@k1)"): ("H03", 1),
    ("test", "H03@k2"): ("H03", 2), ("test", "H03@k3"): ("H03", 3), ("test", "H03@k4"): ("H03", 4),
    ("test", "H03 (k5)"): ("H03", 5), ("test", "H02 (=H04@k1)"): ("H04", 1), ("test", "H04@k2"): ("H04", 2),
    ("test", "H04@k3"): ("H04", 3), ("test", "H04@k4"): ("H04", 4), ("test", "H04 (k5; sampiyon)"): ("H04", 5),
    ("test", "R6@2"): ("R6", 2), ("test", "R6@3 (kesifsel)"): ("R6", 3), ("test", "R6@4 (kesifsel)"): ("R6", 4),
    ("test", "R6@5 (kesifsel)"): ("R6", 5), ("test", "R6@6"): ("R6", 6),
    ("test", "T08@1"): ("T08", 1), ("test", "T08@2"): ("T08", 2), ("test", "T08@3 (kesifsel)"): ("T08", 3),
    ("test", "T08@4 (kesifsel)"): ("T08", 4), ("test", "T08@5 (kesifsel)"): ("T08", 5), ("test", "T08@6"): ("T08", 6),
}


def nokta(kume, M, S, eksen, adim):
    """M: metrics.json, S: test_kilitli.json (test) ya da None. (pass, cagri, token) dondurur."""
    on = kume
    skor = S if kume == "test" else M
    if eksen == "tek":
        return skor[f"{on}_pass1"], M.get("cagri_per_problem"), M.get("token_per_problem")
    if eksen == "k+elestiri":
        return skor[f"{on}_pass1"], M.get("cagri_per_problem"), M.get("token_per_problem")
    h = "k" if eksen == "k" else "n"
    # cagri/token egri sayaclari skor tasimaz: metrics.json'da (val ve test) yazili; yoksa test_kilitli.json'a bakilir
    c = M.get(f"cagri_per_problem_{h}{adim}", (S or {}).get(f"cagri_per_problem_{h}{adim}"))
    t = M.get(f"token_per_problem_{h}{adim}", (S or {}).get(f"token_per_problem_{h}{adim}"))
    return skor[f"{on}_pass1_{h}{adim}"], c, t


def topla(kume, tanimlar):
    satirlar, tablo = [], {}
    for kol, var, eksen, adimlar, T, gb in tanimlar:
        gerekli = ("metrics.json", "test_kilitli.json") if kume == "test" else ("metrics.json",)
        K = O.kosumlar(var, gerekli)
        Ms = {s: O.oku_json(K[s] / "metrics.json") for s in O.SEEDS}
        Ss = {s: (O.oku_json(K[s] / "test_kilitli.json") if kume == "test" else None) for s in O.SEEDS}
        for s in O.SEEDS:
            assert Ms[s].get("kume") in (kume, None), f"{K[s].name}: kume {Ms[s].get('kume')} != {kume}"
            if kume == "val":
                assert not any(k.startswith("test_") for k in Ms[s]), f"{K[s].name}: val metrics'te test_ anahtari"
        noktalar = [(eksen, a) for a in adimlar]
        if kol == "H06":
            noktalar.append(("k+elestiri", "k5+elestiri"))
        for eks, a in noktalar:
            p, c, t = zip(*[nokta(kume, Ms[s], Ss[s], eks, a) for s in O.SEEDS])
            pm, ps = O.ort_std(list(p))
            cm, cs = O.ort_std(list(c))
            tm, ts = O.ort_std(list(t))
            tablo[(kol, a)] = {"p": pm, "seed": list(p), "c": cm, "t": tm, "cs": list(c), "ts": list(t),
                               "runs": [K[s].name for s in O.SEEDS]}
            satirlar.append([kume, kol, var, eks, a, T, gb, len(p), O.f4(pm), O.f4(ps), *[O.f4(x) for x in p],
                             O.f4(cm), O.f4(cs), O.f4(tm, 2), O.f4(ts, 2), ";".join(K[s].name for s in O.SEEDS)])
    return satirlar, tablo


def main() -> int:
    D = O.Dogrulama("egri")
    sv, tv = topla("val", VAL)
    st_, tt = topla("test", TEST)
    O.yaz_csv(O.CIKTI / "egri_val.csv", BASLIK, sv)
    O.yaz_csv(O.CIKTI / "egri_test.csv", BASLIK, st_)

    # --- capraz kontrol + ablasyon_denetim.csv: ablasyon.csv'nin dolu her hucresi (iade 2-3) ---
    # ablasyon.csv DEGISTIRILMEZ; her dolu pass/cagri/token hucresi seed ortalamasiyla tek tek karsilastirilir.
    denetim = []
    for i, r in enumerate(O.oku_csv(O.SONUC / "ablasyon.csv"), start=2):
        if r["satir_tipi"] != "kol":
            continue
        anahtar = ABL.get((r["kume"], r["ad"]))
        if anahtar is None:
            continue
        tab = (tv if r["kume"] == "val" else tt).get(anahtar)
        ad = f"{r['kume']} {r['ad']}"
        if tab is None:
            D.kontrol(f"{ad}: egride nokta yok", None, r["pass1_ort"], kaynak="ablasyon.csv")
            continue
        hucreler = [("pass1_ort", tab["p"], tab["seed"]), ("cagri_per_problem", tab["c"], tab["cs"]),
                    ("token_per_problem", tab["t"], tab["ts"])]
        for alan, olc, seedler in hucreler:
            if not r[alan]:
                continue
            durum = D.kontrol_yuvarlama(f"{ad} {alan}", olc, r[alan], seedler,
                                        f"ablasyon.csv satir {i} (kaynak sutunu: {r['kaynak']})", s0_kontrol=True)
            son = D.satirlar[-1]
            denetim.append([r["kume"], r["ad"], alan, r[alan], son["kaynak_basamak"], O.f4(olc, 6),
                            O.f4(son["olculen_kaynak_basamagina"], son["kaynak_basamak"]),
                            O.f4(son.get("yuvarlanmis_seedlerin_ort"), son["kaynak_basamak"] + 2),
                            *[O.f4(x, 6) for x in seedler], O.f4(son["fark"], son["kaynak_basamak"] + 3), durum,
                            i, r["kaynak"], ";".join(tab["runs"])])
        if r["pass1_seed_s0_s4"]:
            D.kontrol(f"{ad} pass1 seedler", [round(x, 4) for x in tab["seed"]],
                      [float(x) for x in r["pass1_seed_s0_s4"].split(";")], 0.00005 + 1e-9, "ablasyon.csv")
    O.yaz_csv(O.CIKTI / "ablasyon_denetim.csv",
              ["kume", "ad", "alan", "ablasyon_degeri", "basamak", "seed_ort_kesin", "seed_ort_ablasyon_basamagi",
               "yuvarlanmis_seedlerin_ort", "s0", "s1", "s2", "s3", "s4", "fark", "durum", "ablasyon_satir",
               "ablasyon_kaynak_sutunu", "run_ids"], denetim)
    # --- leaderboard/gunluk ana degerleri (val) ---
    for kol, a, bek in [("baseline", 1, "0.7292"), ("H01", 1, "0.7821"), ("H02", 1, "0.7969"), ("H03", 5, "0.8156"),
                        ("H04", 5, "0.8389"), ("H05", 5, "0.8109"), ("H06", "k5+elestiri", "0.8350"),
                        ("baseline_resample", 2, "0.7518"), ("R6", 6, "0.7626"), ("T08", 6, "0.7875")]:
        D.kontrol_yuvarlama(f"val {kol}@{a} pass1_ort (gunluk/manifest)", tv[(kol, a)]["p"], bek, tv[(kol, a)]["seed"],
                            "deney-gunlugu.md / software_manifest varyant tablosu")
    # karar.md §2: test kol tablosu
    for kol, a, bek in [("baseline", 1, "0.8244"), ("H03", 1, "0.8390"), ("H04", 1, "0.8415"), ("H03", 5, "0.8622"),
                        ("H04", 5, "0.8720"), ("R6", 6, "0.8488"), ("T08", 6, "0.8488"), ("T08", 2, "0.8317"),
                        ("T08", 1, "0.8122")]:
        D.kontrol_yuvarlama(f"test {kol}@{a} pass1_ort (karar §2)", tt[(kol, a)]["p"], bek, tt[(kol, a)]["seed"],
                            "karar.md §2")
    ozet = {}
    for d in denetim:
        ozet[d[14]] = ozet.get(d[14], 0) + 1
    print("ablasyon_denetim:", ozet)
    return D.yaz()


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)

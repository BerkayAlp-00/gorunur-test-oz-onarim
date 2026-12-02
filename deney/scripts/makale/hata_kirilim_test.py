# -*- coding: utf-8 -*-
"""Madde 3 — TEST (HumanEval 164) hata kirilimi + val/test birlesik tablo (makale icin sonradan eklendi).

KOSUMSUZ; scripts/analiz/hata_analizi.py DEGISTIRILMEDI (o betik MBPP'ye sabit ve skoru metrics.json'dan okur; testte skor
test_kilitli.json / problemler.jsonl'da). Bu betik bagimsizdir; bolum adlari hata-kirilim.csv ile aynidir.
Okunan: runs/*_K5-{baseline, H03_repl_k5, H04_repl_k5_deger, baseline_resample6_T08}_s0..s4/{problemler.jsonl,
test_kilitli.json}; sonuclar/hata-kirilim.csv (val baseline), sonuclar/hata-kirilim-H04.csv (val H04).

Tanimlar (nihai kod = problemler.jsonl ust duzey kaydi; gizli sinif = kayit["gizli"]["sinif"]):
  * gorunur testi olmayan 35 problem (k5_istatistik.py listesi) 1b/1c/1d'de "gorunur" hucrelerine GIRMEZ; ayri
    gorunur_test_yok&gizli_{pass,fail} satirlari 164'e tamamlar (oranlar /164).
  * havuz (ilk pas): dongu kollarinda denemeler[0].gorunur_gecti == False; rakipte gorunur_gecti is False (null = test yok).
    T08'in ilk pasi T=0.8 ornegidir (baseline DEGIL).
Cikti: sonuclar/makale/hata_kirilim_test.csv, hata_kirilim_birlesik.csv, dogrulama_hata_kirilim.json
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mk_ortak as O  # noqa: E402

KOLLAR = [("baseline", "K5-baseline", "tek"), ("H03", "K5-H03_repl_k5", "repl"),
          ("H04", "K5-H04_repl_k5_deger", "repl"), ("T08@6", "K5-baseline_resample6_T08", "resample")]
ANA = ["pass", "assertion_fail", "runtime_error", "syntax_error", "timeout"]
BASLIK = ["kume", "kol", "bolum", "kategori", "s0", "s1", "s2", "s3", "s4", "ort", "std", "birim", "not"]
K_PASS_FAIL = "gorunur_pass&gizli_fail (geri beslemenin GOREMEDIGI)"
K_FAIL_FAIL = "gorunur_fail&gizli_fail (geri beslemenin GOREBILECEGI)"
K_FAIL_PASS = "gorunur_fail&gizli_pass (MBPP'de 0 olmali)"


def sinif_turu(g):
    return f"runtime_error:{g['hata_turu']}" if g["sinif"] == "runtime_error" else g["sinif"]


def gorunur_var(t):
    return t not in O.GORUNUR_YOK


def ilk_gorunur_fail(r, tur):
    if tur == "tek":
        return r.get("gorunur_gecti") is False
    den = r.get("denemeler") or []
    return bool(den) and den[0].get("gorunur_gecti") is False


def ilk_gizli(r, tur):
    if tur == "tek":
        return bool(r["gizli_gecti"])
    return bool((r.get("denemeler") or [{}])[0].get("gizli_gecti"))


def main() -> int:
    D = O.Dogrulama("hata_kirilim")
    P, TK = {}, {}
    for kol, var, tur in KOLLAR:
        K = O.kosumlar(var, ("problemler.jsonl", "test_kilitli.json"))
        P[kol] = {s: O.problemler(K[s]) for s in O.SEEDS}
        TK[kol] = {s: O.oku_json(K[s] / "test_kilitli.json") for s in O.SEEDS}
    gorevler = sorted(P["baseline"][0], key=O.task_no)
    N = len(gorevler)
    D.kontrol("test problem sayisi", N, 164, kaynak="data_manifest / k5-istatistik.json n_problem")
    D.kontrol("gorunur testsiz alt grup", sum(1 for t in gorevler if not gorunur_var(t)), 35, kaynak="k5-istatistik alt_grup_n")
    var_ids = [t for t in gorevler if gorunur_var(t)]
    yok_ids = [t for t in gorevler if not gorunur_var(t)]

    satirlar = []
    # (kol, bolum, kategori) -> [seed degerleri].
    # DUZELTME (iade 1, 2026-10-18): anahtar onceden (kol, kategori) idi; 'assertion_fail' / 'runtime_error' /
    # 'syntax_error' / 'timeout' kategori adlari 1_gizli_sinif, 1c ve 1d bolumlerinde TEKRARLANDIGI icin 1. bolumun
    # degerleri en son 1d (gorunur_pass&gizli_fail sinifi = kor nokta) degerleriyle EZILIYOR ve test_kilitli.json
    # kontrolu yanlis satiri okuyordu. CSV satirlari dogruydu; yalniz kontrol yanlisti. Artik bolum anahtarda ve
    # tekrar eden anahtar hata verir.
    sayim = {}

    def ekle(kol, bolum, kat, deg, birim="oran", notu=""):
        vals = [deg[s] for s in O.SEEDS]
        m, sd = O.ort_std(vals)
        fmt = (lambda x: O.f4(x)) if birim == "oran" else (lambda x: "" if x is None else (str(x) if isinstance(x, int) else O.f4(x)))
        satirlar.append(["test", kol, bolum, kat, *[fmt(v) for v in vals], O.f4(m), O.f4(sd), birim, notu])
        assert (kol, bolum, kat) not in sayim, f"tekrar eden satir anahtari: {(kol, bolum, kat)}"
        sayim[(kol, bolum, kat)] = vals

    for kol, var, tur in KOLLAR:
        S = P[kol]
        # 1. gizli sinif
        for k in ANA:
            ekle(kol, "1_gizli_sinif", k, {s: sum(S[s][t]["gizli"]["sinif"] == k for t in gorevler) / N for s in O.SEEDS})
        rt = sorted({sinif_turu(S[s][t]["gizli"]) for s in O.SEEDS for t in gorevler} - set(ANA))
        for k in rt:
            ekle(kol, "1_gizli_runtime_turu", k,
                 {s: sum(sinif_turu(S[s][t]["gizli"]) == k for t in gorevler) / N for s in O.SEEDS})

        # 1b. gorunur x gizli (nihai kod; gorunur testi olan 129 problemde), oranlar /164
        def iki(s, t):
            r = S[s][t]
            return bool(r.get("gorunur_gecti")), bool(r["gizli_gecti"])
        for (gv, gz), ad in [((True, True), "gorunur_pass&gizli_pass"), ((True, False), K_PASS_FAIL),
                             ((False, False), K_FAIL_FAIL), ((False, True), K_FAIL_PASS)]:
            ekle(kol, "1b_gorunur_x_gizli", ad, {s: sum(iki(s, t) == (gv, gz) for t in var_ids) / N for s in O.SEEDS},
                 notu="yalniz gorunur testi olan 129 problem; payda 164")
        ekle(kol, "1b_gorunur_x_gizli", "gorunur_test_yok&gizli_pass",
             {s: sum(bool(S[s][t]["gizli_gecti"]) for t in yok_ids) / N for s in O.SEEDS}, notu="35 problem; payda 164")
        ekle(kol, "1b_gorunur_x_gizli", "gorunur_test_yok&gizli_fail",
             {s: sum(not S[s][t]["gizli_gecti"] for t in yok_ids) / N for s in O.SEEDS}, notu="35 problem; payda 164")
        ekle(kol, "1b_gorunur_x_gizli", "gorunur_fail payi / tum gizli_fail",
             {s: (sum(iki(s, t) == (False, False) for t in var_ids) /
                  max(1, sum(not S[s][t]["gizli_gecti"] for t in gorevler))) for s in O.SEEDS},
             notu="nihai kodda geri beslemenin erisebildigi hata payi (baseline icin = pi)")
        # 1c / 1d
        for k in ANA[1:]:
            ekle(kol, "1c_gorunur_fail_sinif", k,
                 {s: sum(S[s][t].get("gorunur_gecti") is False and S[s][t]["gorunur"]["sinif"] == k for t in var_ids) / N
                  for s in O.SEEDS}, notu="nihai kodun gorunur test sinifi (129 problem; payda 164)")
        for k in ANA[1:]:
            ekle(kol, "1d_gorunurpass_gizlifail_sinif", k,
                 {s: sum(iki(s, t) == (True, False) and S[s][t]["gizli"]["sinif"] == k for t in var_ids) / N
                  for s in O.SEEDS})
        # 1e alt grup pass1
        ekle(kol, "1e_alt_grup_pass1", "gorunur_testi_var (n=129)",
             {s: sum(bool(S[s][t]["gizli_gecti"]) for t in var_ids) / len(var_ids) for s in O.SEEDS})
        ekle(kol, "1e_alt_grup_pass1", "gorunur_testi_yok (n=35)",
             {s: sum(bool(S[s][t]["gizli_gecti"]) for t in yok_ids) / len(yok_ids) for s in O.SEEDS})
        # 1f sayim (problem / seed)
        not_ilk = "T08: ilk pas = T=0.8 ornegi (baseline degil)" if kol == "T08@6" else ""
        havuz = {s: [t for t in var_ids if ilk_gorunur_fail(S[s][t], tur) and not ilk_gizli(S[s][t], tur)] for s in O.SEEDS}
        ekle(kol, "1f_sayim", "havuz: ilk pas gorunur_fail&gizli_fail", {s: len(havuz[s]) for s in O.SEEDS},
             birim="problem", notu=not_ilk)
        ekle(kol, "1f_sayim", "ilk pas gorunur_fail&gizli_pass",
             {s: sum(1 for t in var_ids if ilk_gorunur_fail(S[s][t], tur) and ilk_gizli(S[s][t], tur)) for s in O.SEEDS},
             birim="problem", notu="0 beklenir (karar.md §1.2)")
        ekle(kol, "1f_sayim", "havuz -> nihai gizli_pass (onarilan)",
             {s: sum(1 for t in havuz[s] if S[s][t]["gizli_gecti"]) for s in O.SEEDS}, birim="problem")
        ekle(kol, "1f_sayim", "havuz -> nihai gorunur_pass&gizli_fail (uydurma)",
             {s: sum(1 for t in havuz[s] if S[s][t].get("gorunur_gecti") and not S[s][t]["gizli_gecti"]) for s in O.SEEDS},
             birim="problem")
        ekle(kol, "1f_sayim", "havuz -> nihai gorunur_fail (kalan)",
             {s: sum(1 for t in havuz[s] if S[s][t].get("gorunur_gecti") is False) for s in O.SEEDS}, birim="problem")
        ekle(kol, "1f_sayim", "kor nokta: nihai gorunur_pass&gizli_fail (129 icinde)",
             {s: sum(1 for t in var_ids if iki(s, t) == (True, False)) for s in O.SEEDS}, birim="problem")
        ekle(kol, "1f_sayim", "gorunur testsiz 35'te gizli_fail",
             {s: sum(1 for t in yok_ids if not S[s][t]["gizli_gecti"]) for s in O.SEEDS}, birim="problem")
        if kol != "baseline":
            ekle(kol, "1f_sayim", "bozulan dogru (baseline gizli_pass -> kol gizli_fail)",
                 {s: sum(1 for t in gorevler if P["baseline"][s][t]["gizli_gecti"] and not S[s][t]["gizli_gecti"])
                  for s in O.SEEDS}, birim="problem")
            ekle(kol, "1f_sayim", "kazanilan (baseline gizli_fail -> kol gizli_pass)",
                 {s: sum(1 for t in gorevler if not P["baseline"][s][t]["gizli_gecti"] and S[s][t]["gizli_gecti"])
                  for s in O.SEEDS}, birim="problem")

        # --- capraz kontrol: test_kilitli.json ---
        for k, anah in [("pass", "test_pass1"), ("assertion_fail", "test_assertion_orani"),
                        ("runtime_error", "test_runtime_orani"), ("syntax_error", "test_syntax_orani"),
                        ("timeout", "test_timeout_orani")]:
            D.kontrol(f"{kol} {k} oran (s0-s4)", [round(x, 6) for x in sayim[(kol, "1_gizli_sinif", k)]],
                      [TK[kol][s][anah] for s in O.SEEDS], 0.0000011, "test_kilitli.json")
        D.kontrol(f"{kol} alt grup var pass1",
                  [round(x, 6) for x in sayim[(kol, "1e_alt_grup_pass1", "gorunur_testi_var (n=129)")]],
                  [round(TK[kol][s]["alt_grup"]["gorunur_testi_var"], 6) for s in O.SEEDS], 0.0000011,
                  "test_kilitli.json alt_grup")
        D.kontrol(f"{kol} alt grup yok pass1",
                  [round(x, 6) for x in sayim[(kol, "1e_alt_grup_pass1", "gorunur_testi_yok (n=35)")]],
                  [round(TK[kol][s]["alt_grup"]["gorunur_testi_yok"], 6) for s in O.SEEDS], 0.0000011,
                  "test_kilitli.json alt_grup")
        # bagimsiz ikinci kaynak: dongu/resample kollarinda test_kilitli.json -> hata_gizli.gizli_son {sinif:tur -> sayi}
        if "hata_gizli" in TK[kol][0]:
            for s in O.SEEDS:
                olc = Counter(f"{S[s][t]['gizli']['sinif']}:{S[s][t]['gizli']['hata_turu']}"
                              if S[s][t]["gizli"]["sinif"] != "pass" else "pass" for t in gorevler)
                bek = TK[kol][s]["hata_gizli"]["gizli_son"]
                D.kontrol(f"{kol} s{s} gizli sinif:tur dagilimi = hata_gizli.gizli_son",
                          json.dumps(dict(sorted(olc.items()))), json.dumps(dict(sorted(bek.items()))),
                          kaynak="test_kilitli.json hata_gizli")
        if tur != "tek":
            # cekirdegin sayaci (dongu_cekirdek.py:746) 164 problemin tamaminda ilk denemenin gorunur-fail sayisidir
            D.kontrol(f"{kol} ilk pas gorunur_fail (164) = test_ilk_pas_gorunur_fail_sayisi",
                      [sum(1 for t in gorevler if ilk_gorunur_fail(S[s][t], tur)) for s in O.SEEDS],
                      [TK[kol][s].get("test_ilk_pas_gorunur_fail_sayisi") for s in O.SEEDS], 0, "test_kilitli.json")
            if "hata_gizli" in TK[kol][0]:
                D.kontrol(f"{kol} gizli pass sayisi = hata_gizli.gizli_son.pass",
                          [round(x * N) for x in sayim[(kol, "1_gizli_sinif", "pass")]],
                          [TK[kol][s]["hata_gizli"]["gizli_son"].get("pass", 0) for s in O.SEEDS], 0,
                          "test_kilitli.json hata_gizli")

    # --- capraz kontrol: karar.md §1.2 / §4.3 ---
    def f(kol, kat):
        return sayim[(kol, "1f_sayim", kat)]

    D.kontrol("baseline havuz/seed", f("baseline", "havuz: ilk pas gorunur_fail&gizli_fail"), [9, 11, 12, 10, 12], 0,
              "karar.md §4.3 (54/820; 9/11/12/10/12)")
    D.kontrol("H04 onarilan/seed", f("H04", "havuz -> nihai gizli_pass (onarilan)"), [7, 9, 6, 7, 10], 0,
              "karar.md §4.3 (39/54)")
    D.kontrol("H03 onarilan toplam", sum(f("H03", "havuz -> nihai gizli_pass (onarilan)")), 31, 0, "karar.md §1.2/§4.3")
    D.kontrol("H04 uydurma/seed", f("H04", "havuz -> nihai gorunur_pass&gizli_fail (uydurma)"), [0, 1, 2, 1, 0], 0,
              "karar.md §1.2")
    D.kontrol("H03 uydurma toplam", sum(f("H03", "havuz -> nihai gorunur_pass&gizli_fail (uydurma)")), 7, 0,
              "karar.md §1.2 (38/31)")
    D.kontrol("baseline kor nokta ort/seed",
              round(O.ort_std(f("baseline", "kor nokta: nihai gorunur_pass&gizli_fail (129 icinde)"))[0], 1),
              7.6, 0.0, "karar.md §1.2 / §4.3")
    D.kontrol("H04 kor nokta ort/seed",
              round(O.ort_std(f("H04", "kor nokta: nihai gorunur_pass&gizli_fail (129 icinde)"))[0], 1),
              8.4, 0.0, "karar.md §1.2")
    D.kontrol("baseline yok-grubu hata ort/seed", round(O.ort_std(f("baseline", "gorunur testsiz 35'te gizli_fail"))[0], 1),
              10.4, 0.0, "karar.md §4.3")
    for kol in ("H03", "H04"):
        D.kontrol(f"{kol} bozulan dogru/seed", f(kol, "bozulan dogru (baseline gizli_pass -> kol gizli_fail)"),
                  [0, 0, 0, 0, 0], 0, "karar.md §1.1")
        D.kontrol(f"{kol} ilk pas gorunur_fail&gizli_pass", f(kol, "ilk pas gorunur_fail&gizli_pass"), [0] * 5, 0,
                  "karar.md §1.2")
    D.kontrol("baseline pi (seed ort)",
              round(O.ort_std(sayim[("baseline", "1b_gorunur_x_gizli", "gorunur_fail payi / tum gizli_fail")])[0], 3),
              0.375, 0.0015, "karar.md §4.3 (pi test 0.375)", bilgi=True)
    # ic tutarlilik: 1d (kor nokta sinif kirilimi) toplami = 1f kor nokta sayimi
    for kol, _, _ in KOLLAR:
        top1d = [round(sum(sayim[(kol, "1d_gorunurpass_gizlifail_sinif", k)][i] for k in ANA[1:]) * N) for i in range(5)]
        D.kontrol(f"{kol} 1d sinif toplami = 1f kor nokta", top1d,
                  f(kol, "kor nokta: nihai gorunur_pass&gizli_fail (129 icinde)"), 0, "ic tutarlilik")

    O.yaz_csv(O.CIKTI / "hata_kirilim_test.csv", BASLIK, satirlar)

    # --- birlesik: val (mevcut CSV'ler aynen) + test ---
    birlesik = []
    for kol, dosya in [("baseline", "hata-kirilim.csv"), ("H04", "hata-kirilim-H04.csv")]:
        val = O.oku_csv(O.SONUC / dosya)
        for r in val:
            birlesik.append(["val", kol, *[r.get(c, "") for c in BASLIK[2:]]])
        pas = next(r for r in val if r["bolum"] == "1_gizli_sinif" and r["kategori"] == "pass")
        D.kontrol(f"val {kol} pass ort ({dosya})", float(pas["ort"]), 0.7292 if kol == "baseline" else 0.8389, 0.00005,
                  "leaderboard / deney-gunlugu")
    birlesik.extend(satirlar)
    O.yaz_csv(O.CIKTI / "hata_kirilim_birlesik.csv", BASLIK, birlesik)
    return D.yaz()


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)

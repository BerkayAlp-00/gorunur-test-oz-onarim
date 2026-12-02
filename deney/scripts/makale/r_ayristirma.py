# -*- coding: utf-8 -*-
"""Madde 4 — [kesifsel] kurtarma orani ayristirmasi r = q * pi, val ve test (makale icin sonradan eklendi).

Tanim (sonuclar/karar.md §4.3, aynen):
  p0     = baseline (tek-pas) pass@1
  havuz  = baseline'in GORUNUR-FAIL (gorunur_gecti is False; null = gorunur test yok, havuza girmez) ve GIZLI-FAIL problemleri
  pi     = |havuz| / (N - baseline gizli-pass sayisi)          (dongunun gorebildigi hata payi)
  q      = havuzda kolun nihai gizli-pass orani                  (havuz ici onarim verimi)
  delta  = kol - p0 ;  r = delta / (1 - p0)
  Dongu yalniz gorunur-fail problemlere girer ve bozulan-dogru 0 ise delta = q*havuz, r = q*pi TAM saglanir.
  artik  = r - q*pi = (havuz disi kazanc - bozulan dogru) / (N - baseline pass)  -> H01..H04'te 0 beklenir.
  T08@6: ilk ornek T=0.8 (baseline degil) -> ozdeslik beklenmez; q ayni havuz uzerinden, artik raporlanir.
Kollar: val H01..H04 (ayri kosumlar), T08@6; test H01 = K5-H03@k1, H02 = K5-H04@k1 (onek), H03, H04, T08@6.
Satirlar: seed basina; 'havuzlanmis' (5 seed toplam sayilar uzerinden oran); 'seed_ort' (seed degerlerinin ort; std ayri).
Cikti: sonuclar/makale/r_ayristirma.csv, dogrulama_r_ayristirma.json
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mk_ortak as O  # noqa: E402

TANIM = {
    "val": {"baseline": ("baseline", "tek", None),
            "H01": ("H01_repl_k1", "repl", None), "H02": ("H02_repl_k1_deger", "repl", None),
            "H03": ("H03_repl_k5", "repl", None), "H04": ("H04_repl_k5_deger", "repl", None),
            "T08@6": ("baseline_resample6_T08", "resample", None)},
    "test": {"baseline": ("K5-baseline", "tek", None),
             "H01": ("K5-H03_repl_k5", "repl", 1), "H02": ("K5-H04_repl_k5_deger", "repl", 1),
             "H03": ("K5-H03_repl_k5", "repl", None), "H04": ("K5-H04_repl_k5_deger", "repl", None),
             "T08@6": ("K5-baseline_resample6_T08", "resample", None)},
}
# karar.md §4.3 ve §2'deki yuvarlanmis degerler: (kume, kol, alan) -> (deger, ondalik)
KARAR = {
    ("val", "baseline", "p0"): (0.7292, 4), ("val", "baseline", "bir_eksi_p0"): (0.2708, 4),
    ("val", "baseline", "havuz_oran"): (0.215, 3), ("val", "baseline", "pi"): (0.794, 3),
    ("val", "H04", "q"): (0.511, 3), ("val", "H03", "q"): (0.402, 3),
    ("val", "H04", "r"): (0.405, 3), ("val", "H04", "q_carpi_pi"): (0.406, 3),
    ("val", "H01", "r"): (0.195, 3), ("val", "H02", "r"): (0.250, 3), ("val", "H03", "r"): (0.319, 3),
    ("val", "T08@6", "r"): (0.216, 3),
    ("test", "baseline", "p0"): (0.8244, 4), ("test", "baseline", "bir_eksi_p0"): (0.1756, 4),
    ("test", "baseline", "havuz_oran"): (0.0659, 4), ("test", "baseline", "pi"): (0.375, 3),
    ("test", "H04", "q"): (0.722, 3), ("test", "H03", "q"): (0.574, 3), ("test", "H04", "r"): (0.271, 3),
    ("test", "H01", "r"): (0.083, 3), ("test", "H02", "r"): (0.097, 3), ("test", "H03", "r"): (0.215, 3),
    ("test", "T08@6", "r"): (0.139, 3),
}
KARAR_SEED = {("test", "baseline", "havuz_n"): [9, 11, 12, 10, 12], ("test", "H04", "onarilan_n"): [7, 9, 6, 7, 10]}
BASLIK = ["kume", "kol", "satir", "n_problem", "p0", "bir_eksi_p0", "havuz_n", "havuz_oran", "pi", "onarilan_n", "q",
          "kol_pass1", "delta", "r", "q_carpi_pi", "artik", "bozulan_dogru_n", "havuz_disi_kazanc_n",
          "gorunurfail_gizlipass_n", "ilk_pas_uyusmaz_n", "karar_md", "karar_md_tutuyor", "not"]
ALANLAR = BASLIK[3:20]


def bolu(a, b):
    return a / b if b else None


def main() -> int:
    D = O.Dogrulama("r_ayristirma")
    satirlar = []
    ozet = {}
    for kume, kollar in TANIM.items():
        gerekli = ("problemler.jsonl", "test_kilitli.json") if kume == "test" else ("problemler.jsonl", "metrics.json")
        P = {}
        for kol, (var, tur, onek) in kollar.items():
            K = O.kosumlar(var, gerekli)
            P[kol] = {s: O.problemler(K[s]) for s in O.SEEDS}
        B = P["baseline"]
        for kol, (var, tur, onek) in kollar.items():
            seedler = []
            for s in O.SEEDS:
                ids = sorted(B[s], key=O.task_no)
                N = len(ids)
                bp = {t: bool(B[s][t]["gizli_gecti"]) for t in ids}
                havuz = [t for t in ids if B[s][t].get("gorunur_gecti") is False and not bp[t]]
                gf_gp = sum(1 for t in ids if B[s][t].get("gorunur_gecti") is False and bp[t])
                if kol == "baseline":
                    kp = dict(bp)
                    uyusmaz = 0
                else:
                    kp = {t: O.onek_deneme(P[kol][s][t], tur, onek)["gizli_gecti"] for t in ids}
                    uyusmaz = sum(1 for t in ids
                                  if bool(((P[kol][s][t].get("denemeler") or [{}])[0]).get("gizli_gecti")) != bp[t])
                n_bp, n_kp = sum(bp.values()), sum(kp.values())
                onarilan = sum(1 for t in havuz if kp[t])
                bozulan = sum(1 for t in ids if bp[t] and not kp[t])
                disari = sum(1 for t in ids if not bp[t] and t not in havuz and kp[t])
                seedler.append({"N": N, "nbp": n_bp, "nkp": n_kp, "havuz": len(havuz), "onarilan": onarilan,
                                "bozulan": bozulan, "disari": disari, "gfgp": gf_gp, "uyusmaz": uyusmaz})

            def tur_satiri(d):
                N, kalan = d["N"], d["N"] - d["nbp"]
                p0, pk = d["nbp"] / N, d["nkp"] / N
                pi, q = bolu(d["havuz"], kalan), bolu(d["onarilan"], d["havuz"])
                r = bolu(d["nkp"] - d["nbp"], kalan)
                qpi = q * pi if (q is not None and pi is not None) else None
                return {"n_problem": N, "p0": p0, "bir_eksi_p0": 1 - p0, "havuz_n": d["havuz"],
                        "havuz_oran": d["havuz"] / N, "pi": pi, "onarilan_n": d["onarilan"], "q": q, "kol_pass1": pk,
                        "delta": pk - p0, "r": r, "q_carpi_pi": qpi,
                        "artik": (r - qpi) if (r is not None and qpi is not None) else None,
                        "bozulan_dogru_n": d["bozulan"], "havuz_disi_kazanc_n": d["disari"],
                        "gorunurfail_gizlipass_n": d["gfgp"], "ilk_pas_uyusmaz_n": d["uyusmaz"]}

            per = [tur_satiri(d) for d in seedler]
            top = {k: sum(d[k] for d in seedler) for k in seedler[0]}
            havz = tur_satiri(top)
            ortv = {k: O.ort_std([p[k] for p in per])[0] for k in ALANLAR}
            stdv = {k: O.ort_std([p[k] for p in per])[1] for k in ALANLAR}
            ozet[(kume, kol)] = {"per": per, "havuz": havz, "ort": ortv}
            notu = "[kesifsel] karar.md §4.3 tanimi"
            if kol == "T08@6":
                notu += "; ilk ornek T=0.8 (baseline degil): r != q*pi, artik = (havuz disi kazanc - bozulan)/(N-p0N)"
            if kume == "test" and kol in ("H01", "H02"):
                notu += f"; onek: {kollar[kol][0]}@k1"

            # karar.md karsilastirmasi (yuvarlanmis deger, nd ondalik):
            #   EVET  = havuzlanmis ya da seed_ort ayni ondaliga yuvarlaninca birebir esit
            #   YAKIN = birebir degil ama |fark| <= 1 son basamak (karar.md bazi oranlari yuvarlanmis ara degerlerden
            #           hesapladi, or. pi = 0.215/0.2708) -> raporlanir, duzeltilmez
            #   HAYIR = daha buyuk fark
            def karar_hucre(alan):
                if (kume, kol, alan) not in KARAR:
                    return "", "", None
                deger, nd = KARAR[(kume, kol, alan)]
                a, b = havz[alan], ortv[alan]
                if a is not None and round(a, nd) == round(deger, nd):
                    return f"{alan}={deger}", "EVET (havuzlanmis)", "EVET"
                if b is not None and round(b, nd) == round(deger, nd):
                    return f"{alan}={deger}", "EVET (seed_ort)", "EVET"
                birim = 10 ** (-nd)
                if any(x is not None and abs(round(x, nd) - deger) <= birim + 1e-12 for x in (a, b)):
                    return f"{alan}={deger}", f"YAKIN (havuzlanmis {O.f4(a, nd + 1)}; seed_ort {O.f4(b, nd + 1)})", "YAKIN"
                return f"{alan}={deger}", f"HAYIR (havuzlanmis {O.f4(a, nd + 1)}; seed_ort {O.f4(b, nd + 1)})", "HAYIR"

            ALAN7 = ("p0", "bir_eksi_p0", "havuz_oran", "pi", "q", "r", "q_carpi_pi")
            hucre = [karar_hucre(a) for a in ALAN7]
            k_md = "; ".join(h[0] for h in hucre if h[0])
            k_ok = "; ".join(h[1] for h in hucre if h[0])
            for alan, h in zip(ALAN7, hucre):
                if h[2] is None:
                    continue
                # q_carpi_pi: karar.md'de yuvarlanmis q ve pi'nin carpimi ("0.406 ~ 0.405") -> kapi disi bilgi
                D.kontrol(f"{kume} {kol} {alan} vs karar.md ({h[1]})", h[2], "EVET",
                          kaynak="karar.md §4.3/§2 (yuvarlanmis)", bilgi=(alan == "q_carpi_pi" or h[2] == "YAKIN"))
            for s, p in zip(O.SEEDS, per):
                satirlar.append([kume, kol, f"s{s}", *[O.f4(p[k]) if isinstance(p[k], float) else p[k] for k in ALANLAR],
                                 "", "", notu])
            satirlar.append([kume, kol, "havuzlanmis", *[O.f4(havz[k]) if isinstance(havz[k], float) else havz[k]
                                                          for k in ALANLAR], k_md, k_ok, notu + "; 5 seed toplam sayilar"])
            satirlar.append([kume, kol, "seed_ort", *[O.f4(ortv[k]) for k in ALANLAR], "", "", notu])
            satirlar.append([kume, kol, "seed_std", *[O.f4(stdv[k]) for k in ALANLAR], "", "", notu])

            for alan, anah in (("havuz_n", "havuz"), ("onarilan_n", "onarilan")):
                if (kume, kol, alan) in KARAR_SEED:
                    D.kontrol(f"{kume} {kol} {alan} seed", [d[anah] for d in seedler], KARAR_SEED[(kume, kol, alan)], 0,
                              "karar.md §4.3")
            if kol in ("H01", "H02", "H03", "H04"):
                D.kontrol(f"{kume} {kol} artik r-q*pi (havuzlanmis) = 0", round(havz["artik"], 12), 0.0, 1e-9,
                          "ozdeslik (karar.md §4.3)")
                D.kontrol(f"{kume} {kol} bozulan dogru toplam", havz["bozulan_dogru_n"], 0, 0, "karar.md §1.1")
                D.kontrol(f"{kume} {kol} ilk pas uyusmaz toplam", havz["ilk_pas_uyusmaz_n"], 0, 0,
                          "ilk pas = baseline (karar.md §1.1)")
            D.kontrol(f"{kume} {kol} gorunur-fail&gizli-pass (baseline) toplam", havz["gorunurfail_gizlipass_n"], 0, 0,
                      "karar.md §1.2", bilgi=True)
    # oranlar (karar.md §4.3 'oran' sutunu)
    pv, pt = ozet[("val", "baseline")]["havuz"]["pi"], ozet[("test", "baseline")]["havuz"]["pi"]
    qv, qt = ozet[("val", "H04")]["havuz"]["q"], ozet[("test", "H04")]["havuz"]["q"]
    rv, rt = ozet[("val", "H04")]["havuz"]["r"], ozet[("test", "H04")]["havuz"]["r"]
    D.kontrol(f"pi test/val ({pt / pv:.4f})", round(pt / pv, 2), 0.47, 0.0, "karar.md §4.3")
    D.kontrol(f"q(H04) test/val ({qt / qv:.4f})", round(qt / qv, 2), 1.41, 0.0, "karar.md §4.3")
    # karar.md 0.669'u yuvarlanmis r'lerden hesapladi (0.271/0.405); kesin oran ayrica adda raporlanir
    D.kontrol(f"r(H04) test/val yuvarlanmis r'lerden (kesin oran {rt / rv:.4f})", round(round(rt, 3) / round(rv, 3), 3),
              0.669, 0.0, "karar.md §0/§4.1")
    O.yaz_csv(O.CIKTI / "r_ayristirma.csv", BASLIK, satirlar)
    return D.yaz()


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)

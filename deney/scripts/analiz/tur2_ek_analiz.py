#!/usr/bin/env python
"""Tur 2 ek analiz (deney-tahlilci, K4c tur 2). KOSUMSUZ: API cagrisi yapmaz, sandbox calistirmaz.

Yalniz runs/<id>/{problemler.jsonl, geri_besleme.jsonl, metrics.json} ve varyantlar/ortak/altkumeler.json okur.
Kullanim (WS kokunden ya da herhangi bir yerden):
    env\\.venv\\Scripts\\python.exe -I -X utf8 scripts\\analiz\\tur2_ek_analiz.py
Cikti: sonuclar/tur2-ek-analiz.json  (+ stdout ozet). Tahlil: sonuclar/tahlil-tur2.md §8.

Hesaplananlar (tahlil-tur2.md'de elle yapilamayan, kartlarin istedigi denetimler):
  A. Sanity: problemler.jsonl'dan sayilan gizli-gecti = round(metrics val_pass1 * 257) (her kosum)
  B. H04 vs H03: seed basina kazanilan/kaybedilen problem listesi; veri_kusuru11 / hep_gorunur_fail39 / diger kirilimi;
     veri_kusuru11 haric Delta ve eslestirilmis t; problem-duzeyi eslestirilmis bootstrap GA (seed ortalamasi uzerinden)
  C. Kismi plasebo (H04 karti): H04'te HIC deger satiri denenmemis (tum turlarda deger_denendi=false) problemlerde
     geri besleme mesaj-hash dizisi ve nihai sonuc H03 ile ayni mi
  D. Dongusel tekrar (H05 karti): tur r>=1 kodunun ayni problemde herhangi bir onceki tur kod hash'iyle eslesmesi
     (ardisik ve ardisik-olmayan ayri) - H03, H04, H05
  E. K01: T08'de 5 seed'in ilk ornek kodu birebir ayni olan problem payi (cesitlilik; T=0.2'de %43.2)
  F. H05 vs H03 TOST (%90 GA), H03 vs T08@6, H01 vs T08@2 (scipy t; yoksa df=4 kapali bicim)
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
RUNS = WS / "runs"
CIKTI = WS / "sonuclar" / "tur2-ek-analiz.json"
ALT = WS / "varyantlar" / "ortak" / "altkumeler.json"
N_P = 257
B_BOOT = 10000

KOSUMLAR = {
    "baseline": ["20261016-212910_baseline_s0", "20261016-213034_baseline_s1", "20261016-213159_baseline_s2",
                 "20261016-213322_baseline_s3", "20261016-213507_baseline_s4"],
    "H01": ["20261017-005700_H01_repl_k1_s0", "20261017-005753_H01_repl_k1_s1", "20261017-005819_H01_repl_k1_s2",
            "20261017-005912_H01_repl_k1_s3", "20261017-010009_H01_repl_k1_s4"],
    "H02": ["20261017-010040_H02_repl_k1_deger_s0", "20261017-010129_H02_repl_k1_deger_s1",
            "20261017-010154_H02_repl_k1_deger_s2", "20261017-010244_H02_repl_k1_deger_s3",
            "20261017-010335_H02_repl_k1_deger_s4"],
    "H03": ["20261018-140549_H03_repl_k5_s0", "20261018-140758_H03_repl_k5_s1", "20261018-140852_H03_repl_k5_s2",
            "20261018-141115_H03_repl_k5_s3", "20261018-141343_H03_repl_k5_s4"],
    "H04": ["20261018-151746_H04_repl_k5_deger_s0", "20261018-151956_H04_repl_k5_deger_s1",
            "20261018-152058_H04_repl_k5_deger_s2", "20261018-152314_H04_repl_k5_deger_s3",
            "20261018-152537_H04_repl_k5_deger_s4"],
    "H05": ["20261018-152703_H05_repl_k5_taze_s0", "20261018-152930_H05_repl_k5_taze_s1",
            "20261018-153119_H05_repl_k5_taze_s2", "20261018-153344_H05_repl_k5_taze_s3",
            "20261018-153618_H05_repl_k5_taze_s4"],
    "T08": ["20261018-145953_baseline_resample6_T08_s0", "20261018-150230_baseline_resample6_T08_s1",
            "20261018-150516_baseline_resample6_T08_s2", "20261018-150758_baseline_resample6_T08_s3",
            "20261018-151125_baseline_resample6_T08_s4"],
}

try:
    from scipy import stats as ST  # venv'de scipy 1.18.1 (gunluk ariza tablosu 2026-10-18)
except Exception:  # pragma: no cover
    ST = None


def oku_jsonl(p: Path) -> list[dict]:
    out = []
    with open(p, encoding="utf-8") as f:
        for satir in f:
            satir = satir.strip()
            if satir:
                out.append(json.loads(satir))
    return out


def problemler(run: str) -> dict[str, dict]:
    return {d["task_id"]: d for d in oku_jsonl(RUNS / run / "problemler.jsonl")}


def geri_besleme(run: str) -> dict[str, list[dict]]:
    p = RUNS / run / "geri_besleme.jsonl"
    g: dict[str, list[dict]] = {}
    if not p.exists():
        return g
    for d in oku_jsonl(p):
        g.setdefault(d["task_id"], []).append(d)
    for v in g.values():
        v.sort(key=lambda x: x["tur"])
    return g


def metrik(run: str) -> dict:
    return json.loads((RUNS / run / "metrics.json").read_text(encoding="utf-8"))


def eslestirilmis(d: list[float], guven: float = 0.95) -> dict:
    """Seed basina farklar d (problem sayisi) -> ort, sd, t, iki kuyruklu p, GA. Birimler: problem ve pp."""
    n = len(d)
    m = sum(d) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1)) if n > 1 else float("nan")
    se = sd / math.sqrt(n)
    if se == 0:
        return {"n": n, "ort_problem": m, "ort_pp": 100 * m / N_P, "sd_problem": 0.0, "t": None,
                "p": 0.0 if m else 1.0, "guven": guven, "ga_pp": [100 * m / N_P] * 2}
    t = m / se
    if ST is not None:
        p = float(2 * ST.t.sf(abs(t), n - 1))
        q = float(ST.t.ppf(0.5 + guven / 2, n - 1))
    elif n == 5:
        x = abs(t) / math.sqrt(t * t + 4)
        p = 1 - 1.5 * x + 0.5 * x ** 3
        q = {0.95: 2.776445, 0.90: 2.131847}[guven]
    else:
        raise SystemExit("scipy gerekli (n != 5)")
    return {"n": n, "ort_problem": round(m, 4), "ort_pp": round(100 * m / N_P, 3), "sd_problem": round(sd, 4),
            "t": round(t, 4), "p": p, "guven": guven,
            "ga_pp": [round(100 * (m - q * se) / N_P, 3), round(100 * (m + q * se) / N_P, 3)]}


def gecti(P: dict[str, dict]) -> set[str]:
    return {t for t, d in P.items() if d.get("gizli_gecti")}


def main() -> int:
    A = {k: [problemler(r) for r in v] for k, v in KOSUMLAR.items()}
    M = {k: [metrik(r) for r in v] for k, v in KOSUMLAR.items()}
    alt = json.loads(ALT.read_text(encoding="utf-8"))
    VK = set(alt["veri_kusuru11"]["task_ids"])
    F39 = set(alt["hep_gorunur_fail39"]["task_ids"])
    rapor: dict = {"kosumlar": KOSUMLAR, "scipy": ST is not None}

    # A. sanity
    san = []
    for kol in A:
        for s in range(5):
            n_m = round(M[kol][s]["val_pass1"] * N_P)
            n_p = len(gecti(A[kol][s]))
            san.append({"kol": kol, "seed": s, "metrics": n_m, "problemler": n_p, "esit": n_m == n_p,
                        "n_problem": len(A[kol][s])})
    rapor["A_sanity"] = san
    if not all(x["esit"] and x["n_problem"] == N_P for x in san):
        print("UYARI: sanity uyusmazligi var -> rapor A_sanity")

    # B. H04 vs H03 problem duzeyi
    B = {"seed": [], "toplam_kazanilan": {}, "toplam_kaybedilen": {}}
    d_tum, d_vkharic, d_f39_vkharic = [], [], []
    from collections import Counter
    kaz_say, kay_say = Counter(), Counter()
    for s in range(5):
        g4, g3 = gecti(A["H04"][s]), gecti(A["H03"][s])
        kaz, kay = sorted(g4 - g3), sorted(g3 - g4)
        kaz_say.update(kaz)
        kay_say.update(kay)

        def kir(ids):
            return {"veri_kusuru11": sum(1 for t in ids if t in VK),
                    "fail39_vk_haric": sum(1 for t in ids if t in F39 and t not in VK),
                    "diger": sum(1 for t in ids if t not in F39 and t not in VK)}
        net = len(kaz) - len(kay)
        net_vk = kir(kaz)["veri_kusuru11"] - kir(kay)["veri_kusuru11"]
        d_tum.append(net)
        d_vkharic.append(net - net_vk)
        B["seed"].append({"seed": s, "kazanilan": kaz, "kaybedilen": kay, "net": net,
                          "kazanilan_kirilim": kir(kaz), "kaybedilen_kirilim": kir(kay), "net_veri_kusuru11": net_vk})
    B["toplam_kazanilan"] = dict(kaz_say.most_common())
    B["toplam_kaybedilen"] = dict(kay_say.most_common())
    B["eslestirilmis_tum"] = eslestirilmis(d_tum)
    B["eslestirilmis_veri_kusuru11_haric"] = eslestirilmis(d_vkharic)
    # problem-duzeyi bootstrap: her problem icin seed ortalamasi farki, problemler uzerinden yeniden ornekleme
    ids = sorted(A["H03"][0].keys())
    fark = []
    for t in ids:
        a4 = sum(1 for s in range(5) if A["H04"][s][t].get("gizli_gecti")) / 5
        a3 = sum(1 for s in range(5) if A["H03"][s][t].get("gizli_gecti")) / 5
        fark.append(a4 - a3)
    rng = random.Random(20261018)
    boots = []
    for _ in range(B_BOOT):
        smp = [fark[rng.randrange(len(fark))] for _ in range(len(fark))]
        boots.append(100 * sum(smp) / len(smp))
    boots.sort()
    B["bootstrap_problem_pp"] = {"ort": round(100 * sum(fark) / len(fark), 3),
                                 "ga95": [round(boots[int(0.025 * B_BOOT)], 3), round(boots[int(0.975 * B_BOOT) - 1], 3)],
                                 "B": B_BOOT}
    fark_vk = [f for t, f in zip(ids, fark) if t not in VK]
    boots = []
    for _ in range(B_BOOT):
        smp = [fark_vk[rng.randrange(len(fark_vk))] for _ in range(len(fark_vk))]
        boots.append(100 * sum(smp) / N_P)  # payda 257: tum val'e gore pp
    boots.sort()
    B["bootstrap_problem_pp_vk_haric"] = {"ort": round(100 * sum(fark_vk) / N_P, 3),
                                          "ga95": [round(boots[int(0.025 * B_BOOT)], 3),
                                                   round(boots[int(0.975 * B_BOOT) - 1], 3)]}
    rapor["B_H04_vs_H03"] = B

    # C. kismi plasebo
    C = []
    for s in range(5):
        gb4, gb3 = geri_besleme(KOSUMLAR["H04"][s]), geri_besleme(KOSUMLAR["H03"][s])
        n_pl = n_hash = n_sonuc = 0
        ayrik = []
        for t, lst in gb4.items():
            if any(x.get("deger_denendi") for x in lst):
                continue
            n_pl += 1
            h4 = [x["mesaj_hash"] for x in lst]
            h3 = [x["mesaj_hash"] for x in gb3.get(t, [])]
            ayni_hash = h4 == h3
            ayni_sonuc = A["H04"][s][t].get("gizli_gecti") == A["H03"][s][t].get("gizli_gecti")
            n_hash += ayni_hash
            n_sonuc += ayni_sonuc
            if not (ayni_hash and ayni_sonuc):
                ayrik.append({"task_id": t, "ayni_hash": ayni_hash, "ayni_sonuc": ayni_sonuc})
        C.append({"seed": s, "plasebo_problem": n_pl, "hash_dizisi_ayni": n_hash, "sonuc_ayni": n_sonuc,
                  "ayrisan": ayrik})
    rapor["C_kismi_plasebo_H04_H03"] = C

    # D. dongusel tekrar
    D = {}
    for kol in ("H03", "H04", "H05"):
        satir = []
        for s in range(5):
            n = ard = herhangi = ardisik_olmayan = 0
            for t, d in A[kol][s].items():
                den = d.get("denemeler") or []
                hs = [x.get("kod_hash") for x in den]
                for i in range(1, len(hs)):
                    n += 1
                    if hs[i] == hs[i - 1]:
                        ard += 1
                    if hs[i] in hs[:i]:
                        herhangi += 1
                    if hs[i] in hs[:i - 1] and hs[i] != hs[i - 1]:
                        ardisik_olmayan += 1
            satir.append({"seed": s, "tur_ge1_deneme": n, "ardisik_tekrar": round(ard / n, 4) if n else None,
                          "herhangi_onceki": round(herhangi / n, 4) if n else None,
                          "dongusel_ardisik_olmayan": round(ardisik_olmayan / n, 4) if n else None})
        ort = {k: round(sum(x[k] for x in satir) / 5, 4) for k in
               ("ardisik_tekrar", "herhangi_onceki", "dongusel_ardisik_olmayan")}
        D[kol] = {"seed": satir, "ort": ort}
    rapor["D_dongusel_tekrar"] = D

    # E. T08 cesitlilik: 5 seed'de ilk ornek kod hash'i ayni olan problem payi
    ids = sorted(A["T08"][0].keys())
    ayni = 0
    for t in ids:
        hs = {(A["T08"][s][t].get("denemeler") or [{}])[0].get("kod_hash") for s in range(5)}
        ayni += (len(hs) == 1)
    rapor["E_T08_ilk_ornek_5seed_ayni_payi"] = round(ayni / len(ids), 4)

    # F. seed-duzeyi kararlar (problem sayisi)
    def n_(kol, s, anahtar="val_pass1"):
        return round(M[kol][s][anahtar] * N_P)
    F = {
        "H05_vs_H03_tost90": eslestirilmis([n_("H05", s) - n_("H03", s) for s in range(5)], 0.90),
        "H05_vs_H03_95": eslestirilmis([n_("H05", s) - n_("H03", s) for s in range(5)], 0.95),
        "H05_token_orani_q": [round(M["H05"][s]["token_per_problem"] / M["H03"][s]["token_per_problem"], 5)
                              for s in range(5)],
        "H04_vs_H03": eslestirilmis([n_("H04", s) - n_("H03", s) for s in range(5)]),
        "H04_vs_T08n6": eslestirilmis([n_("H04", s) - n_("T08", s) for s in range(5)]),
        "H03_vs_T08n6": eslestirilmis([n_("H03", s) - n_("T08", s) for s in range(5)]),
        "H01_vs_T08n2": eslestirilmis([n_("H01", s) - n_("T08", s, "val_pass1_n2") for s in range(5)]),
        "H03k2_vs_T08n6_token_esit": eslestirilmis([n_("H03", s, "val_pass1_k2") - n_("T08", s) for s in range(5)]),
        "DiD_T08": eslestirilmis([(n_("H03", s) - n_("H01", s)) - (n_("T08", s) - n_("T08", s, "val_pass1_n2"))
                                  for s in range(5)]),
        "etkilesim_2x2": eslestirilmis([(n_("H04", s) - n_("H03", s)) - (n_("H02", s) - n_("H01", s))
                                        for s in range(5)]),
    }
    q = F["H05_token_orani_q"]
    F["H05_token_orani_q_ort"] = round(sum(q) / 5, 5)
    rapor["F_seed_duzeyi"] = F

    CIKTI.write_text(json.dumps(rapor, ensure_ascii=False, indent=2), encoding="utf-8")

    # ozet
    print(f"[tur2_ek_analiz] scipy={'var' if ST else 'yok'} -> {CIKTI}")
    print("A sanity tamam:", all(x["esit"] for x in san))
    print("B H04-H03:", B["eslestirilmis_tum"]["ort_pp"], "pp p=", B["eslestirilmis_tum"]["p"],
          "| vk11 haric:", B["eslestirilmis_veri_kusuru11_haric"]["ort_pp"], "pp p=",
          B["eslestirilmis_veri_kusuru11_haric"]["p"])
    print("  bootstrap (problem):", B["bootstrap_problem_pp"], "| vk haric:", B["bootstrap_problem_pp_vk_haric"])
    print("C plasebo:", [(c["plasebo_problem"], c["hash_dizisi_ayni"], c["sonuc_ayni"]) for c in C])
    print("D dongusel:", {k: v["ort"] for k, v in D.items()})
    print("E T08 5-seed ayni ilk kod payi:", rapor["E_T08_ilk_ornek_5seed_ayni_payi"])
    print("F H05 TOST90 GA pp:", F["H05_vs_H03_tost90"]["ga_pp"], "q_ort:", F["H05_token_orani_q_ort"], "q:", q)
    for k in ("H03_vs_T08n6", "H01_vs_T08n2", "H03k2_vs_T08n6_token_esit", "DiD_T08", "etkilesim_2x2"):
        print(f"F {k}: {F[k]['ort_pp']} pp p={F[k]['p']:.4g} GA={F[k]['ga_pp']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

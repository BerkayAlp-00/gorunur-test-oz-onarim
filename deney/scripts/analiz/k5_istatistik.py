#!/usr/bin/env python
"""K5 ON-KAYITLI istatistik betigi (deney-tahlilci, 2026-10-18; TEST GORULMEDEN yazildi — mtime ön-kayit kaniti).

KOSUMSUZ: API yok, sandbox yok. YALNIZ K5 tam kosumlari bittikten ve mekanik kapi GECTI dedikten sonra, BIR KEZ kosulur.
Kullanim:
    env\\.venv\\Scripts\\python.exe -I -X utf8 scripts\\analiz\\k5_istatistik.py
Cikti: sonuclar/k5-istatistik.json (+ stdout tablo). Plan: sonuclar/k5-plani.md §5.

Okunan: runs/*_K5-<kol>_s{0..4}/{problemler.jsonl, test_kilitli.json, .done}. Varyant adlari k5-plani.md §3.
Problem duzeyi gecti bilgisi problemler.jsonl'dan; onekler (k / n) dongu_cekirdek.py satir 678-685 ile ayni tanim:
  repl  k : denemeler[:k+1][-1].gizli_gecti     resample n : denemeler[:n][-1].gizli_gecti     baseline : gizli_gecti
Testler (on-kayit):
  - seed duzeyi eslestirilmis t (df=4, iki kuyruklu), %95 GA;   - problem duzeyi eslestirilmis bootstrap (B=10000,
    seed ortalamasi farki, 164 problem yeniden ornekleme), %95 yuzdelik GA;
  - BIRINCIL aile P1..P4: Holm (alfa 0.05) seed-t p'leri uzerinde; "saglam" etiketi = Holm p<0.05 VE bootstrap GA alt > 0
  - IKINCIL aile S1..S9: ayri Holm; yalniz raporlanir, karar degil.
  - alt gruplar: gorunur_testi_var (129) / gorunur_testi_yok (35; data_manifest.md satir 69)
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
RUNS = WS / "runs"
CIKTI = WS / "sonuclar" / "k5-istatistik.json"
B_BOOT = 10000
SEEDS = [0, 1, 2, 3, 4]
GORUNUR_YOK = {f"HumanEval/{i}" for i in (32, 38, 41, 50, 51, 67, 68, 76, 78, 79, 80, 81, 83, 84, 94, 105, 107, 108,
                                           112, 115, 116, 120, 122, 128, 129, 133, 141, 142, 143, 145, 147, 149, 156,
                                           160, 162)}
# kol -> (varyant, tur, onek)
KOLLAR = {
    "baseline": ("K5-baseline", "tek", None),
    "H01": ("K5-H03_repl_k5", "repl", 1), "H03": ("K5-H03_repl_k5", "repl", 5),
    "H03k2": ("K5-H03_repl_k5", "repl", 2), "H03k3": ("K5-H03_repl_k5", "repl", 3), "H03k4": ("K5-H03_repl_k5", "repl", 4),
    "H02": ("K5-H04_repl_k5_deger", "repl", 1), "H04": ("K5-H04_repl_k5_deger", "repl", 5),
    "H04k2": ("K5-H04_repl_k5_deger", "repl", 2), "H04k3": ("K5-H04_repl_k5_deger", "repl", 3),
    "H04k4": ("K5-H04_repl_k5_deger", "repl", 4),
    "R6@2": ("K5-baseline_resample6", "resample", 2), "R6@6": ("K5-baseline_resample6", "resample", 6),
    "T08@1": ("K5-baseline_resample6_T08", "resample", 1), "T08@2": ("K5-baseline_resample6_T08", "resample", 2),
    "T08@6": ("K5-baseline_resample6_T08", "resample", 6),
}
# (ad, a, b[, c, d]) : a - b  ya da (a - b) - (c - d). val_pp: tahlil-tur1/tur2'de olculen val farki (val->test dususu)
BIRINCIL = [("P1 H04 - baseline", "H04", "baseline", None, None, 10.97),
            ("P2 H04 - T08@6", "H04", "T08@6", None, None, 5.14),
            ("P3 H03 - T08@6", "H03", "T08@6", None, None, 2.80),
            ("P4 H01 - T08@2", "H01", "T08@2", None, None, 2.18)]
IKINCIL = [("S1 H02 - H01 (deger, k1)", "H02", "H01", None, None, 1.48),
           ("S2 H04 - H03 (deger, k5)", "H04", "H03", None, None, 2.34),
           ("S3 H03 - H01 (tur, iz)", "H03", "H01", None, None, 3.35),
           ("S4 H04 - H02 (tur, deger)", "H04", "H02", None, None, 4.20),
           ("S5 etkilesim (H04-H03)-(H02-H01)", "H04", "H03", "H02", "H01", 0.86),
           ("S6 H04 - R6@6 (T0.2)", "H04", "R6@6", None, None, 7.63),
           ("S7 R6@6 - baseline", "R6@6", "baseline", None, None, 3.34),
           ("S8 T08@6 - baseline", "T08@6", "baseline", None, None, 5.83),
           ("S9 DiD (H03-H01)-(T08@6-T08@2)", "H03", "H01", "T08@6", "T08@2", 0.62)]

try:
    from scipy import stats as ST
except Exception:  # pragma: no cover
    ST = None


def oku_jsonl(p: Path) -> list[dict]:
    with open(p, encoding="utf-8") as f:
        return [json.loads(s) for s in f if s.strip()]


def kosum_bul(varyant: str, seed: int) -> Path | None:
    aday = []
    for d in sorted(RUNS.glob(f"*_{varyant}_s{seed}")):
        try:
            dn = json.loads((d / ".done").read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if dn.get("rc") == 0 and (d / "test_kilitli.json").exists() and (d / "problemler.jsonl").exists():
            aday.append(d)
    if len(aday) > 1:
        print(f"UYARI: {varyant} s{seed} icin {len(aday)} gecerli kosum; en sonuncusu alinir: {aday[-1].name}")
    return aday[-1] if aday else None


def gecti_haritasi(d: Path, tur: str, onek) -> dict[str, dict]:
    out = {}
    for r in oku_jsonl(d / "problemler.jsonl"):
        if r.get("ornek", 0) != 0:
            continue
        if tur == "tek":
            g, gv = bool(r["gizli_gecti"]), bool(r.get("gorunur_gecti"))
        else:
            den = r.get("denemeler") or []
            idx = onek if tur == "repl" else onek - 1
            son = den[:idx + 1][-1] if den else r
            g, gv = bool(son.get("gizli_gecti")), bool(son.get("gorunur_gecti"))
        ilk = (r.get("denemeler") or [{}])[0]
        out[r["task_id"]] = {"g": g, "gv": gv, "ilk_g": ilk.get("gizli_gecti"), "nihai_g": bool(r.get("gizli_gecti"))}
    return out


def t_testi(d: list[float], n_p: int) -> dict:
    n = len(d)
    m = sum(d) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1))
    se = sd / math.sqrt(n)
    if se == 0:
        return {"ort_pp": 100 * m / n_p, "p": 0.0 if m else 1.0, "ga95_pp": [100 * m / n_p] * 2, "sd_problem": 0.0}
    t = m / se
    p = float(2 * ST.t.sf(abs(t), n - 1)) if ST else (lambda x: 1 - 1.5 * x + 0.5 * x ** 3)(abs(t) / math.sqrt(t * t + 4))
    q = float(ST.t.ppf(0.975, n - 1)) if ST else 2.776445
    return {"ort_pp": round(100 * m / n_p, 3), "sd_problem": round(sd, 3), "t": round(t, 3), "p": p,
            "ga95_pp": [round(100 * (m - q * se) / n_p, 3), round(100 * (m + q * se) / n_p, 3)]}


def bootstrap(v: list[float], tohum: int = 20261018) -> list[float]:
    rnd, n, ort = random.Random(tohum), len(v), []
    for _ in range(B_BOOT):
        ort.append(sum(v[rnd.randrange(n)] for _ in range(n)) / n)
    ort.sort()
    return [round(100 * ort[int(0.025 * B_BOOT)], 3), round(100 * ort[int(0.975 * B_BOOT) - 1], 3)]


def holm(ps: list[float]) -> list[float]:
    m = len(ps)
    sira = sorted(range(m), key=lambda i: ps[i])
    adj, onceki = [0.0] * m, 0.0
    for j, i in enumerate(sira):
        onceki = max(onceki, min(1.0, (m - j) * ps[i]))
        adj[i] = onceki
    return adj


def main() -> int:
    G = {}  # kol -> seed -> task -> dict
    eksik = []
    for kol, (var, tur, onek) in KOLLAR.items():
        G[kol] = {}
        for s in SEEDS:
            d = kosum_bul(var, s)
            if d is None:
                eksik.append(f"{var} s{s}")
                continue
            G[kol][s] = gecti_haritasi(d, tur, onek)
    if eksik:
        print("EKSIK KOSUM (analiz yapilmaz):", sorted(set(eksik)))
        return 2
    gorevler = sorted(G["baseline"][0])
    n_p = len(gorevler)
    alt = {"tum": gorevler, "gorunur_var": [t for t in gorevler if t not in GORUNUR_YOK],
           "gorunur_yok": [t for t in gorevler if t in GORUNUR_YOK]}
    out = {"n_problem": n_p, "alt_grup_n": {k: len(v) for k, v in alt.items()}, "kollar": {}, "birincil": [],
           "ikincil": [], "degismezler": {}}

    def oran(kol, s, ids):
        return sum(G[kol][s][t]["g"] for t in ids) / len(ids)

    p0 = sum(oran("baseline", s, gorevler) for s in SEEDS) / 5
    for kol in KOLLAR:
        out["kollar"][kol] = {a: {"ort": round(sum(oran(kol, s, ids) for s in SEEDS) / 5, 4),
                                  "seed": [round(oran(kol, s, ids), 4) for s in SEEDS]} for a, ids in alt.items()}
        out["kollar"][kol]["r_tum"] = round((out["kollar"][kol]["tum"]["ort"] - p0) / (1 - p0), 4) if p0 < 1 else None

    def kiyas(tanim):
        ad, a, b, c, dd, val_pp = tanim
        sonuc = {"ad": ad, "val_pp": val_pp}
        for alt_ad, ids in alt.items():
            def f(s, t):
                x = int(G[a][s][t]["g"]) - int(G[b][s][t]["g"])
                if c:
                    x -= int(G[c][s][t]["g"]) - int(G[dd][s][t]["g"])
                return x
            seed_fark = [sum(f(s, t) for t in ids) for s in SEEDS]
            prob_fark = [sum(f(s, t) for s in SEEDS) / 5 for t in ids]
            r = t_testi(seed_fark, len(ids))
            r["seed_fark_problem"] = seed_fark
            r["bootstrap_ga95_pp"] = bootstrap(prob_fark)
            sonuc[alt_ad] = r
        if val_pp:
            sonuc["test_bolu_val"] = round(sonuc["tum"]["ort_pp"] / val_pp, 3)
        return sonuc

    for aile, liste in (("birincil", BIRINCIL), ("ikincil", IKINCIL)):
        rs = [kiyas(t) for t in liste]
        adj = holm([r["tum"]["p"] for r in rs])
        for r, pa in zip(rs, adj):
            r["p_holm"] = pa
            r["saglam"] = bool(pa < 0.05 and r["tum"]["bootstrap_ga95_pp"][0] > 0)
        out[aile] = rs

    # degismezler (k5-plani §4)
    dz = {}
    for kol in ("H03", "H04", "R6@6"):
        dz[f"{kol}_ilk_pas_uyusmaz"] = [sum(1 for t in gorevler if G[kol][s][t]["ilk_g"] is not None and
                                            bool(G[kol][s][t]["ilk_g"]) != G["baseline"][s][t]["g"]) for s in SEEDS]
    for kol in ("H03", "H04"):
        dz[f"{kol}_bozulan_dogru"] = [sum(1 for t in gorevler if G["baseline"][s][t]["g"] and not G[kol][s][t]["g"])
                                      for s in SEEDS]
        dz[f"{kol}_yok_altgrup_baseline_alti"] = [sum(1 for t in alt["gorunur_yok"] if G["baseline"][s][t]["g"]
                                                      and not G[kol][s][t]["g"]) for s in SEEDS]
    for kol in ("baseline", "H04", "T08@6"):
        dz[f"{kol}_gizli_gecti_gorunur_kaldi"] = [sum(1 for t in gorevler if G[kol][s][t]["g"] and not G[kol][s][t]["gv"])
                                                  for s in SEEDS]
    dz["H04_k1_esittir_H02_tanim"] = "yapisal (ayni kosum oneki)"
    out["degismezler"] = dz
    out["p0_test"] = round(p0, 4)
    CIKTI.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"p0(test baseline) = {p0:.4f}  n={n_p}  alt gruplar {out['alt_grup_n']}")
    for aile in ("birincil", "ikincil"):
        print(f"--- {aile} ---")
        for r in out[aile]:
            t = r["tum"]
            print(f"{r['ad']:<38} {t['ort_pp']:+7.2f} pp  GA[{t['ga95_pp'][0]:+.2f},{t['ga95_pp'][1]:+.2f}]  "
                  f"p={t['p']:.4g} holm={r['p_holm']:.4g}  boot[{t['bootstrap_ga95_pp'][0]:+.2f},"
                  f"{t['bootstrap_ga95_pp'][1]:+.2f}]  var {r['gorunur_var']['ort_pp']:+.2f} / yok "
                  f"{r['gorunur_yok']['ort_pp']:+.2f}  test/val {r.get('test_bolu_val')}  saglam={r['saglam']}")
    print("degismezler:", json.dumps(dz, ensure_ascii=False))
    print("->", CIKTI)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

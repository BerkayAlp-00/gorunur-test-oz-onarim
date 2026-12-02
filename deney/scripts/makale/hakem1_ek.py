# -*- coding: utf-8 -*-
"""Hakem tur-1 ek analizleri — [KESIFSEL] (makale Faz 5 revizyonu, Asama A; 2026-10-20).

KOSUMSUZ: API yok, sandbox yok, yeni kosum yok. Yalniz runs/*/ ve sonuclar/* OKUNUR; ciktilar sonuclar/makale/ altina.
Kosum secimi mk_ortak.kosum_bul (= k5_istatistik.py kurali). pi, q, r tanimi r_ayristirma.py ile BIREBIR:
  havuz  = baseline gorunur_gecti is False (None = gorunur test yok, havuza girmez) ve baseline gizli-fail
  pi     = |havuz| / (N - baseline gizli-pass)       q = havuzda kolun nihai gizli-pass orani
  r      = (kol gizli-pass - baseline gizli-pass) / (N - baseline gizli-pass)       havuzlanmis = 5 seed toplam sayilar
Bolumler (hepsi on-kayit disi, KESIFSEL):
  B5_cekilme   R6 ve T08 (val, test): 6. ornegin cekildigi problem-seed sayisi; n5 -> n6 yeni cozulen / kaybedilen
  B4_deger     test H04: geri_besleme.jsonl ileti sayisi, deger probu denenen / eklenen ileti; metrics mek_h02_deger_kapsami
  Y1_bootstrap pi, q, r (H03, H04, T08@6) problem-kumeli bootstrap %95 GA (B=10000, sabit tohum), val ve test; test/val oranlari
  Y1_etkili    test havuzu: problem-seed sayisi, farkli problem, 5 seed'in hepsinde havuzda olan problemler
  Y10_ters_yon T08@6 gecer & H04 kalir / H04 gecer & T08@6 kalir; seed basina, val ve test (+ test gorunur var/yok)
  K15_seed_fark VK-P2 (H04 - T08@6, val) ve VK-O01 (O01 - H04, val) seed farklari [problem]
  Y2_ipucu31   duyarlilik: docstring ipuclu 31 gorunur-testsiz problemde tek-pas gizli-fail sayisi ve pi ust siniri
Cikti: sonuclar/makale/hakem1_ek.json, hakem1_ek.csv, dogrulama_hakem1_ek.json
Kullanim (deney WS kokunden): env\\.venv\\Scripts\\python.exe -I -X utf8 scripts\\makale\\hakem1_ek.py
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mk_ortak as O  # noqa: E402

ETIKET = "KESIFSEL (on-kayit disi; hakem tur-1 ek analizi, 2026-10-20)"
B_BOOT = 10000
TOHUM = 20261020  # sabit; k5_istatistik.py ile ayni yuzdelik kurali (sirali[int(0.025B)], sirali[int(0.975B)-1])
# data/data_manifest.md satir 70: gorunur testi cikarilamayan 35 problemden docstring'inde ornek ipucu olan 31'i
IPUCU31 = {f"HumanEval/{i}" for i in (32, 51, 67, 68, 76, 78, 79, 80, 81, 84, 94, 105, 107, 108, 112, 115, 116, 120,
                                       122, 128, 129, 133, 141, 142, 143, 145, 147, 149, 156, 160, 162)}

VAL = {"baseline": ("baseline", "tek", None), "H03": ("H03_repl_k5", "repl", None),
       "H04": ("H04_repl_k5_deger", "repl", None), "R6": ("baseline_resample6", "resample", 6),
       "T08": ("baseline_resample6_T08", "resample", 6), "O01": ("O01_ORACLE_k5_deger", "repl", None)}
TEST = {"baseline": ("K5-baseline", "tek", None), "H03": ("K5-H03_repl_k5", "repl", None),
        "H04": ("K5-H04_repl_k5_deger", "repl", None), "R6": ("K5-baseline_resample6", "resample", 6),
        "T08": ("K5-baseline_resample6_T08", "resample", 6)}
GEREKLI = {"val": ("problemler.jsonl", "metrics.json"), "test": ("problemler.jsonl", "test_kilitli.json")}
# r_ayristirma.csv havuzlanmis satirlari (evidence RQ-*): (kume, kol, alan) -> deger (4 ondalik)
RQ_BEKLENEN = {("val", "baseline", "pi"): 0.7931, ("val", "H03", "q"): 0.4022, ("val", "H03", "r"): 0.3190,
               ("val", "H04", "q"): 0.5109, ("val", "H04", "r"): 0.4052, ("val", "T08", "q"): 0.2754,
               ("val", "T08", "r"): 0.2155, ("test", "baseline", "pi"): 0.3750, ("test", "H03", "q"): 0.5741,
               ("test", "H03", "r"): 0.2153, ("test", "H04", "q"): 0.7222, ("test", "H04", "r"): 0.2708,
               ("test", "T08", "q"): 0.3889, ("test", "T08", "r"): 0.1389}


def yukle(kume: str, tanim: dict) -> tuple[dict, dict, list[str]]:
    """-> (P[kol][s][task] = problemler satiri, K[kol][s] = kosum dizini, gorev listesi)"""
    P, K = {}, {}
    for kol, (var, _tur, _onek) in tanim.items():
        K[kol] = O.kosumlar(var, GEREKLI[kume])
        P[kol] = {s: O.problemler(K[kol][s]) for s in O.SEEDS}
    ids = sorted(P["baseline"][0], key=O.task_no)
    for kol in P:
        for s in O.SEEDS:
            if sorted(P[kol][s], key=O.task_no) != ids:
                raise SystemExit(f"GOREV KUMESI UYUSMAZ: {kume} {kol} s{s}")
    return P, K, ids


def gecti(P, tanim, kol, s, t) -> bool:
    _var, tur, onek = tanim[kol]
    return bool(O.onek_deneme(P[kol][s][t], tur, onek)["gizli_gecti"])


def yuzdelik(v: list[float]) -> list[float] | None:
    v = sorted(x for x in v if x is not None)
    if not v:
        return None
    return [v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1]]


def r4(x):
    return None if x is None else round(x, 4)


# ------------------------------------------------------------------ B5
def b5_cekilme(kume, P, K, tanim, ids, D):
    out = {}
    for kol in ("R6", "T08"):
        sd = {a: [] for a in ("cekildi5", "cekildi6", "n6_gorunur_gecti", "n6_gizli_gecti", "yeni_cozulen_n6",
                              "kaybedilen_n6", "n_cagri_uyusmaz")}
        yeni_liste = []
        for s in O.SEEDS:
            c = {a: 0 for a in sd}
            for t in ids:
                r = P[kol][s][t]
                den = r.get("denemeler") or []
                if (r.get("n_cagri") is not None) and r["n_cagri"] != len(den):
                    c["n_cagri_uyusmaz"] += 1
                c["cekildi5"] += len(den) >= 5
                if len(den) >= 6:
                    c["cekildi6"] += 1
                    c["n6_gorunur_gecti"] += den[5].get("gorunur_gecti") is True
                    c["n6_gizli_gecti"] += bool(den[5].get("gizli_gecti"))
                g5 = bool(O.onek_deneme(r, "resample", 5)["gizli_gecti"])
                g6 = bool(O.onek_deneme(r, "resample", 6)["gizli_gecti"])
                if g6 and not g5:
                    c["yeni_cozulen_n6"] += 1
                    yeni_liste.append(f"{t}:s{s}")
                c["kaybedilen_n6"] += g5 and not g6
            for a in sd:
                sd[a].append(c[a])
            # capraz kontrol: 6. ornek sayisi / N == cagri_per_problem_n6 - n5 (kosumun kendi sayaci)
            M = O.oku_json(K[kol][s] / "metrics.json")
            S = O.oku_json(K[kol][s] / "test_kilitli.json") if kume == "test" else {}
            c6 = M.get("cagri_per_problem_n6", S.get("cagri_per_problem_n6"))
            c5 = M.get("cagri_per_problem_n5", S.get("cagri_per_problem_n5"))
            if c6 is not None and c5 is not None:
                D.kontrol(f"B5 {kume} {kol} s{s}: 6. ornek sayisi/N = cagri_n6 - cagri_n5", round(c["cekildi6"] / len(ids), 6),
                          round(c6 - c5, 6), 2e-6, f"{K[kol][s].name}/metrics.json", bilgi=True)
        out[kol] = {"n_problem_seed": len(ids) * len(O.SEEDS),
                    **{f"{a}_seed": v for a, v in sd.items()}, **{f"{a}_toplam": sum(v) for a, v in sd.items()},
                    "yeni_cozulen_n6_liste": yeni_liste, "kosumlar": [K[kol][s].name for s in O.SEEDS]}
        D.kontrol(f"B5 {kume} {kol}: n_cagri == len(denemeler)", sum(sd["n_cagri_uyusmaz"]), 0, 0, "problemler.jsonl",
                  bilgi=True)
    return out


# ------------------------------------------------------------------ B4
def b4_deger(D):
    var = TEST["H04"][0]
    K = O.kosumlar(var, ("problemler.jsonl", "test_kilitli.json", "geri_besleme.jsonl", "metrics.json"))
    sd = {a: [] for a in ("ileti", "assertion_ileti", "deger_denendi", "deger_eklendi", "deger_eklendi_assertion",
                          "mek_ek_cagri_sayisi", "mek_h02_deger_kapsami")}
    for s in O.SEEDS:
        G = O.oku_jsonl(K[s] / "geri_besleme.jsonl")
        M = O.oku_json(K[s] / "metrics.json")
        sd["ileti"].append(len(G))
        sd["assertion_ileti"].append(sum(1 for g in G if g.get("gorunur_sinif") == "assertion_fail"))
        sd["deger_denendi"].append(sum(1 for g in G if g.get("deger_denendi")))
        sd["deger_eklendi"].append(sum(1 for g in G if g.get("deger_eklendi")))
        sd["deger_eklendi_assertion"].append(sum(1 for g in G if g.get("deger_eklendi")
                                                 and g.get("gorunur_sinif") == "assertion_fail"))
        sd["mek_ek_cagri_sayisi"].append(M.get("mek_ek_cagri_sayisi"))
        sd["mek_h02_deger_kapsami"].append(M.get("mek_h02_deger_kapsami"))
        D.kontrol(f"B4 test H04 s{s}: ileti sayisi = mek_ek_cagri_sayisi", len(G), M.get("mek_ek_cagri_sayisi"), 0,
                  f"{K[s].name}/metrics.json", bilgi=True)
    return {**{f"{a}_seed": v for a, v in sd.items()},
            **{f"{a}_toplam": sum(v) for a, v in sd.items() if a != "mek_h02_deger_kapsami"},
            "mek_h02_deger_kapsami_min": min(sd["mek_h02_deger_kapsami"]),
            "kosumlar": [K[s].name for s in O.SEEDS]}


# ------------------------------------------------------------------ Y1
def problem_tablosu(P, tanim, ids, kollar):
    """Problem basina 5 seed toplam sayilar: kalan, havuz, onarilan[kol], kazanc[kol] (= kol pass - baseline pass)."""
    tab = []
    for t in ids:
        satir = {"kalan": 0, "havuz": 0, **{f"on_{k}": 0 for k in kollar}, **{f"kz_{k}": 0 for k in kollar}}
        for s in O.SEEDS:
            b = P["baseline"][s][t]
            bp = bool(b["gizli_gecti"])
            hv = b.get("gorunur_gecti") is False and not bp
            satir["kalan"] += not bp
            satir["havuz"] += hv
            for k in kollar:
                kp = gecti(P, tanim, k, s, t)
                satir[f"on_{k}"] += hv and kp
                satir[f"kz_{k}"] += int(kp) - int(bp)
        tab.append(satir)
    return tab


def istatistik(tab, idx, kollar):
    kalan = sum(tab[i]["kalan"] for i in idx)
    havuz = sum(tab[i]["havuz"] for i in idx)
    o = {"pi": havuz / kalan if kalan else None}
    for k in kollar:
        on = sum(tab[i][f"on_{k}"] for i in idx)
        kz = sum(tab[i][f"kz_{k}"] for i in idx)
        o[f"q_{k}"] = on / havuz if havuz else None
        o[f"r_{k}"] = kz / kalan if kalan else None
    return o


def y1_bootstrap(tablolar: dict, kollar, D):
    out, ornek = {}, {}
    for j, (kume, tab) in enumerate(tablolar.items()):
        n = len(tab)
        nokta = istatistik(tab, range(n), kollar)
        rnd = random.Random(TOHUM + j)
        rep = []
        for _ in range(B_BOOT):
            idx = [rnd.randrange(n) for _ in range(n)]
            rep.append(istatistik(tab, idx, kollar))
        ornek[kume] = rep
        out[kume] = {"n_problem": n, "B": B_BOOT, "tohum": TOHUM + j}
        for a in nokta:
            vals = [x[a] for x in rep]
            out[kume][a] = {"nokta": r4(nokta[a]), "ga95": [r4(x) for x in (yuzdelik(vals) or [None, None])],
                            "gecersiz_tekrar": sum(1 for v in vals if v is None)}
        for (km, kol, alan), bek in RQ_BEKLENEN.items():
            if km != kume:
                continue
            anah = "pi" if alan == "pi" else f"{alan}_{kol}"
            D.kontrol(f"Y1 {kume} {anah} nokta = r_ayristirma.csv havuzlanmis", round(nokta[anah], 4), bek, 5e-5,
                      "sonuclar/makale/r_ayristirma.csv (RQ-*)")
    # test/val oranlari: iki kume bagimsiz yeniden orneklenir; tekrar indeksiyle eslenir
    oran = {}
    for a in ["pi"] + [f"q_{k}" for k in kollar] + [f"r_{k}" for k in kollar]:
        v = [(t[a] / w[a]) if (t[a] is not None and w[a]) else None for t, w in zip(ornek["test"], ornek["val"])]
        nt, nv = out["test"][a]["nokta"], out["val"][a]["nokta"]
        gec = [x for x in v if x is not None]
        oran[a] = {"nokta": r4(nt / nv) if (nt is not None and nv) else None, "ga95": [r4(x) for x in yuzdelik(v)],
                   "oran_gt1_payi": r4(sum(1 for x in gec if x > 1) / len(gec)) if gec else None}
    out["test_bolu_val"] = oran
    return out


def y1_etkili(P, ids, D):
    ciftler = []
    for s in O.SEEDS:
        for t in ids:
            b = P["baseline"][s][t]
            if b.get("gorunur_gecti") is False and not bool(b["gizli_gecti"]):
                ciftler.append((t, s))
    sayi = {}
    for t, _s in ciftler:
        sayi[t] = sayi.get(t, 0) + 1
    hepsi5 = sorted([t for t, c in sayi.items() if c == len(O.SEEDS)], key=O.task_no)
    D.kontrol("Y1 test havuzu problem-seed = 54 (RQ-ETKILI)", len(ciftler), 54, 0, "karar.md satir 251")
    D.kontrol("Y1 test havuzu farkli problem = 17 (RQ-ETKILI)", len(sayi), 17, 0, "karar.md satir 251")
    return {"havuz_problem_seed": len(ciftler), "havuz_farkli_problem": len(sayi),
            "bes_seedde_havuzda_n": len(hepsi5), "bes_seedde_havuzda": hepsi5,
            "problem_basina_seed": {t: sayi[t] for t in sorted(sayi, key=O.task_no)}}


# ------------------------------------------------------------------ Y10 + K15
def y10_ters_yon(kume, P, tanim, ids, D, beklenen_fark=None):
    alt = {"tum": ids}
    if kume == "test":
        alt["gorunur_var"] = [t for t in ids if t not in O.GORUNUR_YOK]
        alt["gorunur_yok"] = [t for t in ids if t in O.GORUNUR_YOK]
    out = {}
    t08_liste = []
    for ad, grup in alt.items():
        t08_yalniz, h04_yalniz = [], []
        for s in O.SEEDS:
            a = b = 0
            for t in grup:
                h = gecti(P, tanim, "H04", s, t)
                r = gecti(P, tanim, "T08", s, t)
                if r and not h:
                    a += 1
                    if ad == "tum":
                        t08_liste.append(f"{t}:s{s}")
                b += h and not r
            t08_yalniz.append(a)
            h04_yalniz.append(b)
        out[ad] = {"t08_gecer_h04_kalir_seed": t08_yalniz, "t08_gecer_h04_kalir_toplam": sum(t08_yalniz),
                   "h04_gecer_t08_kalir_seed": h04_yalniz, "h04_gecer_t08_kalir_toplam": sum(h04_yalniz),
                   "net_fark_seed": [x - y for x, y in zip(h04_yalniz, t08_yalniz)], "n_problem": len(grup)}
    out["t08_gecer_h04_kalir_liste"] = t08_liste
    if beklenen_fark is not None:
        D.kontrol(f"Y10 {kume} H04 - T08@6 seed farki = on-kayitli/onceki analiz", out["tum"]["net_fark_seed"],
                  beklenen_fark, 0, "k5-istatistik.json birincil P2 (test) / VAL-H04, VAL-T08 seed degerleri (val)")
    return out


def k15_seed_fark(P, tanim, ids, D, tur2, tur3):
    h04 = [sum(gecti(P, tanim, "H04", s, t) for t in ids) for s in O.SEEDS]
    t08 = [sum(gecti(P, tanim, "T08", s, t) for t in ids) for s in O.SEEDS]
    o01 = [sum(gecti(P, tanim, "O01", s, t) for t in ids) for s in O.SEEDS]
    p2 = [a - b for a, b in zip(h04, t08)]
    o1 = [a - b for a, b in zip(o01, h04)]
    f = tur2["F_seed_duzeyi"]["H04_vs_T08n6"]
    D.kontrol("K15 VK-P2 seed farki ortalamasi = tur2-ek-analiz ort_problem", round(sum(p2) / 5, 4), f["ort_problem"],
              1e-9, "sonuclar/tur2-ek-analiz.json F_seed_duzeyi.H04_vs_T08n6")
    D.kontrol("K15 VK-O01 ortalama pp = tur3-ek-analiz", round(100 * sum(o1) / 5 / len(ids), 3),
              tur3["C_O01"]["bootstrap_O01_eksi_H04"]["ort_pp"], 5e-4, "sonuclar/tur3-ek-analiz.json C_O01")
    return {"VK_P2_H04_eksi_T08_seed": p2, "VK_O01_O01_eksi_H04_seed": o1,
            "VK_P2_sirali": sorted(p2), "VK_O01_sirali": sorted(o1), "ayni_coklu_kume": sorted(p2) == sorted(o1),
            "gecen_sayisi_seed": {"H04": h04, "T08@6": t08, "O01": o01}, "n_problem": len(ids)}


# ------------------------------------------------------------------ Y2
def y2_ipucu31(P, ids, D):
    D.kontrol("Y2 IPUCU31 boyutu = 31 ve GORUNUR_YOK alt kumesi", int(len(IPUCU31) == 31 and IPUCU31 <= O.GORUNUR_YOK),
              1, 0, "data/data_manifest.md satir 69-70")
    kalan = havuz = f31 = f4 = 0
    seed31 = []
    for s in O.SEEDS:
        a = 0
        for t in ids:
            b = P["baseline"][s][t]
            bp = bool(b["gizli_gecti"])
            kalan += not bp
            havuz += b.get("gorunur_gecti") is False and not bp
            if t in IPUCU31 and not bp:
                a += 1
            elif t in O.GORUNUR_YOK and not bp:
                f4 += 1
        seed31.append(a)
        f31 += a
    return {"ipucu31_tekpas_gizli_fail_seed": seed31, "ipucu31_tekpas_gizli_fail_toplam": f31,
            "ipucusuz4_tekpas_gizli_fail_toplam": f4, "havuz_toplam": havuz, "kalan_toplam": kalan,
            "pi": r4(havuz / kalan), "pi_ust_sinir_31_havuza_girseydi": r4((havuz + f31) / kalan),
            "not": "ust sinir: 31 problemin her tek-pas gizli-fail'i gorunur-fail olsaydi (gorunur test cikarilabilseydi)"}


# ------------------------------------------------------------------ main
def csv_satirlari(on, x, satirlar):
    if isinstance(x, dict):
        for k, v in x.items():
            csv_satirlari(f"{on}.{k}" if on else k, v, satirlar)
    elif isinstance(x, list):
        satirlar.append([on, ";".join(str(v) for v in x)])
    else:
        satirlar.append([on, x])


def main() -> int:
    D = O.Dogrulama("hakem1_ek")
    tur2 = O.oku_json(O.SONUC / "tur2-ek-analiz.json")
    tur3 = O.oku_json(O.SONUC / "tur3-ek-analiz.json")
    k5 = O.oku_json(O.SONUC / "k5-istatistik.json")
    p2_test = next(b for b in k5["birincil"] if str(b.get("ad", "")).startswith("P2"))["tum"]["seed_fark_problem"]

    Pv, Kv, idv = yukle("val", VAL)
    Pt, Kt, idt = yukle("test", TEST)
    out = {"etiket": ETIKET, "betik": "scripts/makale/hakem1_ek.py", "B_boot": B_BOOT, "tohum": TOHUM,
           "kosumlar": {"val": {k: [Kv[k][s].name for s in O.SEEDS] for k in Kv},
                        "test": {k: [Kt[k][s].name for s in O.SEEDS] for k in Kt}}}
    out["B5_cekilme"] = {"val": b5_cekilme("val", Pv, Kv, VAL, idv, D), "test": b5_cekilme("test", Pt, Kt, TEST, idt, D)}
    out["B4_deger"] = {"test_H04": b4_deger(D)}
    kollar = ("H03", "H04", "T08")
    out["Y1_bootstrap"] = y1_bootstrap({"val": problem_tablosu(Pv, VAL, idv, kollar),
                                        "test": problem_tablosu(Pt, TEST, idt, kollar)}, kollar, D)
    out["Y1_etkili"] = {"test": y1_etkili(Pt, idt, D)}
    out["K15_seed_fark"] = {"val": k15_seed_fark(Pv, VAL, idv, D, tur2, tur3)}
    out["Y10_ters_yon"] = {"val": y10_ters_yon("val", Pv, VAL, idv, D, out["K15_seed_fark"]["val"]["VK_P2_H04_eksi_T08_seed"]),
                           "test": y10_ters_yon("test", Pt, TEST, idt, D, p2_test)}
    D.kontrol("K15 VK-P2 seed farklari = hakem elle hesabi {14,14,11,12,15}", out["K15_seed_fark"]["val"]["VK_P2_H04_eksi_T08_seed"],
              [14, 14, 11, 12, 15], 0, "notes/hakem-raporu-tur1.md bolum 0", bilgi=True)
    out["Y2_ipucu31"] = {"test": y2_ipucu31(Pt, idt, D)}

    O.CIKTI.mkdir(parents=True, exist_ok=True)
    (O.CIKTI / "hakem1_ek.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    satirlar = []
    csv_satirlari("", {k: v for k, v in out.items() if k != "kosumlar"}, satirlar)
    O.yaz_csv(O.CIKTI / "hakem1_ek.csv", ["anahtar", "deger"], satirlar)
    print("yazildi:", O.CIKTI / "hakem1_ek.json")
    print("yazildi:", O.CIKTI / "hakem1_ek.csv")
    # kisa ozet
    for kume in ("val", "test"):
        for kol in ("R6", "T08"):
            b = out["B5_cekilme"][kume][kol]
            print(f"B5 {kume} {kol}: 6. ornek {b['cekildi6_toplam']}/{b['n_problem_seed']}; n6 yeni cozulen "
                  f"{b['yeni_cozulen_n6_toplam']}, kaybedilen {b['kaybedilen_n6_toplam']}")
    for kume in ("val", "test"):
        y = out["Y1_bootstrap"][kume]
        print(f"Y1 {kume}: pi {y['pi']['nokta']} {y['pi']['ga95']}; q_H04 {y['q_H04']['nokta']} {y['q_H04']['ga95']}; "
              f"r_H04 {y['r_H04']['nokta']} {y['r_H04']['ga95']}")
    print("Y1 test/val q_H04:", out["Y1_bootstrap"]["test_bolu_val"]["q_H04"])
    for kume in ("val", "test"):
        t = out["Y10_ters_yon"][kume]["tum"]
        print(f"Y10 {kume}: T08 gecer & H04 kalir {t['t08_gecer_h04_kalir_seed']} (top {t['t08_gecer_h04_kalir_toplam']}); "
              f"H04 gecer & T08 kalir {t['h04_gecer_t08_kalir_seed']} (top {t['h04_gecer_t08_kalir_toplam']})")
    return D.yaz()


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)

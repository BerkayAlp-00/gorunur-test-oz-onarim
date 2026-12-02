#!/usr/bin/env python
"""Tur 3 ek analiz (deney-tahlilci, K4c tur 3). KOSUMSUZ: API cagrisi yapmaz, sandbox calistirmaz.

Yalniz runs/<id>/{problemler.jsonl, geri_besleme.jsonl, elestiri.jsonl, metrics.json} okur.
Kullanim:
    env\\.venv\\Scripts\\python.exe -I -X utf8 scripts\\analiz\\tur3_ek_analiz.py
Cikti: sonuclar/tur3-ek-analiz.json (+ stdout ozet). Tahlil: sonuclar/tahlil-tur3.md §7.

Hesaplananlar (tahlil-tur3.md'de metrics.json'dan elle yapilamayan, kartlarin istedigi denetimler):
  A. Sanity: problemler.jsonl gizli-gecti sayimi = round(metrics val_pass1 * 257) (H04, H06, O01, H04-t3o)
  B. H06 degismezleri (SIRALAMA T3.6):
     B1 elestiri oncesi kod/sonuc = H04 nihai kod/sonuc (problem basina)
     B2 plasebo payi: tetiklenmeyen / OK / geri donulen problemlerde H06 nihai kod = H04 nihai kod
     B3 kazanilan (H04 fail -> H06 pass) ⊂ H04 kor nokta (H04 gorunur-pass ∧ gizli-fail)
     B4 duzelten / bozulan listeleri (task_id), seed basina
     B5 elestirmen karisiklik matrisi (tetiklenenler): onceki gizli sonucu x VERDICT; kesinlik, duyarlilik, FPR;
        tetiklenmeyen kor nokta sayisi (metrics'teki duyarlilik paydasinin tanimi)
     B6 geri-donussuz ablasyon (a) problem duzeyinde
     B7 H06 - H04 problem-duzeyi bootstrap GA
  C. O01 gecerlilik (O01 karti):
     C1 v_durus = H04 nihai (problem basina), kaybedilen = 0, kazanilan ⊂ H04 kor nokta
     C2 test_indeksi=0 geri besleme mesaj-hash'i = H04 ayni (task, tur) mesaj-hash'i
     C3 q_O seed basina; O01 - H04 bootstrap GA
     C4 ablasyon (a): kor nokta problemlerinin H04 durma turuna (v_durus.r) gore oracle onarim orani
     C5 test_indeksi>=1 olup sizinti=0 olan geri besleme satirlari (sayac uyumsuzlugu s2/s4)
  D. Ortak H06 x O01: H04 kor noktasi -> {O01 onardi, onaramadi} x {H06 DEFECT, H06 duzeltti}
  E. H04-t3o regresyonu: problem basina nihai kod ve sonuc tur-2 H04 ile ayni mi
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
RUNS = WS / "runs"
CIKTI = WS / "sonuclar" / "tur3-ek-analiz.json"
N_P = 257
B_BOOT = 10000

KOSUMLAR = {
    "H04": ["20261018-151746_H04_repl_k5_deger_s0", "20261018-151956_H04_repl_k5_deger_s1",
            "20261018-152058_H04_repl_k5_deger_s2", "20261018-152314_H04_repl_k5_deger_s3",
            "20261018-152537_H04_repl_k5_deger_s4"],
    "H06": ["20261018-171822_H06_repl_k5_deger_elestiri_s0", "20261018-172057_H06_repl_k5_deger_elestiri_s1",
            "20261018-172242_H06_repl_k5_deger_elestiri_s2", "20261018-172518_H06_repl_k5_deger_elestiri_s3",
            "20261018-172914_H06_repl_k5_deger_elestiri_s4"],
    "O01": ["20261018-174009_O01_ORACLE_k5_deger_s0", "20261018-174221_O01_ORACLE_k5_deger_s1",
            "20261018-174320_O01_ORACLE_k5_deger_s2", "20261018-174532_O01_ORACLE_k5_deger_s3",
            "20261018-174747_O01_ORACLE_k5_deger_s4"],
    "H04t3o": ["20261018-173310_H04-t3o_s0", "20261018-173519_H04-t3o_s1", "20261018-173534_H04-t3o_s2",
               "20261018-173743_H04-t3o_s3", "20261018-173953_H04-t3o_s4"],
}


def oku_jsonl(p: Path) -> list[dict]:
    out = []
    if not p.exists():
        return out
    with open(p, encoding="utf-8") as f:
        for s in f:
            s = s.strip()
            if s:
                out.append(json.loads(s))
    return out


def problemler(run: str) -> dict[str, dict]:
    return {d["task_id"]: d for d in oku_jsonl(RUNS / run / "problemler.jsonl")}


def geri_besleme(run: str) -> dict[tuple, dict]:
    return {(d["task_id"], d["tur"]): d for d in oku_jsonl(RUNS / run / "geri_besleme.jsonl")
            if isinstance(d.get("tur"), int)}


def metrik(run: str) -> dict:
    return json.loads((RUNS / run / "metrics.json").read_text(encoding="utf-8"))


def bootstrap(fark_problem: dict[str, float], b: int = B_BOOT, tohum: int = 20261018) -> dict:
    """fark_problem: task_id -> seed ortalamasi farki (0/1 farklarin ortalamasi). Problem yeniden ornekleme."""
    v = list(fark_problem.values())
    n = len(v)
    rnd = random.Random(tohum)
    ort = []
    for _ in range(b):
        ort.append(sum(v[rnd.randrange(n)] for _ in range(n)) / n)
    ort.sort()
    return {"ort_pp": round(100 * sum(v) / n, 3), "ga95_pp": [round(100 * ort[int(0.025 * b)], 3),
                                                             round(100 * ort[int(0.975 * b) - 1], 3)], "B": b}


def kor_nokta(P: dict[str, dict]) -> set[str]:
    return {t for t, d in P.items() if d.get("gorunur_gecti") and not d.get("gizli_gecti")}


def main() -> int:
    A = {k: [problemler(r) for r in v] for k, v in KOSUMLAR.items()}
    M = {k: [metrik(r) for r in v] for k, v in KOSUMLAR.items()}
    out: dict = {"kosumlar": KOSUMLAR}

    # A. sanity
    out["A_sanity"] = [{"kol": k, "seed": s, "metrics": round(M[k][s]["val_pass1"] * N_P),
                        "problemler": sum(1 for d in A[k][s].values() if d.get("gizli_gecti")),
                        "n": len(A[k][s])} for k in A for s in range(5)]

    # B. H06
    B = {"seed": []}
    fark_h06 = {}
    for s in range(5):
        h4, h6 = A["H04"][s], A["H06"][s]
        kn = kor_nokta(h4)
        r = {"seed": s, "oncesi_kod_farkli": [], "oncesi_sonuc_farkli": [], "plasebo_kod_farkli": [],
             "kazanilan_kor_nokta_disi": [], "duzelten": [], "bozulan": [], "huni": {},
             "karisiklik": {"defect_fail": 0, "defect_pass": 0, "ok_fail": 0, "ok_pass": 0},
             "tetiklenmeyen_kor_nokta": 0, "geri_donussuz_gecen": 0, "geri_donus_kurtardi": [],
             "revizyon_degismedi": 0}
        huni = {"tetik": 0, "OK": 0, "DEFECT": 0, "diger_karar": 0, "revize_secildi": 0, "onceki_secildi": 0}
        for t, d6 in h6.items():
            d4 = h4[t]
            e = d6.get("elestiri") or {}
            fark_h06[t] = fark_h06.get(t, 0.0) + (int(bool(d6["gizli_gecti"])) - int(bool(d4["gizli_gecti"]))) / 5
            if e.get("tetik"):
                huni["tetik"] += 1
                if e.get("onceki_gizli_gecti") != d4.get("gizli_gecti"):
                    r["oncesi_sonuc_farkli"].append(t)
                if e.get("onceki_kod_hash") and d4.get("denemeler") and \
                        e["onceki_kod_hash"] != d4["denemeler"][-1].get("kod_hash"):
                    r["oncesi_kod_farkli"].append(t)
                k = e.get("karar")
                huni[k if k in ("OK", "DEFECT") else "diger_karar"] += 1
                onceki_fail = not e.get("onceki_gizli_gecti")
                anahtar = ("defect_" if k == "DEFECT" else "ok_") + ("fail" if onceki_fail else "pass")
                r["karisiklik"][anahtar] += 1
                rev = e.get("revizyon") or {}
                if k == "DEFECT" and rev:
                    if rev.get("kod_hash") == e.get("onceki_kod_hash"):
                        r["revizyon_degismedi"] += 1
                    # ablasyon (a): revize kod her zaman secilseydi
                    r["geri_donussuz_gecen"] += int(bool(rev.get("gizli_gecti")))
                    if e.get("secim") == "onceki" and e.get("onceki_gizli_gecti") and not rev.get("gizli_gecti"):
                        r["geri_donus_kurtardi"].append(t)
                else:
                    r["geri_donussuz_gecen"] += int(bool(e.get("onceki_gizli_gecti")))
                if e.get("secim") == "revize":
                    huni["revize_secildi"] += 1
                elif e.get("secim") == "onceki":
                    huni["onceki_secildi"] += 1
            else:
                r["geri_donussuz_gecen"] += int(bool(d6["gizli_gecti"]))
                if t in kn:
                    r["tetiklenmeyen_kor_nokta"] += 1
            # plasebo: revize secilmeyen her problemde nihai kod = H04 nihai kod
            if e.get("secim") != "revize" and d6.get("kod") != d4.get("kod"):
                r["plasebo_kod_farkli"].append(t)
            if d6["gizli_gecti"] and not d4["gizli_gecti"]:
                r["duzelten"].append(t)
                if t not in kn:
                    r["kazanilan_kor_nokta_disi"].append(t)
            if d4["gizli_gecti"] and not d6["gizli_gecti"]:
                r["bozulan"].append(t)
        r["huni"] = huni
        c = r["karisiklik"]
        dfail, dpass, ofail, opass = c["defect_fail"], c["defect_pass"], c["ok_fail"], c["ok_pass"]
        r["kesinlik"] = round(dfail / (dfail + dpass), 4) if dfail + dpass else None
        r["duyarlilik_tetiklenen"] = round(dfail / (dfail + ofail), 4) if dfail + ofail else None
        r["duyarlilik_tum_kor_nokta"] = round(dfail / len(kn), 4) if kn else None
        r["fpr_dogru_koda_defect"] = round(dpass / (dpass + opass), 4) if dpass + opass else None
        r["taban_oran_fail"] = round((dfail + ofail) / (dfail + dpass + ofail + opass), 4) if huni["tetik"] else None
        r["delta_problem"] = len(r["duzelten"]) - len(r["bozulan"])
        r["metrics_delta_problem"] = round(M["H06"][s]["val_pass1"] * N_P) - round(M["H04"][s]["val_pass1"] * N_P)
        B["seed"].append(r)
    tot = {k: sum(x["karisiklik"][k] for x in B["seed"]) for k in ("defect_fail", "defect_pass", "ok_fail", "ok_pass")}
    B["toplam_karisiklik"] = tot
    B["toplam_kesinlik"] = round(tot["defect_fail"] / max(1, tot["defect_fail"] + tot["defect_pass"]), 4)
    B["toplam_duyarlilik_tetiklenen"] = round(tot["defect_fail"] / max(1, tot["defect_fail"] + tot["ok_fail"]), 4)
    B["toplam_fpr"] = round(tot["defect_pass"] / max(1, tot["defect_pass"] + tot["ok_pass"]), 4)
    B["bootstrap_H06_eksi_H04"] = bootstrap(fark_h06)
    out["B_H06"] = B

    # C. O01
    C = {"seed": []}
    fark_o = {}
    for s in range(5):
        h4, o = A["H04"][s], A["O01"][s]
        kn = kor_nokta(h4)
        g4, go = geri_besleme(KOSUMLAR["H04"][s]), geri_besleme(KOSUMLAR["O01"][s])
        r = {"seed": s, "v_durus_farkli": [], "kaybedilen": [], "kazanilan_kor_nokta_disi": [],
             "kazanilan": [], "kor_nokta_n": len(kn), "hash0_karsilastirilan": 0, "hash0_farkli": [],
             "gizli_gb_sizinti0": [], "durma_turu": {}}
        for t, d in o.items():
            d4 = h4[t]
            fark_o[t] = fark_o.get(t, 0.0) + (int(bool(d["gizli_gecti"])) - int(bool(d4["gizli_gecti"]))) / 5
            vd = d.get("v_durus") or {}
            if bool(vd.get("gizli_gecti")) != bool(d4["gizli_gecti"]):
                r["v_durus_farkli"].append(t)
            if d4["gizli_gecti"] and not d["gizli_gecti"]:
                r["kaybedilen"].append(t)
            if d["gizli_gecti"] and not d4["gizli_gecti"]:
                r["kazanilan"].append(t)
                if t not in kn:
                    r["kazanilan_kor_nokta_disi"].append(t)
            if t in kn:
                rr = str(vd.get("r"))
                dt = r["durma_turu"].setdefault(rr, {"n": 0, "onarilan": 0})
                dt["n"] += 1
                dt["onarilan"] += int(bool(d["gizli_gecti"]))
        for (t, tur), line in go.items():
            if line.get("test_indeksi") == 0 and (t, tur) in g4:
                r["hash0_karsilastirilan"] += 1
                if line.get("mesaj_hash") != g4[(t, tur)].get("mesaj_hash"):
                    r["hash0_farkli"].append([t, tur])
            if (line.get("test_indeksi") or 0) >= 1 and not line.get("sizinti"):
                r["gizli_gb_sizinti0"].append([t, tur, line.get("test_indeksi")])
        r["q_O"] = round(len(r["kazanilan"]) / len(kn), 4) if kn else None
        C["seed"].append(r)
    C["q_O_ort"] = round(sum(x["q_O"] for x in C["seed"]) / 5, 4)
    C["bootstrap_O01_eksi_H04"] = bootstrap(fark_o)
    out["C_O01"] = C

    # D. ortak H06 x O01
    D = {"seed": []}
    for s in range(5):
        h4, h6, o = A["H04"][s], A["H06"][s], A["O01"][s]
        kn = kor_nokta(h4)
        hucre = {"O_onardi": {"n": 0, "H06_defect": 0, "H06_duzeltti": 0},
                 "O_onaramadi": {"n": 0, "H06_defect": 0, "H06_duzeltti": 0}}
        for t in kn:
            k = "O_onardi" if o[t]["gizli_gecti"] else "O_onaramadi"
            hucre[k]["n"] += 1
            e = h6[t].get("elestiri") or {}
            hucre[k]["H06_defect"] += int(e.get("karar") == "DEFECT")
            hucre[k]["H06_duzeltti"] += int(bool(h6[t]["gizli_gecti"]))
        D["seed"].append({"seed": s, **hucre})
    D["toplam"] = {k: {m: sum(x[k][m] for x in D["seed"]) for m in ("n", "H06_defect", "H06_duzeltti")}
                   for k in ("O_onardi", "O_onaramadi")}
    out["D_ortak"] = D

    # E. H04-t3o regresyonu
    E = []
    for s in range(5):
        h4, h4o = A["H04"][s], A["H04t3o"][s]
        E.append({"seed": s, "sonuc_farkli": [t for t in h4 if bool(h4[t]["gizli_gecti"]) != bool(h4o[t]["gizli_gecti"])],
                  "kod_farkli": [t for t in h4 if h4[t].get("kod") != h4o[t].get("kod")]})
    out["E_H04t3o"] = E

    CIKTI.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    # stdout ozet
    print("A sanity esit:", all(x["metrics"] == x["problemler"] for x in out["A_sanity"]))
    for r in B["seed"]:
        print(f"H06 s{r['seed']}: duz {len(r['duzelten'])} boz {len(r['bozulan'])} (metrics D {r['metrics_delta_problem']}) "
              f"plasebo_farkli {len(r['plasebo_kod_farkli'])} oncesi_farkli {len(r['oncesi_sonuc_farkli'])} "
              f"kazanilan_disi {len(r['kazanilan_kor_nokta_disi'])} kesinlik {r['kesinlik']} fpr {r['fpr_dogru_koda_defect']} "
              f"tetiklenmeyen_kor {r['tetiklenmeyen_kor_nokta']} geri_donussuz {r['geri_donussuz_gecen']}")
    print("H06 toplam karisiklik:", B["toplam_karisiklik"], "bootstrap:", B["bootstrap_H06_eksi_H04"])
    for r in C["seed"]:
        print(f"O01 s{r['seed']}: q_O {r['q_O']} kayip {len(r['kaybedilen'])} v_durus_farkli {len(r['v_durus_farkli'])} "
              f"disi {len(r['kazanilan_kor_nokta_disi'])} hash0 {len(r['hash0_farkli'])}/{r['hash0_karsilastirilan']} "
              f"sizinti0 {len(r['gizli_gb_sizinti0'])} durma {r['durma_turu']}")
    print("O01 bootstrap:", C["bootstrap_O01_eksi_H04"])
    print("D ortak:", D["toplam"])
    print("E H04-t3o:", [(x["seed"], len(x["sonuc_farkli"]), len(x["kod_farkli"])) for x in E])
    print("->", CIKTI)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

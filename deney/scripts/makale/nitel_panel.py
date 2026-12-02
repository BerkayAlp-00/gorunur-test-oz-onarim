# -*- coding: utf-8 -*-
"""Madde 1 — Nitel gercek-cikti paneli verisi (figure-style §A2, kod uretimi uyarlamasi; makale icin sonradan eklendi).

KOSUMSUZ. Okunan (yalniz K5 TEST tam kosumlari, s0..s4):
  K5-H04_repl_k5_deger      : problemler.jsonl (denemeler[] gorunur/gizli sinif), preds.jsonl (tur basina kod),
                              geri_besleme.jsonl (modele giden mesajin tam metni)
  K5-baseline               : problemler.jsonl (tek-pas kod + gizli sonuc)
  K5-baseline_resample6_T08 : problemler.jsonl (nihai kod, 6 ornek), preds.jsonl
  data/humaneval/test.jsonl : yalniz prompt metni ve gorunur testler (gorevler.yukle CAGRILMAZ; test kilidine dokunulmaz)

SECIM OLCUTU — kosumdan ONCE yazildi, sonuca bakilarak DEGISTIRILMEZ (surum SECIM_SURUMU):
  Tarama sirasi: seed s0; bir panel tipinde s0'da aday yoksa s1, s2, s3, s4 sirayla. Problem tekrari yok (A..D farkli).
  Ortak tabanlar (tum paneller):
    T1 kapsama   : uc kolun (H04, baseline, T08@6) o seed'de cikarilmis kodu bos degil.
    T2 rakip normal: baseline'in o seed'deki gizli hatasi assertion_fail ya da runtime_error (cikarim/syntax/timeout
                   coküsü degil) — rakibin coktugu kare secilmez.
    T3 gorunur test var (35 gorunur testsiz problem disarida; o problemlerde dongu yapisal olarak devreye girmez).
  A  iz ile onarim       : H04 ilk pasi gorunur-fail; H04 nihai gizli-pass; onaran denemeden onceki mesajda deger satiri
                           YOK (deger_eklendi=false); T08@6 ayni seed'de gizli-fail; baseline problemi 5 seed'in >= 4'unde
                           kaciriyor (b <= 1: rakibin tipik davranisi, sans seed'i degil).
  B  deger satiri ile onarim: A ile ayni, ama onaran denemeden onceki mesajda deger_eklendi=true. A'nin problemi haric.
     A/B siralama: (h - r) azalan, (h - b) azalan, task_id numarasi artan.
       h, b, r = H04 / baseline / T08@6'nin 5 seed'de gizli-pass sayisi (T08'in genelde cozdugu problem one cikamaz).
  C  kor nokta           : H04 ilk pasi gorunur-PASS ve gizli-FAIL (dongu hic girmez; kod = baseline).
     siralama: bu durumun goruldugu seed sayisi (kor_n) azalan, task_id artan. T08 sonucuna gore suzme YOK.
  D  dongu girdi, onaramadi: H04 ilk pasi gorunur-fail ve nihai gizli-fail.
     siralama: bu durumun goruldugu seed sayisi (basarisiz_n) azalan, task_id artan. T08 sonucuna gore suzme YOK.
Cikti: sonuclar/makale/nitel_panel.json, nitel_panel.md, dogrulama_nitel_panel.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mk_ortak as O  # noqa: E402

SECIM_SURUMU = "nitel-panel-olcut-v1 (2026-10-18, kosumdan once)"
VAR = {"H04": "K5-H04_repl_k5_deger", "baseline": "K5-baseline", "T08": "K5-baseline_resample6_T08"}
KISA_SATIR = 18
OLCUT = {
    "A": ("Iz geri beslemesiyle onarim: H04'un ilk pasi gorunur testte kaldi, degersiz (yalniz traceback) mesajdan sonra "
          "gizli testi gecti; ayni seed'de T08@6 kaldi; tek-pas 5 seed'in en az 4'unde kaciriyor. Siralama: 5-seed "
          "(H04 - T08@6) gizli-pass farki azalan, sonra (H04 - tek-pas), sonra task_id."),
    "B": ("Deger satiriyla onarim: A ile ayni, ama onaran denemeden onceki mesaj uretilen/beklenen deger satirini "
          "tasiyor. Ayni siralama."),
    "C": ("Kor nokta: tek-pas kodu gorunur testi geciyor ama gizli testte kaliyor, dongu hic devreye girmiyor. Siralama: "
          "bu durumun goruldugu seed sayisi azalan, sonra task_id; T08 sonucuna gore suzme yok."),
    "D": ("Dongu girdi ama onaramadi: H04'un ilk pasi gorunur-fail, nihai kod gizli-fail. Siralama: bu durumun goruldugu "
          "seed sayisi azalan, sonra task_id; T08 sonucuna gore suzme yok."),
    "ortak": ("Ortak tabanlar: uc kolun kodu bos degil; tek-pasin gizli hatasi assertion ya da runtime (cokme degil); "
              "gorunur testi olan 129 problem; once seed 0, aday yoksa sirayla 1-4."),
}


def kisalt(kod: str, n: int = KISA_SATIR) -> str:
    s = (kod or "").rstrip("\n").splitlines()
    return "\n".join(s) if len(s) <= n else "\n".join(s[:n] + [f"# ... ({len(s) - n} satir kisaltildi)"])


def prompt_kisa(prompt: str, n_satir: int = 8, n_kar: int = 600) -> str:
    """Resmi prompt'un docstring/govde kismindan ilk n_satir bos olmayan satir (import satirlari atlanir)."""
    s = [x for x in prompt.splitlines() if x.strip() and not x.strip().startswith(("from ", "import "))]
    out = "\n".join(s[:n_satir])
    return out if len(out) <= n_kar else out[:n_kar] + " ..."


def cekirdek(mesaj: str) -> str:
    """Geri besleme mesajinin sablon disi kismi: 'Execution feedback:' ile 'Fix the code.' arasi (iz + deger satirlari)."""
    a = mesaj.find("Execution feedback:")
    b = mesaj.find("Fix the code.")
    if a < 0:
        return mesaj
    return mesaj[a + len("Execution feedback:"): b if b > 0 else None].strip()


def main() -> int:
    D = O.Dogrulama("nitel_panel")
    veri = {r["task_id"]: r for r in O.oku_jsonl(O.WS / "data" / "humaneval" / "test.jsonl")}
    K = {k: O.kosumlar(v, ("problemler.jsonl", "test_kilitli.json")) for k, v in VAR.items()}
    P = {k: {s: O.problemler(K[k][s]) for s in O.SEEDS} for k in VAR}
    PR, GB = {}, {}
    for s in O.SEEDS:
        PR[s] = {}
        for r in O.oku_jsonl(K["H04"][s] / "preds.jsonl"):
            PR[s][(r["task_id"], int(r["tur"]))] = r
        GB[s] = {}
        for r in O.oku_jsonl(K["H04"][s] / "geri_besleme.jsonl"):
            GB[s].setdefault(r["task_id"], {})[int(r["tur"])] = r
    gorevler = sorted(P["baseline"][0], key=O.task_no)
    D.kontrol("test problem sayisi", len(gorevler), 164, kaynak="k5-istatistik.json")

    def ilk(s, t):
        return (P["H04"][s][t].get("denemeler") or [{}])[0]

    # 5 seed sayaclari
    h = {t: sum(bool(P["H04"][s][t]["gizli_gecti"]) for s in O.SEEDS) for t in gorevler}
    b = {t: sum(bool(P["baseline"][s][t]["gizli_gecti"]) for s in O.SEEDS) for t in gorevler}
    r8 = {t: sum(bool(P["T08"][s][t]["gizli_gecti"]) for s in O.SEEDS) for t in gorevler}
    kor_n = {t: sum(1 for s in O.SEEDS if ilk(s, t).get("gorunur_gecti") and not ilk(s, t).get("gizli_gecti"))
             for t in gorevler}
    bas_n = {t: sum(1 for s in O.SEEDS if ilk(s, t).get("gorunur_gecti") is False and not P["H04"][s][t]["gizli_gecti"])
             for t in gorevler}
    dongu_n = {t: sum(1 for s in O.SEEDS if ilk(s, t).get("gorunur_gecti") is False) for t in gorevler}
    # capraz kontrol: dongu (havuz) karar.md §4.3 — 54 problem-seed, 17 farkli problem
    D.kontrol("H04 dongu giren problem-seed (164 icinde)", sum(dongu_n.values()), 54, 0, "karar.md §4.3 (54/820)")
    D.kontrol("H04 dongu giren farkli problem", sum(1 for t in gorevler if dongu_n[t] > 0), 17, 0, "karar.md §4.3")
    her_seed = sorted((t for t in gorevler if dongu_n[t] == 5), key=O.task_no)
    D.kontrol("her seed'de havuzda olanlar", ",".join(her_seed),
              ",".join(f"HumanEval/{i}" for i in sorted([77, 93, 121, 54, 127, 102])), kaynak="karar.md §4.3")

    def taban(s, t):
        if t in O.GORUNUR_YOK:
            return False
        kodlar = [P["H04"][s][t].get("kod"), P["baseline"][s][t].get("kod"), P["T08"][s][t].get("kod")]
        if not all((k or "").strip() for k in kodlar):
            return False
        return P["baseline"][s][t]["gizli"]["sinif"] in ("assertion_fail", "runtime_error")

    def onaran_mesaj(s, t):
        """Nihai gizli-pass ise, onaran denemeden (ilk gizli-pass deneme) onceki mesaj."""
        den = P["H04"][s][t].get("denemeler") or []
        j = next((i for i, d in enumerate(den) if d.get("gizli_gecti")), None)
        if not j:
            return None, None
        return j, GB[s].get(t, {}).get(j)

    def aday_A_B(s, t, deger: bool):
        if not taban(s, t) or ilk(s, t).get("gorunur_gecti") is not False:
            return False
        if not P["H04"][s][t]["gizli_gecti"] or P["T08"][s][t]["gizli_gecti"] or b[t] > 1:
            return False
        j, m = onaran_mesaj(s, t)
        return m is not None and bool(m.get("deger_eklendi")) == deger

    def aday_C(s, t):
        return taban(s, t) and bool(ilk(s, t).get("gorunur_gecti")) and not ilk(s, t).get("gizli_gecti")

    def aday_D(s, t):
        return taban(s, t) and ilk(s, t).get("gorunur_gecti") is False and not P["H04"][s][t]["gizli_gecti"]

    tipler = [("A", lambda s, t: aday_A_B(s, t, False), lambda t: (-(h[t] - r8[t]), -(h[t] - b[t]), O.task_no(t))),
              ("B", lambda s, t: aday_A_B(s, t, True), lambda t: (-(h[t] - r8[t]), -(h[t] - b[t]), O.task_no(t))),
              ("C", aday_C, lambda t: (-kor_n[t], O.task_no(t))),
              ("D", aday_D, lambda t: (-bas_n[t], O.task_no(t)))]
    secilen, paneller = set(), []
    for tip, kosul, anahtar in tipler:
        bulundu = None
        for s in O.SEEDS:
            adaylar = sorted((t for t in gorevler if t not in secilen and kosul(s, t)), key=anahtar)
            if adaylar:
                bulundu = (s, adaylar)
                break
        if not bulundu:
            paneller.append({"tip": tip, "olcut": OLCUT[tip], "durum": "ADAY YOK (olcut gevsetilmedi)"})
            continue
        s, adaylar = bulundu
        t = adaylar[0]
        secilen.add(t)
        rh, rb, rt = P["H04"][s][t], P["baseline"][s][t], P["T08"][s][t]
        den = rh.get("denemeler") or []
        denemeler = []
        for d in den:
            pr = PR[s].get((t, int(d["r"])), {})
            denemeler.append({"r": d["r"], "kod_kisa": kisalt(pr.get("kod", "")), "kod_tam": pr.get("kod", ""),
                              "kod_hash": d.get("kod_hash"), "gorunur_sinif": d.get("gorunur_sinif"),
                              "gorunur_hata_turu": d.get("gorunur_hata_turu"), "gizli_sinif": d.get("gizli_sinif"),
                              "gizli_gecti": d.get("gizli_gecti"), "token_girdi": d.get("token_girdi"),
                              "token_cikti": d.get("token_cikti")})
        mesajlar = [{"tur": k, "gorunur_sinif": m.get("gorunur_sinif"), "gorunur_hata_turu": m.get("gorunur_hata_turu"),
                     "deger_eklendi": m.get("deger_eklendi"), "sizinti": m.get("sizinti"),
                     "cekirdek": cekirdek(m.get("mesaj", "")), "mesaj_tam": m.get("mesaj", "")}
                    for k, m in sorted(GB[s].get(t, {}).items())]
        t08_den = rt.get("denemeler") or []
        v = veri.get(t, {})
        j, _ = onaran_mesaj(s, t)
        panel = {
            "tip": tip, "olcut": OLCUT[tip], "task_id": t, "seed": s, "aday_sayisi": len(adaylar),
            "ilk_bes_aday": adaylar[:5],
            "siralama_anahtari": {"h04_gizli_pass_5seed": h[t], "baseline_gizli_pass_5seed": b[t],
                                  "t08_gizli_pass_5seed": r8[t], "dongu_giren_seed": dongu_n[t],
                                  "kor_nokta_seed": kor_n[t], "dongu_basarisiz_seed": bas_n[t]},
            "problem": {"entry_point": v.get("entry_point"), "prompt_kisa": prompt_kisa(v.get("prompt", "")),
                        "gorunur_testler": list(v.get("visible_tests") or [])[:6],
                        "gorunur_test_sayisi": len(v.get("visible_tests") or [])},
            "h04": {"n_cagri": rh.get("n_cagri"), "nihai_gizli_sinif": rh["gizli"]["sinif"],
                    "nihai_gizli_hata_turu": rh["gizli"].get("hata_turu"),
                    "nihai_gizli_gecti": rh["gizli_gecti"], "nihai_gorunur_gecti": rh.get("gorunur_gecti"),
                    "onaran_deneme": j, "denemeler": denemeler, "mesajlar": mesajlar,
                    "ilk_kod_baseline_ile_ayni": (denemeler[0]["kod_tam"] == rb.get("kod")) if denemeler else None},
            "baseline": {"kod_kisa": kisalt(rb.get("kod", "")), "kod_tam": rb.get("kod", ""),
                         "gorunur_gecti": rb.get("gorunur_gecti"), "gorunur_sinif": (rb.get("gorunur") or {}).get("sinif"),
                         "gizli_sinif": rb["gizli"]["sinif"], "hata_turu": rb["gizli"].get("hata_turu"),
                         "hata_mesaji_kisa": (rb["gizli"].get("hata_mesaji") or "")[:200]},
            "t08": {"n_cagri": rt.get("n_cagri"), "kod_kisa": kisalt(rt.get("kod", "")), "kod_tam": rt.get("kod", ""),
                    "gorunur_gecti": rt.get("gorunur_gecti"), "gizli_sinif": rt["gizli"]["sinif"],
                    "hata_turu": rt["gizli"].get("hata_turu"),
                    "gorunur_gecen_ornek": sum(1 for d in t08_den if d.get("gorunur_gecti")),
                    "farkli_kod": len({d.get("kod_hash") for d in t08_den}),
                    "ornek_gizli_sinif": [d.get("gizli_sinif") for d in t08_den]},
            "kaynak_kosumlar": {k: K[k][s].name for k in VAR},
        }
        paneller.append(panel)
        # panel ici tutarlilik
        D.kontrol(f"{tip} {t} s{s}: H04 ilk kod = baseline kodu", panel["h04"]["ilk_kod_baseline_ile_ayni"], 1, 0,
                  "karar.md §1.1 (ilk pas = baseline)")
        D.kontrol(f"{tip} {t} s{s}: mesaj sayisi = deneme sayisi - 1", len(mesajlar), max(0, len(denemeler) - 1), 0,
                  "dongu_cekirdek.py:489-496")
        D.kontrol(f"{tip} {t} s{s}: sizinti 0", sum(m.get("sizinti") or 0 for m in mesajlar), 0, 0, "karar.md §1.1")
        if tip in ("A", "B"):
            D.kontrol(f"{tip} {t} s{s}: onarilan nihai gizli-pass", bool(rh["gizli_gecti"]), 1, 0, "olcut")

    out = {"secim_kurali_surumu": SECIM_SURUMU, "olcut": OLCUT, "paneller": paneller,
           "not": ("HumanEval test kosumlarindan (bir kez acilan kilit) yalniz OKUMA; yeniden kosum yok. Gizli testin "
                   "(check) kaynak kodu panele konmaz; yalniz gizli sinif/hata turu ve kisa hata mesaji (<=200 kr). "
                   "Modele giden geri besleme mesaji (mesaj_tam) yalniz gorunur testi tasir (sizinti sayaci 0).")}
    O.CIKTI.mkdir(parents=True, exist_ok=True)
    (O.CIKTI / "nitel_panel.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # okunur dokum
    md = [f"# Nitel panel verisi (K5 test, HumanEval) — {SECIM_SURUMU}", "",
          "Uretici: `scripts/makale/nitel_panel.py` (kosumsuz). Kaynak: K5 tam kosumlari s0-s4.", "",
          f"**Ortak taban:** {OLCUT['ortak']}", ""]
    for p in paneller:
        md += [f"## Panel {p['tip']} — {p.get('task_id', '-')}" + (f" (seed {p['seed']})" if "seed" in p else ""), "",
               f"*Olcut:* {p['olcut']}", ""]
        if "durum" in p:
            md += [f"**{p['durum']}**", ""]
            continue
        sa = p["siralama_anahtari"]
        md += [f"- aday sayisi: {p['aday_sayisi']} (ilk 5: {', '.join(p['ilk_bes_aday'])})",
               f"- 5 seed gizli-pass: H04 {sa['h04_gizli_pass_5seed']}/5 · tek-pas {sa['baseline_gizli_pass_5seed']}/5 · "
               f"T08@6 {sa['t08_gizli_pass_5seed']}/5; dongu giren seed {sa['dongu_giren_seed']}, kor nokta seed "
               f"{sa['kor_nokta_seed']}",
               f"- kosumlar: {p['kaynak_kosumlar']}", "", "**Problem (prompt kisaltilmis):**", "", "```python",
               p["problem"]["prompt_kisa"], "```", "",
               f"**Gorunur testler** ({p['problem']['gorunur_test_sayisi']}): " +
               "; ".join(f"`{x}`" for x in p["problem"]["gorunur_testler"]), ""]
        for dd in p["h04"]["denemeler"]:
            md += [f"**H04 deneme r={dd['r']}** — gorunur: {dd['gorunur_sinif']} ({dd['gorunur_hata_turu']}), "
                   f"gizli: {dd['gizli_sinif']}", "", "```python", dd["kod_kisa"], "```", ""]
            m = next((x for x in p["h04"]["mesajlar"] if x["tur"] == dd["r"] + 1), None)
            if m:
                md += [f"*Geri besleme mesaji (tur {m['tur']}; deger satiri: {m['deger_eklendi']}):*", "", "```",
                       m["cekirdek"], "```", ""]
        md += [f"**Tek-pas (baseline, ayni seed)** — gizli: {p['baseline']['gizli_sinif']} "
               f"({p['baseline']['hata_turu']}): {p['baseline']['hata_mesaji_kisa']}", "",
               "```python", p["baseline"]["kod_kisa"], "```", "",
               f"**T08@6 (ayni seed)** — {p['t08']['n_cagri']} ornek, {p['t08']['farkli_kod']} farkli kod, gorunur gecen "
               f"{p['t08']['gorunur_gecen_ornek']}; nihai gizli: {p['t08']['gizli_sinif']} ({p['t08']['hata_turu']})", "",
               "```python", p["t08"]["kod_kisa"], "```", ""]
    (O.CIKTI / "nitel_panel.md").write_text("\n".join(md), encoding="utf-8")
    D.kontrol("panel sayisi (A-D, aday yok dahil)", len(paneller), 4, 0, "teklif")
    D.kontrol("aday bulunan panel sayisi", sum(1 for p in paneller if "durum" not in p), 4, 0, "teklif", bilgi=True)
    return D.yaz()


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""K5 HumanEval tasima birim testi (k5-plani.md §2 T-1..T-5) — MODEL CAGRISI YOK, gizli degerlendirme YOK.

HumanEval gorevleri yalniz GOREV KAYDI olarak yuklenir (prompt, gorunur assert'ler, check() kaynagi); aday kodlar
sentetiktir (None donduren, NameError, SyntaxError, kanonik sonucu listeye saran, cagri sayacli) ve YALNIZ gorunur
testlerle (G.gorunur_degerlendir) kosulur. Hicbir LLM istegi, hicbir G.gizli_degerlendir cagrisi, hicbir test_kilitli.json
uretimi/okumasi yoktur. CLI kontrolleri (F) cekirdegi Istemci kurulmadan ONCE donen yollarda kosar (rc 4 / rc 2).

  A  T-3  HumanEval sizinti_say: (A2) gorunur-olmayan bir gizli assert gomulu sentetik mesaj -> >= 1;
          (A3) gorunur assert'leri iceren mesaj -> 0; (A4) gercek akistaki geri besleme mesajlari (iz + deger) -> 0
  B  T-3  MBPP dali eski fonksiyonla bayt bayt ayni sayim (val 257, gizli test / gorunur test gomulu mesajlar)
  C  T-4  basarisiz gorunur assert test_idx>=1 iken prob o assert'i kullanir; MBPP'de deger_test_idx hic yazilmaz
  D  T-5  sabit_kod_mu: MBPP'de literal listesi eskiyle ayni; ikinci assert literali artik yakalanir
  E  T-1  cikti_ayir / mek_sayaclari: test kipinde metrics.json'da skor anahtari yok; val kipi eski bicim
  F  T-1/T-2  CLI: --kume test kilitsiz -> rc 4; kilitli ama K5-baseline yok -> rc 2 (dongu_kos + resample_kos
          arguman iletimi); oracle + test -> argparse hatasi; hicbirinde cagrilar.jsonl / test_kilitli.json yok
  G  T-1  statik: progress/stdout anlik pass yalniz `not gizli_kume` dalinda
Cikti: varyantlar/birim_he_port.json; rc 0 = hepsi GECTI.
"""
import ast
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

V = Path(__file__).resolve().parent
sys.path.insert(0, str(V))
import dongu_cekirdek as C  # noqa: E402

G, SB, DP = C.G, C.SB, C.DP
PY = sys.executable


def eski_sizinti_say(gorev, mesaj):  # T-3 oncesi MBPP govdesi (karsilastirma icin birebir kopya)
    gor = gorev["gorunur_testler"][0] if gorev["gorunur_testler"] else ""
    n = 0
    for t in gorev["gizli_testler"][1:]:
        t = (t or "").strip()
        if t and t not in gor and t in mesaj:
            n += 1
    return n


def he_adaylar(g):
    ep, pr = g["entry_point"], g["prompt"]
    yield "none", pr + "\n" + f"def {ep}(*a, **k):\n    return None\n"
    yield "nameerror", pr + "\n" + f"def {ep}(*a, **k):\n    return tanimsiz_ad_xyz\n"
    yield "syntax", pr + "\n" + f"def {ep}(:\n    return 1\n"
    yield "sarili", (pr + g["kanonik"]).rstrip("\n") + \
        f"\n\n_kk_orijinal = {ep}\n\ndef {ep}(*a, **k):\n    return [_kk_orijinal(*a, **k)]\n"


def he_tek(g):
    out = []
    for ad, onek in he_adaylar(g):
        gr = G.gorunur_degerlendir(g, onek, 10.0)
        if gr["sinif"] == "pass":
            continue
        for mod in ("iz", "deger"):
            mesaj, bilgi = C.geri_besleme(g, gr, onek, mod, 10.0)
            out.append({"task_id": g["task_id"], "aday": ad, "mod": mod, "sinif": gr["sinif"],
                        "sizinti": C.sizinti_say(g, mesaj), "deger_eklendi": bilgi["deger_eklendi"],
                        "deger_denendi": bilgi["deger_denendi"]})
    return out


def t4_tek(g):
    """Ilk cagri dogru, sonrakiler [r] -> gorunur test 0 gecer, test 1 kalir (test_idx >= 1)."""
    ep = g["entry_point"]
    onek = (g["prompt"] + g["kanonik"]).rstrip("\n") + (
        f"\n\n_kk_orijinal = {ep}\n_kk_n = [0]\n\ndef {ep}(*a, **k):\n    _kk_n[0] += 1\n"
        f"    r = _kk_orijinal(*a, **k)\n    return r if _kk_n[0] == 1 else [r]\n")
    gr = G.gorunur_degerlendir(g, onek, 10.0)
    if gr["sinif"] != "assertion_fail" or not isinstance(gr.get("test_idx"), int) or gr["test_idx"] < 1:
        return None
    ti = gr["test_idx"]
    mesaj, bilgi = C.geri_besleme(g, gr, onek, "deger", 10.0)
    p = DP.plan(g["gorunur_testler"][ti], ep)
    p0 = DP.plan(g["gorunur_testler"][0], ep)
    beklenen = ("  call:     " + p["cagri"]) if p else None
    return {"task_id": g["task_id"], "test_idx": ti, "bilgi_idx": bilgi.get("deger_test_idx"),
            "deger_eklendi": bilgi["deger_eklendi"], "prob": (bilgi.get("prob") or {}).get("durum"),
            "dogru_cagri": bool(beklenen and beklenen in mesaj) if bilgi["deger_eklendi"] else None,
            "ayirt_edici": bool(p and p0 and p["cagri"] != p0["cagri"]),
            "eski_cagri_yok": bool(p0 and ("  call:     " + p0["cagri"] + "\n") not in mesaj) if p and p0 and
            p["cagri"] != p0["cagri"] and bilgi["deger_eklendi"] else None}


def cli(args, cikti):
    r = subprocess.run([PY, "-I", "-X", "utf8"] + args + ["--cikti", str(cikti)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=300)
    return {"rc": r.returncode, "son": (r.stdout + r.stderr).strip().splitlines()[-1:] or [""],
            "cagrilar_var": (cikti / "cagrilar.jsonl").exists(), "kilitli_var": (cikti / "test_kilitli.json").exists(),
            "metrics_var": (cikti / "metrics.json").exists()}


def main():
    sonuc, hatalar = {}, []

    def kontrol(ad, kosul, ayrinti=""):
        sonuc.setdefault("kontroller", []).append({"ad": ad, "gecti": bool(kosul), "ayrinti": ayrinti})
        if not kosul:
            hatalar.append(f"{ad}: {ayrinti}")

    he = G.yukle("test", test_kilidi_ac=True)   # yalniz gorev kaydi; model / gizli degerlendirme yok
    val = G.yukle("val")
    kontrol("A0 HumanEval gorev sayisi", len(he) == 164, str(len(he)))

    # ---------------- A: T-3 HumanEval
    formlar = {g["task_id"]: C.he_gizli_assertler(g) for g in he}
    n_form = sum(1 for v in formlar.values() if v)
    sonuc["A1"] = {"gizli_assert_toplam": sum(len(v) for v in formlar.values()), "gizli_assertli_gorev": n_form,
                   "gorunur_olarak_dusulen_dahil_check_bulunan": sum(1 for g in he if "def check" in g["gizli_kurulum"])}
    def check_assert_n(g):
        t = ast.parse(g["gizli_kurulum"])
        ch = next((n for n in t.body if isinstance(n, ast.FunctionDef) and n.name == "check"), None)
        return -1 if ch is None else sum(1 for x in ast.walk(ch) if isinstance(x, ast.Assert)
                                         and not isinstance(x.test, ast.Constant))
    bos = [g["task_id"] for g in he if not formlar[g["task_id"]]]
    sonuc["A1"]["gizli_assertsiz_gorev"] = bos  # yalniz butun check() assert'leri zaten gorunur olanlar olabilir
    kontrol("A1 her gorevde check(); gizli-assertsiz gorevlerin tum assert'leri gorunur",
            all(check_assert_n(g) >= 1 for g in he) and all(
                len(next(g for g in he if g["task_id"] == t)["gorunur_testler"]) >= check_assert_n(
                    next(g for g in he if g["task_id"] == t)) for t in bos), f"{n_form}/164 gizli assertli; bos {bos}")
    a2 = []
    for g in he:
        for i, bicim in enumerate(formlar[g["task_id"]]):
            msj = C.GB_SABLON.format(iz=f'Traceback (most recent call last):\n  File "<test0>", line 1\n    {bicim[-1]}\n'
                                        f"AssertionError", entry_point=g["entry_point"])
            a2.append(C.sizinti_say(g, msj) >= 1)
    kontrol("A2 gizli assert gomulu mesaj -> sizinti >= 1", a2 and all(a2), f"{sum(a2)}/{len(a2)}")
    a3 = []
    for g in he:
        if not g["gorunur_testler"]:
            continue
        msj = C.GB_SABLON.format(iz="\n".join(g["gorunur_testler"]), entry_point=g["entry_point"])
        a3.append(C.sizinti_say(g, msj))
    kontrol("A3 gorunur assert'ler gomulu mesaj -> sizinti 0", sum(a3) == 0, f"{len(a3)} mesaj, toplam {sum(a3)}")
    with ThreadPoolExecutor(max_workers=8) as ex:
        a4 = [r for rs in ex.map(he_tek, he) for r in rs]
    sonuc["A4"] = {"mesaj": len(a4), "sizinti": sum(r["sizinti"] for r in a4),
                   "sinif": {k: sum(1 for r in a4 if r["sinif"] == k and r["mod"] == "iz")
                             for k in ("assertion_fail", "runtime_error", "syntax_error", "timeout")},
                   "deger_denenen": sum(1 for r in a4 if r["deger_denendi"]),
                   "deger_eklendi": sum(1 for r in a4 if r["deger_eklendi"])}
    kontrol("A4 gercek akis geri besleme mesajlari -> sizinti 0", sonuc["A4"]["sizinti"] == 0 and len(a4) > 0,
            json.dumps(sonuc["A4"]))

    # ---------------- B: T-3 MBPP dali ayni
    b_fark, b_n = 0, 0
    for g in val:
        msjler = [C.GB_SABLON.format(iz=t, entry_point=g["entry_point"]) for t in g["gizli_testler"]]
        msjler.append("\n".join(g["gizli_testler"]))
        for msj in msjler:
            b_n += 1
            b_fark += C.sizinti_say(g, msj) != eski_sizinti_say(g, msj)
    kontrol("B MBPP sizinti_say eskiyle ayni", b_fark == 0, f"{b_n} mesaj, fark {b_fark}")

    # ---------------- C: T-4
    cok = [g for g in he if len(g["gorunur_testler"]) >= 2]
    with ThreadPoolExecutor(max_workers=8) as ex:
        c = [r for r in ex.map(t4_tek, cok) if r]
    ek = [r for r in c if r["deger_eklendi"]]
    sonuc["C"] = {"gorunur_>=2_gorev": len(cok), "test_idx>=1_vaka": len(c), "deger_eklendi": len(ek),
                  "ayirt_edici_vaka": sum(1 for r in ek if r["ayirt_edici"])}
    kontrol("C1 test_idx>=1 vakasi var", len(c) >= 10, str(len(c)))
    kontrol("C2 bilgi.deger_test_idx == basarisiz assert idx", all(r["bilgi_idx"] == r["test_idx"] for r in c),
            str([r["task_id"] for r in c if r["bilgi_idx"] != r["test_idx"]][:5]))
    kontrol("C3 deger satiri basarisiz assert'in cagrisini tasiyor", ek and all(r["dogru_cagri"] for r in ek),
            str([r["task_id"] for r in ek if not r["dogru_cagri"]][:5]))
    ae = [r for r in ek if r["eski_cagri_yok"] is not None]
    kontrol("C4 ayirt edici vakalarda assert 0 cagrisi mesajda yok", ae and all(r["eski_cagri_yok"] for r in ae),
            f"{len(ae)} vaka")
    # MBPP: test_idx hep 0 -> deger_test_idx yazilmaz (ilk 40 val gorevi, 'sarili' aday)
    mb = []
    for g in val[:40]:
        onek = g["kanonik"].rstrip("\n") + (f"\n\n_kk_orijinal = {g['entry_point']}\n\ndef {g['entry_point']}(*a, **k):"
                                            f"\n    return [_kk_orijinal(*a, **k)]\n")
        gr = G.gorunur_degerlendir(g, onek, 10.0)
        if gr["sinif"] == "assertion_fail":
            _, bilgi = C.geri_besleme(g, gr, onek, "deger", 10.0)
            mb.append("deger_test_idx" not in bilgi and gr.get("test_idx") in (0, None))
    kontrol("C5 MBPP'de deger_test_idx yok, test_idx 0", mb and all(mb), f"{sum(mb)}/{len(mb)}")

    # ---------------- D: T-5
    d_fark = sum(1 for g in val if list(dict.fromkeys(
        s for t in g["gorunur_testler"] for s in DP.gorunur_literaller(t, g["entry_point"]))) !=
        DP.gorunur_literaller(g["gorunur_testler"][0] if g["gorunur_testler"] else "", g["entry_point"]))
    kontrol("D1 MBPP literal listesi eskiyle ayni", d_fark == 0, f"fark {d_fark}/257")
    sg = {"task_id": "sentetik", "entry_point": "f", "gorunur_testler": ["assert f(1234) == 5678",
                                                                         "assert f(98765) == 43210"]}
    kontrol("D2 ikinci assert literali yakalanir", C.sabit_kod_mu(sg, "def f(x):\n    return 43210\n") and
            not C.sabit_kod_mu(sg, "def f(x):\n    return x + 1\n"))

    # ---------------- E: T-1 cikti ayrimi (saf fonksiyon)
    m = {"test_pass1": 0.5, "test_ilk_pas_pass1": 0.4, "test_onarim_orani": 0.3,
         "test_gizli_gecti_gorunur_kaldi_sayisi": 2, "test_ilk_pas_istek_eslesme_orani": 1.0,
         "test_geri_besleme_gizli_sizinti_sayisi": 0, "test_butce_asimi_sayisi": 0, "test_h02_deger_kapsami": 0.7,
         "test_ek_cagri_sayisi": 33, "test_pass1_k1": 0.45, "cagri_per_problem_k1": 1.2, "token_per_problem_k1": 900.0}
    islem = {"cagri_sayisi": 100, "api_cagri_sayisi": 40, "cagri_per_problem": 1.6, "kesik_yanit_orani": 0.0,
             "model_uyusmazlik": 0}
    alt = {"gorunur_testi_var": 0.6, "gorunur_testi_yok": 0.2, "gorunur_testi_var_n": 129, "gorunur_testi_yok_n": 35}
    hata = {"gizli_son": {"pass": 80}, "gorunur_ilk": {"pass": 90}, "finish_reason": {"stop": 100}}
    mek = C.mek_sayaclari(m, "test", ayni_sicaklik=True)
    mt, kl, hz = C.cikti_ayir(m, islem, alt, hata, mek, gizli_kume=True)
    yasak = [k for k in mt if k.startswith("test_") or "pass" in k or "gecti" in k or "onarim" in k]
    kontrol("E1 test metrics.json'da skor anahtari yok", not yasak and mt["alt_grup"] == {"gorunur_testi_var_n": 129,
                                                                                          "gorunur_testi_yok_n": 35},
            str(yasak))
    kontrol("E2 mek_* = §4 listesi", set(mek) == {"mek_ilk_pas_istek_eslesme_orani",
                                                  "mek_geri_besleme_gizli_sizinti_sayisi", "mek_butce_asimi_sayisi",
                                                  "mek_h02_deger_kapsami", "mek_ek_cagri_sayisi"}, str(sorted(mek)))
    kontrol("E3 farkli sicaklikta eslesme ayri anahtar",
            set(C.mek_sayaclari(m, "test", ayni_sicaklik=False)) & {"mek_ilk_pas_istek_eslesme_orani"} == set() and
            "mek_ilk_pas_istek_eslesme_orani_farkli_T" in C.mek_sayaclari(m, "test", ayni_sicaklik=False))
    kontrol("E4 skorlar test_kilitli'de, hata_ozeti'nde gizli yok",
            all(kl[k] == v for k, v in m.items()) and kl["alt_grup"] == alt and "gizli_son" not in hz
            and kl["hata_gizli"] == {"gizli_son": {"pass": 80}} and mt["skor_kilitli_dosyada"] == 1)
    mv, kv, hv = C.cikti_ayir({"val_pass1": 0.8}, islem, {"gorunur_testi_var": 0.8, "gorunur_testi_var_n": 10},
                              hata, {}, gizli_kume=False)
    kontrol("E5 val kipi eski bicim", kv is None and hv is hata and
            mv == {"val_pass1": 0.8, **islem, "alt_grup": {"gorunur_testi_var": 0.8, "gorunur_testi_var_n": 10}})

    # ---------------- F: CLI (Istemci kurulmadan donen yollar; model / API yok)
    tmp = Path(tempfile.mkdtemp(prefix="khp_"))
    repl, res, orc = (str(V / "H01_repl_k1" / "dongu_kos.py"), str(V / "baseline_resample" / "resample_kos.py"),
                      str(V / "O01_oracle" / "oracle_kos.py"))
    f = {"kilitsiz": cli([repl, "--kume", "test", "--seed", "0", "--k-max", "5"], tmp / "f1"),
         "repl_k5_baseline_yok": cli([repl, "--kume", "test", "--test-kilidi-ac", "--seed", "0", "--k-max", "5",
                                      "--geri-besleme", "deger"], tmp / "f2"),
         "resample_k5_baseline_yok": cli([res, "--kume", "test", "--test-kilidi-ac", "--seed", "0", "--n-max", "6",
                                          "--sicaklik", "0.8"], tmp / "f3"),
         "oracle_test": cli([orc, "--kume", "test", "--test-kilidi-ac", "--seed", "0", "--k-max", "5",
                             "--geri-besleme", "deger"], tmp / "f4")}
    sonuc["F"] = f
    kontrol("F1 kilitsiz -> rc 4", f["kilitsiz"]["rc"] == 4, str(f["kilitsiz"]))
    for k in ("repl_k5_baseline_yok", "resample_k5_baseline_yok"):
        kontrol(f"F2 {k} -> rc 2 (K5-baseline)", f[k]["rc"] == 2 and "K5-baseline" in f[k]["son"][0], str(f[k]))
    kontrol("F3 oracle + test -> argparse hatasi", f["oracle_test"]["rc"] == 2 and "O01" in f["oracle_test"]["son"][0],
            str(f["oracle_test"]))
    kontrol("F4 hicbir CLI yolunda LLM istemcisi / test_kilitli / metrics yok",
            not any(x["cagrilar_var"] or x["kilitli_var"] or x["metrics_var"] for x in f.values()))
    kontrol("F5 T-2 val eslemesi degismedi", C.baseline_kaydi(0, "val")[0] == C.baseline_kaydi(0)[0] and
            C.baseline_kaydi(0)[0] is not None and C.baseline_kaydi(0, "test") == (None, {}),
            str(C.baseline_kaydi(0)[0]))

    # ---------------- G: statik (anlik pass yalniz val dalinda)
    src = Path(C.__file__).read_text(encoding="utf-8")
    agac = ast.parse(src)
    ihlal = []
    for n in ast.walk(agac):
        if isinstance(n, ast.JoinedStr) and "_pass1_anlik" in ast.unparse(n):
            ihlal.append(n.lineno)
    izinli = [n.lineno for n in ast.walk(agac) if isinstance(n, ast.If) and ast.unparse(n.test) == "not gizli_kume"]
    kontrol("G1 anlik pass anahtari yalniz `if not gizli_kume:` altinda",
            ihlal and all(any(0 < s - i <= 2 for i in izinli) for s in ihlal), f"anlik satir {ihlal}, kosul {izinli}")

    sonuc["ozet"] = {"kontrol": len(sonuc["kontroller"]), "gecti": sum(k["gecti"] for k in sonuc["kontroller"]),
                     "hatalar": hatalar}
    (V / "birim_he_port.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=2), encoding="utf-8")
    for k in sonuc["kontroller"]:
        print(("GECTI " if k["gecti"] else "KALDI ") + k["ad"] + (f"  [{k['ayrinti']}]" if k["ayrinti"] else ""))
    print(json.dumps(sonuc["ozet"], ensure_ascii=False))
    return 0 if not hatalar else 1


if __name__ == "__main__":
    sys.exit(main())

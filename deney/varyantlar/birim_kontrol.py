#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Birim kontrol (model cagrisi YOK): geri besleme mesajlari gizli testleri sizdirmiyor mu, H02 deger probu calisiyor mu.

VAL'in 257 problemi icin sentetik hatali adaylar uretilir (None donduren, NameError, SyntaxError, kanonik cozumun
sonucunu listeye saran "neredeyse dogru" aday; tek problemde sonsuz dongu/zaman asimi). Her biri icin gercek
akisla AYNI fonksiyonlar (G.gorunur_degerlendir -> dongu_cekirdek.geri_besleme, iz ve deger kipleri) cagrilir ve:
  (1) uretilen her mesajda gizli_testler[1:] (= test_list[1:]) dizgisi geciyor mu  -> 0 olmali
  (2) mesaj, gorev kaydindaki gizli-yalniz test literal ifadelerinin (ast.unparse) hicbirini icermiyor mu (ek, daha siki)
  (3) H02 kapsami (assertion-fail mesajlarinda deger satiri uretilebilen pay)
Tur 3: (4) H06 elestirmen istemi ve revizyon mesaji (ayni sablonlar) icin (1)+(2); (5) cekirdek AST denetimi: gizli
degerlendirme/oracle geri beslemesi yalniz `if oracle:` altinda veya dongu sonrasi skor dongusunde, H06 blogunda gizli erisim yok.
Ayrica --run-dizini verilirse bir kosumun geri_besleme.jsonl dosyasi ayni (1) kontroluyle yeniden denetlenir.
Cikti: varyantlar/birim_kontrol.json (veya --cikti)."""
import argparse
import ast
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

V = Path(__file__).resolve().parent
sys.path.insert(0, str(V))
import dongu_cekirdek as C  # noqa: E402

G, SB = C.G, C.SB


def adaylar(g):
    ep = g["entry_point"]
    yield "none", f"def {ep}(*a, **k):\n    return None\n"
    yield "nameerror", f"def {ep}(*a, **k):\n    return tanimsiz_ad_xyz\n"
    yield "syntax", f"def {ep}(:\n    return 1\n"
    yield "sarili", g["kanonik"].rstrip("\n") + f"\n\n_kk_orijinal = {ep}\n\ndef {ep}(*a, **k):\n    return [_kk_orijinal(*a, **k)]\n"


def gizli_literaller(g):
    gor = g["gorunur_testler"][0]
    out = []
    for t in g["gizli_testler"][1:]:
        try:
            out.append(ast.unparse(ast.parse(t)).strip())
        except SyntaxError:
            out.append(t.strip())
    return [s for s in out if s and s not in gor and s not in ast.unparse(ast.parse(gor))]


def tek(g):
    satirlar = []
    for ad, kod in adaylar(g):
        gr = G.gorunur_degerlendir(g, kod, 10.0)
        if gr["sinif"] == "pass":
            satirlar.append({"task_id": g["task_id"], "aday": ad, "gorunur": "pass"})
            continue
        for mod in ("iz", "deger"):
            mesaj, bilgi = C.geri_besleme(g, gr, kod, mod, 10.0)
            satirlar.append({"task_id": g["task_id"], "aday": ad, "mod": mod, "gorunur": gr["sinif"],
                             "sizinti": C.sizinti_say(g, mesaj),
                             "sizinti_ast": sum(1 for s in gizli_literaller(g) if s in mesaj),
                             "deger_denendi": bilgi["deger_denendi"], "deger_eklendi": bilgi["deger_eklendi"],
                             "prob": (bilgi.get("prob") or {}).get("durum"), "mesaj": mesaj})
    return satirlar


def run_denetle(run_dizini: Path):
    """geri_besleme.jsonl (dongu + H06 elestiri istemi / revizyon mesaji) ve varsa elestiri.jsonl (ham elestirmen
    ciktisi) icin sizinti (1) ve AST sizintisi (2)."""
    gm = {g["task_id"]: g for g in G.yukle("val")}
    n, siz, siz_ast, tur = 0, 0, 0, {}
    for s in (run_dizini / "geri_besleme.jsonl").read_text(encoding="utf-8").splitlines():
        if s.strip():
            r = json.loads(s)
            n += 1
            t = str(r.get("tur")) if r.get("tur") in ("elestiri", "revizyon") else "dongu"
            tur[t] = tur.get(t, 0) + 1
            siz += C.sizinti_say(gm[r["task_id"]], r["mesaj"])
            siz_ast += sum(1 for x in gizli_literaller(gm[r["task_id"]]) if x in r["mesaj"])
    out = {"run": run_dizini.name, "mesaj": n, "mesaj_tur": tur, "sizinti": siz, "sizinti_ast": siz_ast}
    ef = run_dizini / "elestiri.jsonl"
    if ef.exists():
        e = [json.loads(s) for s in ef.read_text(encoding="utf-8").splitlines() if s.strip()]
        out["elestiri_ham"] = len(e)
        out["elestiri_ham_sizinti"] = sum(C.sizinti_say(gm[r["task_id"]], r["ham"] or "") for r in e)
    return out


# ----------------------------------------------------------------------------- tur 3 (H06 / O01) statik + sentetik
def h06_sentetik(g):
    """H06 elestirmen istemi ve revizyon mesaji, gercek akistaki ayni sablon/girdiyle (kanonik kod + sentetik elestiri)
    uretilir; gizli test metni / AST literali gecmemeli."""
    istem = C.ES.ELESTIRMEN_SABLON.format(problem=G.mesajlar(g)[1]["content"], kod=g["kanonik"])
    rmsg = C.ES.GB_ELESTIRI.format(elestiri="f([]) should return 0\nf([1, 1]) should return 1",
                                   entry_point=g["entry_point"])
    out = []
    for ad, msj in (("elestiri_istem", istem), ("revizyon_mesaj", rmsg)):
        out.append({"task_id": g["task_id"], "tur": ad, "sizinti": C.sizinti_say(g, msj),
                    "sizinti_ast": sum(1 for s in gizli_literaller(g) if s in msj)})
    return out


def statik_denetim():
    """dongu_cekirdek.main/isle AST'si: (i) G.gizli_degerlendir ve oracle_geri_besleme cagrilari yalniz `if oracle:` altinda
    ya da dongu sonrasi skor dongusunde; (ii) H06 blogunda (`if elestir:`) hicbir 'gizli' adi/anahtari okunmuyor."""
    src = Path(C.__file__).read_text(encoding="utf-8")
    agac = ast.parse(src)
    isle = next(n for n in ast.walk(agac) if isinstance(n, ast.FunctionDef) and n.name == "isle")
    ebeveyn = {}
    for n in ast.walk(isle):
        for c in ast.iter_child_nodes(n):
            ebeveyn[c] = n

    def atalar(n):
        while n in ebeveyn:
            n = ebeveyn[n]
            yield n
    ihlal_oracle, ihlal_h06, n_gizli = [], [], 0
    for n in ast.walk(isle):
        if isinstance(n, ast.Call):
            ad = n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", None)
            if ad in ("gizli_degerlendir", "oracle_geri_besleme"):
                n_gizli += 1
                ok = any(isinstance(x, ast.If) and isinstance(x.test, ast.Name) and x.test.id == "oracle" for x in atalar(n))
                skor = any(isinstance(x, ast.For) and "gizli_onbellek" in ast.unparse(x) and x in isle.body for x in atalar(n))
                if not (ok or (skor and ad == "gizli_degerlendir")):
                    ihlal_oracle.append(f"satir {n.lineno}: {ad}")
    for n in isle.body:
        if isinstance(n, ast.If) and isinstance(n.test, ast.Name) and n.test.id == "elestir":
            for x in ast.walk(n):
                if (isinstance(x, ast.Constant) and isinstance(x.value, str) and "gizli" in x.value) or \
                        (isinstance(x, ast.Name) and "gizli" in x.id) or \
                        (isinstance(x, ast.Attribute) and "gizli" in x.attr):
                    ihlal_h06.append(f"satir {x.lineno}: {ast.unparse(x)[:60]}")
    return {"gizli_cagri_sayisi_isle": n_gizli, "oracle_disi_gizli_erisim": ihlal_oracle,
            "h06_blogunda_gizli_erisim": ihlal_h06}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cikti", default=str(V / "birim_kontrol.json"))
    p.add_argument("--run-dizini", nargs="*", default=[])
    p.add_argument("--isci", type=int, default=8)
    a = p.parse_args()
    if a.run_dizini:
        for d in a.run_dizini:
            print(json.dumps(run_denetle(Path(d)), ensure_ascii=False))
        return 0
    gs = G.yukle("val")
    with ThreadPoolExecutor(max_workers=a.isci) as ex:
        tum = [r for rs in ex.map(tek, gs) for r in rs]
    # zaman asimi ornegi (tek problem)
    g0 = gs[0]
    kod = f"def {g0['entry_point']}(*a, **k):\n    while True:\n        pass\n"
    gr = G.gorunur_degerlendir(g0, kod, 10.0)
    zm, _ = C.geri_besleme(g0, gr, kod, "iz", 10.0)
    msj = [r for r in tum if "mesaj" in r]
    ass = [r for r in msj if r["mod"] == "deger" and r["deger_denendi"]]
    ozet = {"problem": len(gs), "aday": len(gs) * 4, "mesaj": len(msj) + 1,
            "sizinti_gizli_testler_1_ve_sonrasi": sum(r["sizinti"] for r in msj) + C.sizinti_say(g0, zm),
            "sizinti_ast_normal": sum(r["sizinti_ast"] for r in msj),
            "gorunur_sinif": {k: sum(1 for r in msj if r["gorunur"] == k and r["mod"] == "iz")
                              for k in ("assertion_fail", "runtime_error", "syntax_error", "timeout")},
            "h02_assertion_mesaj": len(ass), "h02_deger_eklendi": sum(r["deger_eklendi"] for r in ass),
            "h02_kapsam": round(sum(r["deger_eklendi"] for r in ass) / len(ass), 4) if ass else None,
            "h02_prob_durum": {k: sum(1 for r in ass if r["prob"] == k) for k in sorted({str(r["prob"]) for r in ass})},
            "zaman_asimi_ornegi": {"sinif": gr["sinif"], "mesaj": zm},
            "GERI_BESLEME_HASH": C.GERI_BESLEME_HASH,
            "ornek_mesajlar": {
                "iz_assertion": next((r["mesaj"] for r in msj if r["mod"] == "iz" and r["aday"] == "sarili"), None),
                "deger_assertion": next((r["mesaj"] for r in msj if r["mod"] == "deger" and r["deger_eklendi"]
                                         and r["aday"] == "sarili"), None),
                "deger_isclose": next((r["mesaj"] for r in msj if r["mod"] == "deger" and r["deger_eklendi"]
                                       and r["task_id"] == "MBPP/82"), None),
                "iz_nameerror": next((r["mesaj"] for r in msj if r["aday"] == "nameerror"), None),
                "iz_syntax": next((r["mesaj"] for r in msj if r["aday"] == "syntax"), None)},
            "sizinti_olan": [r["task_id"] + "/" + r["aday"] + "/" + r["mod"] for r in msj if r["sizinti"] or r["sizinti_ast"]]}
    # tur 3: H06 elestirmen istemi + revizyon mesaji (257 x 2) ve cekirdek statik denetimi
    h6 = [r for g in gs for r in h06_sentetik(g)]
    st = statik_denetim()
    ozet["tur3_h06"] = {"mesaj": len(h6), "sizinti": sum(r["sizinti"] for r in h6),
                        "sizinti_ast": sum(r["sizinti_ast"] for r in h6),
                        "sizinti_olan": [r["task_id"] + "/" + r["tur"] for r in h6 if r["sizinti"] or r["sizinti_ast"]]}
    ozet["tur3_statik"] = st
    Path(a.cikti).write_text(json.dumps(ozet, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in ozet.items() if k != "ornek_mesajlar"}, ensure_ascii=False, indent=1))
    temiz = (ozet["sizinti_gizli_testler_1_ve_sonrasi"] == 0 and ozet["sizinti_ast_normal"] == 0
             and ozet["tur3_h06"]["sizinti"] == 0 and ozet["tur3_h06"]["sizinti_ast"] == 0
             and not st["oracle_disi_gizli_erisim"] and not st["h06_blogunda_gizli_erisim"])
    return 0 if temiz else 1


if __name__ == "__main__":
    sys.exit(main())

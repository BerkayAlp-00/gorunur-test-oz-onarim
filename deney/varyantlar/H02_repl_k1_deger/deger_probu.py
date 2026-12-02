# -*- coding: utf-8 -*-
"""H02 deger probu: gorunur assert'ten "uretilen vs beklenen" degerleri hesaplar (yalniz gorunur test + gorunur kurulum).

Girdi kisiti (H02 karti): prob YALNIZ gorev["gorunur_testler"][0] ve gorev["gorunur_kurulum"] gorur; gizli testlere
erisim yoktur (bu modul gizli_* alanlarini HIC okumaz).

Bicim:
  * `assert <Compare>` (tek karsilastirma): sol ve sag taraf ayri ayri degerlendirilir; `==` disi islecte
    `comparison: <op>` satiri eklenir.
  * Compare olmayan assert (ör. math.isclose(f(x), y, ...)): entry_point'e yapilan ilk cagrinin degeri `returned`
    (expected satiri yok).
  * Prob ayri sandbox surecinde (ortak.sandbox.calistir) kosar: onek = aday kod, kurulum = gorunur_kurulum, test = prob.
    Deger, stdout'a tek satir JSON (isaretli) olarak basilir ve sandbox'in stdout_kuyruk alanindan okunur
    (_kosucu istisna mesajini 300 karakterde kestigi icin iki repr[:300] + tip istisnaya sigmaz). Prob istisna verir,
    zaman asimina ugrar ya da cikti ayrilamazsa None doner -> H01 mesajina dusulur (kapsam paydasinda sayilir).
"""
from __future__ import annotations

import ast
import json

ISARET = "__KPROB_7f3a__"

_OP = {ast.Eq: "==", ast.NotEq: "!=", ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">=", ast.Is: "is",
       ast.IsNot: "is not", ast.In: "in", ast.NotIn: "not in"}

DEGER_SABLON = ("Values computed from the visible test:\n"
                "  call:     {cagri}\n"
                "  returned: {sol} (type: {sol_tip})")
EXPECTED_SATIR = "\n  expected: {sag} (type: {sag_tip})"
OP_SATIR = "\n  comparison: {op}"


def _ilk_cagri(dugum, ep):
    for x in ast.walk(dugum):
        if isinstance(x, ast.Call):
            f = x.func
            if (isinstance(f, ast.Name) and f.id == ep) or (isinstance(f, ast.Attribute) and f.attr == ep):
                return x
    return None


def plan(gorunur_test: str, ep: str):
    """Gorunur assert'in AST'sinden prob plani. Ayristirilamazsa / assert yoksa None."""
    try:
        agac = ast.parse(gorunur_test)
    except (SyntaxError, ValueError):
        return None
    a = next((n for n in agac.body if isinstance(n, ast.Assert)), None)
    if a is None:
        return None
    t = a.test
    seg = lambda n: ast.get_source_segment(gorunur_test, n) or ast.unparse(n)  # noqa: E731
    if isinstance(t, ast.Compare) and len(t.ops) == 1:
        c = _ilk_cagri(t, ep)
        return {"tur": "compare", "sol": seg(t.left), "sag": seg(t.comparators[0]),
                "op": _OP.get(type(t.ops[0]), type(t.ops[0]).__name__), "cagri": seg(c) if c is not None else seg(t.left)}
    c = _ilk_cagri(t, ep)
    if c is None:
        return None
    return {"tur": "cagri", "sol": seg(c), "sag": None, "op": None, "cagri": seg(c)}


def prob_kodu(p: dict) -> str:
    s = ["import json as __kp_json", "__kp_l = (\n" + p["sol"] + "\n)"]
    alanlar = '"l": repr(__kp_l)[:300], "lt": type(__kp_l).__name__'
    if p["sag"] is not None:
        s.append("__kp_r = (\n" + p["sag"] + "\n)")
        alanlar += ', "r": repr(__kp_r)[:300], "rt": type(__kp_r).__name__'
    s.append('print("\\n%s" + __kp_json.dumps({%s}, ensure_ascii=False), flush=True)' % (ISARET, alanlar))
    return "\n".join(s) + "\n"


def _ayikla(stdout_kuyruk: str):
    i = (stdout_kuyruk or "").rfind(ISARET)
    if i < 0:
        return None
    satir = stdout_kuyruk[i + len(ISARET):].splitlines()[0] if stdout_kuyruk[i + len(ISARET):] else ""
    try:
        d = json.loads(satir)
    except json.JSONDecodeError:
        return None
    return d if isinstance(d, dict) and "l" in d else None


def deger_satirlari(gorev, onek: str, SB, zaman_asimi: float):
    """Dondur: (metin | None, bilgi). metin None ise H01 mesajina dusulur."""
    gt = gorev["gorunur_testler"][0] if gorev["gorunur_testler"] else ""
    p = plan(gt, gorev["entry_point"])
    if p is None:
        return None, {"durum": "plan_yok"}
    r = SB.calistir(onek, [prob_kodu(p)], gorev["gorunur_kurulum"], zaman_asimi=zaman_asimi)
    if r["sinif"] != "pass":
        return None, {"durum": "prob_" + str(r["sinif"]), "hata_turu": r.get("hata_turu")}
    d = _ayikla(r.get("stdout_kuyruk") or "")
    if d is None or (p["sag"] is not None and "r" not in d):
        return None, {"durum": "cikti_ayrilamadi"}
    metin = DEGER_SABLON.format(cagri=p["cagri"], sol=d["l"], sol_tip=d["lt"])
    if p["sag"] is not None:
        metin += EXPECTED_SATIR.format(sag=d["r"], sag_tip=d["rt"])
        if p["op"] != "==":
            metin += OP_SATIR.format(op=p["op"])
    return metin, {"durum": "ok", "tur": p["tur"]}


def gorunur_literaller(gorunur_test: str, ep: str):
    """val_onarim_sabit_kod_orani icin: gorunur testteki beklenen deger ve entry_point cagri argumanlarinin kaynak
    metinleri (ast.unparse ile normal bicim). Onemsiz kisa literaller (<4 karakter, True/False/None) atilir."""
    try:
        agac = ast.parse(gorunur_test)
    except (SyntaxError, ValueError):
        return []
    out = []

    def literal_mi(n):
        try:
            ast.literal_eval(n)
            return True
        except (ValueError, TypeError, SyntaxError, MemoryError, RecursionError):
            return False

    def gez(n):  # en dis (maksimal) literal dugumleri: girdiler ve beklenen deger (rel_tol gibi keyword'ler haric)
        if isinstance(n, ast.keyword):
            return
        if not isinstance(n, (ast.Name, ast.Load)) and literal_mi(n):
            out.append(ast.unparse(n))
            return
        for c in ast.iter_child_nodes(n):
            gez(c)
    for a in (n for n in agac.body if isinstance(n, ast.Assert)):
        gez(a.test)
    return [s for s in dict.fromkeys(out) if len(s) >= 4 and s not in ("True", "False", "None")]

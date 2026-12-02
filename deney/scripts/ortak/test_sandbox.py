#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Sandbox + kod cikarici + pass@k + resmi harness esdegerligi BIRIM TESTI (model cagrisi YOK, API anahtari gerekmez).

  python -I -X utf8 scripts/ortak/test_sandbox.py                 # A-E (MBPP val canonical dahil, ~1-2 dk)
  python -I -X utf8 scripts/ortak/test_sandbox.py --he-kanonik    # + F: HumanEval canonical (YALNIZ canonical,
                                                                  #   model yok; harness'in K5 yolunu dogrular)
Bolumler:
  A  sandbox siniflandirmasi: bilincli bozuk kodlar -> dogru sinif (pass/syntax/runtime(tur)/assertion/timeout)
  B  kod cikarici + program olusturma (sentetik yanitlar; HumanEval govde/tam fonksiyon modlari)
  C  pass@k tarafsiz kestirici == tam C(n-c,k)/C(n,k)
  D  resmi human-eval@6d43fb9 esdegerligi: check_program ifadesi (AST'den guvenli degerlendirme), reliability_guard
     atama kumesi, exec_globals = {}, estimator bicimi  (rakip/human-eval indirilmis olmali)
  E  MBPP-sanitized VAL 257 canonical: kademeli gizli / gorunur / tek-program (resmi bicim) / cikarici yolu = %100;
     bozuk varyant (entry_point -> None donduren lambda): kademeli karar == tek-program karari (%100 uyum)
  F  (--he-kanonik) HumanEval 164 canonical: kademeli == resmi tek-program == pass; gorunur testler pass
Cikti: WS/sonuclar/sandbox-dogrulama.json ; cikis 0 = hepsi gecti, 1 = en az bir HATA.
"""
from __future__ import annotations

import argparse
import ast
import json
import platform
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

BURASI = Path(__file__).resolve().parent
if str(BURASI.parent) not in sys.path:
    sys.path.insert(0, str(BURASI.parent))

from ortak import _kosucu as KS  # noqa: E402  (yalniz sabitler okunur; main() calistirilmaz)
from ortak import gorevler as G  # noqa: E402
from ortak import metrik as M  # noqa: E402
from ortak import sandbox as SB  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
except Exception:
    pass

WS = BURASI.parents[1]
HE_DIZIN = WS / "rakip" / "human-eval" / "human_eval"
KAYIT = []


def kontrol(bolum, ad, kosul, ayrinti=""):
    KAYIT.append({"bolum": bolum, "ad": ad, "ok": bool(kosul), "ayrinti": str(ayrinti)[:600]})
    print(f"[{'OK  ' if kosul else 'HATA'}] {bolum} | {ad}" + ("" if kosul or not ayrinti else f" -- {str(ayrinti)[:300]}"),
          flush=True)


# ----------------------------------------------------------------------------- A
def bolum_a():
    D = [  # ad, onek, testler, kurulum, sinif, tur, zaman_asimi, ek kontrol
        ("dogru", "def f(x):\n    return x + 1\n", ["assert f(1) == 2", "assert f(-1) == 0"], "", "pass", None, 10,
         lambda r: r["gecen"] == 2),
        ("sozdizimi", "def f(x)\n    return x\n", ["assert f(1) == 1"], "", "syntax_error", "SyntaxError", 10,
         lambda r: r["asama"] == "derleme"),
        ("girinti", "def f(x):\nreturn x\n", ["assert f(1) == 1"], "", "syntax_error", "IndentationError", 10, None),
        ("null_bayt", "def f():\n    return 1\x00\n", [], "", "syntax_error", None, 10, None),
        ("ad_hatasi_testte", "def g(x):\n    return x\n", ["assert f(1) == 1"], "", "runtime_error", "NameError", 10,
         lambda r: r["asama"] == "test" and r["test_idx"] == 0),
        ("iz_kaynak_satiri", "def f(x):\n    return undefined_name + x\n", ["assert f(1) == 1"], "", "runtime_error",
         "NameError", 10, lambda r: "return undefined_name + x" in r["iz"] and "<cozum>" in r["iz"]),
        ("tanimda_sifira_bolme", "Y = 1 / 0\ndef f(x):\n    return x\n", ["assert f(1) == 1"], "", "runtime_error",
         "ZeroDivisionError", 10, lambda r: r["asama"] == "tanim"),
        ("yanlis_sonuc", "def f(x):\n    return x\n", ["assert f(1) == 2"], "", "assertion_fail", "AssertionError", 10,
         lambda r: r["test_idx"] == 0),
        ("tur_hatasi", "def f(x):\n    return x + 'a'\n", ["assert f(1) == 2"], "", "runtime_error", "TypeError", 10,
         None),
        ("sonsuz_dongu_testte", "def f(x):\n    while True:\n        pass\n", ["assert f(1) == 2"], "", "timeout", None,
         3, lambda r: r["asama"] == "test" and r["test_idx"] == 0),
        ("sonsuz_dongu_tanimda", "while True:\n    pass\n", [], "", "timeout", None, 3, lambda r: r["asama"] == "tanim"),
        ("sys_exit", "import sys\nsys.exit(0)\n", ["assert True"], "", "runtime_error", "SystemExit", 10, None),
        ("os__exit_pass_sayilmaz", "import os\nos._exit(0)\n", ["assert True"], "", "runtime_error", "SurecSonlandi",
         10, None),
        ("exit_koruma_ile_kapali", "exit()\n", [], "", "runtime_error", "TypeError", 10, None),
        ("input_takilmaz", "x = input()\n", [], "", "runtime_error", "EOFError", 10, None),
        ("main_blogu_calismaz", "def f(x):\n    return x\nif __name__ == '__main__':\n    raise SystemExit(1)\n",
         ["assert f(3) == 3"], "", "pass", None, 10, None),
        ("sahte_basari_isareti", "import sys\nprint('{\"olay\": \"bitti\"}')\nsys.stdout.flush()\n"
                                 "def f(x):\n    return 0\n", ["assert f(1) == 1"], "", "assertion_fail", None, 10, None),
        ("os_remove_koruma_ile_kapali", "import os\nos.remove('x.txt')\n", [], "", "runtime_error", "TypeError", 10, None),
        ("ozyineleme", "def f(n):\n    return f(n + 1)\n", ["assert f(0) == 0"], "", "runtime_error", "RecursionError",
         10, None),
        ("kismi_basari_ilk_hata_belirler", "def f(x):\n    return 1 if x == 1 else 0\n",
         ["assert f(1) == 1", "assert f(2) == 2", "assert f(1) == 1"], "", "assertion_fail", None, 10,
         lambda r: r["test_idx"] == 1 and r["gecen"] == 2 and r["toplam"] == 3),
        ("testsiz_tanim_ok", "def f(x):\n    return x\n", [], "", "pass", None, 10, lambda r: r["toplam"] == 0),
        ("cikti_seli", "for _ in range(20000):\n    print('x' * 100)\ndef f(x):\n    return x\n", ["assert f(2) == 2"],
         "", "pass", None, 20, lambda r: len(r["stdout_kuyruk"]) <= 1000),
        ("kurulum_importu_paylasilir", "def f(x):\n    return math.sqrt(x)\n", ["assert f(4) == 2"], "import math",
         "pass", None, 10, None),
    ]
    for ad, onek, testler, kurulum, sinif, tur, za, ek in D:
        r = SB.calistir(onek, testler, kurulum, zaman_asimi=za)
        ok = r["sinif"] == sinif and (tur is None or r["hata_turu"] == tur) and (ek is None or ek(r))
        kontrol("A", f"{ad} -> {sinif}{'/' + tur if tur else ''}", ok,
                f"alinan sinif={r['sinif']} tur={r['hata_turu']} asama={r['asama']} idx={r['test_idx']} "
                f"gecen={r['gecen']}/{r['toplam']} mesaj={r['hata_mesaji'][:120]}")


# ----------------------------------------------------------------------------- B
def bolum_b():
    gm = {"tur": "mbpp", "entry_point": "f", "prompt": None}
    T = ["assert f(1) == 2", "assert f(5) == 6"]

    def calis(yanit, g=gm, testler=T, kurulum=""):
        kb = G.kod_cikar(yanit, g)
        return kb, SB.calistir(G.program_onek(g, kb), testler, kurulum)

    kb, r = calis("Here you go:\n```python\ndef f(x):\n    return x + 1\n```\nThis adds one.")
    kontrol("B", "duz yazi + python blogu", kb["tanimli"] and kb["n_blok"] == 1 and r["sinif"] == "pass", (kb, r["sinif"]))
    kb, r = calis("```python\nprint(f(2))\n```\nand\n```python\ndef f(x):\n    return x + 1\n```")
    kontrol("B", "iki blok: entry_point tanimlayan secilir", kb["tanimli"] and r["sinif"] == "pass", (kb, r["sinif"]))
    kb, r = calis("Sure! Here is the code:\ndef f(x):\n    return x + 1\n")
    kontrol("B", "citsiz yanit: duz yazi atilir", kb["mod"] == "ham" and kb["tanimli"] and r["sinif"] == "pass", (kb, r["sinif"]))
    kb, r = calis("```python\ndef f(x):\n    return x + 1\n")
    kontrol("B", "kapanmamis blok (kesik yanit)", kb["tanimli"] and r["sinif"] == "pass", (kb, r["sinif"]))
    kb, r = calis("```python\ndef f(x):\n    return x + 1\n\nassert f(1) == 3\nprint(f(5))\nresult = f(2)\n```")
    kontrol("B", "ust duzey assert/print/cagri atilir", kb["atilan_ust_duzey"] == 3 and r["sinif"] == "pass", (kb, r["sinif"]))
    kb, r = calis("```python\nimport math\ndef f(x):\n    return x + 1\nif __name__ == '__main__':\n    print(f(1))\n```")
    kontrol("B", "__main__ blogu atilir, import korunur", kb["atilan_ust_duzey"] == 1 and "import math" in kb["kod"]
            and r["sinif"] == "pass", (kb, r["sinif"]))
    kb, r = calis("```python\nimport sys\nsys.setrecursionlimit(5000)\nMEMO = {}\ndef f(x):\n    return x + 1\n```")
    kontrol("B", "kurulum deyimleri korunur", kb["atilan_ust_duzey"] == 0 and "setrecursionlimit" in kb["kod"]
            and "MEMO" in kb["kod"] and r["sinif"] == "pass", (kb, r["sinif"]))
    kb, r = calis("```Python\ndef f(x):\n    return x + 1\n```")
    kontrol("B", "buyuk harf dil etiketi", kb["tanimli"] and r["sinif"] == "pass", (kb, r["sinif"]))
    kb, r = calis("")
    kontrol("B", "bos yanit -> NameError (pass degil)", kb["mod"] == "bos" and r["sinif"] == "runtime_error"
            and r["hata_turu"] == "NameError", (kb, r["sinif"], r["hata_turu"]))
    kb, r = calis("```python\ndef f(x)\n    return x\n```")
    kontrol("B", "bozuk blok -> syntax_error", (not kb["ayristirildi"]) and r["sinif"] == "syntax_error", (kb, r["sinif"]))
    # HumanEval bicimi (sentetik; test kumesi degil)
    p1 = 'def add(a: int, b: int) -> int:\n    """Return a + b.\n    >>> add(1, 2)\n    3\n    """\n'
    gh = {"tur": "humaneval", "entry_point": "add", "prompt": p1}
    chk = "def check(candidate):\n    assert candidate(2, 3) == 5\n    assert candidate(-1, 1) == 0\n"
    kb, r = calis("```python\n    return a + b\n```", g=gh, testler=["check(add)"], kurulum=chk)
    kontrol("B", "HE govde tamamlama -> prompt + kod (resmi bicim)", (not kb["tanimli"]) and r["sinif"] == "pass",
            (kb, r["sinif"], r["hata_mesaji"]))
    kb, r = calis("```python\ndef add(a: int, b: int) -> int:\n    return a + b\n```", g=gh, testler=["check(add)"], kurulum=chk)
    kontrol("B", "HE tam fonksiyon -> prompt + \\n + kod", kb["tanimli"] and r["sinif"] == "pass", (kb, r["sinif"]))
    p2 = 'def _h(x):\n    return x * 2\n\n\ndef dbl(x):\n    """Double using _h."""\n'
    gh2 = {"tur": "humaneval", "entry_point": "dbl", "prompt": p2}
    kb, r = calis("```python\ndef dbl(x):\n    return _h(x)\n```", g=gh2, testler=["check(dbl)"],
                  kurulum="def check(candidate):\n    assert candidate(3) == 6\n")
    kontrol("B", "HE prompt'taki yardimci fonksiyon kullanilabilir", r["sinif"] == "pass", (kb, r["sinif"], r["hata_mesaji"]))
    kontrol("B", "resmi_program birlestirme bicimi",
            G.resmi_program({"prompt": "P", "test": "T", "entry_point": "E"}, "C") == "PC\nT\ncheck(E)")
    # sablon / mesaj
    gt = {"tur": "mbpp", "entry_point": "f", "metin": "Write a function f.", "gorunur_testler": ["assert f(1) == 2"],
          "prompt": None}
    ms = G.mesajlar(gt)
    kontrol("B", "MBPP mesaji gorunur testi icerir, gizliyi icermez",
            "assert f(1) == 2" in ms[1]["content"] and ms[0]["content"] == G.SISTEM and len(ms) == 2)
    try:
        G.yukle("test")
        kontrol("B", "test kumesi kilidi", False, "kilit acilmadan yuklendi!")
    except G.TestKilidi:
        kontrol("B", "test kumesi kilidi (bayraksiz yukleme reddedilir)", True)


# ----------------------------------------------------------------------------- C
def bolum_c():
    en_kotu = 0.0
    for n in range(1, 21):
        for c in range(0, n + 1):
            for k in range(1, n + 1):
                en_kotu = max(en_kotu, abs(M.pass_at_k(n, c, k) - M.pass_at_k_kesin(n, c, k)))
    kontrol("C", "pass@k kararli bicim == tam bicim (n<=20)", en_kotu < 1e-12, f"maks fark {en_kotu}")
    kontrol("C", "pass@1 = c/n", abs(M.pass_at_k(5, 2, 1) - 0.4) < 1e-12 and M.pass_at_k(1, 1, 1) == 1.0
            and M.pass_at_k(1, 0, 1) == 0.0)
    kontrol("C", "ortalama_pass_at_k n<k disarida", M.ortalama_pass_at_k([(1, 1), (5, 0)], 5) == 0.0)


# ----------------------------------------------------------------------------- D
def _guvenli(node, ortam):
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return _guvenli(node.left, ortam) + _guvenli(node.right, ortam)
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.Name) and node.id in ortam:
        return ortam[node.id]
    if (isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name) and node.value.id in ortam
            and isinstance(node.slice, ast.Constant) and isinstance(node.slice.value, str)):
        return ortam[node.value.id][node.slice.value]
    if isinstance(node, ast.JoinedStr):
        return "".join(_guvenli(v, ortam) for v in node.values)
    if isinstance(node, ast.FormattedValue) and node.conversion == -1 and node.format_spec is None:
        return str(_guvenli(node.value, ortam))
    raise ValueError(f"izin verilmeyen AST dugumu: {type(node).__name__}")


def bolum_d():
    ex, ev = HE_DIZIN / "execution.py", HE_DIZIN / "evaluation.py"
    if not ex.exists():
        kontrol("D", "rakip/human-eval indirilmis", False, "once: scripts/harness_indir.py")
        return
    agac = ast.parse(ex.read_text(encoding="utf-8"))  # yalniz AST; dosya calistirilmaz/import edilmez
    fonk = {n.name: n for n in ast.walk(agac) if isinstance(n, ast.FunctionDef)}
    cp = None
    for n in ast.walk(fonk.get("unsafe_execute", agac)):
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "check_program" for t in n.targets):
            cp = n.value
    if cp is None:
        kontrol("D", "check_program ifadesi bulundu", False)
    else:
        prob = {"prompt": "<<P>>", "test": "<<T>>", "entry_point": "ep_x", "task_id": "x"}
        try:
            resmi = _guvenli(cp, {"problem": prob, "completion": "<<C>>"})
            kontrol("D", "check_program == gorevler.resmi_program", resmi == G.resmi_program(prob, "<<C>>"), repr(resmi))
        except (ValueError, KeyError) as e:
            kontrol("D", "check_program ifadesi guvenli degerlendirildi", False, f"{e} | {ast.dump(cp)[:300]}")
    eg = [n for n in ast.walk(fonk.get("unsafe_execute", agac)) if isinstance(n, ast.Assign)
          and any(isinstance(t, ast.Name) and t.id == "exec_globals" for t in n.targets)]
    kontrol("D", "resmi exec_globals = {} (bizde g = {})",
            bool(eg) and isinstance(eg[0].value, ast.Dict) and not eg[0].value.keys)
    rg = fonk.get("reliability_guard")
    resmi_set = set()
    if rg is not None:
        for n in ast.walk(rg):
            if not (isinstance(n, ast.Assign) and len(n.targets) == 1):
                continue
            t, v = n.targets[0], n.value
            if isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) and isinstance(v, ast.Constant) and v.value is None:
                resmi_set.add(f"{t.value.id}.{t.attr}")
            elif isinstance(t, ast.Subscript) and isinstance(t.slice, ast.Constant):
                if isinstance(t.value, ast.Attribute) and t.value.attr == "modules":
                    resmi_set.add(f"sys.modules[{t.slice.value}]")
                elif isinstance(t.value, ast.Name) and t.value.id == "__builtins__":
                    resmi_set.add(f"builtins.{t.slice.value}")
    bizim = ({f"os.{a}" for a in KS._OS_KAPATILAN} | {f"sys.modules[{m}]" for m in KS._SYS_KAPATILAN} |
             {"builtins.exit", "builtins.quit", "builtins.help", "shutil.rmtree", "shutil.move", "shutil.chown",
              "subprocess.Popen"})
    kontrol("D", "reliability_guard atama kumesi == koruma_uygula", bool(resmi_set) and resmi_set == bizim,
            f"yalniz resmi: {sorted(resmi_set - bizim)} yalniz bizim: {sorted(bizim - resmi_set)}")
    if ev.exists():
        s = ev.read_text(encoding="utf-8")
        kontrol("D", "resmi estimator bicimi (np.prod(1.0 - k / np.arange(n - c + 1, n + 1)))",
                "np.prod(1.0 - k / np.arange(n - c + 1, n + 1))" in s)


# ----------------------------------------------------------------------------- E
def _mbpp_kanonik(g):
    kod, ep = g["kanonik"], g["entry_point"]
    imp = g["gizli_kurulum"]
    a = SB.calistir(kod, g["gizli_testler"], imp)
    b = SB.calistir(kod, g["gorunur_testler"], g["gorunur_kurulum"])
    tek = kod + "\n" + ("\n".join([imp] if imp else []) + "\n" if imp else "") + "\n".join(g["gizli_testler"]) + "\n"
    c = SB.tek_program(tek)
    kb = G.kod_cikar("```python\n" + kod + "\n```", g)
    d = SB.calistir(G.program_onek(g, kb), g["gizli_testler"], imp)
    bozuk = kod + f"\n\n{ep} = lambda *a, **k: None\n"
    e1 = SB.calistir(bozuk, g["gizli_testler"], imp)
    e2 = SB.tek_program(bozuk + "\n" + (imp + "\n" if imp else "") + "\n".join(g["gizli_testler"]) + "\n")
    return {"task_id": g["task_id"], "kademeli": a["sinif"], "gorunur": b["sinif"], "tek": c["sinif"], "cikarici": d["sinif"],
            "cikarici_atilan": kb["atilan_ust_duzey"], "bozuk_kademeli": e1["sinif"], "bozuk_tek": e2["sinif"],
            "mesaj": (a["hata_mesaji"] or c["hata_mesaji"] or d["hata_mesaji"])[:200]}


def bolum_e(limit, isci):
    gorevler = G.yukle("val", limit=limit)
    t0 = time.time()
    with ThreadPoolExecutor(isci) as ex:
        R = list(ex.map(_mbpp_kanonik, gorevler))
    n = len(R)

    def say(f):
        return [r["task_id"] for r in R if not f(r)]

    for ad, f in [("canonical x gizli (kademeli) = pass", lambda r: r["kademeli"] == "pass"),
                  ("canonical x gorunur = pass", lambda r: r["gorunur"] == "pass"),
                  ("canonical x tek-program (resmi bicim) = pass", lambda r: r["tek"] == "pass"),
                  ("canonical -> cikarici -> program -> gizli = pass", lambda r: r["cikarici"] == "pass"),
                  ("bozuk varyant: kademeli karar == tek-program karari",
                   lambda r: (r["bozuk_kademeli"] == "pass") == (r["bozuk_tek"] == "pass"))]:
        k = say(f)
        kontrol("E", f"MBPP val {ad}: {n - len(k)}/{n}", not k, f"basarisiz: {k[:15]} " +
                "; ".join(f"{r['task_id']}:{r['mesaj']}" for r in R if r["task_id"] in k[:3]))
    atilan = [r["task_id"] for r in R if r["cikarici_atilan"] > 0]
    print(f"     bilgi: cikaricinin deyim attigi canonical sayisi {len(atilan)} {atilan[:10]}; "
          f"bozuk varyantta pass kalan {sum(r['bozuk_tek'] == 'pass' for r in R)}; sure {time.time() - t0:.0f}s", flush=True)
    return {"n": n, "sure_sn": round(time.time() - t0, 1), "cikarici_atilan": atilan}


# ----------------------------------------------------------------------------- F
def _he_kanonik(g):
    prob = {"prompt": g["prompt"], "test": g["gizli_kurulum"], "entry_point": g["entry_point"]}
    onek = G.program_onek(g, {"kod": g["kanonik"], "tanimli": False})
    a = SB.calistir(onek, g["gizli_testler"], g["gizli_kurulum"])
    b = SB.tek_program(G.resmi_program(prob, g["kanonik"]))
    c = SB.calistir(onek, g["gorunur_testler"], "") if g["gorunur_testler"] else {"sinif": "pass"}
    kb = G.kod_cikar("```python\n" + g["prompt"] + g["kanonik"] + "\n```", g)
    d = SB.calistir(G.program_onek(g, kb), g["gizli_testler"], g["gizli_kurulum"])
    return {"task_id": g["task_id"], "kademeli": a["sinif"], "resmi": b["sinif"], "gorunur": c["sinif"],
            "cikarici": d["sinif"], "mesaj": (a["hata_mesaji"] or b["hata_mesaji"] or d["hata_mesaji"])[:200]}


def bolum_f(isci):
    print("     NOT: HumanEval TEST kumesi yalniz canonical cozumlerle (model YOK) harness dogrulamasi icin acildi.",
          flush=True)
    gorevler = G.yukle("test", test_kilidi_ac=True)
    with ThreadPoolExecutor(isci) as ex:
        R = list(ex.map(_he_kanonik, gorevler))
    n = len(R)
    for ad, key in [("kademeli", "kademeli"), ("resmi tek-program", "resmi"), ("gorunur", "gorunur"),
                    ("cikarici (tam fonksiyon yolu)", "cikarici")]:
        k = [r["task_id"] for r in R if r[key] != "pass"]
        kontrol("F", f"HumanEval canonical {ad} = pass: {n - len(k)}/{n}", not k,
                f"{k[:15]} " + "; ".join(f"{r['task_id']}:{r['mesaj']}" for r in R if r["task_id"] in k[:3]))
    return {"n": n}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--he-kanonik", action="store_true")
    p.add_argument("--limit", type=int, default=None, help="E bolumunde ilk N MBPP gorevi (hizli deneme)")
    p.add_argument("--isci", type=int, default=8)
    a = p.parse_args()
    t0 = time.time()
    print(f"sandbox birim testi | python {sys.version.split()[0]} ({sys.executable}) | sablon_hash={G.SABLON_HASH} "
          f"| {G.SABLON_SURUM} / {G.CIKARICI_SURUM}", flush=True)
    bolum_a()
    bolum_b()
    bolum_c()
    bolum_d()
    e = bolum_e(a.limit, a.isci)
    f = bolum_f(a.isci) if a.he_kanonik else None
    hata = [k for k in KAYIT if not k["ok"]]
    out = WS / "sonuclar" / "sandbox-dogrulama.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"zaman": datetime.now().isoformat(timespec="seconds"), "python": sys.version.split()[0],
                               "platform": platform.platform(), "sablon_hash": G.SABLON_HASH,
                               "sablon_surum": G.SABLON_SURUM, "cikarici_surum": G.CIKARICI_SURUM,
                               "zaman_asimi_sn": SB.VARSAYILAN_ZAMAN_ASIMI, "toplam": len(KAYIT), "hata": len(hata),
                               "E": e, "F": f, "kontroller": KAYIT, "sure_sn": round(time.time() - t0, 1)},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nSONUC: {len(KAYIT) - len(hata)}/{len(KAYIT)} kontrol gecti; {time.time() - t0:.0f}s -> {out}", flush=True)
    if hata:
        print("BASARISIZ: " + "; ".join(f"{k['bolum']}:{k['ad']}" for k in hata), flush=True)
    return 1 if hata else 0


if __name__ == "__main__":
    sys.exit(main())

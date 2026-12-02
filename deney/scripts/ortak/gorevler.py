# -*- coding: utf-8 -*-
"""Gorev yukleme, SABIT prompt sablonu, yanittan kod cikarma ve degerlendirme — rakip ve varyantlar icin TEK kaynak.

Kumeler (data/splits/kumeler.json, kullanici karari 2026-10-16):
  'val'        -> VAL = MBPP-sanitized resmi `test` split (257)  — K3/K4 tum metrikler
  'test'       -> TEST_KILITLI = HumanEval (164) — YALNIZ K5; yukle(..., test_kilidi_ac=True) olmadan HATA
  'gelistirme' -> MBPP-sanitized `validation` (43) — yalniz gelistirme/duman (val'e dokunmadan)

Gorunur / gizli ayrimi (sef kisiti 1):
  MBPP : gorunur = test_list[0] (prompt'a ACIKCA eklenir; fonksiyon adini/imzasini da verir),
         gizli = test_imports + tum test_list (gorunur bunun alt kumesi).
  HE   : gorunur = docstring orneklerinden cikarilip canonical ile dogrulanmis assert'ler (veri_hazirla.py);
         gizli = `test` (check tanimi) + check(entry_point). Prompt = resmi prompt (imza + docstring), degistirilmez.
  Geri besleme (K4) YALNIZ gorunur_degerlendir() ciktisindan uretilir. gizli_* alanlari modele ASLA gitmez;
  gizli_degerlendir() yalniz skor icindir (oracle kolu ayrica etiketlenir).

Kod cikarma kurali (CIKARICI_SURUM; rakip ve varyantlar AYNI):
  1. ``` ile cevrili bloklar (dil etiketi bos/python/py/python3/py3; etiketsiz/baska dilde blok yalniz python
     blogu yoksa aday). Kapanmamis son blok (max_tokens kesmesi) sonuna kadar alinir.
  2. Blok yoksa yanitin tamami; ilk `def/class/import/from/@` satirindan oncesi duz yazi sayilip atilir.
  3. Adaylardan: entry_point'i ust duzeyde tanimlayan ve ayristirilabilen ILK blok; yoksa entry_point'i metinde
     tanimlayan ilk blok; yoksa en uzun blok.
  4. Ayristirilabiliyorsa ust duzey "cozumu calistiran" deyimler atilir (EvalPlus sanitize benzeri): assert,
     `if __name__ == "__main__"`, ve yerel tanimli bir fonksiyonu / print / input cagiran her ust duzey deyim.
     import, def, class, cagri icermeyen atamalar ve diger kurulum deyimleri (ör. sys.setrecursionlimit) KORUNUR.
     Atma sonucu bos kalirsa ham kod korunur. Eksik import EKLENMEZ (cezasiz/oduncsuz: model ne yazdiysa).
  5. HumanEval: kod entry_point'i ust duzeyde tanimliyorsa program = prompt + "\\n" + kod (prompt'taki import ve
     yardimci fonksiyonlar mevcut; aday tanim onu ezer). Tanimlamiyorsa (govde tamamlama) resmi bicim
     prompt + kod denenir. MBPP: program = kod.
"""
from __future__ import annotations

import ast
import hashlib
import json
import re
from pathlib import Path

from . import sandbox as SB

WS = Path(__file__).resolve().parents[2]
KUMELER = WS / "data" / "splits" / "kumeler.json"
BEKLENEN_SAYI = {"val": 257, "test": 164, "gelistirme": 43}

SABLON_SURUM = "k3-sablon-v1"
CIKARICI_SURUM = "k3-cikarici-v1"

SISTEM = ("You are an expert Python programmer. Write a correct, self-contained Python 3 solution. "
          "Reply with a single ```python code block containing the complete solution: the required imports, "
          "any helper functions, and the requested function with exactly the given name and signature. "
          "Do not include test cases, example usage, input() calls or explanations.")
HE_SABLON = ("Complete the following Python function. Return the complete function definition, including its "
             "signature, in a single ```python code block.\n\n```python\n{prompt}\n```")
MBPP_SABLON = ("Here is your task: {metin}\nYour code should pass this test:\n\n```python\n{gorunur_test}\n```\n\n"
               "Return the complete function in a single ```python code block.")

SABLON_HASH = hashlib.sha256(json.dumps(
    {"sablon_surum": SABLON_SURUM, "cikarici_surum": CIKARICI_SURUM, "sistem": SISTEM, "he": HE_SABLON,
     "mbpp": MBPP_SABLON}, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]


class TestKilidi(RuntimeError):
    pass


def ornek_seed(seed: int, j: int) -> int:
    """j. ornegin API random_seed'i. j=0 -> seed (varyantlarin ilk ornegi baseline ile ESLESIR);
    j>0 -> seed + 100000*j (seed 0..4 ile cakisma yok)."""
    return int(seed) + 100000 * int(j)


def _jsonl(yol):
    with open(yol, encoding="utf-8") as f:
        return [json.loads(s) for s in f if s.strip()]


def yukle(kume: str = "val", test_kilidi_ac: bool = False, limit=None):
    if kume == "test" and not test_kilidi_ac:
        raise TestKilidi("HumanEval TEST kumesi KILITLI (yalniz K5): --kume test VE --test-kilidi-ac gerekir")
    K = json.loads(KUMELER.read_text(encoding="utf-8"))
    if kume == "val":
        ks, tur = K["VAL"], "mbpp"
    elif kume == "test":
        ks, tur = K["TEST_KILITLI"], "humaneval"
    elif kume == "gelistirme":
        ks, tur = K["FEWSHOT_GELISTIRME"]["validation"], "mbpp"
    else:
        raise ValueError(f"bilinmeyen kume: {kume!r} (val | test | gelistirme)")
    dosya = WS / ks["dosya"]
    satirlar = {r["task_id"]: r for r in _jsonl(dosya)}
    ids = list(ks["task_ids"])
    if len(ids) != BEKLENEN_SAYI[kume] or any(t not in satirlar for t in ids):
        raise RuntimeError(f"{kume}: beklenen {BEKLENEN_SAYI[kume]} gorev, kumeler.json {len(ids)} / dosya {len(satirlar)}")
    gorevler = [_gorev(satirlar[t], tur, kume) for t in ids]
    if limit:
        gorevler = gorevler[: int(limit)]
    return gorevler


def _gorev(r, tur, kume):
    if tur == "mbpp":
        imp = "\n".join(r.get("test_imports") or [])
        return {"task_id": r["task_id"], "kume": kume, "tur": "mbpp", "metin": r["prompt"], "prompt": None,
                "entry_point": r["entry_point"], "gorunur_testler": list(r.get("visible_tests") or []),
                "gorunur_kurulum": imp, "gizli_kurulum": imp, "gizli_testler": list(r["test_list"]),
                "kanonik": r["code"]}
    return {"task_id": r["task_id"], "kume": kume, "tur": "humaneval", "metin": None, "prompt": r["prompt"],
            "entry_point": r["entry_point"], "gorunur_testler": list(r.get("visible_tests") or []),
            "gorunur_kurulum": "", "gizli_kurulum": r["test"], "gizli_testler": ["check(%s)" % r["entry_point"]],
            "kanonik": r["canonical_solution"]}


# ----------------------------------------------------------------------------- prompt
def kullanici_mesaji(gorev) -> str:
    if gorev["tur"] == "humaneval":
        return HE_SABLON.format(prompt=gorev["prompt"].rstrip("\n"))
    gt = gorev["gorunur_testler"][0] if gorev["gorunur_testler"] else ""
    return MBPP_SABLON.format(metin=gorev["metin"].strip(), gorunur_test=gt)


def mesajlar(gorev):
    return [{"role": "system", "content": SISTEM}, {"role": "user", "content": kullanici_mesaji(gorev)}]


# ----------------------------------------------------------------------------- kod cikarma
_BLOK = re.compile(r"```[ \t]*([A-Za-z0-9_+.\-]*)[^\n]*\n(.*?)(?:\n?```|\Z)", re.S)
_PY = {"", "python", "py", "python3", "py3"}
_KOD_BASI = re.compile(r"^(def |async def |class |import |from |@)", re.M)


def _ayrisir(kod):
    try:
        return ast.parse(kod)
    except (SyntaxError, ValueError, MemoryError, RecursionError):
        return None


def _ust_duzey_tanimli(agac, ad):
    return any(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.name == ad
               for n in agac.body) if agac is not None else False


def _main_korumasi(n):
    if not isinstance(n, ast.If):
        return False
    t = n.test
    return (isinstance(t, ast.Compare) and isinstance(t.left, ast.Name) and t.left.id == "__name__")


def _calistiran_cagri(n, yerel):
    for x in ast.walk(n):
        if isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and (x.func.id in yerel or
                                                                         x.func.id in ("print", "input")):
            return True
    return False


def _temizle(kod):
    """Ust duzey 'cozumu calistiran' deyimleri at. Dondur: (kod, atilan_sayisi)."""
    agac = _ayrisir(kod)
    if agac is None:
        return kod, 0
    satirlar = kod.splitlines()
    yerel = {n.name for n in agac.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}
    tut, atilan = [], 0
    for n in agac.body:
        if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            tut.append(n)
        elif isinstance(n, ast.Assert) or _main_korumasi(n):
            atilan += 1
        elif isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str):
            tut.append(n)  # modul docstring'i: zararsiz
        elif _calistiran_cagri(n, yerel):
            atilan += 1
        else:
            tut.append(n)
    if not tut:
        return kod, 0
    if atilan == 0:
        return kod, 0
    parcalar = []
    for n in tut:
        bas = min([n.lineno] + [d.lineno for d in getattr(n, "decorator_list", [])])
        son = getattr(n, "end_lineno", None) or n.lineno
        parcalar.append("\n".join(satirlar[bas - 1: son]))
    return "\n".join(parcalar) + "\n", atilan


def kod_cikar(yanit: str, gorev) -> dict:
    ep = gorev["entry_point"]
    yanit = yanit or ""
    bloklar = [(m.group(1).lower(), m.group(2)) for m in _BLOK.finditer(yanit)]
    py = [b for d, b in bloklar if d in _PY]
    adaylar = py or [b for _, b in bloklar]
    mod = "blok"
    if not adaylar:
        mod = "ham"
        m = _KOD_BASI.search(yanit)
        adaylar = [yanit[m.start():] if m else yanit]
    secilen = None
    for b in adaylar:
        if _ust_duzey_tanimli(_ayrisir(b), ep):
            secilen = b
            break
    if secilen is None:
        tanim = re.compile(r"^\s*(?:async\s+)?def\s+" + re.escape(ep or "\x00") + r"\s*\(", re.M)
        secilen = next((b for b in adaylar if tanim.search(b)), None)
    if secilen is None:
        secilen = max(adaylar, key=len) if adaylar else ""
    kod = secilen.strip("\n")
    kod = kod + "\n" if kod else ""
    temiz, atilan = _temizle(kod)
    agac = _ayrisir(temiz)
    if not temiz.strip():
        mod = "bos"
    return {"kod": temiz, "mod": mod, "n_blok": len(bloklar), "n_python_blok": len(py),
            "atilan_ust_duzey": atilan, "ayristirildi": agac is not None,
            "tanimli": _ust_duzey_tanimli(agac, ep)}


def program_onek(gorev, kb: dict) -> str:
    """Sandbox'a verilecek aday program (testlerden ONCE calisir)."""
    kod = kb["kod"]
    if gorev["tur"] == "mbpp":
        return kod
    prompt = gorev["prompt"]
    if kb["tanimli"]:
        return prompt + "\n" + kod
    aday = prompt + kod  # resmi human-eval bicimi: govde tamamlama
    if _ayrisir(aday) is not None:
        return aday
    return prompt + "\n" + kod


def resmi_program(problem: dict, completion: str) -> str:
    """openai/human-eval@6d43fb9 execution.py check_program ifadesinin birebir karsiligi (esdegerlik testi icin)."""
    return (problem["prompt"] + completion + "\n" + problem["test"] + "\n" + f"check({problem['entry_point']})")


# ----------------------------------------------------------------------------- degerlendirme
def gizli_degerlendir(gorev, onek, zaman_asimi=SB.VARSAYILAN_ZAMAN_ASIMI) -> dict:
    """SKOR icin. Sonucu/mesaji modele geri besleme olarak VERILMEZ (oracle)."""
    return SB.calistir(onek, gorev["gizli_testler"], gorev["gizli_kurulum"], zaman_asimi=zaman_asimi)


def gorunur_degerlendir(gorev, onek, zaman_asimi=SB.VARSAYILAN_ZAMAN_ASIMI) -> dict:
    """GERI BESLEME icin tek mesru kaynak. Gorunur testi yoksa yalniz derleme/tanim hatalari sinanir."""
    return SB.calistir(onek, gorev["gorunur_testler"], gorev["gorunur_kurulum"], zaman_asimi=zaman_asimi)


def veri_sha256(kume: str) -> str:
    K = json.loads(KUMELER.read_text(encoding="utf-8"))
    ks = {"val": K["VAL"], "test": K["TEST_KILITLI"], "gelistirme": K["FEWSHOT_GELISTIRME"]["validation"]}[kume]
    return hashlib.sha256((WS / ks["dosya"]).read_bytes()).hexdigest()

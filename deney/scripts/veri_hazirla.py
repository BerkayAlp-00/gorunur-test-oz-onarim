# -*- coding: utf-8 -*-
"""K2 Veri hazirlama — 11.2 (MBPP-sanitized VAL + HumanEval kilitli TEST).

Calistirma (WS\\env\\KURULUM.md):
    $env:HF_HOME = "$WS\\data\\hf_cache"
    & "$WS\\env\\.venv\\Scripts\\python.exe" -I -X utf8 "$WS\\scripts\\veri_hazirla.py" --ws "$WS"

Yaptiklari (hepsi olculur, hicbir sayi elle yazilmaz):
  1. HF Hub'dan sabit commit'te parquet indir (hf_hub_download), resmi LFS sha256 ile dogrula.
  2. JSONL'e normalize et (task_id, prompt, entry_point, canonical_solution/code, test, visible_tests).
  3. Gorunur test ayrimi: HumanEval docstring ornekleri -> assert; MBPP test_list[0].
     Gorunur testler canonical cozumle dogrulanir; gecmeyen = cikarim hatasi -> cikarilir, sayilir.
  4. Canonical cozum x gizli testler: her problem ayri subprocess, zaman asimi, gecici dizin.
  5. Sizinti/cakisma: MBPP <-> HumanEval metin / fonksiyon adi / kod (normalize hash + difflib).
  6. sha256, dosya sayisi, boyut; data_manifest.json + data_manifest.md.
HumanEval test kumesine yalniz istatistik/butunluk amaciyla dokunulur (model cagrisi yok).
"""
from __future__ import annotations

import argparse
import ast
import builtins
import datetime as dt
import difflib
import doctest
import hashlib
import io
import json
import keyword
import os
import platform
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import tokenize
from concurrent.futures import ThreadPoolExecutor

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

# ----------------------------------------------------------------------------- sabitler
# Kaynak: HF Hub API (2026-10-16 sorgu): /api/datasets/<repo> "sha" ve /tree/main lfs.oid
MBPP_REPO = "google-research-datasets/mbpp"
MBPP_REV = "4bb6404fdc6cacfda99d4ac4205087b89d32030c"
MBPP_FILES = {
    "prompt": ("sanitized/prompt-00000-of-00001.parquet",
               "73c623309b7b5d65fd5661204b35f779f8e66301aa9832d1ad4b8fc3b21151fd", 6717),
    "train": ("sanitized/train-00000-of-00001.parquet",
              "d95f8ad6d2fff08fe4826122d6e3e31f75716825d0c5c340d297aca5e9e0de0e", 33854),
    "validation": ("sanitized/validation-00000-of-00001.parquet",
                   "27e065fcab3c863959933328a7fdbf404e1bcb5464b1be6fe0dcd9530e420204", 13987),
    "test": ("sanitized/test-00000-of-00001.parquet",
             "e9e9efa2c0d59ef5e55537a9d126b8f875d5ac010a8d75628d76824884e15850", 60864),
}
MBPP_CARD_COUNTS = {"train": 120, "test": 257, "validation": 43, "prompt": 7}

HE_REPO = "openai/openai_humaneval"
HE_REV = "7dce6050a7d6d172f3cc5c32aa97f52fa1a2e544"
HE_FILES = {
    "test": ("openai_humaneval/test-00000-of-00001.parquet",
             "2f2871a15fbc95b6c683043359f4ed8e144c5a1c4f24f25f66bc51f598dfcfb6", 83920),
}
HE_CARD_COUNTS = {"test": 164}

TIMEOUT_S = 20
WORKERS = max(1, min(8, (os.cpu_count() or 2)))


# ----------------------------------------------------------------------------- yardimcilar
def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_jsonl(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def dir_stats(root, exclude=()):
    n, size = 0, 0
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if os.path.join(dp, d) not in exclude]
        for fn in fns:
            n += 1
            size += os.path.getsize(os.path.join(dp, fn))
    return n, size


def summ(xs):
    if not xs:
        return {"n": 0}
    return {"n": len(xs), "mean": round(statistics.mean(xs), 3), "median": statistics.median(xs),
            "min": min(xs), "max": max(xs), "sum": sum(xs)}


# ----------------------------------------------------------------------------- sandbox
def _clean_env(tmp):
    env = {"PYTHONIOENCODING": "utf-8", "TEMP": tmp, "TMP": tmp, "PYTHONDONTWRITEBYTECODE": "1"}
    for k in ("SYSTEMROOT", "SystemRoot", "WINDIR", "COMSPEC"):
        if k in os.environ:
            env[k] = os.environ[k]
    return env


def run_program(src, timeout=TIMEOUT_S):
    """Programi ayri surecte, gecici dizinde, -I izole kipte, zaman asimiyla calistir."""
    with tempfile.TemporaryDirectory(prefix="k2sb_") as tmp:
        fp = os.path.join(tmp, "prog.py")
        with open(fp, "w", encoding="utf-8") as f:
            f.write(src)
        try:
            cp = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", fp], cwd=tmp,
                                env=_clean_env(tmp), stdin=subprocess.DEVNULL,
                                capture_output=True, timeout=timeout)
            out = cp.stdout.decode("utf-8", "replace")
            err = cp.stderr.decode("utf-8", "replace")
            return {"rc": cp.returncode, "timeout": False, "stdout": out, "stderr": err[-1500:]}
        except subprocess.TimeoutExpired:
            return {"rc": None, "timeout": True, "stdout": "", "stderr": "TIMEOUT"}


ASSERT_HARNESS = r'''

import json as __j
__TESTS = __j.loads(__TESTS_JSON)
__res = []
for __src in __TESTS:
    try:
        exec(__src, globals())
        __res.append([True, ""])
    except BaseException as __e:
        __res.append([False, type(__e).__name__ + ": " + str(__e)[:200]])
print("__K2RESULT__" + __j.dumps(__res))
'''


def run_asserts(code, tests, timeout=TIMEOUT_S):
    """code + her assert ayri try/except; tek surec. Zaman asiminda her assert ayri surecte."""
    src = code + "\n\n__TESTS_JSON = " + repr(json.dumps(tests)) + ASSERT_HARNESS
    r = run_program(src, timeout)
    for line in reversed(r["stdout"].splitlines()):
        if line.startswith("__K2RESULT__"):
            return json.loads(line[len("__K2RESULT__"):])
    if r["timeout"] and len(tests) > 1:
        return [run_asserts(code, [t], timeout)[0] for t in tests]
    msg = "TIMEOUT" if r["timeout"] else ("NO_RESULT rc=%s %s" % (r["rc"], r["stderr"][-300:]))
    return [[False, msg] for _ in tests]


# ----------------------------------------------------------------------------- indirme
def download(ws, repo, rev, files, sub):
    from huggingface_hub import hf_hub_download
    import huggingface_hub
    out = {}
    raw_dir = os.path.join(ws, "data", "raw", sub)
    os.makedirs(raw_dir, exist_ok=True)
    for split, (fn, sha_off, size_off) in files.items():
        p = hf_hub_download(repo_id=repo, filename=fn, repo_type="dataset", revision=rev)
        dst = os.path.join(raw_dir, os.path.basename(fn))
        shutil.copyfile(p, dst)
        sha = sha256_file(dst)
        out[split] = {"hf_path": fn, "local": os.path.relpath(dst, ws), "bytes": os.path.getsize(dst),
                      "bytes_resmi": size_off, "sha256": sha, "sha256_resmi": sha_off,
                      "sha256_eslesme": sha == sha_off}
    return out, huggingface_hub.__version__


def read_parquet(ws, rel):
    import pyarrow.parquet as pq
    return pq.read_table(os.path.join(ws, rel)).to_pylist()


# ----------------------------------------------------------------------------- HumanEval gorunur test cikarimi
OPS = ["the output should be", "output should be", "should return", "should be", "==>", "==", "=>",
       "->", "➞", "→", "returns", "return", "gives", "="]


def find_call_end(s, start):
    depth, i, q = 0, start, None
    while i < len(s):
        c = s[i]
        if q:
            if c == "\\":
                i += 2
                continue
            if c == q:
                q = None
        elif c in "'\"":
            q = c
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return -1


def is_expr(s):
    try:
        ast.parse(s.strip(), mode="eval")
        return bool(s.strip())
    except SyntaxError:
        return False


_SIMPLE = (ast.Call, ast.Name, ast.Attribute, ast.Subscript, ast.Constant, ast.List, ast.Dict, ast.Set)


def _wrap(s):
    try:
        node = ast.parse(s, mode="eval").body
    except SyntaxError:
        return "(%s)" % s
    if isinstance(node, _SIMPLE) or (isinstance(node, ast.UnaryOp) and isinstance(node.operand, ast.Constant)):
        return s
    return "(%s)" % s  # zincir karsilastirma / tuple-as-message hatasini onler


def make_assert(lhs, rhs):
    lhs, rhs = lhs.strip(), rhs.strip()
    try:
        v = ast.literal_eval(rhs)
    except Exception:
        v = None
    if isinstance(v, float):
        return "assert abs(%s - %s) < 1e-6" % (_wrap(lhs), _wrap(rhs))
    return "assert %s == %s" % (_wrap(lhs), _wrap(rhs))


def rhs_variants(r):
    r = r.strip()
    vs = [r, r.rstrip(".,; "), r.split(" #")[0].rstrip(".,; "), r.split("  ")[0].rstrip(".,; "),
          r.split(" (")[0].rstrip(".,; ")]
    m = re.split(r",?\s+(?:and|or|but)\s+", r)
    vs.append(m[0].rstrip(".,; "))
    seen, out = set(), []
    for v in vs:
        if v and v not in seen:
            seen.add(v)
            out.append(v)
    return out


def docstrings_of(prompt, canonical):
    ds = []
    try:
        tree = ast.parse(prompt + canonical)
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Module)):
                d = ast.get_docstring(node, clean=True)
                if d:
                    ds.append(d)
    except SyntaxError:
        pass
    if not ds:
        ds = re.findall(r'("""|\'\'\')(.*?)\1', prompt, flags=re.S)
        ds = [d[1] for d in ds] or [prompt]
    return ds


def extract_visible_he(prompt, canonical, entry):
    """Aday gorunur assert'ler: [{'assert','origin','line'}], ve atlanan/sorunlu satirlar."""
    cands, skipped = [], []
    dss = docstrings_of(prompt, canonical)
    parser = doctest.DocTestParser()
    call_re = re.compile(r"(?<![\w.])" + re.escape(entry) + r"\s*\(")
    for d in dss:
        # (a) doctest >>> ornekleri
        try:
            exs = parser.get_examples(d)
        except ValueError as e:
            exs = []
            skipped.append({"line": "<doctest parse>", "neden": str(e)[:120]})
        for ex in exs:
            src = ex.source.strip()
            want = " ".join(ex.want.split())
            if not call_re.search(src):
                skipped.append({"line": src, "neden": "entry_point cagrisi yok"})
                continue
            if not want:
                skipped.append({"line": src, "neden": "beklenen cikti yok"})
                continue
            if not is_expr(src) or not is_expr(want):
                skipped.append({"line": src + " -> " + want, "neden": "ifade ayristirilamadi"})
                continue
            cands.append({"assert": make_assert(src, want), "origin": "doctest", "line": src + " -> " + want})
        # (b) ">>>" olmayan satirlar: f(...) ==/->/➞/should return ... ; ya da sonuc bir sonraki satirda
        lines = d.splitlines()
        for li, line in enumerate(lines):
            if line.lstrip().startswith(">>>") or line.lstrip().startswith("..."):
                continue
            for m in call_re.finditer(line):
                st = line.index("(", m.start())
                en = find_call_end(line, st)
                if en < 0:
                    continue
                lhs = line[m.start():en]
                if not is_expr(lhs):
                    continue
                rest = line[en:].strip()
                nxt = call_re.search(rest)
                seg = rest[:nxt.start()] if nxt else rest
                done = False
                for op in OPS:
                    if seg.lower().startswith(op):
                        r = seg[len(op):]
                        for rv in rhs_variants(r):
                            if is_expr(rv) and not call_re.search(rv):
                                cands.append({"assert": make_assert(lhs, rv), "origin": "pattern",
                                              "line": line.strip()})
                                done = True
                                break
                        break
                if not done and seg.strip(" :.,") == "" and li + 1 < len(lines):
                    nl = lines[li + 1].strip()
                    if nl and is_expr(nl) and not call_re.search(nl) and not nl.startswith(">>>"):
                        cands.append({"assert": make_assert(lhs, nl), "origin": "pattern_nextline",
                                      "line": line.strip() + " / " + nl})
                        done = True
                if not done:
                    skipped.append({"line": line.strip(), "neden": "beklenen deger bulunamadi"})
    # tekillestir
    seen, uniq = set(), []
    for c in cands:
        k = re.sub(r"\s+", "", c["assert"])
        if k not in seen:
            seen.add(k)
            uniq.append(c)
    cue = any(re.search(r">>>|example|for instance|e\.g\.|➞|->|=>", d, flags=re.I) for d in dss)
    return uniq, skipped, cue


# ----------------------------------------------------------------------------- MBPP
def mbpp_entry_point(code, first_test):
    defined = []
    try:
        for node in ast.walk(ast.parse(code)):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                defined.append(node.name)
    except SyntaxError:
        pass
    called = []
    try:
        for node in ast.walk(ast.parse(first_test)):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                called.append(node.func.id)
    except SyntaxError:
        pass
    for c in called:
        if c in defined:
            return c
    return defined[-1] if defined else None


# ----------------------------------------------------------------------------- benzerlik
BUILTIN_NAMES = set(dir(builtins))


def strip_docstrings(tree):
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Module)):
            b = node.body
            if b and isinstance(b[0], ast.Expr) and isinstance(getattr(b[0], "value", None), ast.Constant) \
                    and isinstance(b[0].value.value, str):
                node.body = b[1:] or [ast.Pass()]
    return tree


def code_tokens(src):
    try:
        code = ast.unparse(strip_docstrings(ast.parse(src)))
    except SyntaxError:
        return None
    toks = []
    try:
        for t in tokenize.generate_tokens(io.StringIO(code).readline):
            if t.type == tokenize.NAME:
                toks.append(t.string if (keyword.iskeyword(t.string) or t.string in BUILTIN_NAMES) else "ID")
            elif t.type in (tokenize.OP, tokenize.NUMBER):
                toks.append(t.string)
            elif t.type == tokenize.STRING:
                toks.append("STR")
    except tokenize.TokenError:
        return None
    return toks


def text_words(s):
    return re.findall(r"[a-z0-9]+", s.lower())


def he_nl(prompt, canonical):
    ds = docstrings_of(prompt, canonical)
    keep = []
    for d in ds:
        for line in d.splitlines():
            s = line.strip()
            if s.startswith(">>>") or not s:
                continue
            keep.append(s)
    return " ".join(keep)


def hsh(x):
    return hashlib.sha256(x.encode("utf-8")).hexdigest()


def pair_sim(A, B, thr_pref=0.6):
    """A,B: [(id, seq)]. Dondur: tum ciftlerde quick_ratio>=thr_pref olanlar icin ratio listesi."""
    res = []
    for ia, a in A:
        if not a:
            continue
        sm = difflib.SequenceMatcher(None, autojunk=False)
        sm.set_seq2(a)
        for ib, b in B:
            if not b:
                continue
            sm.set_seq1(b)
            if sm.real_quick_ratio() < thr_pref or sm.quick_ratio() < thr_pref:
                continue
            r = sm.ratio()
            if r >= thr_pref:
                res.append((round(r, 4), ia, ib))
    res.sort(reverse=True)
    return res


def jaccard(a, b):
    a, b = set(a), set(b)
    return len(a & b) / max(1, len(a | b))


# ----------------------------------------------------------------------------- ana akis
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ws", required=True)
    args = ap.parse_args()
    ws = os.path.abspath(args.ws)
    data = os.path.join(ws, "data")
    den = os.path.join(data, "denetim")
    os.makedirs(den, exist_ok=True)
    t0 = dt.datetime.now()
    M = {"tarih": t0.isoformat(timespec="seconds"), "makine": platform.node(),
         "os": platform.platform(), "python": sys.version.split()[0], "python_exe": sys.executable,
         "HF_HOME": os.environ.get("HF_HOME"), "sandbox": {"timeout_s": TIMEOUT_S, "workers": WORKERS,
         "yontem": "her problem ayri subprocess, python -I -B, TemporaryDirectory cwd, temiz env"}}

    # 1) indirme + resmi hash
    mb_dl, hfv = download(ws, MBPP_REPO, MBPP_REV, MBPP_FILES, "mbpp_sanitized")
    he_dl, _ = download(ws, HE_REPO, HE_REV, HE_FILES, "humaneval")
    import pyarrow
    M["paketler"] = {"huggingface_hub": hfv, "pyarrow": pyarrow.__version__}
    M["indirme"] = {"mbpp": {"repo": MBPP_REPO, "revision": MBPP_REV, "dosyalar": mb_dl},
                    "humaneval": {"repo": HE_REPO, "revision": HE_REV, "dosyalar": he_dl}}
    print("[1] indirildi; sha eslesme:", all(v["sha256_eslesme"] for v in list(mb_dl.values()) + list(he_dl.values())))

    # 2) normalize
    mb_raw = {s: read_parquet(ws, mb_dl[s]["local"]) for s in MBPP_FILES}
    he_raw = read_parquet(ws, he_dl["test"]["local"])
    M["mbpp_kolonlar"] = sorted(mb_raw["test"][0].keys())
    M["humaneval_kolonlar"] = sorted(he_raw[0].keys())

    mb = {}
    for s, rows in mb_raw.items():
        out = []
        for r in rows:
            tl = list(r["test_list"])
            ti = list(r.get("test_imports") or [])
            ep = mbpp_entry_point(r["code"], tl[0] if tl else "")
            out.append({
                "task_id": "MBPP/%d" % r["task_id"], "mbpp_task_id": r["task_id"], "split": s,
                "source_file": r.get("source_file"), "prompt": r["prompt"], "text": r["prompt"],
                "entry_point": ep, "canonical_solution": r["code"], "code": r["code"],
                "test_imports": ti, "test_list": tl,
                "test": "\n".join(ti + tl) + "\n",
                "visible_tests": tl[:1],
                "hidden_eval": "test (= test_imports + tum test_list; gorunur test bunun alt kumesi)",
            })
        mb[s] = out

    he = []
    for r in he_raw:
        he.append({"task_id": r["task_id"], "prompt": r["prompt"], "entry_point": r["entry_point"],
                   "canonical_solution": r["canonical_solution"], "test": r["test"],
                   "visible_tests": None, "visible_tests_meta": None,
                   "hidden_eval": "test icindeki check(candidate) -> check(entry_point)"})

    # 3) HumanEval gorunur test cikarimi + canonical dogrulama
    ext = {}
    for p in he:
        cands, skipped, cue = extract_visible_he(p["prompt"], p["canonical_solution"], p["entry_point"])
        ext[p["task_id"]] = {"cands": cands, "skipped": skipped, "cue": cue}

    def _val_he(p):
        c = ext[p["task_id"]]["cands"]
        if not c:
            return p["task_id"], []
        return p["task_id"], run_asserts(p["prompt"] + p["canonical_solution"], [x["assert"] for x in c])

    with ThreadPoolExecutor(WORKERS) as ex:
        he_vres = dict(ex.map(_val_he, he))

    vis_report = {"humaneval": {}, "mbpp": {}}
    removed_he, n_cand_he = [], 0
    for p in he:
        tid = p["task_id"]
        c, res = ext[tid]["cands"], he_vres[tid]
        n_cand_he += len(c)
        keep = []
        for ci, rr in zip(c, res):
            if rr[0]:
                keep.append(ci)
            else:
                removed_he.append({"task_id": tid, "assert": ci["assert"], "origin": ci["origin"],
                                   "line": ci["line"], "hata": rr[1]})
        p["visible_tests"] = [k["assert"] for k in keep]
        p["visible_tests_meta"] = [{"origin": k["origin"], "line": k["line"]} for k in keep]
        vis_report["humaneval"][tid] = {"aday": len(c), "kalan": len(keep), "ornek_ipucu": ext[tid]["cue"],
                                        "atlanan_satirlar": ext[tid]["skipped"]}
    he_zero = [p["task_id"] for p in he if not p["visible_tests"]]
    he_zero_cue = [t for t in he_zero if ext[t]["cue"]]
    he_counts = [len(p["visible_tests"]) for p in he]
    origin_counts = {}
    for p in he:
        for m in p["visible_tests_meta"]:
            origin_counts[m["origin"]] = origin_counts.get(m["origin"], 0) + 1
    print("[3] HE gorunur: aday=%d kalan=%d cikarilan(hatali)=%d sifir=%d" %
          (n_cand_he, sum(he_counts), len(removed_he), len(he_zero)))

    # 4) canonical x gizli testler
    def _hid_he(p):
        src = p["prompt"] + p["canonical_solution"] + "\n\n" + p["test"] + "\n\ncheck(%s)\n" % p["entry_point"]
        r = run_program(src)
        return p["task_id"], {"gecti": r["rc"] == 0, "timeout": r["timeout"], "stderr": r["stderr"][-400:] if r["rc"] != 0 else ""}

    def _hid_mb(p):
        r = run_program(p["code"] + "\n\n" + p["test"])
        return p["task_id"], {"gecti": r["rc"] == 0, "timeout": r["timeout"], "stderr": r["stderr"][-400:] if r["rc"] != 0 else ""}

    def _vis_mb(p):
        if not p["visible_tests"]:
            return p["task_id"], []
        return p["task_id"], run_asserts(p["code"] + "\n" + "\n".join(p["test_imports"]), p["visible_tests"])

    all_mb = [p for s in mb for p in mb[s]]
    with ThreadPoolExecutor(WORKERS) as ex:
        he_hid = dict(ex.map(_hid_he, he))
        mb_hid = dict(ex.map(_hid_mb, all_mb))
        mb_vis = dict(ex.map(_vis_mb, all_mb))

    removed_mb = []
    for p in all_mb:
        res = mb_vis[p["task_id"]]
        if res and not res[0][0]:
            removed_mb.append({"task_id": p["task_id"], "split": p["split"], "assert": p["visible_tests"][0], "hata": res[0][1]})
            p["visible_tests"] = []
        vis_report["mbpp"][p["task_id"]] = {"split": p["split"], "kalan": len(p["visible_tests"])}

    canon = {
        "humaneval": {"n": len(he), "gecen": sum(v["gecti"] for v in he_hid.values()),
                      "gecmeyen": [{"task_id": k, **v} for k, v in he_hid.items() if not v["gecti"]]},
        "mbpp": {}}
    for s in mb:
        ids = [p["task_id"] for p in mb[s]]
        canon["mbpp"][s] = {"n": len(ids), "gecen": sum(mb_hid[i]["gecti"] for i in ids),
                            "gecmeyen": [{"task_id": i, **mb_hid[i]} for i in ids if not mb_hid[i]["gecti"]]}
    print("[4] canonical HE %d/%d; MBPP-test %d/%d" % (canon["humaneval"]["gecen"], len(he),
          canon["mbpp"]["test"]["gecen"], canon["mbpp"]["test"]["n"]))

    # MBPP: gorunur assert metinde var mi? entry_point adi metinde geciyor mu?
    mb_txt_has_assert = {s: sum(1 for p in mb[s] if p["visible_tests"] and p["visible_tests"][0].strip() in p["prompt"]) for s in mb}
    mb_txt_has_ep = {s: sum(1 for p in mb[s] if p["entry_point"] and p["entry_point"] in p["prompt"]) for s in mb}
    mb_ep_none = [p["task_id"] for p in all_mb if not p["entry_point"]]

    # yaz
    write_jsonl(os.path.join(data, "humaneval", "test.jsonl"), he)
    for s in mb:
        write_jsonl(os.path.join(data, "mbpp_sanitized", s + ".jsonl"), mb[s])
    kumeler = {
        "aciklama": "Kullanici karari 2026-10-16: VAL (secim/arama) = MBPP-sanitized resmi 'test' split; "
                    "TEST (kilitli, yalniz K5) = HumanEval 164. MBPP prompt/train/validation yalniz few-shot/gelistirme.",
        "VAL": {"dosya": "data/mbpp_sanitized/test.jsonl", "kaynak": "%s@%s sanitized/test" % (MBPP_REPO, MBPP_REV),
                "task_ids": [p["task_id"] for p in mb["test"]]},
        "TEST_KILITLI": {"dosya": "data/humaneval/test.jsonl", "kaynak": "%s@%s test" % (HE_REPO, HE_REV),
                         "task_ids": [p["task_id"] for p in he]},
        "FEWSHOT_GELISTIRME": {s: {"dosya": "data/mbpp_sanitized/%s.jsonl" % s, "task_ids": [p["task_id"] for p in mb[s]]}
                               for s in ("prompt", "train", "validation")},
        "rastgelelik": "yok — tum bolmeler resmi; seed kullanilmadi",
    }
    os.makedirs(os.path.join(data, "splits"), exist_ok=True)
    with open(os.path.join(data, "splits", "kumeler.json"), "w", encoding="utf-8") as f:
        json.dump(kumeler, f, ensure_ascii=False, indent=1)

    # 5) sizinti / cakisma
    def norm_text(s):
        return " ".join(text_words(s))

    he_items = [{"id": p["task_id"], "ep": p["entry_point"], "nl": he_nl(p["prompt"], p["canonical_solution"]),
                 "code": p["prompt"] + p["canonical_solution"]} for p in he]
    mb_items = {s: [{"id": p["task_id"], "ep": p["entry_point"], "nl": p["prompt"], "code": p["code"]} for p in mb[s]] for s in mb}

    def overlap(A, B, label):
        tA = {a["id"]: hsh(norm_text(a["nl"])) for a in A}
        tB = {b["id"]: hsh(norm_text(b["nl"])) for b in B}
        cA = {a["id"]: code_tokens(a["code"]) for a in A}
        cB = {b["id"]: code_tokens(b["code"]) for b in B}
        chA = {k: hsh(" ".join(v)) for k, v in cA.items() if v}
        chB = {k: hsh(" ".join(v)) for k, v in cB.items() if v}
        text_exact = [(a, b) for a in tA for b in tB if tA[a] == tB[b]]
        code_exact = [(a, b) for a in chA for b in chB if chA[a] == chB[b]]
        epA = {}
        for a in A:
            epA.setdefault(a["ep"], []).append(a["id"])
        name_eq = [(ia, b["id"], b["ep"]) for b in B for ia in epA.get(b["ep"], []) if b["ep"]]
        # metin benzerligi: jaccard on-filtre (>=0.3) + difflib kelime dizisi
        wA = {a["id"]: text_words(a["nl"]) for a in A}
        wB = {b["id"]: text_words(b["nl"]) for b in B}
        txt_pairs = []
        for ia, wa in wA.items():
            for ib, wb in wB.items():
                if jaccard(wa, wb) >= 0.3:
                    r = difflib.SequenceMatcher(None, wa, wb, autojunk=False).ratio()
                    txt_pairs.append((round(r, 4), ia, ib))
        txt_pairs.sort(reverse=True)
        code_pairs = pair_sim([(k, v) for k, v in cA.items()], [(k, v) for k, v in cB.items()], 0.6)
        return {
            "etiket": label, "nA": len(A), "nB": len(B), "cift_sayisi": len(A) * len(B),
            "metin_normalize_hash_esit": len(text_exact), "metin_hash_esit_ciftler": text_exact,
            "kod_anonim_token_hash_esit": len(code_exact), "kod_hash_esit_ciftler": code_exact,
            "kod_ayristirilamayan": {"A": sum(1 for v in cA.values() if not v), "B": sum(1 for v in cB.values() if not v)},
            "fonksiyon_adi_esit": len(name_eq), "fonksiyon_adi_esit_ciftler": name_eq,
            "metin_difflib_ge_0.8": sum(1 for r in txt_pairs if r[0] >= 0.8),
            "metin_difflib_ge_0.6": sum(1 for r in txt_pairs if r[0] >= 0.6),
            "metin_top10": txt_pairs[:10],
            "kod_difflib_ge_0.9": sum(1 for r in code_pairs if r[0] >= 0.9),
            "kod_difflib_ge_0.8": sum(1 for r in code_pairs if r[0] >= 0.8),
            "kod_top10": code_pairs[:10],
        }

    leak = {"VAL_vs_TEST": overlap(mb_items["test"], he_items, "MBPP-sanitized test (VAL) x HumanEval (TEST)"),
            "MBPPdiger_vs_TEST": overlap(mb_items["prompt"] + mb_items["train"] + mb_items["validation"], he_items,
                                         "MBPP-sanitized prompt+train+validation (few-shot) x HumanEval (TEST)"),
            "MBPPdiger_vs_VAL": overlap(mb_items["prompt"] + mb_items["train"] + mb_items["validation"], mb_items["test"],
                                        "MBPP-sanitized prompt+train+validation x MBPP-sanitized test (VAL)")}
    idsets = {s: {p["mbpp_task_id"] for p in mb[s]} for s in mb}
    leak["mbpp_task_id_kesisim"] = {"%s&%s" % (a, b): len(idsets[a] & idsets[b])
                                   for i, a in enumerate(mb) for b in list(mb)[i + 1:]}
    leak["humaneval_task_id_tekil"] = len({p["task_id"] for p in he}) == len(he)
    print("[5] VAL x TEST: metin-hash=%d kod-hash=%d ad=%d kod>=0.8=%d metin>=0.8=%d" % (
        leak["VAL_vs_TEST"]["metin_normalize_hash_esit"], leak["VAL_vs_TEST"]["kod_anonim_token_hash_esit"],
        leak["VAL_vs_TEST"]["fonksiyon_adi_esit"], leak["VAL_vs_TEST"]["kod_difflib_ge_0.8"],
        leak["VAL_vs_TEST"]["metin_difflib_ge_0.8"]))

    # denetim dosyalari
    with open(os.path.join(den, "gorunur_test_cikarim.json"), "w", encoding="utf-8") as f:
        json.dump({"humaneval_cikarilan_hatali": removed_he, "mbpp_cikarilan_hatali": removed_mb,
                   "humaneval_sifir_gorunur": he_zero, "per_problem": vis_report}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(den, "canonical_dogrulama.json"), "w", encoding="utf-8") as f:
        json.dump(canon, f, ensure_ascii=False, indent=1)
    with open(os.path.join(den, "cakisma.json"), "w", encoding="utf-8") as f:
        json.dump(leak, f, ensure_ascii=False, indent=1)

    # 6) dagilim + butunluk
    def he_assert_count(t):
        return len(re.findall(r"^\s*assert\b", t, flags=re.M))

    dist = {
        "humaneval": {"n": len(he), "prompt_karakter": summ([len(p["prompt"]) for p in he]),
                      "gizli_assert_sayisi_metin_sayimi": summ([he_assert_count(p["test"]) for p in he]),
                      "gorunur_test": {"problem_gorunur_var": sum(1 for c in he_counts if c > 0),
                                       "problem_gorunur_yok": len(he_zero),
                                       "ornek_ipucu_var_ama_cikarilamadi": len(he_zero_cue),
                                       "ornek_ipucu_var_ama_cikarilamadi_ids": he_zero_cue,
                                       "gorunur_yok_ids": he_zero,
                                       "ortalama_tum_problemler": round(sum(he_counts) / len(he), 3),
                                       "ortalama_gorunur_olanlarda": round(sum(he_counts) / max(1, len([c for c in he_counts if c])), 3),
                                       "dagilim": summ(he_counts), "toplam_aday": n_cand_he,
                                       "toplam_kalan": sum(he_counts), "canonical_ile_gecmeyen_cikarilan": len(removed_he),
                                       "kaynak_turu": origin_counts}},
        "mbpp": {}}
    for s in mb:
        vc = [len(p["visible_tests"]) for p in mb[s]]
        dist["mbpp"][s] = {"n": len(mb[s]), "prompt_karakter": summ([len(p["prompt"]) for p in mb[s]]),
                           "test_list_uzunlugu": summ([len(p["test_list"]) for p in mb[s]]),
                           "test_imports_dolu": sum(1 for p in mb[s] if p["test_imports"]),
                           "gorunur_test": {"problem_gorunur_var": sum(1 for c in vc if c), "ortalama": round(sum(vc) / max(1, len(vc)), 3),
                                            "canonical_ile_gecmeyen_cikarilan": sum(1 for r in removed_mb if r["split"] == s)},
                           "gizli_yalniz_test_sayisi": summ([max(0, len(p["test_list"]) - 1) for p in mb[s]]),
                           "gorunur_assert_metinde_gecen": mb_txt_has_assert[s],
                           "entry_point_adi_metinde_gecen": mb_txt_has_ep[s]}
    dist["mbpp_entry_point_bulunamayan"] = mb_ep_none

    outs = []
    for dp, _, fns in os.walk(data):
        if os.path.abspath(dp).startswith(os.path.join(data, "hf_cache")):
            continue
        for fn in fns:
            fp = os.path.join(dp, fn)
            if fn.startswith("data_manifest"):
                continue
            outs.append({"dosya": os.path.relpath(fp, ws).replace("\\", "/"), "bytes": os.path.getsize(fp), "sha256": sha256_file(fp)})
    outs.sort(key=lambda x: x["dosya"])
    n_cache, sz_cache = dir_stats(os.path.join(data, "hf_cache")) if os.path.isdir(os.path.join(data, "hf_cache")) else (0, 0)
    M["butunluk"] = {"dosyalar": outs, "dosya_sayisi_hf_cache_haric": len(outs),
                     "toplam_bytes_hf_cache_haric": sum(o["bytes"] for o in outs),
                     "hf_cache": {"dosya": n_cache, "bytes": sz_cache},
                     "resmi_hash_hepsi_eslesti": all(v["sha256_eslesme"] for v in list(mb_dl.values()) + list(he_dl.values()))}
    M["split"] = {"mbpp_sanitized": {s: len(mb[s]) for s in mb}, "humaneval": {"test": len(he)},
                  "kart_sayilari": {"mbpp_sanitized": MBPP_CARD_COUNTS, "humaneval": HE_CARD_COUNTS},
                  "kart_ile_uyum": {"mbpp": {s: len(mb[s]) == MBPP_CARD_COUNTS[s] for s in mb},
                                    "humaneval": len(he) == HE_CARD_COUNTS["test"]}}
    M["dagilim"] = dist
    M["canonical"] = {"humaneval": {"n": canon["humaneval"]["n"], "gecen": canon["humaneval"]["gecen"],
                                    "gecmeyen_ids": [g["task_id"] for g in canon["humaneval"]["gecmeyen"]]},
                      "mbpp": {s: {"n": v["n"], "gecen": v["gecen"], "gecmeyen_ids": [g["task_id"] for g in v["gecmeyen"]]}
                               for s, v in canon["mbpp"].items()}}
    lk = {}
    for k in ("VAL_vs_TEST", "MBPPdiger_vs_TEST", "MBPPdiger_vs_VAL"):
        L = leak[k]
        lk[k] = {x: L[x] for x in ("etiket", "nA", "nB", "cift_sayisi", "metin_normalize_hash_esit", "kod_anonim_token_hash_esit",
                                   "fonksiyon_adi_esit", "fonksiyon_adi_esit_ciftler", "metin_difflib_ge_0.8", "metin_difflib_ge_0.6",
                                   "kod_difflib_ge_0.9", "kod_difflib_ge_0.8", "metin_top10", "kod_top10", "kod_ayristirilamayan")}
    lk["mbpp_task_id_kesisim"] = leak["mbpp_task_id_kesisim"]
    lk["humaneval_task_id_tekil"] = leak["humaneval_task_id_tekil"]
    M["sizinti"] = lk
    M["sure_s"] = round((dt.datetime.now() - t0).total_seconds(), 1)
    with open(os.path.join(data, "data_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(M, f, ensure_ascii=False, indent=1)
    write_md(ws, M, removed_he, removed_mb)
    print("[6] manifest yazildi:", os.path.join(data, "data_manifest.md"), "sure_s=", M["sure_s"])


# ----------------------------------------------------------------------------- manifest md
def write_md(ws, M, removed_he, removed_mb):
    S, D, C, L, B = M["split"], M["dagilim"], M["canonical"], M["sizinti"], M["butunluk"]
    hv = D["humaneval"]["gorunur_test"]
    md = []
    a = md.append
    a("# Veri Manifesti — MBPP-sanitized (VAL) + HumanEval (kilitli TEST) (11.2)\n")
    a("*Bu dosya `scripts/veri_hazirla.py` tarafindan uretildi; tum sayilar `data_manifest.json` ile ayni koşumdan.*\n")
    a("İndirme komutu (PowerShell, `WS` = workspace kökü; ayrıntı `env/KURULUM.md`):\n")
    a("```powershell\n$env:HF_HOME = \"$WS\\data\\hf_cache\"; $env:PYTHONIOENCODING = \"utf-8\"\n"
      "& \"$WS\\env\\.venv\\Scripts\\python.exe\" -I -X utf8 \"$WS\\scripts\\veri_hazirla.py\" --ws \"$WS\"\n```\n")
    a("İçeride: `huggingface_hub.hf_hub_download(repo_type='dataset', revision=<commit>)` — "
      "`%s@%s` (`sanitized/*.parquet`), `%s@%s` (`openai_humaneval/test-*.parquet`).\n" % (MBPP_REPO, MBPP_REV, HE_REPO, HE_REV))
    a("Tarih: %s · Hedef makine: %s (%s) · Ortam: `env/.venv` Python %s, huggingface_hub %s, pyarrow %s · Süre: %s s\n" % (
        M["tarih"], M["makine"], M["os"], M["python"], M["paketler"]["huggingface_hub"], M["paketler"]["pyarrow"], M["sure_s"]))

    a("## Bütünlük\n")
    a("| dosya (ham parquet) | bayt (ölçülen / resmî) | sha256 ölçülen | resmî (HF LFS oid) eşleşme |\n|---|---|---|---|")
    for ds in ("mbpp", "humaneval"):
        for s, v in M["indirme"][ds]["dosyalar"].items():
            a("| `%s` | %d / %d | `%s` | %s |" % (v["local"].replace("\\", "/"), v["bytes"], v["bytes_resmi"], v["sha256"],
                                               "EVET" if v["sha256_eslesme"] else "**HAYIR**"))
    a("\nTüm resmî hash'ler eşleşti: **%s**. `data/` (hf_cache hariç): **%d dosya, %d bayt**; hf_cache: %d dosya, %d bayt.\n" % (
        "EVET" if B["resmi_hash_hepsi_eslesti"] else "HAYIR", B["dosya_sayisi_hf_cache_haric"], B["toplam_bytes_hf_cache_haric"],
        B["hf_cache"]["dosya"], B["hf_cache"]["bytes"]))
    a("| üretilen dosya | bayt | sha256 |\n|---|---|---|")
    for o in B["dosyalar"]:
        if o["dosya"].startswith("data/raw/"):
            continue
        a("| `%s` | %d | `%s` |" % (o["dosya"], o["bytes"], o["sha256"]))

    a("\n## Split\n")
    a("| küme | bölüm | örnek | kaynak | rol |\n|---|---|---|---|---|")
    a("| **VAL (seçim/arama)** | MBPP-sanitized `test` | %d | resmî | K3/K4 tüm metrikler |" % S["mbpp_sanitized"]["test"])
    a("| **TEST (KİLİTLİ)** | HumanEval `test` | %d | resmî | yalnız K5'te bir kez |" % S["humaneval"]["test"])
    for s in ("prompt", "train", "validation"):
        a("| geliştirme/few-shot | MBPP-sanitized `%s` | %d | resmî | prompt örnekleri, duman testi |" % (s, S["mbpp_sanitized"][s]))
    a("\nRastgele bölme yok (seed gerekmedi); id listeleri `data/splits/kumeler.json`. "
      "Karar: alan-protokolleri §11 + kullanıcı kararı — HumanEval'de resmî val yok; val rolünü ayrı veri seti (MBPP-sanitized test) üstlenir, "
      "HumanEval'den val ayrılmaz.\n")

    a("## Dağılım\n")
    a("Kod üretimi: sınıf yok. Problem başına test ve görünür-test istatistikleri:\n")
    he_g = D["humaneval"]["gizli_assert_sayisi_metin_sayimi"]
    a("| küme | n | gizli assert/problem (ort / min / max) | prompt karakter (ort) |\n|---|---|---|---|")
    a("| HumanEval | %d | %s / %s / %s (check() içinde `assert` satır sayımı) | %s |" % (
        D["humaneval"]["n"], he_g.get("mean"), he_g.get("min"), he_g.get("max"), D["humaneval"]["prompt_karakter"].get("mean")))
    for s in ("test", "train", "validation", "prompt"):
        m = D["mbpp"][s]
        t = m["test_list_uzunlugu"]
        a("| MBPP-sanitized %s | %d | %s / %s / %s (test_list) | %s |" % (s, m["n"], t.get("mean"), t.get("min"), t.get("max"),
                                                                       m["prompt_karakter"].get("mean")))

    a("\n### Görünür test ayrımı (şef kısıtı 1)\n")
    a("- **HumanEval:** prompt docstring'indeki `>>>` doctest örnekleri ve `f(...) ==/->/➞/=>/should return ...` kalıpları "
      "(gerekirse sonuç bir sonraki satırda) otomatik assert'e çevrildi; float beklentide `abs(.)<1e-6`. "
      "Her aday canonical çözümle ayrı subprocess'te doğrulandı; geçmeyen aday = çıkarım hatası → çıkarıldı.")
    a("  - aday assert: **%d** · canonical ile geçmeyip çıkarılan: **%d** · kalan görünür assert: **%d** (kaynak: %s)" % (
        hv["toplam_aday"], hv["canonical_ile_gecmeyen_cikarilan"], hv["toplam_kalan"], hv["kaynak_turu"]))
    a("  - görünür testi olan problem: **%d / %d**; ortalama görünür test: **%s** (tüm problemler), **%s** (görünürü olanlarda); "
      "dağılım min %s / medyan %s / max %s" % (hv["problem_gorunur_var"], D["humaneval"]["n"], hv["ortalama_tum_problemler"],
                                              hv["ortalama_gorunur_olanlarda"], hv["dagilim"].get("min"), hv["dagilim"].get("median"), hv["dagilim"].get("max")))
    a("  - görünür testi çıkarılamayan: **%d** → `%s`" % (hv["problem_gorunur_yok"], ", ".join(hv["gorunur_yok_ids"]) or "—"))
    a("    - bunların docstring'inde örnek ipucu olup çıkarılamayan: **%d** → `%s`; kalanında docstring'de örnek yok." % (
        hv["ornek_ipucu_var_ama_cikarilamadi"], ", ".join(hv["ornek_ipucu_var_ama_cikarilamadi_ids"]) or "—"))
    if removed_he:
        a("  - çıkarılan hatalı adaylar (ilk 25; tamamı `data/denetim/gorunur_test_cikarim.json`):\n")
        a("| task_id | aday assert | hata |\n|---|---|---|")
        for r in removed_he[:25]:
            a("| %s | `%s` | %s |" % (r["task_id"], r["assert"].replace("|", "\\|")[:120], r["hata"].replace("|", "\\|")[:80]))
    mt = D["mbpp"]["test"]
    a("\n- **MBPP-sanitized:** görünür = `test_list[0]`, gizli değerlendirme = tüm `test_list` (+`test_imports`); "
      "görünür test gizli kümenin alt kümesidir (gizli-yalnız test/problem ort %s)." % mt["gizli_yalniz_test_sayisi"].get("mean"))
    for s in ("test", "train", "validation", "prompt"):
        m = D["mbpp"][s]
        a("  - %s: görünür testi olan %d / %d (ort %s); canonical ile geçmeyip çıkarılan %d; görünür assert metni prompt'ta geçen %d; "
          "entry_point adı prompt'ta geçen %d" % (s, m["gorunur_test"]["problem_gorunur_var"], m["n"], m["gorunur_test"]["ortalama"],
                                                 m["gorunur_test"]["canonical_ile_gecmeyen_cikarilan"], m["gorunur_assert_metinde_gecen"],
                                                 m["entry_point_adi_metinde_gecen"]))
    a("  - entry_point çıkarılamayan MBPP problemi: %d %s" % (len(D["mbpp_entry_point_bulunamayan"]), D["mbpp_entry_point_bulunamayan"][:20]))

    a("\n### Canonical çözüm × gizli testler (sandbox: ayrı subprocess, `-I`, geçici dizin, %d s zaman aşımı)\n" % M["sandbox"]["timeout_s"])
    a("| küme | geçen / n | geçmeyen |\n|---|---|---|")
    a("| HumanEval | %d / %d | %s |" % (C["humaneval"]["gecen"], C["humaneval"]["n"], ", ".join(C["humaneval"]["gecmeyen_ids"]) or "—"))
    for s, v in C["mbpp"].items():
        a("| MBPP-sanitized %s | %d / %d | %s |" % (s, v["gecen"], v["n"], ", ".join(v["gecmeyen_ids"]) or "—"))
    a("\nAyrıntı (stderr): `data/denetim/canonical_dogrulama.json`.\n")

    a("## Sızıntı denetimi\n")
    a("Normalizasyon: metin = küçük harf + alfasayısal kelime dizisi (HumanEval'de docstring, `>>>` satırları hariç); "
      "kod = `ast.unparse` (docstring/yorum silinmiş) → token dizisi, tanımlayıcılar `ID`, string'ler `STR` (anonim). "
      "Yakın-çakışma: `difflib.SequenceMatcher.ratio` (metinde Jaccard≥0.3 ön-filtre, kodda quick_ratio≥0.6 ön-filtre).\n")
    a("| karşılaştırma | çift | metin hash eşit | kod hash eşit | fonksiyon adı eşit | metin ≥0.8 | metin ≥0.6 | kod ≥0.9 | kod ≥0.8 |\n|---|---|---|---|---|---|---|---|---|")
    for k in ("VAL_vs_TEST", "MBPPdiger_vs_TEST", "MBPPdiger_vs_VAL"):
        x = L[k]
        a("| %s | %d | %d | %d | %d | %d | %d | %d | %d |" % (x["etiket"], x["cift_sayisi"], x["metin_normalize_hash_esit"],
          x["kod_anonim_token_hash_esit"], x["fonksiyon_adi_esit"], x["metin_difflib_ge_0.8"], x["metin_difflib_ge_0.6"],
          x["kod_difflib_ge_0.9"], x["kod_difflib_ge_0.8"]))
    v = L["VAL_vs_TEST"]
    a("\nVAL×TEST fonksiyon adı eşit çiftler: %s" % (v["fonksiyon_adi_esit_ciftler"] or "—"))
    a("\nVAL×TEST metin benzerliği ilk 10 (oran, MBPP, HumanEval): %s" % v["metin_top10"])
    a("\nVAL×TEST anonim-kod benzerliği ilk 10: %s" % v["kod_top10"])
    a("\n*Not:* anonim token dizisinde kısa fonksiyonlar (ör. tek satır `return ID + ID`) yapısal olarak benzer çıkabilir; "
      "kod ≥0.8 çiftleri problem anlamı açısından elle incelenmeli (top-10 yukarıda, tamamı `data/denetim/cakisma.json`).\n")
    a("MBPP split'leri arası task_id kesişimi: %s · HumanEval task_id tekil: %s\n" % (L["mbpp_task_id_kesisim"], L["humaneval_task_id_tekil"]))
    a("Zaman sırası: uygulanamaz (statik problem kümeleri). Bölme türü: problem bazlı, resmî; VAL ve TEST farklı veri setleri.\n")
    a("**Test kirliliği (ön-eğitim) beyanı:** HumanEval (Chen ve ark., 2021, Temmuz 2021) ve MBPP (Austin ve ark., 2021, Ağustos 2021) "
      "halka açık GitHub/HF kaynaklarında yıllardır bulunuyor; taban model Llama-3.1-8B-Instruct'ın ön-eğitim verisi bu tarihlerden "
      "sonrasını kapsar (model kartı bilgi kesimi: Aralık 2023). İkisinin de ön-eğitimde görülmüş olabileceği dışlanamaz; mutlak pass@1 "
      "değerleri bu nedenle iyimser olabilir. İddialar mutlak skor yerine aynı model içi göreli kıyaslara (tek-pas vs. döngü vs. eşit "
      "bütçeli yeniden örnekleme) dayandırılmalıdır. Bu çalışmada kirlilik ölçümü (ör. n-gram/üyelik testi) yapılmadı.\n")

    a("## Lisans ve etik\n")
    a("| veri | lisans | ticari kullanım | atıf | kaynak |\n|---|---|---|---|---|")
    a("| HumanEval (`%s`) | MIT | serbest (telif bildirimi korunur) | Chen ve ark. 2021, *Evaluating Large Language Models Trained on Code*, arXiv:2107.03374 | HF kart `license: mit`; github.com/openai/human-eval LICENSE |" % HE_REPO)
    a("| MBPP (`%s`) | CC-BY-4.0 | serbest, atıf zorunlu | Austin ve ark. 2021, *Program Synthesis with Large Language Models*, arXiv:2108.07732 | HF kart `license: cc-by-4.0` |" % MBPP_REPO)
    a("\nKişisel/tıbbi veri yok. Güvenlik: veri setindeki ve modelin ürettiği kod güvenilmeyen koddur; yalnız ayrı süreçte, "
      "zaman aşımıyla, geçici dizinde çalıştırılır (şef kısıtı 4). Windows'ta ağ/dosya sistemi yalıtımı süreç düzeyinde yoktur "
      "(docker/nsjail kullanılmıyor) — makalede sınırlılık olarak beyan edilir.\n")

    a("## Literatürle uyum\n")
    a("| küme | ölçülen | referans | uyum |\n|---|---|---|---|")
    a("| HumanEval test | %d | 164 (konu.md; Chen ve ark. 2021; HF kart) | %s |" % (S["humaneval"]["test"], "EVET" if S["kart_ile_uyum"]["humaneval"] else "**HAYIR**"))
    for s in ("test", "train", "validation", "prompt"):
        a("| MBPP-sanitized %s | %d | %d (HF dataset_info) | %s |" % (s, S["mbpp_sanitized"][s], MBPP_CARD_COUNTS[s],
                                                                    "EVET" if S["kart_ile_uyum"]["mbpp"][s] else "**HAYIR**"))
    a("\nMBPP-sanitized toplam ölçülen: %d (HF kart toplamı 427). HumanEval canonical başarı oranı literatürde %%100 beklenir "
      "(resmî harness); ölçülen yukarıda.\n" % sum(S["mbpp_sanitized"].values()))

    a("## Belirsizlikler\n")
    a("- MBPP-sanitized `prompt` alanı test assert'ini içermez (ölçüm: görünür assert metni prompt'ta geçen sayısı yukarıda). "
      "Görünür test (`test_list[0]`) ajan prompt'una **açıkça eklenmelidir**; bu aynı zamanda fonksiyon adını/imzasını verir. "
      "Rakip ve tüm varyantlar aynı prompt şablonunu kullanmalı (K3).")
    a("- HumanEval görünür testleri docstring örneklerinden türetildi; bunlar gizli `check()` testlerinin çoğunlukla alt kümesidir "
      "(görünür testi geçmek gizliyi geçmeyi garanti etmez). Örneği olmayan / çıkarılamayan problemlerde geri besleme yalnız "
      "sözdizimi/çalışma zamanı hatalarından (ör. import/tanım) gelebilir — K3.5 hata analizinde bu alt küme ayrı raporlanmalı.")
    a("- Çıkarım kuralları sezgiseldir; canonical doğrulaması yanlış-pozitif assert'i eler, ama örneği kaçırmayı (yanlış-negatif) "
      "eleyemez. Kaçan örnekler `data/denetim/gorunur_test_cikarim.json` → `atlanan_satirlar`.")
    a("- Float karşılaştırmada 1e-6 tolerans görünür testlere özeldir; gizli değerlendirme resmî `check()` / `test_list` ile yapılır.")
    a("- Sandbox süreç yalıtımı sağlar, işletim sistemi yalıtımı sağlamaz (Windows, docker yok).")
    with open(os.path.join(ws, "data", "data_manifest.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(md) + "\n")


if __name__ == "__main__":
    main()

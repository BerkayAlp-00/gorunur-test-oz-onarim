# -*- coding: utf-8 -*-
"""Sandbox KOSUCUSU — yalniz AYRI SURECTE calisir. sandbox.py bu dosyayi her kosumda gecici dizine KOPYALAR ve
`python -I -B -X utf8 kosucu.py girdi.json sonuc.jsonl` ile baslatir (aday kod kaynak dosyamiza dokunamaz).
Yalniz stdlib; ortak paketin geri kalanini import ETMEZ.

Anlam — openai/human-eval@6d43fb9 human_eval/execution.py ile mantik esdegeri:
  resmi : exec(prompt + completion + "\n" + test + "\n" + f"check({entry_point})", exec_globals={})
  burada: g = {}; exec(onek, g); exec(kurulum, g); exec(test_0, g); exec(test_1, g) ...  (AYNI sozluk, sirayla)
          onek = prompt + completion (HumanEval) | aday kod (MBPP); kurulum = test (HE, check tanimi) |
          test_imports (MBPP); test_i = "check(<entry_point>)" (HE) | test_list[i] (MBPP).
  exec_globals = {} oldugundan `__name__` -> builtins.__name__ == "builtins"; yani aday koddaki
  `if __name__ == "__main__":` blogu resmi harness'taki gibi CALISMAZ.
  reliability_guard: ayni atamalar (koruma_uygula); bellek siniri (resource) Windows'ta yok.
Olaylar sonuc.jsonl'e satir satir (her satir flush) yazilir: derleme / tanim / kurulum / test_basla / test / bitti.
Zaman asiminda ebeveyn sureci oldurur; son olay hangi asamada kalindigini gosterir.
"""
import json
import os
import sys
import traceback

_OS_KAPATILAN = ("kill", "system", "putenv", "remove", "removedirs", "rmdir", "fchdir", "setuid", "fork",
                 "forkpty", "killpg", "rename", "renames", "truncate", "replace", "unlink", "fchmod", "fchown",
                 "chmod", "chown", "chroot", "lchflags", "lchmod", "lchown", "getcwd", "chdir")
_SYS_KAPATILAN = ("ipdb", "joblib", "resource", "psutil", "tkinter")


def _kisa(s, n):
    try:
        s = str(s)
    except BaseException:
        s = "<str() basarisiz>"
    return s if len(s) <= n else s[: n - 3] + "..."


def koruma_uygula():
    """human_eval.execution.reliability_guard (6d43fb9) ile ayni atamalar (maximum_memory_bytes=None yolu)."""
    import builtins
    import faulthandler
    import shutil
    import subprocess
    faulthandler.disable()
    builtins.exit = None
    builtins.quit = None
    os.environ["OMP_NUM_THREADS"] = "1"
    for ad in _OS_KAPATILAN:
        # yalniz VAR OLAN ozniteligi kapat: Windows'ta os.fork yok; None olarak YARATILIRSA random.py
        # hasattr(os, "fork") -> True gorup olmayan os.register_at_fork'u cagirir (HE/32,38,50,53 coker).
        # Linux'ta hepsi var -> resmi reliability_guard ile ayni etki.
        if hasattr(os, ad):
            setattr(os, ad, None)
    shutil.rmtree = None
    shutil.move = None
    shutil.chown = None
    subprocess.Popen = None
    builtins.help = None
    for m in _SYS_KAPATILAN:
        sys.modules[m] = None


def main():
    girdi_yolu, sonuc_yolu = sys.argv[1], sys.argv[2]
    with open(girdi_yolu, encoding="utf-8") as f:
        G = json.load(f)
    out = open(sonuc_yolu, "a", encoding="utf-8")
    # not: koruma sonrasi os.getcwd=None oldugundan iz() icinde os.path.abspath KULLANILMAZ; dogrudan karsilastirma
    dumps, cikis, kendi = json.dumps, os._exit, __file__

    def olay(**k):
        out.write(dumps(k, ensure_ascii=False) + "\n")
        out.flush()

    onek = G["onek"]
    kurulum = G.get("kurulum") or ""
    testler = list(G.get("testler") or [])
    kaynak = {"<cozum>": onek.splitlines(), "<kurulum>": kurulum.splitlines()}
    for i, t in enumerate(testler):
        kaynak["<test%d>" % i] = t.splitlines()

    def iz(e):
        try:
            cer = [fs for fs in traceback.extract_tb(e.__traceback__) if fs.filename != kendi]
        except BaseException:
            cer = []
        sat = []
        for fs in cer[-6:]:
            src = kaynak.get(fs.filename)
            kod = ""
            if src is not None and fs.lineno and 1 <= fs.lineno <= len(src):
                kod = src[fs.lineno - 1].strip()
            elif src is None:
                try:
                    kod = (fs.line or "").strip()
                except BaseException:
                    kod = ""
            sat.append('  File "%s", line %s, in %s%s' % (fs.filename, fs.lineno, fs.name,
                                                          ("\n    " + kod) if kod else ""))
        sat.append("%s: %s" % (type(e).__name__, _kisa(e, 300)))
        return _kisa("Traceback (most recent call last):\n" + "\n".join(sat), 2000)

    # 1) derleme (aday kod) — SyntaxError/IndentationError/TabError/null bayt
    try:
        k_onek = compile(onek, "<cozum>", "exec", dont_inherit=True)
    except (SyntaxError, ValueError, MemoryError, RecursionError, OverflowError) as e:
        satir = getattr(e, "lineno", None)
        metin = (getattr(e, "text", None) or "").rstrip("\n")
        olay(olay="derleme", ok=False, tur=type(e).__name__, mesaj=_kisa(getattr(e, "msg", None) or e, 300),
             satir=satir, iz=_kisa('  File "<cozum>", line %s\n    %s\n%s: %s' % (
                 satir, metin.strip(), type(e).__name__, getattr(e, "msg", None) or e), 2000))
        out.close()
        cikis(0)
    olay(olay="derleme", ok=True)

    # 2) harness parcalari (kurulum + testler) — bunlar veri setinden gelir; derlenemezse harness hatasi
    try:
        k_kur = compile(kurulum, "<kurulum>", "exec", dont_inherit=True) if kurulum.strip() else None
        k_test = [compile(t, "<test%d>" % i, "exec", dont_inherit=True) for i, t in enumerate(testler)]
    except BaseException as e:
        olay(olay="harness_hatasi", ok=False, tur=type(e).__name__, mesaj=_kisa(e, 300))
        out.close()
        cikis(0)

    import numpy  # HumanEval+ testleri icin: koruma (reliability_guard) oncesi yuklenir
    if G.get("koruma", True):
        koruma_uygula()

    g = {}  # resmi harness: exec_globals = {}

    def calis(kod, ad, **ek):
        try:
            exec(kod, g)
            olay(olay=ad, ok=True, **ek)
            return True
        except BaseException as e:  # resmi: except BaseException -> "failed: ..."
            olay(olay=ad, ok=False, tur=type(e).__name__, mesaj=_kisa(e, 300), iz=iz(e), **ek)
            return False

    if not calis(k_onek, "tanim"):
        out.close()
        cikis(0)
    if k_kur is not None and not calis(k_kur, "kurulum"):
        out.close()
        cikis(0)
    ilk_dur = bool(G.get("ilk_hatada_dur", False))
    for i, k in enumerate(k_test):
        olay(olay="test_basla", idx=i)
        if not calis(k, "test", idx=i) and ilk_dur:
            out.close()
            cikis(0)
    olay(olay="bitti")
    out.close()
    try:
        sys.stdout.flush()
    except BaseException:
        pass
    cikis(0)  # aday kodun birakabilecegi is parcaciklarini/atexit'i beklemeden cik (sonuc zaten yazildi)


if __name__ == "__main__":
    main()

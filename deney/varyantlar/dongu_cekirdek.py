#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""K4 tur 1 cekirdegi: kapali dongu REPL geri beslemesi (H01/H02/H03) ve esit-butceli gorunur-filtreli yeniden
ornekleme (baseline_resample / baseline_resample6). scripts/ortak YALNIZ import edilir; rakip koduna dokunulmaz.

Kollar:
  --kol repl     --k-max K --geri-besleme {iz, deger}   (deger == iz+deger)
       tur 0: G.mesajlar(gorev), random_seed = ornek_seed(s,0)  -> baseline ile AYNI istek (onbellekten)
       gorunur_degerlendir pass -> dur; degilse sohbete {assistant: ham yanit} + {user: geri besleme} eklenir,
       tur r: random_seed = ornek_seed(s,r). Dongunun durma karari YALNIZ gorunur teste baglidir.
       --gecmis {birikir, taze} (tur 2, H05): birikir = varsayilan, yukaridaki birikimli sohbet (bit-bit ayni);
       taze = tur r>=2 istegi G.mesajlar(gorev) + [tur r-1 ham yaniti, tur r-1 geri beslemesi] (4 mesaj).
       Yalniz taze kipte val_taze_maks_mesaj_sayisi yazilir; repl kolunda metrics.json'a gecmis_politikasi yazilir.
  --kol resample --n-max N
       ornek j: G.mesajlar(gorev), random_seed = ornek_seed(s,j) (j=0 baseline ile ayni); gorunur testi gecen ilk
       ornekte dur; hicbiri gecmezse son ornek.
Gizli degerlendirme (skor) problem dongusu TAMAMEN bittikten sonra yapilir (her denemenin kodu icin; yalniz skor ve
onek-egrisi kaydi). Gizli sonuc hicbir mesaja girmez; geri besleme yalniz G.gorunur_degerlendir ciktisindan uretilir.

Ciktilar {RUN_DIR}: metrics.json (duz; test_* yok), problemler.jsonl, preds.jsonl, geri_besleme.jsonl, cagrilar.jsonl,
progress.json, hata_ozeti.json, varyant_config.json, model_bilgisi.json.
Cikis kodlari rakip_kos.py ile ayni: 0 tamam, 2 anahtar/ayar, 3 API kalici hatasi, 4 test kilidi, 5 beklenmeyen hata.

K5 HumanEval tasimasi (sonuclar/k5-plani.md §2, sef onayli; val/gelistirme yolu bayt bayt ayni):
  T-1 --kume test + --test-kilidi-ac (G.yukle(..., test_kilidi_ac=True)); onek "test". Skor tasiyan her anahtar (m,
      alt_grup, hata_ozeti gizli sayimi) test_kilitli.json'a; metrics.json'a yalniz islem sayaclari + mek_* (skor
      bilgisi tasimayan mekanik sayaclar); progress.json / stdout'ta anlik pass yok (rakip_kos.py 212-216 deseni).
  T-2 baseline_kaydi(seed, kume): test -> 'K5-baseline' tam kosumu; yoksa kosum rc=2 ile durur.
  T-3 sizinti_say: HumanEval'de gizli assert'ler gizli_kurulum'daki check() govdesinden ast ile cikarilir.
  T-4 deger probuna basarisiz gorunur assert'i tasiyan gorev kopyasi verilir (deger_probu.py degismez).
  T-5 sabit_kod_mu: butun gorunur assert'lerin literalleri.
  T-6 gizli-gecti ∧ gorunur-kaldi mekanik kapidan cikar (yalniz test_kilitli.json'da sayilir).
"""
from __future__ import annotations

import argparse
import ast
import copy
import hashlib
import json
import os
import platform
import re
import sys
import time
import traceback
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

VARYANTLAR = Path(__file__).resolve().parent
WS = VARYANTLAR.parent
SCRIPTS = WS / "scripts"
for _p in (str(SCRIPTS), str(VARYANTLAR / "H02_repl_k1_deger"), str(VARYANTLAR / "H06_elestiri")):
    if _p not in sys.path:  # -I kipte betik dizini sys.path'e eklenmez
        sys.path.insert(0, _p)

from ortak import ORTAK_SURUM  # noqa: E402
from ortak import gorevler as G  # noqa: E402
from ortak import llm_istemci as L  # noqa: E402
from ortak import metrik as M  # noqa: E402
from ortak import sandbox as SB  # noqa: E402
import deger_probu as DP  # noqa: E402
import elestiri_sablon as ES  # noqa: E402  (H06 sabit metinleri; yalniz --elestirmen gecti kipinde kullanilir)

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
except Exception:
    pass

CIHAZ = "api:mistral/ministral-8b-2512 + cpu sandbox"
DONGU_SURUM = "k4-dongu-v1"

# ----------------------------------------------------------------------------- SABIT geri besleme sablonu (H01 karti)
GB_SABLON = ("The code above failed the visible test. Execution feedback:\n\n"
             "```\n{iz}\n```\n\n"
             "Fix the code. Reply with a single ```python code block containing the complete corrected solution "
             "(imports, helper functions and the function `{entry_point}` with exactly the given name and signature). "
             "Do not include test cases or explanations.")
GB_SABLON_DEGER = ("The code above failed the visible test. Execution feedback:\n\n"
                   "```\n{iz}\n```\n\n"
                   "{degerler}\n\n"
                   "Fix the code. Reply with a single ```python code block containing the complete corrected solution "
                   "(imports, helper functions and the function `{entry_point}` with exactly the given name and "
                   "signature). Do not include test cases or explanations.")
ZAMAN_ASIMI_IZ = "Timeout: the visible test did not finish within {sn} seconds."
BOS_YANIT_IKAME = "(empty response)"


def _h(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]


GERI_BESLEME_HASH = {
    "iz": _h({"surum": DONGU_SURUM, "sablon": GB_SABLON, "zaman_asimi": ZAMAN_ASIMI_IZ, "bos_iz": "{hata_turu}: {hata_mesaji}",
              "bos_yanit": BOS_YANIT_IKAME}),
    "deger": _h({"surum": DONGU_SURUM, "sablon": GB_SABLON, "sablon_deger": GB_SABLON_DEGER, "zaman_asimi": ZAMAN_ASIMI_IZ,
                 "bos_iz": "{hata_turu}: {hata_mesaji}", "bos_yanit": BOS_YANIT_IKAME, "deger": DP.DEGER_SABLON,
                 "expected": DP.EXPECTED_SATIR, "op": DP.OP_SATIR}),
}
# tur 3 (H06 / O01): ayri anahtarlar; "iz" ve "deger" degerleri DEGISMEZ (regresyon H04-t3 / H04-t3o)
GERI_BESLEME_HASH["deger+elestiri"] = _h({"deger": GERI_BESLEME_HASH["deger"], "elestirmen_sistem": ES.ELESTIRMEN_SISTEM,
                                         "elestirmen_sablon": ES.ELESTIRMEN_SABLON, "gb_elestiri": ES.GB_ELESTIRI,
                                         "verdict_re": ES.VERDICT_RE.pattern, "elestiri_maks": ES.ELESTIRI_MAKS,
                                         "seed_j": [ES.ELESTIRI_SEED_J, ES.REVIZYON_SEED_J],
                                         "tetik_maks_cagri": ES.TETIK_MAKS_CAGRI})
GERI_BESLEME_HASH["deger@oracle"] = _h({"deger": GERI_BESLEME_HASH["deger"], "test_kaynagi": "oracle",
                                       "durma": "G.gizli_degerlendir pass",
                                       "hedef": "i=0 gorunur (degismemis gorev), sonra ilk kalan test_list[i>=1] "
                                                "(gorev kopyasi, gizli kurulum); tekil uyumsuzlukta gizli iz (iz kipi)"})


def simdi():
    return datetime.now().isoformat(timespec="seconds")


def atomik_yaz(yol: Path, veri, deneme=20):
    tmp = yol.with_name(yol.name + ".tmp")
    tmp.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")
    for i in range(deneme):
        try:
            os.replace(tmp, yol)
            return True
        except PermissionError:
            time.sleep(0.05 * (i + 1))
    return False


def sha256_dosya(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def kod_hash(s: str) -> str:
    return hashlib.sha256((s or "").encode("utf-8")).hexdigest()[:16]


# ----------------------------------------------------------------------------- geri besleme
def iz_metni(gr: dict, zaman_asimi: float) -> str:
    if gr["sinif"] == "timeout":
        return ZAMAN_ASIMI_IZ.format(sn=int(round(zaman_asimi)))
    iz = (gr.get("iz") or "").strip("\n")
    if not iz:
        iz = f"{gr.get('hata_turu')}: {gr.get('hata_mesaji') or ''}".rstrip()
    return iz


def geri_besleme(gorev, gr: dict, onek: str, mod: str, zaman_asimi: float):
    """YALNIZ gorunur_degerlendir ciktisi (gr) + gorunur test/kurulum kullanir. Dondur: (mesaj, bilgi)."""
    iz = iz_metni(gr, zaman_asimi)
    bilgi = {"deger_denendi": False, "deger_eklendi": False}
    if mod == "deger" and gr["sinif"] == "assertion_fail":
        bilgi["deger_denendi"] = True
        # T-4 (K5 HumanEval tasimasi): prob, BASARISIZ gorunur assert'i tasiyan gorev kopyasini gorur (O01 gorev_i
        # deseni; deger_probu.py degismez). MBPP'de tek gorunur assert -> test_idx hep 0 -> ayni nesne (bayt bayt ayni).
        gt, ti = gorev["gorunur_testler"], gr.get("test_idx")
        gorev_p = gorev
        if isinstance(ti, int) and 0 < ti < len(gt):
            gorev_p = {**gorev, "gorunur_testler": [gt[ti]]}
            bilgi["deger_test_idx"] = ti
        satirlar, pb = DP.deger_satirlari(gorev_p, onek, SB, zaman_asimi)
        bilgi["prob"] = pb
        if satirlar is not None:
            bilgi["deger_eklendi"] = True
            return GB_SABLON_DEGER.format(iz=iz, degerler=satirlar, entry_point=gorev["entry_point"]), bilgi
    return GB_SABLON.format(iz=iz, entry_point=gorev["entry_point"]), bilgi


_HE_GIZLI = {}  # task_id -> [[bicim, ...], ...] (T-3 onbellegi; gorev kaydindan deterministik)


def _aday_adi(dugum, ep: str):
    """check(candidate) govdesindeki `candidate` adini entry_point ile degistirilmis kopya (gorunur test bicimi)."""
    class _Ad(ast.NodeTransformer):
        def visit_Name(self, n):
            return ast.copy_location(ast.Name(id=ep, ctx=n.ctx), n) if n.id == "candidate" else n
    return _Ad().visit(copy.deepcopy(dugum))


def he_gizli_assertler(gorev):
    """T-3: HumanEval gizli assert'leri = gizli_kurulum (resmi `test`) icindeki check() govdesinin ast.Assert dugumleri.
    Her assert icin metin bicimleri: ham kaynak, `candidate`->entry_point, ast.unparse ve adlandirilmis unparse.
    Sabit testli (assert True, ...) assert'ler bilgi tasimaz, atilir. Bicimlerinden biri gorunur testlerde (ham ya da
    ast.unparse normal bicim) zaten geciyorsa (prompt'ta acik) dusulur. Dondur: [[bicim, ...], ...]."""
    tid = gorev["task_id"]
    if tid in _HE_GIZLI:
        return _HE_GIZLI[tid]
    src, ep = gorev.get("gizli_kurulum") or "", gorev["entry_point"]
    out = []
    try:
        agac = ast.parse(src)
    except (SyntaxError, ValueError):
        agac = None
    check = next((n for n in agac.body if isinstance(n, ast.FunctionDef) and n.name == "check"), None) if agac else None
    if check is not None:
        gor = list(gorev["gorunur_testler"])
        for t in list(gor):
            try:
                gor.append(ast.unparse(ast.parse(t)))
            except (SyntaxError, ValueError):
                pass
        gor_metin = "\n".join(gor)
        for n in ast.walk(check):
            if not isinstance(n, ast.Assert) or isinstance(n.test, ast.Constant):
                continue
            ham = (ast.get_source_segment(src, n) or "").strip()
            bicim = {ham, re.sub(r"\bcandidate\b", ep, ham), ast.unparse(n), ast.unparse(_aday_adi(n, ep))}
            bicim = sorted(b for b in bicim if b)
            if not bicim or any(b in gor_metin for b in bicim):
                continue
            out.append(bicim)
    _HE_GIZLI[tid] = out
    return out


def sizinti_say(gorev, mesaj: str) -> int:
    """Geri besleme mesajinda gizli-yalniz test metni (gizli_testler[1:]) geciyor mu? Gorunur testin icinde zaten
    gecen (prompt'ta acik) dizgiler sayilmaz (VAL'de 0 tane; birim_kontrol.py ile olculdu).
    HumanEval (T-3): gizli_testler = ["check(ep)"] oldugundan sayac yapi geregi 0 kalirdi; bunun yerine check()
    govdesinin gorunur-olmayan her assert'i icin mesajda (herhangi bir bicimiyle) geciyorsa +1. MBPP dali degismez."""
    if gorev.get("tur") == "humaneval":
        return sum(1 for bicim in he_gizli_assertler(gorev) if any(b in (mesaj or "") for b in bicim))
    gor = gorev["gorunur_testler"][0] if gorev["gorunur_testler"] else ""
    n = 0
    for t in gorev["gizli_testler"][1:]:
        t = (t or "").strip()
        if t and t not in gor and t in mesaj:
            n += 1
    return n


def oracle_geri_besleme(gorev, gr: dict, gz: dict, onek: str, mod: str, zaman_asimi: float):
    """YALNIZ --test-kaynagi oracle (O01, etiketli ust sinir kolu). Dondur: (mesaj, bilgi, test_indeksi).
    i=0: gorunur test (degismemis gorev) kaliyorsa mesaj H04 ile bayt bayt ayni. Geciyorsa test_list sirasinda ilk kalan
    i>=1 assert'i icin gorev KOPYASI (gorunur_testler=[gizli_testler[i]], gorunur_kurulum=gizli kurulum) ile ayni
    geri_besleme() cagrilir. Hicbir tekil assert kalmiyorsa (birlesik kosum kaliyor) gizli izi kullanilir (iz kipi),
    test_indeksi = -1."""
    if gr["sinif"] != "pass":
        m, b = geri_besleme(gorev, gr, onek, mod, zaman_asimi)
        return m, b, 0
    for i in range(1, len(gorev["gizli_testler"])):
        gorev_i = {**gorev, "gorunur_testler": [gorev["gizli_testler"][i]], "gorunur_kurulum": gorev["gizli_kurulum"]}
        gri = G.gorunur_degerlendir(gorev_i, onek, zaman_asimi)
        if gri["sinif"] != "pass":
            m, b = geri_besleme(gorev_i, gri, onek, mod, zaman_asimi)
            return m, b, i
    m, b = geri_besleme(gorev, gz, onek, "iz", zaman_asimi)
    return m, b, -1


# ----------------------------------------------------------------------------- baseline eslemesi
BASELINE_VARYANT = {"val": "baseline", "test": "K5-baseline"}  # T-2: kume -> esleme kosumunun varyant adi


def baseline_kaydi(seed: int, kume: str = "val"):
    """Tam baseline kosumu (val: K3 varyant 'baseline'; test: K5 varyant 'K5-baseline'; ayni seed, rc=0)
    -> (run adi, {task_id: {kod, istek_hash, gizli_gecti}}). Bulunamazsa (None, {})."""
    var = BASELINE_VARYANT[kume]
    for d in sorted((WS / "runs").glob(f"*_{var}_s{seed}")):
        try:
            c = json.loads((d / "config.json").read_text(encoding="utf-8"))
            dn = json.loads((d / ".done").read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if c.get("varyant") != var or str(c.get("seed")) != str(seed) or dn.get("rc") != 0:
            continue
        kayit = {}
        with open(d / "preds.jsonl", encoding="utf-8") as f:
            for s in f:
                if s.strip():
                    r = json.loads(s)
                    if r.get("ornek", 0) == 0:
                        kayit[r["task_id"]] = {"kod": r["kod"], "istek_hash": r["istek_hash"]}
        with open(d / "problemler.jsonl", encoding="utf-8") as f:
            for s in f:
                if s.strip():
                    r = json.loads(s)
                    if r["task_id"] in kayit:
                        kayit[r["task_id"]]["gizli_gecti"] = bool(r["gizli_gecti"])
        return d.name, kayit
    return None, {}


def altkumeler():
    p = VARYANTLAR / "ortak" / "altkumeler.json"
    if not p.exists():
        return {}
    j = json.loads(p.read_text(encoding="utf-8"))
    return {k: set(v["task_ids"]) for k, v in j.items() if isinstance(v, dict) and "task_ids" in v}


def baseline_sicaklik(run_adi):
    """Esleme kosumunun ornekleme sicakligi (rakip_config.json); okunamazsa None."""
    try:
        return float(json.loads((WS / "runs" / run_adi / "rakip_config.json").read_text(encoding="utf-8"))["sicaklik"])
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
        return None


def sabit_kod_mu(gorev, kod: str) -> bool:
    # T-5: butun gorunur assert'lerin literalleri (MBPP'de tek assert -> eski [0] listesiyle ayni)
    lits = list(dict.fromkeys(s for t in gorev["gorunur_testler"] for s in DP.gorunur_literaller(t, gorev["entry_point"])))
    if not lits:
        return False
    try:
        norm = ast.unparse(ast.parse(kod))
    except (SyntaxError, ValueError, RecursionError):
        norm = ""
    return any(s in kod or (norm and s in norm) for s in lits)


# ----------------------------------------------------------------------------- argumanlar
def arguman(zorunlu_kol=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--kol", choices=["repl", "resample"], default=zorunlu_kol, required=zorunlu_kol is None)
    p.add_argument("--k-max", type=int, default=1, help="repl: en cok duzeltme turu")
    p.add_argument("--geri-besleme", default="iz", choices=["iz", "deger", "iz+deger"])
    p.add_argument("--gecmis", default="birikir", choices=["birikir", "taze"],
                   help="repl: birikir (varsayilan; tum turlar sohbette) | taze (tur r>=2 istegi = ilk prompt + yalniz "
                        "tur r-1 ham yaniti + tur r-1 geri beslemesi; H05)")
    p.add_argument("--elestirmen", default="yok", choices=["yok", "gecti"],
                   help="repl (tur 3, H06): yok (varsayilan; bit-bit H04) | gecti = gorunur test ilk gectiginde ve "
                        "kullanilan cagri <= 4 ise tek elestiri + tek revizyon, gorunur kapili geri donus")
    p.add_argument("--test-kaynagi", default="gorunur", choices=["gorunur", "oracle"],
                   help="repl (tur 3, O01): gorunur (varsayilan; bit-bit H04) | oracle = durma ve geri besleme tum "
                        "test_list'ten (ETIKETLI UST SINIR KOLU; sampiyon/K5 disi)")
    p.add_argument("--n-max", type=int, default=2, help="resample: en cok ornek (j=0..n-1)")
    p.add_argument("--kume", default="val", choices=["val", "gelistirme", "test"])
    p.add_argument("--test-kilidi-ac", action="store_true", help="YALNIZ K5: HumanEval test kumesini ac (T-1)")
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--limit", type=int, default=None)
    p.add_argument("--cikti", default=None)
    p.add_argument("--out", default=None)
    p.add_argument("--sicaklik", type=float, default=L.VARSAYILAN_SICAKLIK)
    p.add_argument("--max-token", type=int, default=L.VARSAYILAN_MAX_TOKEN)
    p.add_argument("--isci", type=int, default=8)
    p.add_argument("--zaman-asimi", type=float, default=SB.VARSAYILAN_ZAMAN_ASIMI)
    p.add_argument("--onbellek-okuma-yok", action="store_true")
    p.add_argument("--model-dogrulama-atla", action="store_true")
    a = p.parse_args()
    if zorunlu_kol and a.kol != zorunlu_kol:
        p.error(f"bu giris noktasi yalniz --kol {zorunlu_kol}")
    if a.geri_besleme == "iz+deger":
        a.geri_besleme = "deger"
    if a.kol == "repl" and a.k_max < 1:
        p.error("--k-max >= 1")
    if a.kol == "resample" and a.n_max < 1:
        p.error("--n-max >= 1")
    if a.elestirmen != "yok" or a.test_kaynagi != "gorunur":  # kart kapsami (H06 / O01): yalniz H04 ayari uzerine
        if a.kol != "repl" or a.geri_besleme != "deger" or a.gecmis != "birikir":
            p.error("--elestirmen gecti / --test-kaynagi oracle yalniz --kol repl --geri-besleme deger --gecmis birikir")
        if a.elestirmen != "yok" and a.test_kaynagi != "gorunur":
            p.error("--elestirmen ve --test-kaynagi oracle birlikte kullanilmaz (kart disi)")
    if a.kume == "test" and a.test_kaynagi == "oracle":
        p.error("--test-kaynagi oracle --kume test ile kullanilmaz (O01 kurali 2; k5-plani.md §1)")
    return a


# ----------------------------------------------------------------------------- ana akis
def main(zorunlu_kol=None):
    a = arguman(zorunlu_kol)
    t0 = time.time()
    rd = a.cikti or (str(Path(a.out).parent) if a.out else os.environ.get("RUN_DIR"))
    if not rd:
        print("HATA: --cikti / --out / RUN_DIR yok", flush=True)
        return 2
    run_dir = Path(rd)
    run_dir.mkdir(parents=True, exist_ok=True)
    on = {"val": "val", "gelistirme": "gel", "test": "test"}[a.kume]
    gizli_kume = a.kume == "test"  # T-1: skorlar yalniz test_kilitli.json'a
    atomik_yaz(run_dir / "progress.json", {"adim": 0, "toplam": None, "zaman": simdi(), "durum": "baslatiliyor"})

    try:
        gorevler = G.yukle(a.kume, test_kilidi_ac=a.test_kilidi_ac, limit=a.limit)
    except G.TestKilidi as e:
        print(f"DURDU: {e}", flush=True)
        return 4
    tavan = (a.k_max + 1) if a.kol == "repl" else a.n_max
    egri_n = a.k_max if a.kol == "repl" else a.n_max
    gb_hash = GERI_BESLEME_HASH[a.geri_besleme] if a.kol == "repl" else None
    elestir = a.kol == "repl" and a.elestirmen == "gecti"      # H06
    oracle = a.kol == "repl" and a.test_kaynagi == "oracle"    # O01 (etiketli ust sinir)
    if elestir:
        gb_hash = GERI_BESLEME_HASH["deger+elestiri"]
    elif oracle:
        gb_hash = GERI_BESLEME_HASH["deger@oracle"]
    bl_run, bl = baseline_kaydi(a.seed, a.kume) if a.kume in ("val", "test") else (None, {})
    if gizli_kume and not bl_run:  # T-2: sessiz eslesmesizlik yok
        print(f"HATA: --kume test icin '{BASELINE_VARYANT['test']}' tam kosumu (seed {a.seed}, rc=0) runs/ altinda "
              f"bulunamadi; once k5-a kuyrugu", flush=True)
        return 2
    bl_sicaklik = baseline_sicaklik(bl_run) if gizli_kume else None
    if gizli_kume and bl_sicaklik is None:
        print(f"HATA: esleme kosumunun sicakligi okunamadi: runs/{bl_run}/rakip_config.json", flush=True)
        return 2
    ak = altkumeler()

    kod_dosyalari = {p.name: sha256_dosya(p) for p in sorted((SCRIPTS / "ortak").glob("*.py"))}
    kod_dosyalari |= {str(p.relative_to(VARYANTLAR)).replace("\\", "/"): sha256_dosya(p)
                      for p in sorted(VARYANTLAR.rglob("*.py")) if "__pycache__" not in p.parts}
    cfg = {"baslangic": simdi(), "argumanlar": vars(a), "kol": a.kol, "k_max": a.k_max if a.kol == "repl" else None,
           "n_max": a.n_max if a.kol == "resample" else None, "geri_besleme": a.geri_besleme if a.kol == "repl" else None,
           "gecmis": a.gecmis if a.kol == "repl" else None,
           "GERI_BESLEME_HASH": gb_hash, "geri_besleme_hash_tum": GERI_BESLEME_HASH, "dongu_surum": DONGU_SURUM,
           "geri_besleme_sablonu": GB_SABLON, "geri_besleme_sablonu_deger": GB_SABLON_DEGER,
           "deger_satirlari": DP.DEGER_SABLON + DP.EXPECTED_SATIR + DP.OP_SATIR,
           "cagri_tavani_problem_basina": tavan, "model": L.MODEL, "uc_nokta": L.SOHBET_UC, "sicaklik": a.sicaklik,
           "top_p": L.VARSAYILAN_TOP_P, "max_token": a.max_token, "hiz_siniri": {"rpm": L.RPM_SINIRI, "tpm": L.TPM_SINIRI},
           "isci": a.isci, "sablon_hash": G.SABLON_HASH, "sistem_mesaji": G.SISTEM, "mbpp_sablon": G.MBPP_SABLON,
           "ornek_seed_kurali": "tur/ornek r -> random_seed = seed + 100000*r (G.ornek_seed)", "ortak_surum": ORTAK_SURUM,
           "sandbox_zaman_asimi_sn": a.zaman_asimi, "kume": a.kume, "n_gorev": len(gorevler),
           "veri_sha256": G.veri_sha256(a.kume), "baseline_eslesme_kosumu": bl_run, "kod_sha256": kod_dosyalari,
           "gizli_degerlendirme": "problem dongusu bittikten sonra, her denemenin kodu icin (yalniz skor/egri kaydi)",
           "python": sys.version.split()[0], "platform": platform.platform(), "makine": platform.node(), "cihaz": CIHAZ}
    if a.kol == "repl":
        cfg["elestirmen"] = a.elestirmen
        cfg["test_kaynagi"] = a.test_kaynagi
    if elestir:
        cfg["elestiri"] = {"sistem": ES.ELESTIRMEN_SISTEM, "sablon": ES.ELESTIRMEN_SABLON, "gb_elestiri": ES.GB_ELESTIRI,
                           "verdict_re": ES.VERDICT_RE.pattern, "elestiri_maks": ES.ELESTIRI_MAKS,
                           "tetik": f"gorunur ilk gectiginde kullanilan cagri <= {ES.TETIK_MAKS_CAGRI}",
                           "seed": "elestiri ornek_seed(s,10), revizyon ornek_seed(s,11)",
                           "toplam_cagri_tavani": tavan}
    if oracle:
        cfg["oracle_kolu"] = 1
        cfg["geri_besleme_kaynagi"] = "oracle_gizli"
    if gizli_kume:  # yalniz K5 test kipinde (val config'i degismez)
        cfg["k5_tasima"] = {"plan": "sonuclar/k5-plani.md §2 T-1..T-6", "baseline_sicaklik": bl_sicaklik,
                            "skor_dosyasi": "test_kilitli.json", "metrics_json": "islem + mek_* sayaclari"}
    atomik_yaz(run_dir / "varyant_config.json", cfg)
    print(f"[dongu] kol={a.kol} " + (f"k_max={a.k_max} gb={a.geri_besleme} gb_hash={gb_hash} gecmis={a.gecmis}"
                                      if a.kol == "repl"
                                      else f"n_max={a.n_max}") +
          (" elestirmen=gecti" if elestir else "") + (" test_kaynagi=ORACLE(ust sinir)" if oracle else "") +
          f" | {a.kume}: {len(gorevler)} gorev, seed={a.seed}, baseline={bl_run}", flush=True)

    try:
        ist = L.Istemci(run_dir=run_dir, sicaklik=a.sicaklik, max_token=a.max_token,
                        onbellek_oku=not a.onbellek_okuma_yok, sablon_hash=G.SABLON_HASH)
    except L.AnahtarYok as e:
        print(f"HATA: {e}", flush=True)
        return 2
    if not a.model_dogrulama_atla:
        try:
            mb = ist.model_dogrula(run_dir / "model_bilgisi.json")
            print(f"[dongu] model dogrulandi: {mb['kayit'].get('id')}", flush=True)
        except L.ApiHatasi as e:
            print(f"HATA: model dogrulanamadi: {e}", flush=True)
            ist.kapat()
            return 2

    def cagir(mesajlar, rs, etiket):
        y = ist.sohbet(mesajlar, seed=rs, etiket=etiket)
        u = y["usage"] or {}
        return y, int(u.get("prompt_tokens") or 0), int(u.get("completion_tokens") or 0)

    def isle(gorev):
        tid = gorev["task_id"]
        denemeler, gbler = [], []
        gizli_onbellek = {}
        msgs = G.mesajlar(gorev)
        for r in range(tavan):
            rs = G.ornek_seed(a.seed, r)
            istek = msgs if a.kol == "repl" else G.mesajlar(gorev)
            y, tg, tc = cagir(istek, rs, f"{tid}#{a.kol}{r}")
            kb = G.kod_cikar(y["metin"], gorev)
            onek = G.program_onek(gorev, kb)
            gr = G.gorunur_degerlendir(gorev, onek, a.zaman_asimi)
            denemeler.append({"r": r, "random_seed": rs, "istek_hash": y["istek_hash"], "id": y["id"],
                              "onbellek": y["onbellek"], "finish_reason": y["finish_reason"], "token_girdi": tg,
                              "token_cikti": tc, "yanit": y["metin"], "kod": kb["kod"], "onek": onek,
                              "kod_hash": kod_hash(kb["kod"]), "cikarim_mod": kb["mod"], "tanimli": kb["tanimli"],
                              "gorunur": SB.ozet(gr), "gorunur_gecti": gr["sinif"] == "pass",
                              "mesaj_sayisi": len(istek)})  # yalniz bellekte; problemler.jsonl'a yazilmaz
            if oracle:  # O01: durma = gizli (skorla ayni fonksiyon); gorunur kipte bu dal HIC calismaz
                gz = gizli_onbellek[onek] if onek in gizli_onbellek else G.gizli_degerlendir(gorev, onek, a.zaman_asimi)
                gizli_onbellek[onek] = gz
                dur = gz["sinif"] == "pass"
            else:
                dur = gr["sinif"] == "pass"
            if dur or r == tavan - 1:
                break
            if a.kol == "repl":
                if oracle:
                    mesaj, bilgi, t_ind = oracle_geri_besleme(gorev, gr, gz, onek, a.geri_besleme, a.zaman_asimi)
                    bilgi = {**bilgi, "test_indeksi": t_ind}
                else:
                    mesaj, bilgi = geri_besleme(gorev, gr, onek, a.geri_besleme, a.zaman_asimi)
                bos = not (y["metin"] or "").strip()
                ek_msj = [{"role": "assistant", "content": y["metin"] if not bos else BOS_YANIT_IKAME},
                          {"role": "user", "content": mesaj}]
                # birikir (varsayilan): tum gecmis; taze (H05): ilk prompt + yalniz son yanit + son geri besleme
                msgs = (G.mesajlar(gorev) + ek_msj) if a.gecmis == "taze" else (msgs + ek_msj)
                gbler.append({"task_id": tid, "tur": r + 1, "gorunur_sinif": gr["sinif"],
                              "gorunur_hata_turu": gr.get("hata_turu"), "mesaj": mesaj, "mesaj_hash": kod_hash(mesaj),
                              "sizinti": sizinti_say(gorev, mesaj), "bos_yanit_ikame": bos, **bilgi})
        # --- H06: gorunur-gecti sonrasi tek elestiri + tek revizyon (YALNIZ problem metni + gorunur test + aday kod;
        #     gizli sonuc bu blokta HENUZ hesaplanmamistir ve tetige/mesaja/secime giremez)
        ek = None
        if elestir:
            onceki = denemeler[-1]
            ek = {"tetik": False, "karar": None, "secim": None, "sizinti": 0, "cagri": []}
            if onceki["gorunur_gecti"] and len(denemeler) <= min(ES.TETIK_MAKS_CAGRI, tavan - 2):
                ek["tetik"] = True
                e_ist = [{"role": "system", "content": ES.ELESTIRMEN_SISTEM},
                         {"role": "user", "content": ES.ELESTIRMEN_SABLON.format(problem=G.mesajlar(gorev)[1]["content"],
                                                                               kod=onceki["kod"])}]
                ye, tge, tce = cagir(e_ist, G.ornek_seed(a.seed, ES.ELESTIRI_SEED_J), f"{tid}#elestiri")
                karar, elestiri = ES.ayristir(ye["metin"])
                ek["cagri"].append({"tur": "elestiri", "istek_hash": ye["istek_hash"], "id": ye["id"],
                                    "onbellek": ye["onbellek"], "finish_reason": ye["finish_reason"],
                                    "token_girdi": tge, "token_cikti": tce, "mesaj_sayisi": len(e_ist)})
                ek.update({"karar": karar, "elestiri": elestiri, "elestiri_hash": kod_hash(elestiri or ""),
                           "elestiri_ham": ye["metin"], "elestiri_istem": e_ist[1]["content"]})
                ek["sizinti"] += sizinti_say(gorev, e_ist[1]["content"]) + sizinti_say(gorev, ye["metin"] or "")
                if karar == "DEFECT":
                    rmsg = ES.GB_ELESTIRI.format(elestiri=elestiri, entry_point=gorev["entry_point"])
                    bos = not (onceki["yanit"] or "").strip()
                    r_ist = msgs + [{"role": "assistant", "content": onceki["yanit"] if not bos else BOS_YANIT_IKAME},
                                    {"role": "user", "content": rmsg}]
                    rs2 = G.ornek_seed(a.seed, ES.REVIZYON_SEED_J)
                    yr, tgr, tcr = cagir(r_ist, rs2, f"{tid}#revizyon")
                    kb2 = G.kod_cikar(yr["metin"], gorev)
                    onek2 = G.program_onek(gorev, kb2)
                    gr2 = G.gorunur_degerlendir(gorev, onek2, a.zaman_asimi)
                    ek["cagri"].append({"tur": "revizyon", "istek_hash": yr["istek_hash"], "id": yr["id"],
                                        "onbellek": yr["onbellek"], "finish_reason": yr["finish_reason"],
                                        "token_girdi": tgr, "token_cikti": tcr, "mesaj_sayisi": len(r_ist)})
                    ek["revizyon"] = {"r": "revizyon", "random_seed": rs2, "istek_hash": yr["istek_hash"], "id": yr["id"],
                                      "onbellek": yr["onbellek"], "finish_reason": yr["finish_reason"],
                                      "token_girdi": tgr, "token_cikti": tcr, "yanit": yr["metin"], "kod": kb2["kod"],
                                      "onek": onek2, "kod_hash": kod_hash(kb2["kod"]), "cikarim_mod": kb2["mod"],
                                      "tanimli": kb2["tanimli"], "gorunur": SB.ozet(gr2),
                                      "gorunur_gecti": gr2["sinif"] == "pass", "mesaj_sayisi": len(r_ist)}
                    ek["revizyon_mesaj"] = rmsg
                    ek["sizinti"] += sizinti_say(gorev, rmsg)
                    # SECIM (yalniz gorunur): revize gorunuru gecerse revize, aksi her durumda onceki (H04) kod
                    ek["secim"] = "revize" if gr2["sinif"] == "pass" else "onceki"
        # --- dongu bitti: gizli degerlendirme (yalniz skor; mesajlara HIC girmez)
        for d in denemeler + ([ek["revizyon"]] if ek and "revizyon" in ek else []):
            if d["onek"] not in gizli_onbellek:
                gizli_onbellek[d["onek"]] = G.gizli_degerlendir(gorev, d["onek"], a.zaman_asimi)
            gz = gizli_onbellek[d["onek"]]
            d["gizli"] = SB.ozet(gz, iz_n=800)
            d["gizli_gecti"] = gz["sinif"] == "pass"
        return tid, denemeler, gbler, ek

    sonuc, api_hata, fatal = {}, [], None
    gmap0 = {g["task_id"]: g for g in gorevler}
    ekler = {}  # H06: task_id -> elestiri/revizyon kaydi (varsayilan kipte bos kalir)

    def nihai_d(tid):
        """Nihai secilmis deneme: H06'da secim == revize ise revizyon, aksi (ve varsayilan kipte) dongunun son denemesi."""
        e = ekler.get(tid)
        if e and e.get("secim") == "revize":
            return e["revizyon"]
        return sonuc[tid][0][-1]

    def v_durus_d(den):
        """O01: H04'un durma noktasi = ilk gorunur-pass denemesi (yoksa son deneme)."""
        return next((d for d in den if d["gorunur_gecti"]), den[-1])

    def toplam_cagri(tid):
        e = ekler.get(tid)
        return len(sonuc[tid][0]) + (len(e["cagri"]) if e else 0)

    gecen = 0
    pf = open(run_dir / "preds.jsonl", "w", encoding="utf-8")
    gf = open(run_dir / "geri_besleme.jsonl", "w", encoding="utf-8")
    ef = open(run_dir / "elestiri.jsonl", "w", encoding="utf-8") if elestir else None
    with ThreadPoolExecutor(max_workers=max(1, a.isci)) as ex:
        fut = {ex.submit(isle, g): g["task_id"] for g in gorevler}
        for f in as_completed(fut):
            tid = fut[f]
            if f.cancelled():
                continue
            try:
                _, den, gbs, ek_ = f.result()
            except L.ApiHatasi as e:
                api_hata.append({"task_id": tid, "hata": str(e)[:300]})
                print(f"[dongu] API HATASI {tid}: {str(e)[:200]}", flush=True)
                if len(api_hata) >= 3:
                    for x in fut:
                        x.cancel()
                continue
            except Exception:
                fatal = traceback.format_exc()[-2000:]
                print(f"[dongu] BEKLENMEYEN HATA {tid}:\n{fatal}", flush=True)
                for x in fut:
                    x.cancel()
                continue
            sonuc[tid] = (den, gbs)
            for d in den:
                pf.write(json.dumps({"task_id": tid, "tur": d["r"], "random_seed": d["random_seed"],
                                     "istek_hash": d["istek_hash"], "id": d["id"], "yanit": d["yanit"],
                                     "kod": d["kod"], "program_onek": d["onek"]}, ensure_ascii=False) + "\n")
            for gb in gbs:
                gf.write(json.dumps(gb, ensure_ascii=False) + "\n")
            if ek_ is not None:
                ekler[tid] = ek_
                if ek_["tetik"]:
                    gf.write(json.dumps({"task_id": tid, "tur": "elestiri", "karar": ek_["karar"],
                                         "elestiri_hash": ek_["elestiri_hash"], "mesaj": ek_["elestiri_istem"],
                                         "mesaj_hash": kod_hash(ek_["elestiri_istem"]),
                                         "sizinti": sizinti_say(gmap0[tid], ek_["elestiri_istem"]),
                                         "secim": ek_["secim"]}, ensure_ascii=False) + "\n")
                    ef.write(json.dumps({"task_id": tid, "karar": ek_["karar"], "elestiri_hash": ek_["elestiri_hash"],
                                         "elestiri": ek_["elestiri"], "ham": ek_["elestiri_ham"],
                                         **{k: ek_["cagri"][0][k] for k in ("istek_hash", "id", "onbellek",
                                                                            "finish_reason", "token_girdi",
                                                                            "token_cikti")}},
                                        ensure_ascii=False) + "\n")
                    ef.flush()
                if "revizyon" in ek_:
                    rv = ek_["revizyon"]
                    gf.write(json.dumps({"task_id": tid, "tur": "revizyon", "karar": ek_["karar"],
                                         "elestiri_hash": ek_["elestiri_hash"], "mesaj": ek_["revizyon_mesaj"],
                                         "mesaj_hash": kod_hash(ek_["revizyon_mesaj"]),
                                         "sizinti": sizinti_say(gmap0[tid], ek_["revizyon_mesaj"]),
                                         "secim": ek_["secim"], "revize_gorunur_sinif": rv["gorunur"]["sinif"],
                                         "revize_kod_hash": rv["kod_hash"], "onceki_kod_hash": den[-1]["kod_hash"]},
                                        ensure_ascii=False) + "\n")
                    pf.write(json.dumps({"task_id": tid, "tur": "revizyon", "random_seed": rv["random_seed"],
                                         "istek_hash": rv["istek_hash"], "id": rv["id"], "yanit": rv["yanit"],
                                         "kod": rv["kod"], "program_onek": rv["onek"]}, ensure_ascii=False) + "\n")
            pf.flush()
            gf.flush()
            gecen += 1 if nihai_d(tid)["gizli_gecti"] else 0
            n = len(sonuc)
            pr = {"adim": n, "toplam": len(gorevler), "api_cagri": ist.sayac["api_cagri"],
                  "onbellek_isabet": ist.sayac["onbellek_isabet"], "yeniden_deneme": ist.sayac["yeniden_deneme"]}
            if not gizli_kume:  # T-1: test kumesinde anlik skor yazilmaz (rakip_kos.py 212-216 deseni)
                pr[f"{on}_pass1_anlik"] = round(gecen / n, 4)
            pr["zaman"] = simdi()
            atomik_yaz(run_dir / "progress.json", pr)
            if n % 10 == 0 or n == len(gorevler):
                print(f"[dongu] {n}/{len(gorevler)}" + ("" if gizli_kume else f" pass1_anlik={gecen / n:.3f}") +
                      f" cagri={ist.sayac['cagri']} "
                      f"api={ist.sayac['api_cagri']} onbellek={ist.sayac['onbellek_isabet']} "
                      f"token={ist.sayac['token_girdi']}+{ist.sayac['token_cikti']} {time.time() - t0:.0f}s", flush=True)
    pf.close()
    gf.close()
    if ef:
        ef.close()
    sayac = dict(ist.sayac)
    ist.kapat()
    sure = time.time() - t0

    if api_hata or fatal or len(sonuc) != len(gorevler):
        atomik_yaz(run_dir / "metrics_eksik.json", {"tamamlanan": len(sonuc), "toplam": len(gorevler),
                                                     "api_hatalari": api_hata, "beklenmeyen_hata": fatal,
                                                     "sayac": sayac, "sure_sn": round(sure, 1)})
        print(f"[dongu] TAMAMLANMADI {len(sonuc)}/{len(gorevler)}; metrics.json YAZILMADI.", flush=True)
        return 5 if fatal else 3

    # ------------------------------------------------------------------ problem kayitlari
    gmap = {g["task_id"]: g for g in gorevler}
    satirlar = []
    for g in gorevler:
        den, gbs = sonuc[g["task_id"]]
        son = nihai_d(g["task_id"])  # varsayilan kipte = den[-1]
        satirlar.append({"task_id": g["task_id"], "ornek": 0, "seed": a.seed, "kol": a.kol, "n_cagri": len(den),
                         "sinif": son["gizli"]["sinif"], "hata_turu": son["gizli"].get("hata_turu"),
                         "hata_mesaji": (son["gizli"].get("hata_mesaji") or "")[:300], "gizli_gecti": son["gizli_gecti"],
                         "gorunur_gecti": son["gorunur_gecti"], "kod": son["kod"], "gizli": son["gizli"],
                         "gorunur": son["gorunur"],
                         "ilk_pas": {"kod_hash": den[0]["kod_hash"], "istek_hash": den[0]["istek_hash"],
                                     "onbellek": den[0]["onbellek"], "gizli_gecti": den[0]["gizli_gecti"],
                                     "gorunur_gecti": den[0]["gorunur_gecti"]},
                         "denemeler": [{k: d[k] for k in ("r", "random_seed", "istek_hash", "onbellek", "finish_reason",
                                                          "token_girdi", "token_cikti", "kod_hash", "cikarim_mod",
                                                          "gorunur_gecti", "gizli_gecti")} |
                                       {"gorunur_sinif": d["gorunur"]["sinif"], "gorunur_hata_turu": d["gorunur"]["hata_turu"],
                                        "gizli_sinif": d["gizli"]["sinif"]} for d in den],
                         "geri_besleme_hash": [gb["mesaj_hash"] for gb in gbs]})
        if oracle:
            satirlar[-1]["geri_besleme_test_indeksi"] = [gb["test_indeksi"] for gb in gbs]
            vd = v_durus_d(den)
            satirlar[-1]["v_durus"] = {"r": vd["r"], "kod_hash": vd["kod_hash"], "gorunur_gecti": vd["gorunur_gecti"],
                                       "gizli_gecti": vd["gizli_gecti"], "gizli_sinif": vd["gizli"]["sinif"]}
        if elestir:
            e = ekler[g["task_id"]]
            rv = e.get("revizyon")
            satirlar[-1]["elestiri"] = {
                "tetik": e["tetik"], "karar": e["karar"], "secim": e["secim"], "elestiri_hash": e.get("elestiri_hash"),
                "n_cagri_toplam": toplam_cagri(g["task_id"]), "sizinti": e["sizinti"],
                "onceki_kod_hash": den[-1]["kod_hash"], "onceki_gizli_gecti": den[-1]["gizli_gecti"],
                "onceki_gorunur_gecti": den[-1]["gorunur_gecti"],
                "cagrilar": e["cagri"],
                "revizyon": ({k: rv[k] for k in ("kod_hash", "cikarim_mod", "gorunur_gecti", "gizli_gecti")} |
                             {"gorunur_sinif": rv["gorunur"]["sinif"], "gizli_sinif": rv["gizli"]["sinif"],
                              "kod": rv["kod"]}) if rv else None}
    with open(run_dir / "problemler.jsonl", "w", encoding="utf-8") as f:
        for r in satirlar:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # ------------------------------------------------------------------ metrikler
    n_p = len(gorevler)
    son = [nihai_d(g["task_id"]) for g in gorevler]  # varsayilan kipte = dongunun son denemesi
    ilk = [sonuc[g["task_id"]][0][0] for g in gorevler]
    tum_den = [d for g in gorevler for d in sonuc[g["task_id"]][0]]
    rev_den = [ekler[g["task_id"]]["revizyon"] for g in gorevler
               if g["task_id"] in ekler and "revizyon" in ekler[g["task_id"]]]  # H06 disinda bos
    tum_gb = [gb for g in gorevler for gb in sonuc[g["task_id"]][1]]
    oran = M.sinif_oranlari([d["gizli"]["sinif"] for d in son])
    m = {f"{on}_pass1": round(sum(d["gizli_gecti"] for d in son) / n_p, 6),
         f"{on}_syntax_orani": round(oran["syntax_error"], 6), f"{on}_runtime_orani": round(oran["runtime_error"], 6),
         f"{on}_assertion_orani": round(oran["assertion_fail"], 6), f"{on}_timeout_orani": round(oran["timeout"], 6),
         f"{on}_gorunur_pass": round(sum(d["gorunur_gecti"] for d in son) / n_p, 6),
         # MBPP: gorunur ⊂ gizli -> hicbir denemede gizli-gecti ∧ gorunur-kaldi olamaz (tum denemeler uzerinden).
         # HumanEval (T-6): docstring ornegi check()'te olmayabilir, > 0 mesrudur; yalniz test_kilitli.json'da sayilir.
         f"{on}_gizli_gecti_gorunur_kaldi_sayisi": sum(1 for d in tum_den + rev_den
                                                       if d["gizli_gecti"] and not d["gorunur_gecti"])}
    gp = [d for d in son if d["gorunur_gecti"]]
    if gp:
        m[f"{on}_gorunur_gecti_gizli_kaldi_orani"] = round(sum(1 for d in gp if not d["gizli_gecti"]) / len(gp), 6)

    # ilk pas = baseline kaniti
    m[f"{on}_ilk_pas_pass1"] = round(sum(d["gizli_gecti"] for d in ilk) / n_p, 6)
    m[f"{on}_ilk_pas_onbellek_orani"] = round(sum(d["onbellek"] for d in ilk) / n_p, 6)
    if bl:
        ids = [g["task_id"] for g in gorevler]
        m[f"{on}_ilk_pas_eslesme_orani"] = round(sum(1 for t, d in zip(ids, ilk) if t in bl and
                                                     bl[t]["kod"] == d["kod"]) / n_p, 6)
        m[f"{on}_ilk_pas_istek_eslesme_orani"] = round(sum(1 for t, d in zip(ids, ilk) if t in bl and
                                                           bl[t]["istek_hash"] == d["istek_hash"]) / n_p, 6)
        m[f"{on}_ilk_pas_gizli_eslesme_orani"] = round(sum(1 for t, d in zip(ids, ilk) if t in bl and
                                                           bl[t].get("gizli_gecti") == d["gizli_gecti"]) / n_p, 6)
        m[f"{on}_baseline_ayni_alt_kume_pass1"] = round(sum(1 for t in ids if bl.get(t, {}).get("gizli_gecti")) / n_p, 6)

    # cagri / butce
    # toplam_cagri: varsayilan kipte = len(denemeler); H06'da elestiri + revizyon dahil (kart: toplam tavan 6)
    ek = sum(toplam_cagri(g["task_id"]) - 1 for g in gorevler)
    m[f"{on}_ek_cagri_sayisi"] = ek
    m[f"{on}_butce_asimi_sayisi"] = sum(1 for g in gorevler if toplam_cagri(g["task_id"]) > tavan)
    m[f"{on}_geri_besleme_sayisi"] = len(tum_gb)
    m[f"{on}_geri_besleme_gizli_sizinti_sayisi"] = sum(gb["sizinti"] for gb in tum_gb)
    m[f"{on}_bos_yanit_ikame_sayisi"] = sum(1 for gb in tum_gb if gb.get("bos_yanit_ikame"))
    if a.kol == "repl" and a.geri_besleme == "deger":
        den_ = [gb for gb in tum_gb if gb["deger_denendi"]]
        if den_:  # payda 0 ise (assertion-fail geri beslemesi yok) kapsam tanimsiz -> yazilmaz
            m[f"{on}_h02_deger_kapsami"] = round(sum(gb["deger_eklendi"] for gb in den_) / len(den_), 6)
        m[f"{on}_h02_deger_denenen"] = len(den_)

    # onarim (ilk pas gorunur-fail olanlar)
    gf_ = [(g, sonuc[g["task_id"]][0]) for g in gorevler if not sonuc[g["task_id"]][0][0]["gorunur_gecti"]]
    m[f"{on}_ilk_pas_gorunur_fail_sayisi"] = len(gf_)
    if gf_:
        m[f"{on}_onarim_orani"] = round(sum(nihai_d(g["task_id"])["gizli_gecti"] for g, _ in gf_) / len(gf_), 6)
        m[f"{on}_onarim_gorunur_orani"] = round(sum(nihai_d(g["task_id"])["gorunur_gecti"] for g, _ in gf_) / len(gf_), 6)
        gor_on = [(g, den) for g, den in gf_ if nihai_d(g["task_id"])["gorunur_gecti"]]
        if gor_on:
            m[f"{on}_onarim_uydurma_orani"] = round(sum(1 for g, _ in gor_on if not nihai_d(g["task_id"])["gizli_gecti"]) / len(gor_on), 6)
            m[f"{on}_onarim_sabit_kod_orani"] = round(sum(1 for g, _ in gor_on if sabit_kod_mu(g, nihai_d(g["task_id"])["kod"]))
                                                      / len(gor_on), 6)

        def sinif_adi(d):
            s, t = d["gorunur"]["sinif"], d["gorunur"]["hata_turu"]
            if s == "assertion_fail":
                return "assertion"
            if s == "runtime_error" and t == "NameError":
                return "nameerror"
            if s == "runtime_error" and t == "TypeError":
                return "typeerror"
            return "diger"
        for s in ("assertion", "nameerror", "typeerror", "diger"):
            grp = [g for g, den in gf_ if sinif_adi(den[0]) == s]
            m[f"{on}_onarim_n_{s}"] = len(grp)
            if grp:
                m[f"{on}_onarim_orani_{s}"] = round(sum(nihai_d(g["task_id"])["gizli_gecti"] for g in grp) / len(grp), 6)
    if a.kol == "repl":
        duz = [(den[i - 1]["kod_hash"], den[i]["kod_hash"]) for g in gorevler for den in [sonuc[g["task_id"]][0]]
               for i in range(1, len(den))]
        if duz:
            m[f"{on}_tekrar_kod_orani"] = round(sum(1 for x, y in duz if x == y) / len(duz), 6)
        if a.gecmis == "taze":  # YALNIZ taze kipte (H05 karti); birikir kipte anahtar yazilmaz
            ms2 = [d["mesaj_sayisi"] for d in tum_den if d["r"] >= 1]
            if ms2:  # tur>=2 istegi yoksa tanimsiz -> yazilmaz
                m[f"{on}_taze_maks_mesaj_sayisi"] = max(ms2)
    for ad, ids in ak.items():
        sec = [g for g in gorevler if g["task_id"] in ids]
        m[f"{on}_{ad}_n"] = len(sec)
        m[f"{on}_{ad}_cozulen"] = sum(1 for g in sec if nihai_d(g["task_id"])["gizli_gecti"])

    # onek egrileri: repl k=1..k_max (tur sayisi), resample n=1..n_max (ornek sayisi)
    harf = "k" if a.kol == "repl" else "n"
    for e in range(1, egri_n + 1):
        idx = e if a.kol == "repl" else e - 1
        sec = [sonuc[g["task_id"]][0][:idx + 1] for g in gorevler]
        m[f"{on}_pass1_{harf}{e}"] = round(sum(s[-1]["gizli_gecti"] for s in sec) / n_p, 6)
        m[f"cagri_per_problem_{harf}{e}"] = round(sum(len(s) for s in sec) / n_p, 6)
        m[f"token_per_problem_{harf}{e}"] = round(sum(d["token_girdi"] + d["token_cikti"] for s in sec for d in s) / n_p, 2)

    # ------------------------------------------------------------------ H06 (yalniz --elestirmen gecti)
    if elestir:
        ids = [g["task_id"] for g in gorevler]
        E = [ekler[t] for t in ids]
        onc = {t: sonuc[t][0][-1] for t in ids}  # elestiri oncesi (= H04) son deneme
        tet = [t for t in ids if ekler[t]["tetik"]]
        rev = [t for t in ids if "revizyon" in ekler[t]]
        kab = [t for t in rev if ekler[t]["secim"] == "revize"]
        kar = Counter(ekler[t]["karar"] for t in tet)
        gp_n = sum(1 for t in ids if onc[t]["gorunur_gecti"])
        m[f"{on}_pass1_elestiri_oncesi"] = round(sum(onc[t]["gizli_gecti"] for t in ids) / n_p, 6)
        m[f"{on}_elestiri_tetiklenen"] = len(tet)
        if gp_n:
            m[f"{on}_elestiri_tetiklenme_orani"] = round(len(tet) / gp_n, 6)
        if tet:
            m[f"{on}_elestiri_kusur_orani"] = round((kar["DEFECT"] + kar["bos_kusur"]) / len(tet), 6)
            m[f"{on}_elestiri_ayristirilamadi_orani"] = round(kar["ayristirilamadi"] / len(tet), 6)
        m[f"{on}_elestiri_ok_sayisi"] = kar["OK"]
        m[f"{on}_elestiri_defect_sayisi"] = kar["DEFECT"]
        m[f"{on}_elestiri_bos_kusur_sayisi"] = kar["bos_kusur"]
        m[f"{on}_elestiri_ayristirilamadi_sayisi"] = kar["ayristirilamadi"]
        m[f"{on}_elestiri_revizyon_sayisi"] = len(rev)
        if rev:
            m[f"{on}_elestiri_degismeyen_orani"] = round(
                sum(1 for t in rev if ekler[t]["revizyon"]["kod_hash"] == onc[t]["kod_hash"]) / len(rev), 6)
        m[f"{on}_elestiri_kabul_sayisi"] = len(kab)
        # gorunur regresyon = revize gorunuru kaybetti -> onceki koda geri donuldu
        m[f"{on}_elestiri_gorunur_regresyon_sayisi"] = sum(1 for t in rev if not ekler[t]["revizyon"]["gorunur_gecti"])
        m[f"{on}_elestiri_geri_donus_ihlali"] = sum(1 for t in ids if onc[t]["gorunur_gecti"]
                                                   and not nihai_d(t)["gorunur_gecti"])
        m[f"{on}_elestiri_bozulan_dogru_sayisi"] = sum(1 for t in ids if onc[t]["gizli_gecti"]
                                                      and not nihai_d(t)["gizli_gecti"])
        m[f"{on}_elestiri_duzelten_sayisi"] = sum(1 for t in ids if not onc[t]["gizli_gecti"]
                                                 and nihai_d(t)["gizli_gecti"])
        m[f"{on}_elestiri_gizli_sizinti_sayisi"] = sum(e["sizinti"] for e in E)
        m[f"{on}_elestiri_toplam_cagri_maks"] = max(toplam_cagri(t) for t in ids)
        m[f"{on}_dongu_onbellek_disi_sayisi"] = sum(1 for d in tum_den if not d["onbellek"])
        ec = [c for e in E for c in e["cagri"]]
        m["cagri_per_problem_elestiri"] = round(len(ec) / n_p, 6)
        m["token_per_problem_elestiri"] = round(sum(c["token_girdi"] + c["token_cikti"] for c in ec) / n_p, 2)
        m[f"{on}_elestiri_kesik_yanit_sayisi"] = sum(1 for c in ec if c["finish_reason"] == "length")
        # KOSUM SONRASI analiz (gizli sonuc hicbir karara girmedi; yalniz rapor): ablasyon (a) + isabet
        m[f"{on}_pass1_geri_donussuz"] = round(sum((ekler[t]["revizyon"] if t in rev else onc[t])["gizli_gecti"]
                                                   for t in ids) / n_p, 6)
        dfc = [t for t in tet if ekler[t]["karar"] in ("DEFECT", "bos_kusur")]
        if dfc:
            m[f"{on}_elestiri_kesinlik"] = round(sum(1 for t in dfc if not onc[t]["gizli_gecti"]) / len(dfc), 6)
        kn = [t for t in ids if onc[t]["gorunur_gecti"] and not onc[t]["gizli_gecti"]]
        m[f"{on}_elestiri_kor_nokta_n"] = len(kn)
        if kn:
            m[f"{on}_elestiri_kor_nokta_duyarlilik"] = round(sum(1 for t in kn if t in dfc) / len(kn), 6)
        m[f"{on}_kor_nokta_orani"] = round(sum(1 for d in son if d["gorunur_gecti"] and not d["gizli_gecti"]) / n_p, 6)

    # ------------------------------------------------------------------ O01 (yalniz --test-kaynagi oracle; ust sinir)
    if oracle:
        ids = [g["task_id"] for g in gorevler]
        vd = {t: v_durus_d(sonuc[t][0]) for t in ids}
        m["oracle_kolu"] = 1
        m[f"{on}_pass1_v_durus"] = round(sum(vd[t]["gizli_gecti"] for t in ids) / n_p, 6)
        kn = [t for t in ids if vd[t]["gorunur_gecti"] and not vd[t]["gizli_gecti"]]
        on_ = [t for t in kn if nihai_d(t)["gizli_gecti"]]
        m[f"{on}_oracle_kor_nokta_n"] = len(kn)
        m[f"{on}_oracle_kor_nokta_onarilan"] = len(on_)
        m[f"{on}_oracle_gizli_geri_besleme_sayisi"] = sum(1 for gb in tum_gb if gb.get("test_indeksi", 0) >= 1)
        m[f"{on}_oracle_tekil_uyumsuz_sayisi"] = sum(1 for gb in tum_gb if gb.get("test_indeksi") == -1)
        m[f"{on}_oracle_kaybedilen_sayisi"] = sum(1 for t in ids if vd[t]["gizli_gecti"] and not nihai_d(t)["gizli_gecti"])
        m[f"{on}_oracle_kazanilan_kor_nokta_disi"] = sum(1 for t in ids if not vd[t]["gizli_gecti"]
                                                         and nihai_d(t)["gizli_gecti"] and t not in kn)

        def tum_literaller(g):
            out = []
            for tt in g["gizli_testler"]:
                out += DP.gorunur_literaller(tt, g["entry_point"])
            return list(dict.fromkeys(out))

        def sabit_tum(g, kod):
            lits = tum_literaller(g)
            try:
                norm = ast.unparse(ast.parse(kod))
            except (SyntaxError, ValueError, RecursionError):
                norm = ""
            return any(s in kod or (norm and s in norm) for s in lits)
        if on_:
            m[f"{on}_oracle_sabit_kod_orani"] = round(sum(1 for t in on_ if sabit_tum(gmap[t], nihai_d(t)["kod"]))
                                                      / len(on_), 6)
        for s_ in ("assertion_fail", "runtime_error", "timeout", "syntax_error"):
            grp = [t for t in kn if vd[t]["gizli"]["sinif"] == s_]
            kisa = s_.split("_")[0]
            m[f"{on}_oracle_kor_nokta_n_{kisa}"] = len(grp)
            m[f"{on}_oracle_kor_nokta_onarilan_{kisa}"] = sum(1 for t in grp if nihai_d(t)["gizli_gecti"])
        for t_ in ("MBPP/143", "MBPP/438"):
            if t_ in gmap:
                m[f"{on}_oracle_{t_.replace('/', '').lower()}_cozulen"] = int(nihai_d(t_)["gizli_gecti"])

    islem = {"cagri_sayisi": sayac["cagri"], "api_cagri_sayisi": sayac["api_cagri"],
             "onbellek_isabet": sayac["onbellek_isabet"], "toplam_token_girdi": sayac["token_girdi"],
             "toplam_token_cikti": sayac["token_cikti"], "api_token_girdi": sayac["api_token_girdi"],
             "api_token_cikti": sayac["api_token_cikti"], "yeniden_deneme": sayac["yeniden_deneme"],
             "kesik_yanit_sayisi": sayac["kesik_yanit"],
             "kesik_yanit_orani": round(sayac["kesik_yanit"] / max(1, sayac["cagri"]), 6),
             "model_uyusmazlik": sayac["model_uyusmazlik"], "cagri_per_problem": round(sayac["cagri"] / n_p, 6),
             "cagri_tavani": tavan, "token_per_problem": round((sayac["token_girdi"] + sayac["token_cikti"]) / n_p, 2),
             "maks_girdi_token": max([d["token_girdi"] for d in tum_den] +
                                     [c["token_girdi"] for e in ekler.values() for c in e["cagri"]], default=0),
             "sn_per_problem": round(sure / n_p, 4),
             "ort_api_gecikme_sn": round(sayac["gecikme_toplam_sn"] / sayac["api_cagri"], 3) if sayac["api_cagri"] else 0.0,
             "n_problem": n_p, "egitim_sure_sn": round(sure, 1), "cihaz": CIHAZ, "model": L.MODEL,
             "prompt_sablon_hash": G.SABLON_HASH, "geri_besleme_hash": gb_hash or "yok", "kol": a.kol,
             "k_max": a.k_max if a.kol == "repl" else 0, "n_max": a.n_max if a.kol == "resample" else 0, "kume": a.kume}
    if a.kol == "repl":
        islem["gecmis_politikasi"] = a.gecmis  # H05 karti uygulama notu (dize; sayisal kurallara girmez)
    if elestir:
        islem["elestirmen"] = a.elestirmen
    if oracle:
        islem["geri_besleme_kaynagi"] = "oracle_gizli"  # O01 karti: ORACLE etiketli ust sinir kolu
    if gizli_kume:  # T-1: HumanEval'de gorunur testsiz problemler var (35/164) -> iki alt grup + n
        var_g = [g for g in gorevler if g["gorunur_testler"]]
        yok_g = [g for g in gorevler if not g["gorunur_testler"]]

        def alt_p(gs):
            return round(sum(nihai_d(g["task_id"])["gizli_gecti"] for g in gs) / len(gs), 6) if gs else None
        alt_grup = {"gorunur_testi_var": alt_p(var_g), "gorunur_testi_yok": alt_p(yok_g),
                    "gorunur_testi_var_n": len(var_g), "gorunur_testi_yok_n": len(yok_g)}
    else:
        alt_grup = {"gorunur_testi_var": m[f"{on}_pass1"], "gorunur_testi_var_n": n_p}
    hata = {"gizli_son": Counter(f"{d['gizli']['sinif']}:{d['gizli']['hata_turu']}" if d["gizli"]["sinif"] != "pass"
                                 else "pass" for d in son),
            "gorunur_ilk": Counter(f"{d['gorunur']['sinif']}:{d['gorunur']['hata_turu']}" if d["gorunur"]["sinif"] != "pass"
                                   else "pass" for d in ilk),
            "geri_besleme_gorunur_sinif": Counter(gb["gorunur_sinif"] for gb in tum_gb),
            "h02_prob_durum": Counter((gb.get("prob") or {}).get("durum", "-") for gb in tum_gb if gb["deger_denendi"]),
            "cagri_sayisi_dagilimi": Counter(str(len(sonuc[g["task_id"]][0])) for g in gorevler),
            "finish_reason": Counter(str(d["finish_reason"]) for d in tum_den)}
    mek = mek_sayaclari(m, on, ayni_sicaklik=bl_sicaklik == a.sicaklik) if gizli_kume else {}
    metrics, kilitli, hata_dosya = cikti_ayir(m, islem, alt_grup, {k: dict(v) for k, v in hata.items()}, mek,
                                              gizli_kume)
    atomik_yaz(run_dir / "hata_ozeti.json", hata_dosya)
    assert not any(k.startswith("test_") for k in metrics), "test_* anahtari metrics.json'a yazilmaz"
    if kilitli is not None:  # K5: skorlar ayri dosyada (M4); kosum bitip kapi GECTI demeden kimse okumaz
        atomik_yaz(run_dir / "test_kilitli.json", {**kilitli, "yazilma": simdi()})
    hedef = Path(a.out) if a.out else run_dir / "metrics.json"
    atomik_yaz(hedef, metrics)
    atomik_yaz(run_dir / "progress.json", {**json.loads((run_dir / "progress.json").read_text(encoding="utf-8")),
                                           "durum": "bitti", "zaman": simdi()})
    if gizli_kume:
        print(f"[dongu] BITTI {sure:.0f}s (test; skor test_kilitli.json'da): cagri/problem={islem['cagri_per_problem']} "
              f"api={sayac['api_cagri']} " + " ".join(f"{k}={v}" for k, v in mek.items()), flush=True)
        return 0
    print(f"[dongu] BITTI {sure:.0f}s: {on}_pass1={m[f'{on}_pass1']} ilk_pas={m[f'{on}_ilk_pas_pass1']} "
          f"eslesme={m.get(f'{on}_ilk_pas_eslesme_orani')} cagri/problem={islem['cagri_per_problem']} "
          f"sizinti={m[f'{on}_geri_besleme_gizli_sizinti_sayisi']} api={sayac['api_cagri']}", flush=True)
    return 0


# ----------------------------------------------------------------------------- K5 cikti ayrimi (T-1; saf fonksiyonlar)
MEK_ANAHTARLARI = ("geri_besleme_gizli_sizinti_sayisi", "butce_asimi_sayisi", "h02_deger_kapsami", "ek_cagri_sayisi")


def mek_sayaclari(m: dict, on: str, ayni_sicaklik: bool) -> dict:
    """k5-plani.md §4 mek_* = skor bilgisi tasimayan mekanik sayaclar (gizli sonuc icermez). Ilk pas istek eslesmesi,
    esleme kosumuyla AYNI sicaklikta beklenen 1.0'dir; farkli sicaklikta (T08) istek hash'i T'yi icerdiginden 0
    beklenir -> beklenti_kontrol.py ikincil_aralik varyant suzmedigi icin iki ayri anahtar adiyla yazilir."""
    mek = {}
    k = f"{on}_ilk_pas_istek_eslesme_orani"
    if k in m:
        mek["mek_ilk_pas_istek_eslesme_orani" if ayni_sicaklik else "mek_ilk_pas_istek_eslesme_orani_farkli_T"] = m[k]
    for ad in MEK_ANAHTARLARI:
        if f"{on}_{ad}" in m:
            mek[f"mek_{ad}"] = m[f"{on}_{ad}"]
    return mek


def cikti_ayir(m: dict, islem: dict, alt_grup: dict, hata: dict, mek: dict, gizli_kume: bool):
    """Dondur: (metrics.json, test_kilitli.json | None, hata_ozeti.json). Val/gelistirme: eski bicim birebir.
    Test: metrics = islem sayaclari + mek_* + onek egrisi cagri/token sayaclari + alt grup n'leri; m (butun skorlar),
    alt_grup ve gizli sinif sayimi yalniz test_kilitli.json'a."""
    if not gizli_kume:
        return {**m, **islem, "alt_grup": alt_grup}, None, hata
    egri = {k: v for k, v in m.items() if k.startswith(("cagri_per_problem_", "token_per_problem_"))}
    metrics = {**islem, **mek, **egri, "skor_kilitli_dosyada": 1,  # test_* oneki metrics.json'da hic yok (§4)
               "alt_grup": {k: v for k, v in alt_grup.items() if k.endswith("_n")}}
    hata_acik = {k: v for k, v in hata.items() if not k.startswith("gizli")}
    kilitli = {**m, "alt_grup": alt_grup, "hata_gizli": {k: v for k, v in hata.items() if k.startswith("gizli")}}
    return metrics, kilitli, hata_acik


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""R1: openai/human-eval'i SABIT commit'te WS/rakip/human-eval/ altina indirir (git yok -> GitHub zip arsivi).

  python -I -X utf8 scripts/harness_indir.py            # indir + dogrula + pin yaz
  python -I -X utf8 scripts/harness_indir.py --dogrula  # yalniz mevcut dosyalari pin'e karsi dogrula

* Zip %TEMP% altinda yeni bos bir dizine indirilir (MAX_PATH; guvenilmeyen indirme ayrik tutulur).
* Arsivden HICBIR sey calistirilmaz/import edilmez; yalniz dosya olarak cikarilir (zip-slip korumali).
* Pin: WS/rakip/human-eval.pin.json — commit, URL, zip sha256, dosya basina sha256 (rakip dizininin DISINDA,
  rakip koduna dosya eklenmez — R2).
Yalniz stdlib.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import tempfile
import urllib.request
import zipfile
from datetime import datetime
from pathlib import Path, PurePosixPath

REPO = "openai/human-eval"
COMMIT = "6d43fb980f9fee3c892a914eda09951f772ad10d"
URL = f"https://github.com/{REPO}/archive/{COMMIT}.zip"
WS = Path(__file__).resolve().parents[1]
HEDEF = WS / "rakip" / "human-eval"
PIN = WS / "rakip" / "human-eval.pin.json"
ANAHTAR_DOSYALAR = ("human_eval/execution.py", "human_eval/evaluation.py", "human_eval/data.py", "LICENSE",
                    "README.md", "data/HumanEval.jsonl.gz")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def dosya_hashleri(kok: Path) -> dict:
    return {p.relative_to(kok).as_posix(): sha(p.read_bytes()) for p in sorted(kok.rglob("*")) if p.is_file()}


def dogrula() -> int:
    if not PIN.exists() or not HEDEF.exists():
        print(f"YOK: {PIN.name} veya {HEDEF} — once indir")
        return 1
    pin = json.loads(PIN.read_text(encoding="utf-8"))
    simdi = dosya_hashleri(HEDEF)
    fark = sorted(set(pin["dosyalar"]) ^ set(simdi)) + sorted(k for k in pin["dosyalar"]
                                                              if k in simdi and simdi[k] != pin["dosyalar"][k])
    if fark:
        print(f"UYUSMAZLIK ({len(fark)}): {fark[:10]} — rakip dizini degismis (R2 ihlali?)")
        return 1
    print(f"DOGRULANDI: {REPO}@{COMMIT[:12]} {len(simdi)} dosya pin ile ayni; "
          f"execution.py {simdi.get('human_eval/execution.py', '?')[:16]}")
    return 0


def indir(zorla: bool) -> int:
    if HEDEF.exists() and any(HEDEF.iterdir()) and not zorla:
        print(f"{HEDEF} zaten var -> dogrulama yapiliyor (yeniden indirmek icin --zorla)")
        return dogrula()
    tmpd = Path(tempfile.mkdtemp(prefix="hev_"))
    try:
        zp = tmpd / "arsiv.zip"
        istek = urllib.request.Request(URL, headers={"User-Agent": "k3-harness-indir/1.0"})
        with urllib.request.urlopen(istek, timeout=120) as y, open(zp, "wb") as f:
            shutil.copyfileobj(y, f)
        zb = zp.read_bytes()
        print(f"indirildi: {URL} ({len(zb)} bayt) sha256={sha(zb)}")
        on = f"human-eval-{COMMIT}/"
        if HEDEF.exists():
            shutil.rmtree(HEDEF)
        HEDEF.mkdir(parents=True)
        n = 0
        with zipfile.ZipFile(zp) as z:
            for bilgi in z.infolist():
                ad = bilgi.filename
                if not ad.startswith(on):
                    raise SystemExit(f"HATA: beklenmeyen ust dizin {ad!r} (commit {COMMIT[:12]} degil?)")
                rel = ad[len(on):]
                if not rel or bilgi.is_dir():
                    continue
                pp = PurePosixPath(rel)
                if pp.is_absolute() or ".." in pp.parts or ":" in rel:
                    raise SystemExit(f"HATA: guvensiz yol {rel!r}")
                hedef = (HEDEF / Path(*pp.parts)).resolve()
                if HEDEF.resolve() not in hedef.parents:
                    raise SystemExit(f"HATA: dizin disina yazma {rel!r}")
                hedef.parent.mkdir(parents=True, exist_ok=True)
                hedef.write_bytes(z.read(bilgi))
                n += 1
        hs = dosya_hashleri(HEDEF)
        zorunlu = [d for d in ("human_eval/execution.py", "human_eval/evaluation.py") if d not in hs]
        if zorunlu:
            raise SystemExit(f"HATA: zorunlu dosyalar yok: {zorunlu}")
        for d in ANAHTAR_DOSYALAR:
            if d not in hs:
                print(f"UYARI: beklenen dosya arsivde yok: {d}")
        pin = {"repo": REPO, "commit": COMMIT, "url": URL, "zip_bayt": len(zb), "zip_sha256": sha(zb),
               "indirme_zamani": datetime.now().isoformat(timespec="seconds"), "dosya_sayisi": n,
               "anahtar_dosyalar": {d: hs[d] for d in ANAHTAR_DOSYALAR if d in hs}, "dosyalar": hs,
               "not": "GitHub arsiv zip'inin bayt-bayt kararliligi garanti degildir; dosya basina sha256 baglayicidir."}
        PIN.write_text(json.dumps(pin, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"cikarildi: {n} dosya -> {HEDEF}")
        for d in ANAHTAR_DOSYALAR:
            if d in hs:
                print(f"  {d:<28} {hs[d]}")
        print(f"pin yazildi: {PIN}")
        return 0
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dogrula", action="store_true")
    p.add_argument("--zorla", action="store_true")
    a = p.parse_args()
    return dogrula() if a.dogrula else indir(a.zorla)


if __name__ == "__main__":
    sys.exit(main())

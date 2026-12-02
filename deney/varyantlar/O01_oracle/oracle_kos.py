#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""O01_ORACLE_k5_deger giris noktasi — ORACLE UST SINIR KOLU (hipotez degil; sampiyon / karar adayi / K5 DISI).
Ince sarmalayici: dongu_cekirdek.main(zorunlu_kol="repl"); komut --k-max 5 --geri-besleme deger --test-kaynagi oracle.
--test-kaynagi verilmezse 'oracle' eklenir; 'gorunur' verilirse hata (bu giris noktasi yalniz oracle kolu).
Ortak: --kume val --seed S [--limit N] --cikti {RUN_DIR}. Kart: hipotezler/O01.md. Kuyruk: kuyruk/tur3-oracle.jsonl.
"""
import sys
from pathlib import Path

_V = Path(__file__).resolve().parents[1]
if str(_V) not in sys.path:
    sys.path.insert(0, str(_V))
import dongu_cekirdek  # noqa: E402

if __name__ == "__main__":
    argv = sys.argv[1:]
    if "--test-kaynagi" not in argv:
        sys.argv += ["--test-kaynagi", "oracle"]
    elif argv[argv.index("--test-kaynagi") + 1:argv.index("--test-kaynagi") + 2] != ["oracle"]:
        print("HATA: oracle_kos.py yalniz --test-kaynagi oracle", flush=True)
        sys.exit(2)
    sys.exit(dongu_cekirdek.main(zorunlu_kol="repl"))

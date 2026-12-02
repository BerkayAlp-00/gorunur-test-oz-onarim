#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""REPL geri besleme dongusu giris noktasi (H01/H02/H03 kartlarindaki yol). Cekirdek: varyantlar/dongu_cekirdek.py.
  H01_repl_k1       : --k-max 1 --geri-besleme iz
  H02_repl_k1_deger : --k-max 1 --geri-besleme deger
  H03_repl_k5       : --k-max 5 --geri-besleme iz
  H04_repl_k5_deger : --k-max 5 --geri-besleme deger
  H05_repl_k5_taze  : --k-max 5 --geri-besleme iz --gecmis taze   (--gecmis varsayilani: birikir)
  H06_repl_k5_deger_elestiri : --k-max 5 --geri-besleme deger --elestirmen gecti   (varsayilan: yok)
  (O01 ORACLE kolu ayri giris: varyantlar/O01_oracle/oracle_kos.py, --test-kaynagi oracle; varsayilan: gorunur)
Ortak: --kume val --seed S [--limit N] --cikti {RUN_DIR}
"""
import sys
from pathlib import Path

_V = Path(__file__).resolve().parents[1]
if str(_V) not in sys.path:
    sys.path.insert(0, str(_V))
import dongu_cekirdek  # noqa: E402

if __name__ == "__main__":
    sys.exit(dongu_cekirdek.main(zorunlu_kol="repl"))

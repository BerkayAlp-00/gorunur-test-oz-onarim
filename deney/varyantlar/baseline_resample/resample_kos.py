#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Esit-butceli gorunur-filtreli yeniden ornekleme giris noktasi (H01/H03 kartlarindaki yol).
Cekirdek: varyantlar/dongu_cekirdek.py.
  baseline_resample  : --n-max 2   (H01/H02 karar kolu; cagri profili H01 ile problem problem ayni)
  baseline_resample6 : --n-max 6   (H03 karar kolu; cagri tavani 6 = k_max+1)
Ortak: --kume val --seed S [--limit N] --cikti {RUN_DIR}
"""
import sys
from pathlib import Path

_V = Path(__file__).resolve().parents[1]
if str(_V) not in sys.path:
    sys.path.insert(0, str(_V))
import dongu_cekirdek  # noqa: E402

if __name__ == "__main__":
    sys.exit(dongu_cekirdek.main(zorunlu_kol="resample"))

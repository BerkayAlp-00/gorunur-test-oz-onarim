# -*- coding: utf-8 -*-
"""Makale ek betiklerini (Madde 1-5) sirayla kosar ve dogrulama ozetini yazar (makale icin sonradan eklendi).

KOSUMSUZ: API yok, sandbox yok, yeni kosum yok; tahmini sure < 1 dk (foreground).
Kullanim (PowerShell):
  $WS = "C:\\Users\\pc\\Desktop\\ödev\\yzmakaleuretimskill\\deney_workspace\\11-2-closed-loop-self-refinement-repl-feedback-code-g"
  & "$WS\\env\\.venv\\Scripts\\python.exe" -I -X utf8 "$WS\\scripts\\makale\\hepsi.py"
Cikti: sonuclar/makale/{nitel_panel.json,.md, egri_val.csv, egri_test.csv, hata_kirilim_test.csv,
       hata_kirilim_birlesik.csv, r_ayristirma.csv, tur_egrisi.csv, dogrulama_*.json, dogrulama.json}
Cikis kodu: 0 = tum kontroller GECTI; 1 = en az bir KALDI (ayrinti dogrulama.json); 2 = bir betik hata verdi.
"""
from __future__ import annotations

import json
import sys
import traceback
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mk_ortak as O  # noqa: E402
import egri  # noqa: E402
import hata_kirilim_test  # noqa: E402
import nitel_panel  # noqa: E402
import r_ayristirma  # noqa: E402
import tur_egrisi  # noqa: E402

SIRA = [("1_nitel_panel", nitel_panel), ("2_egri", egri), ("3_hata_kirilim", hata_kirilim_test),
        ("4_r_ayristirma", r_ayristirma), ("5_tur_egrisi", tur_egrisi)]


def main() -> int:
    ozet, hata = {"zaman": datetime.now().isoformat(timespec="seconds"), "betikler": {}}, False
    for ad, mod in SIRA:
        print(f"\n===== {ad} =====")
        O.UYARILAR.clear()
        try:
            kaldi = mod.main()
            ozet["betikler"][ad] = {"kaldi": kaldi, "durum": "TAMAM"}
        except SystemExit as e:  # kosumlar() eksik kosumda SystemExit(mesaj) atar
            ozet["betikler"][ad] = {"durum": "HATA", "mesaj": str(e)}
            hata = True
            print("HATA:", e)
        except Exception:
            ozet["betikler"][ad] = {"durum": "HATA", "mesaj": traceback.format_exc()}
            hata = True
            traceback.print_exc()
    ozet["toplam_kaldi"] = sum(v.get("kaldi", 0) for v in ozet["betikler"].values())
    ozet["ciktilar"] = sorted(p.name for p in O.CIKTI.glob("*") if p.is_file())
    (O.CIKTI / "dogrulama.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n===== OZET =====")
    print(json.dumps({k: v.get("durum") + (f" KALDI={v['kaldi']}" if "kaldi" in v else "")
                      for k, v in ozet["betikler"].items()}, ensure_ascii=False, indent=1))
    print("ciktilar:", ", ".join(ozet["ciktilar"]))
    return 2 if hata else (1 if ozet["toplam_kaldi"] else 0)


if __name__ == "__main__":
    raise SystemExit(main())

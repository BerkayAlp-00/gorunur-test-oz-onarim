"""K5 on-kayit kaniti (hakem tur 2, Y-7): plan/istatistik/beklenti/kuyruk dosyalarinin mtime ve sha256'si ile
ilk test kosumunun dizin zaman damgasi. Modelsiz, salt okuma. Cikti: sonuclar/makale/onkayit_zaman.txt
Kullanim (deney WS kokunden): env\\.venv\\Scripts\\python.exe -I -X utf8 scripts\\makale\\onkayit_zaman.py"""
import datetime as dt
import hashlib
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
DOSYALAR = ["scripts/analiz/k5_istatistik.py", "sonuclar/k5-plani.md",
            "kuyruk/k5-a.beklenti.json", "kuyruk/k5-a.jsonl",
            "kuyruk/k5-b.beklenti.json", "kuyruk/k5-b.jsonl"]

satirlar = ["# K5 on-kayit zaman kaniti (mtime yerel saat; sha256)"]
for d in DOSYALAR:
    p = WS / d
    mt = dt.datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    satirlar.append(f"{d}\tmtime={mt}\tsha256={h}")
ilk = sorted(x.name for x in (WS / "runs").iterdir() if x.is_dir() and "_K5-" in x.name)[0]
satirlar.append(f"ilk_test_kosumu\t{ilk}")
(WS / "sonuclar" / "makale" / "onkayit_zaman.txt").write_text("\n".join(satirlar) + "\n", encoding="utf-8")
print("\n".join(satirlar))

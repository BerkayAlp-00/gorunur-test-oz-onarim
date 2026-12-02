#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""H01 karti uygulama notu: 39 ("hep gorunur-fail") ve 11 ("veri seti kusuru") problemlik listeleri koşumdan ONCE
varyantlar/ortak/altkumeler.json'a dondurur. Kaynak: K3 baseline problemler.jsonl (s0..s4) ve sonuclar/hata-analizi.md §3.
Var olan dosyanin uzerine yazmaz (--zorla haric)."""
import json
import sys
from collections import defaultdict
from pathlib import Path

V = Path(__file__).resolve().parent
WS = V.parent
HEDEF = V / "ortak" / "altkumeler.json"
# hata-analizi.md §3 tablo satiri "Veri seti kusuru | 11 | 9 | 443 ... 438" (11 problem)
VERI_KUSURU = [443, 461, 468, 248, 260, 430, 102, 411, 229, 143, 438]


def main():
    if HEDEF.exists() and "--zorla" not in sys.argv:
        print(f"zaten var: {HEDEF}")
        return 0
    gor = defaultdict(list)
    kosumlar = []
    for s in range(5):
        d = next(p for p in sorted((WS / "runs").glob(f"*_baseline_s{s}"))
                 if json.loads((p / "config.json").read_text(encoding="utf-8")).get("varyant") == "baseline")
        kosumlar.append(d.name)
        for satir in (d / "problemler.jsonl").read_text(encoding="utf-8").splitlines():
            if satir.strip():
                r = json.loads(satir)
                gor[r["task_id"]].append(bool(r["gorunur_gecti"]))
    hep = sorted((t for t, v in gor.items() if len(v) == 5 and not any(v)), key=lambda t: int(t.split("/")[1]))
    vk = [f"MBPP/{i}" for i in sorted(VERI_KUSURU)]
    eksik = [t for t in vk if t not in gor]
    if eksik:
        raise SystemExit(f"veri kusuru listesinde VAL disi id: {eksik}")
    out = {"_aciklama": "Kosumdan ONCE donduruldu (H01 karti uygulama notu). Degistirilmez.",
           "hep_gorunur_fail39": {"kaynak": "K3 baseline s0..s4 problemler.jsonl: 5 ornegin hicbiri gorunur testi gecmiyor",
                                  "kosumlar": kosumlar, "n": len(hep), "task_ids": hep},
           "veri_kusuru11": {"kaynak": "sonuclar/hata-analizi.md §3 'Veri seti kusuru' satiri", "n": len(vk),
                             "task_ids": vk, "kesisim_hep_gorunur_fail39": len(set(vk) & set(hep))}}
    HEDEF.parent.mkdir(parents=True, exist_ok=True)
    HEDEF.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"yazildi {HEDEF}: hep_gorunur_fail={len(hep)} veri_kusuru={len(vk)} kesisim={len(set(vk) & set(hep))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

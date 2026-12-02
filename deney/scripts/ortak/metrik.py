# -*- coding: utf-8 -*-
"""pass@k tarafsiz kestiricisi (Chen vd. 2021, Denk. 1; human-eval evaluation.py estimate_pass_at_k ile ayni
sayisal bicim, numpy'siz) ve problem bazli ozetler.

    pass@k = E_problem [ 1 - C(n-c, k) / C(n, k) ]
    kararli bicim: n - c < k ise 1.0; aksi halde 1 - prod_{i=n-c+1}^{n} (1 - k/i)
`1-(1-p)^k` kestiricisi asagi yanlidir, KULLANILMAZ.
"""
from __future__ import annotations

import json
import math
from collections import defaultdict
from pathlib import Path


def pass_at_k(n: int, c: int, k: int) -> float:
    if n < 1 or k < 1 or k > n or c < 0 or c > n:
        raise ValueError(f"gecersiz n={n} c={c} k={k}")
    if n - c < k:
        return 1.0
    p = 1.0
    for i in range(n - c + 1, n + 1):
        p *= 1.0 - k / i
    return 1.0 - p


def pass_at_k_kesin(n: int, c: int, k: int) -> float:
    """Dogrulama icin tam sayi bicimi."""
    return 1.0 - math.comb(n - c, k) / math.comb(n, k)


def ortalama_pass_at_k(sayimlar, k: int):
    """sayimlar: [(n, c), ...] problem basina. n < k olan problemler disarida (human-eval ile ayni: k<=n sart)."""
    g = [(n, c) for n, c in sayimlar if n >= k]
    if not g:
        return None
    return sum(pass_at_k(n, c, k) for n, c in g) / len(g)


def sinif_oranlari(siniflar, tum=("pass", "syntax_error", "runtime_error", "assertion_fail", "timeout")):
    n = len(siniflar)
    return {s: (sum(1 for x in siniflar if x == s) / n if n else None) for s in tum}


def runlardan_birlestir(run_dirlari, k_listesi=(1, 5)):
    """Ayni kumede farkli seed'lerle kosulmus run'larin problemler.jsonl'lerini birlestirir:
    problem basina n = toplam ornek, c = gizli testi gecen ornek. Dondur: {"n_run", "n_problem", "pass@k": {...}}.
    (5 baseline seed'i -> pass@5 oracle tavani, literatur-cipa §1.2 / §4.M M3b.)"""
    sayim = defaultdict(lambda: [0, 0])
    for d in run_dirlari:
        for s in Path(d, "problemler.jsonl").read_text(encoding="utf-8").splitlines():
            if not s.strip():
                continue
            r = json.loads(s)
            sayim[r["task_id"]][0] += 1
            sayim[r["task_id"]][1] += 1 if r["gizli"]["sinif"] == "pass" else 0
    ns = {v[0] for v in sayim.values()}
    return {"n_run": len(run_dirlari), "n_problem": len(sayim), "ornek_sayilari": sorted(ns),
            "pass@k": {str(k): ortalama_pass_at_k([tuple(v) for v in sayim.values()], k) for k in k_listesi}}

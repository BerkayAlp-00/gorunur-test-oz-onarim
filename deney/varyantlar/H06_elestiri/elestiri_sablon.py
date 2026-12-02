# -*- coding: utf-8 -*-
"""H06 sabit metinleri (hipotezler/H06.md "Sabit metinler"; on-kayit, bayt bayt). Degistirilmez; degisiklik = H06b.
Eleştirmen ve revizyon YALNIZ problem metni (G.mesajlar user icerigi: metin + gorunur assert) ve aday kodu gorur."""
import re

ELESTIRMEN_SISTEM = "You are a careful Python code reviewer. You check code against the problem statement."

ELESTIRMEN_SABLON = (
    "Problem statement (the test shown in it is the only test available):\n"
    "\n"
    "{problem}\n"
    "\n"
    "Candidate solution, which already passes the test shown above:\n"
    "\n"
    "```python\n"
    "{kod}\n"
    "```\n"
    "\n"
    "Check the solution against the problem statement only. Look for inputs that the statement allows but the shown "
    "test does not cover (edge cases such as empty or single-element inputs, ties, duplicates, negative numbers, "
    "ordering, types, rounding, off-by-one) on which this solution would return a wrong result.\n"
    "\n"
    "Reply in exactly this format:\n"
    "VERDICT: OK\n"
    "if you find no concrete defect, or\n"
    "VERDICT: DEFECT\n"
    "followed by at most 3 short lines, each naming one concrete input and the result the problem statement requires "
    "for it. Do not rewrite the code.")

GB_ELESTIRI = (
    "The code above passes the visible test. A reviewer who saw only the problem statement and this code reported "
    "possible defects:\n"
    "\n"
    "```\n"
    "{elestiri}\n"
    "```\n"
    "\n"
    "The reviewer can be wrong. Change the code only for issues that really violate the problem statement, and keep "
    "it passing the visible test. Reply with a single ```python code block containing the complete solution (imports, "
    "helper functions and the function `{entry_point}` with exactly the given name and signature). Do not include test "
    "cases or explanations.")

VERDICT_RE = re.compile(r"VERDICT\s*:\s*(OK|DEFECT)", re.I)
ELESTIRI_MAKS = 1500
ELESTIRI_SEED_J = 10   # random_seed = G.ornek_seed(s, 10)
REVIZYON_SEED_J = 11   # random_seed = G.ornek_seed(s, 11)
TETIK_MAKS_CAGRI = 4   # gorunur-gecti aninda kullanilan cagri r+1 <= 4 (kalan >= 2)


def ayristir(metin: str):
    """Dondur: (karar, elestiri). karar in {OK, DEFECT, ayristirilamadi, bos_kusur}; ilk eslesme belirler."""
    m = VERDICT_RE.search(metin or "")
    if m is None:
        return "ayristirilamadi", None
    if m.group(1).upper() == "OK":
        return "OK", None
    e = (metin[m.end():]).strip()[:ELESTIRI_MAKS]
    if not e:
        return "bos_kusur", None
    return "DEFECT", e

# Nitel panel verisi (K5 test, HumanEval) — nitel-panel-olcut-v1 (2026-10-18, kosumdan once)

Uretici: `scripts/makale/nitel_panel.py` (kosumsuz). Kaynak: K5 tam kosumlari s0-s4.

**Ortak taban:** Ortak tabanlar: uc kolun kodu bos degil; tek-pasin gizli hatasi assertion ya da runtime (cokme degil); gorunur testi olan 129 problem; once seed 0, aday yoksa sirayla 1-4.

## Panel A — HumanEval/77 (seed 2)

*Olcut:* Iz geri beslemesiyle onarim: H04'un ilk pasi gorunur testte kaldi, degersiz (yalniz traceback) mesajdan sonra gizli testi gecti; ayni seed'de T08@6 kaldi; tek-pas 5 seed'in en az 4'unde kaciriyor. Siralama: 5-seed (H04 - T08@6) gizli-pass farki azalan, sonra (H04 - tek-pas), sonra task_id.

- aday sayisi: 1 (ilk 5: HumanEval/77)
- 5 seed gizli-pass: H04 5/5 · tek-pas 0/5 · T08@6 0/5; dongu giren seed 5, kor nokta seed 0
- kosumlar: {'H04': '20261018-185904_K5-H04_repl_k5_deger_s2', 'baseline': '20261018-184601_K5-baseline_s2', 'T08': '20261018-190741_K5-baseline_resample6_T08_s2'}

**Problem (prompt kisaltilmis):**

```python
def iscube(a):
    '''
    Write a function that takes an integer a and returns True 
    if this ingeger is a cube of some integer number.
    Note: you may assume the input is always valid.
    Examples:
    iscube(1) ==> True
    iscube(2) ==> False
```

**Gorunur testler** (6): `assert iscube(1) == True`; `assert iscube(2) == False`; `assert iscube(-1) == True`; `assert iscube(64) == True`; `assert iscube(0) == True`; `assert iscube(180) == False`

**H04 deneme r=0** — gorunur: runtime_error (TypeError), gizli: runtime_error

```python
import math

def iscube(a):
    if a == 0:
        return True
    root = round(a ** (1/3))
    return root ** 3 == a
```

*Geri besleme mesaji (tur 1; deger satiri: False):*

```
```
Traceback (most recent call last):
  File "<test2>", line 1, in <module>
    assert iscube(-1) == True
  File "<cozum>", line 21, in iscube
    root = round(a ** (1/3))
TypeError: type complex doesn't define __round__ method
```
```

**H04 deneme r=1** — gorunur: pass (None), gizli: pass

```python
import math

def iscube(a):
    if a == 0:
        return True
    root = math.isqrt(abs(a)) ** 3
    if root == abs(a):
        return True
    # Binary search for cube root
    low = -abs(a)
    high = abs(a)
    while low <= high:
        mid = (low + high) // 2
        cube = mid ** 3
        if cube == a:
            return True
        elif cube < a:
            low = mid + 1
# ... (3 satir kisaltildi)
```

**Tek-pas (baseline, ayni seed)** — gizli: runtime_error (TypeError): type complex doesn't define __round__ method

```python
import math

def iscube(a):
    if a == 0:
        return True
    root = round(a ** (1/3))
    return root ** 3 == a
```

**T08@6 (ayni seed)** — 6 ornek, 3 farkli kod, gorunur gecen 0; nihai gizli: runtime_error (TypeError)

```python
import math

def iscube(a):
    if a == 0:
        return True
    root = round(a ** (1/3))
    return root ** 3 == a
```

## Panel B — HumanEval/102 (seed 0)

*Olcut:* Deger satiriyla onarim: A ile ayni, ama onaran denemeden onceki mesaj uretilen/beklenen deger satirini tasiyor. Ayni siralama.

- aday sayisi: 3 (ilk 5: HumanEval/102, HumanEval/121, HumanEval/127)
- 5 seed gizli-pass: H04 4/5 · tek-pas 0/5 · T08@6 0/5; dongu giren seed 5, kor nokta seed 0
- kosumlar: {'H04': '20261018-185737_K5-H04_repl_k5_deger_s0', 'baseline': '20261018-184348_K5-baseline_s0', 'T08': '20261018-190410_K5-baseline_resample6_T08_s0'}

**Problem (prompt kisaltilmis):**

```python
def choose_num(x, y):
    """This function takes two positive numbers x and y and returns the
    biggest even integer number that is in the range [x, y] inclusive. If 
    there's no such number, then the function should return -1.
    For example:
    choose_num(12, 15) = 14
    choose_num(13, 12) = -1
    """
```

**Gorunur testler** (2): `assert choose_num(12, 15) == 14`; `assert choose_num(13, 12) == -1`

**H04 deneme r=0** — gorunur: assertion_fail (AssertionError), gizli: assertion_fail

```python
def choose_num(x, y):
    """This function takes two positive numbers x and y and returns the
    biggest even integer number that is in the range [x, y] inclusive. If
    there's no such number, then the function should return -1.
    """
    start = min(x, y)
    end = max(x, y)

    # Find the largest even number <= end
    largest_even = end if end % 2 == 0 else end - 1

    # Check if the largest even number is >= start
    if largest_even >= start:
        return largest_even
    else:
        return -1
```

*Geri besleme mesaji (tur 1; deger satiri: True):*

```
```
Traceback (most recent call last):
  File "<test1>", line 1, in <module>
    assert choose_num(13, 12) == -1
AssertionError: 
```

Values computed from the visible test:
  call:     choose_num(13, 12)
  returned: 12 (type: int)
  expected: -1 (type: int)
```

**H04 deneme r=1** — gorunur: assertion_fail (AssertionError), gizli: assertion_fail

```python
def choose_num(x, y):
    """This function takes two positive numbers x and y and returns the
    biggest even integer number that is in the range [x, y] inclusive. If
    there's no such number, then the function should return -1.
    """
    start = min(x, y)
    end = max(x, y)

    # Find the largest even number <= end
    largest_even = end if end % 2 == 0 else end - 1

    # Check if the largest even number is >= start and within the original range
    if largest_even >= start and largest_even <= end:
        return largest_even
    else:
        return -1
```

*Geri besleme mesaji (tur 2; deger satiri: True):*

```
```
Traceback (most recent call last):
  File "<test1>", line 1, in <module>
    assert choose_num(13, 12) == -1
AssertionError: 
```

Values computed from the visible test:
  call:     choose_num(13, 12)
  returned: 12 (type: int)
  expected: -1 (type: int)
```

**H04 deneme r=2** — gorunur: assertion_fail (AssertionError), gizli: assertion_fail

```python
def choose_num(x, y):
    """This function takes two positive numbers x and y and returns the
    biggest even integer number that is in the range [x, y] inclusive. If
    there's no such number, then the function should return -1.
    """
    start = min(x, y)
    end = max(x, y)

    # Find the largest even number in the range [start, end]
    if start > end:
        return -1

    # Adjust start to the nearest even number if it's odd
    if start % 2 != 0:
        start += 1

    # Find the largest even number <= end
    largest_even = end if end % 2 == 0 else end - 1
# ... (6 satir kisaltildi)
```

*Geri besleme mesaji (tur 3; deger satiri: True):*

```
```
Traceback (most recent call last):
  File "<test1>", line 1, in <module>
    assert choose_num(13, 12) == -1
AssertionError: 
```

Values computed from the visible test:
  call:     choose_num(13, 12)
  returned: 12 (type: int)
  expected: -1 (type: int)
```

**H04 deneme r=3** — gorunur: assertion_fail (AssertionError), gizli: assertion_fail

```python
def choose_num(x, y):
    """This function takes two positive numbers x and y and returns the
    biggest even integer number that is in the range [x, y] inclusive. If
    there's no such number, then the function should return -1.
    """
    start = min(x, y)
    end = max(x, y)

    # If the range is invalid (start > end) or no even numbers exist
    if start > end or (end - start) < 1:
        return -1

    # Find the largest even number in the range
    if end % 2 == 0:
        return end
    else:
        return end - 1 if (end - 1) >= start else -1
```

*Geri besleme mesaji (tur 4; deger satiri: True):*

```
```
Traceback (most recent call last):
  File "<test1>", line 1, in <module>
    assert choose_num(13, 12) == -1
AssertionError: 
```

Values computed from the visible test:
  call:     choose_num(13, 12)
  returned: 12 (type: int)
  expected: -1 (type: int)
```

**H04 deneme r=4** — gorunur: pass (None), gizli: pass

```python
def choose_num(x, y):
    """This function takes two positive numbers x and y and returns the
    biggest even integer number that is in the range [x, y] inclusive. If
    there's no such number, then the function should return -1.
    """
    if x > y:
        return -1

    # Find the largest even number <= y
    largest_even = y if y % 2 == 0 else y - 1

    # Check if this even number is >= x
    if largest_even >= x:
        return largest_even
    else:
        return -1
```

**Tek-pas (baseline, ayni seed)** — gizli: assertion_fail (AssertionError): 

```python
def choose_num(x, y):
    """This function takes two positive numbers x and y and returns the
    biggest even integer number that is in the range [x, y] inclusive. If
    there's no such number, then the function should return -1.
    """
    start = min(x, y)
    end = max(x, y)

    # Find the largest even number <= end
    largest_even = end if end % 2 == 0 else end - 1

    # Check if the largest even number is >= start
    if largest_even >= start:
        return largest_even
    else:
        return -1
```

**T08@6 (ayni seed)** — 6 ornek, 5 farkli kod, gorunur gecen 0; nihai gizli: assertion_fail (AssertionError)

```python
def choose_num(x, y):
    """This function takes two positive numbers x and y and returns the
    biggest even integer number that is in the range [x, y] inclusive. If
    there's no such number, then the function should return -1.
    """
    start = min(x, y)
    end = max(x, y)

    # Find the largest even number <= end
    largest_even = end if end % 2 == 0 else end - 1

    # If the largest even number is >= start, return it; else return -1
    return largest_even if largest_even >= start else -1
```

## Panel C — HumanEval/65 (seed 0)

*Olcut:* Kor nokta: tek-pas kodu gorunur testi geciyor ama gizli testte kaliyor, dongu hic devreye girmiyor. Siralama: bu durumun goruldugu seed sayisi azalan, sonra task_id; T08 sonucuna gore suzme yok.

- aday sayisi: 9 (ilk 5: HumanEval/65, HumanEval/75, HumanEval/101, HumanEval/132, HumanEval/100)
- 5 seed gizli-pass: H04 0/5 · tek-pas 0/5 · T08@6 0/5; dongu giren seed 0, kor nokta seed 5
- kosumlar: {'H04': '20261018-185737_K5-H04_repl_k5_deger_s0', 'baseline': '20261018-184348_K5-baseline_s0', 'T08': '20261018-190410_K5-baseline_resample6_T08_s0'}

**Problem (prompt kisaltilmis):**

```python
def circular_shift(x, shift):
    """Circular shift the digits of the integer x, shift the digits right by shift
    and return the result as a string.
    If shift > number of digits, return digits reversed.
    >>> circular_shift(12, 1)
    "21"
    >>> circular_shift(12, 2)
    "12"
```

**Gorunur testler** (2): `assert circular_shift(12, 1) == "21"`; `assert circular_shift(12, 2) == "12"`

**H04 deneme r=0** — gorunur: pass (None), gizli: assertion_fail

```python
def circular_shift(x, shift):
    """Circular shift the digits of the integer x, shift the digits right by shift
    and return the result as a string.
    If shift > number of digits, return digits reversed.
    >>> circular_shift(12, 1)
    "21"
    >>> circular_shift(12, 2)
    "12"
    """
    s = str(x)
    n = len(s)
    if n == 0:
        return ""
    shift = shift % n
    if shift == 0:
        return s
    return s[-shift:] + s[:-shift]
```

**Tek-pas (baseline, ayni seed)** — gizli: assertion_fail (AssertionError): 

```python
def circular_shift(x, shift):
    """Circular shift the digits of the integer x, shift the digits right by shift
    and return the result as a string.
    If shift > number of digits, return digits reversed.
    >>> circular_shift(12, 1)
    "21"
    >>> circular_shift(12, 2)
    "12"
    """
    s = str(x)
    n = len(s)
    if n == 0:
        return ""
    shift = shift % n
    if shift == 0:
        return s
    return s[-shift:] + s[:-shift]
```

**T08@6 (ayni seed)** — 1 ornek, 1 farkli kod, gorunur gecen 1; nihai gizli: assertion_fail (AssertionError)

```python
def circular_shift(x, shift):
    """Circular shift the digits of the integer x, shift the digits right by shift
    and return the result as a string.
    If shift > number of digits, return digits reversed.
    >>> circular_shift(12, 1)
    "21"
    >>> circular_shift(12, 2)
    "12"
    """
    s = str(x)
    n = len(s)
    shift = shift % n if n != 0 else 0
    return s[-shift:] + s[:-shift] if shift != 0 else s[::-1] if shift > n else s[-shift:] + s[:-shift]
```

## Panel D — HumanEval/54 (seed 0)

*Olcut:* Dongu girdi ama onaramadi: H04'un ilk pasi gorunur-fail, nihai kod gizli-fail. Siralama: bu durumun goruldugu seed sayisi azalan, sonra task_id; T08 sonucuna gore suzme yok.

- aday sayisi: 2 (ilk 5: HumanEval/54, HumanEval/93)
- 5 seed gizli-pass: H04 0/5 · tek-pas 0/5 · T08@6 0/5; dongu giren seed 5, kor nokta seed 0
- kosumlar: {'H04': '20261018-185737_K5-H04_repl_k5_deger_s0', 'baseline': '20261018-184348_K5-baseline_s0', 'T08': '20261018-190410_K5-baseline_resample6_T08_s0'}

**Problem (prompt kisaltilmis):**

```python
def same_chars(s0: str, s1: str):
    """
    Check if two words have the same characters.
    >>> same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
    True
    >>> same_chars('abcd', 'dddddddabc')
    True
    >>> same_chars('dddddddabc', 'abcd')
```

**Gorunur testler** (6): `assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True`; `assert same_chars('abcd', 'dddddddabc') == True`; `assert same_chars('dddddddabc', 'abcd') == True`; `assert same_chars('eabcd', 'dddddddabc') == False`; `assert same_chars('abcd', 'dddddddabce') == False`; `assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') == False`

**H04 deneme r=0** — gorunur: assertion_fail (AssertionError), gizli: assertion_fail

```python
from collections import defaultdict

def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.
    """
    if len(s0) != len(s1):
        return False

    char_count = defaultdict(int)

    for char in s0:
        char_count[char] += 1

    for char in s1:
        if char_count[char] == 0:
            return False
        char_count[char] -= 1
# ... (2 satir kisaltildi)
```

*Geri besleme mesaji (tur 1; deger satiri: True):*

```
```
Traceback (most recent call last):
  File "<test0>", line 1, in <module>
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True
AssertionError: 
```

Values computed from the visible test:
  call:     same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
  returned: False (type: bool)
  expected: True (type: bool)
```

**H04 deneme r=1** — gorunur: assertion_fail (AssertionError), gizli: assertion_fail

```python
from collections import Counter

def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.
    """
    return Counter(s0) == Counter(s1)
```

*Geri besleme mesaji (tur 2; deger satiri: True):*

```
```
Traceback (most recent call last):
  File "<test0>", line 1, in <module>
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True
AssertionError: 
```

Values computed from the visible test:
  call:     same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
  returned: False (type: bool)
  expected: True (type: bool)
```

**H04 deneme r=2** — gorunur: assertion_fail (AssertionError), gizli: assertion_fail

```python
def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.
    """
    if len(s0) != len(s1):
        return False

    return sorted(s0) == sorted(s1)
```

*Geri besleme mesaji (tur 3; deger satiri: True):*

```
```
Traceback (most recent call last):
  File "<test0>", line 1, in <module>
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True
AssertionError: 
```

Values computed from the visible test:
  call:     same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
  returned: False (type: bool)
  expected: True (type: bool)
```

**H04 deneme r=3** — gorunur: assertion_fail (AssertionError), gizli: assertion_fail

```python
from collections import Counter

def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.
    """
    return Counter(s0) == Counter(s1)
```

*Geri besleme mesaji (tur 4; deger satiri: True):*

```
```
Traceback (most recent call last):
  File "<test0>", line 1, in <module>
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True
AssertionError: 
```

Values computed from the visible test:
  call:     same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
  returned: False (type: bool)
  expected: True (type: bool)
```

**H04 deneme r=4** — gorunur: assertion_fail (AssertionError), gizli: assertion_fail

```python
def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters (case-sensitive, considering multiplicity).
    """
    return sorted(s0) == sorted(s1)
```

*Geri besleme mesaji (tur 5; deger satiri: True):*

```
```
Traceback (most recent call last):
  File "<test0>", line 1, in <module>
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True
AssertionError: 
```

Values computed from the visible test:
  call:     same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
  returned: False (type: bool)
  expected: True (type: bool)
```

**H04 deneme r=5** — gorunur: assertion_fail (AssertionError), gizli: assertion_fail

```python
from collections import defaultdict

def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters with the same frequencies.
    """
    if len(s0) != len(s1):
        return False

    count = defaultdict(int)
    for char in s0:
        count[char] += 1

    for char in s1:
        if count[char] == 0:
            return False
        count[char] -= 1

# ... (1 satir kisaltildi)
```

**Tek-pas (baseline, ayni seed)** — gizli: assertion_fail (AssertionError): 

```python
from collections import defaultdict

def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.
    """
    if len(s0) != len(s1):
        return False

    char_count = defaultdict(int)

    for char in s0:
        char_count[char] += 1

    for char in s1:
        if char_count[char] == 0:
            return False
        char_count[char] -= 1
# ... (2 satir kisaltildi)
```

**T08@6 (ayni seed)** — 6 ornek, 4 farkli kod, gorunur gecen 0; nihai gizli: assertion_fail (AssertionError)

```python
from collections import defaultdict

def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.
    """
    if len(s0) != len(s1):
        return False

    count = defaultdict(int)
    for char in s0:
        count[char] += 1
    for char in s1:
        count[char] -= 1
        if count[char] < 0:
            return False
    return True
```

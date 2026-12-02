# -*- coding: utf-8 -*-
"""Kilitli HumanEval testi için keşifsel ek analizler (yeni model çağrısı YOK).

1) Kayıtlardan kolları yeniden kurar (önek kolları dahil) ve makaledeki P1--P4 farklarını doğrular.
2) Seed başına kesin (binom) McNemar testi; aile içinde, seed içinde Holm düzeltmesi.
3) Görev türüne göre ayrıştırma. Kategoriler yalnız görev metninden, kanonik çözümden ve model
   koşumlarından önce dondurulmuş görünür-test çıkarımından türetilir (model çıktısı kullanılmaz):
     - görünür test sayısı (0 / 1 / 2+),
     - veri türü (fonksiyon imzasından: metin / liste-dizi / sayısal),
     - kanonik çözüm uzunluğu (üçte birlikler).
   Her kategori ve seed için kesin McNemar; Holm seed içinde, bir eksendeki bütün
   kategori x kıyas hücreleri üzerinden. Kategoriler arası farklılaşma: kategori etiketlerini
   karıştıran permütasyon testi. Belirsizlik: problem-bootstrap %95 GA.
4) (varsa) HumanEval+ yeniden puanlama sonuçlarını özetler.

Kullanım: python -I ayristirma_mcnemar.py <deney_workspace> <humanevalplus_sonuc.json|-> <cikti.json>
"""
import json, os, re, sys, glob, math, random
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')

W, PLUS_JSON, OUT = sys.argv[1:4]
B_BOOT, B_PERM = 10000, 10000

ARMS = {'tek-pas': 'K5-baseline', 'H04': 'K5-H04_repl_k5_deger', 'H03': 'K5-H03_repl_k5',
        'R6@6': 'K5-baseline_resample6', 'T08@6': 'K5-baseline_resample6_T08'}
PREFIX = {'H01': ('H03', 1), 'H02': ('H04', 1), 'R6@2': ('R6@6', 2), 'T08@2': ('T08@6', 2)}

def run_dir(var, s):
    c = [p for p in glob.glob(os.path.join(W, 'runs', f'*_{var}_s{s}'))
         if os.path.basename(p).split('_', 1)[1] == f'{var}_s{s}']
    assert len(c) == 1, (var, s, c)
    return c[0]

def truthy(v):
    return v is True or v == 'True'

rec = {}   # kol -> seed -> task -> kayıt
for kol, var in ARMS.items():
    rec[kol] = {}
    for s in range(5):
        rec[kol][s] = {}
        for ln in open(os.path.join(run_dir(var, s), 'problemler.jsonl'), encoding='utf-8'):
            r = json.loads(ln); rec[kol][s][r['task_id']] = r

tasks = sorted(rec['tek-pas'][0], key=lambda t: int(t.split('/')[1]))
assert len(tasks) == 164

data = {}  # kol -> seed -> task -> bool (gizli geçti)
for kol in ARMS:
    data[kol] = {s: {t: truthy(rec[kol][s][t]['gizli_gecti']) for t in tasks} for s in range(5)}
for kol, (ana, n) in PREFIX.items():
    # loops: k turlu önek = ilk n+1 deneme (tur 0 + n düzeltme); örnekleme: n örnek = ilk n deneme
    m = n + 1 if ana in ('H03', 'H04') else n
    data[kol] = {}
    for s in range(5):
        data[kol][s] = {}
        for t in tasks:
            d = rec[ana][s][t]['denemeler']
            if isinstance(d, str):
                d = json.loads(d)
            j = min(len(d), m) - 1
            data[kol][s][t] = truthy(d[j]['gizli_gecti'])

def acc(kol, ts=None):
    ts = ts or tasks
    return 100 * sum(data[kol][s][t] for s in range(5) for t in ts) / (5 * len(ts))

def mcnemar_exact(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)

def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i]); m = len(ps); adj = [0.0] * m; run = 0.0
    for r, i in enumerate(order):
        run = max(run, (m - r) * ps[i]); adj[i] = min(1.0, run)
    return adj

def bc(a, b, s, ts):
    return (sum(data[a][s][t] and not data[b][s][t] for t in ts),
            sum(data[b][s][t] and not data[a][s][t] for t in ts))

def boot(a, b, ts, seed=20261202):
    rng = random.Random(seed)
    d = [sum(data[a][s][t] - data[b][s][t] for s in range(5)) / 5 for t in ts]
    n = len(d)
    vals = sorted(100 * sum(d[rng.randrange(n)] for _ in range(n)) / n for _ in range(B_BOOT))
    return round(vals[int(0.025 * B_BOOT)], 2), round(vals[int(0.975 * B_BOOT) - 1], 2)

def perm_het(a, b, cats, seed=7):
    rng = random.Random(seed)
    d = {t: sum(data[a][s][t] - data[b][s][t] for s in range(5)) / 5 for t in tasks}
    labs = [cats[t] for t in tasks]; mu = sum(d.values()) / len(d)
    def stat(lb):
        g = defaultdict(list)
        for t, l in zip(tasks, lb):
            g[l].append(d[t])
        return sum(len(v) * (sum(v) / len(v) - mu) ** 2 for v in g.values())
    s0 = stat(labs); cnt = 0
    for _ in range(B_PERM):
        lb = labs[:]; rng.shuffle(lb); cnt += stat(lb) >= s0 - 1e-12
    return round((cnt + 1) / (B_PERM + 1), 4)

out = {'genel_pass1': {k: round(acc(k), 2) for k in data}}
import statistics as _st
out['hero_pass1'] = {k: (round(acc(k), 3), round(_st.stdev([100 * sum(data[k][s][t] for t in tasks) / len(tasks) for s in range(5)]), 3)) for k in data}
print('hero (ort, seed std):', out['hero_pass1'])

# ---------------------------------------------------------------- 1) doğrulama: makaledeki farklar
PAPER = {'P1': ('H04', 'tek-pas', 4.76), 'P2': ('H04', 'T08@6', 2.32), 'P3': ('H03', 'T08@6', 1.34),
         'P4': ('H01', 'T08@2', 0.73), 'S6': ('H04', 'R6@6', 2.32), 'S7': ('R6@6', 'tek-pas', 2.44),
         'S8': ('T08@6', 'tek-pas', 2.44)}
dogrulama = {}
for k, (a, b, ref) in PAPER.items():
    v = round(acc(a) - acc(b), 2)
    dogrulama[k] = {'hesap': v, 'makale': ref, 'uyumlu': abs(v - ref) < 0.02}
out['dogrulama'] = dogrulama
print('Doğrulama (makaledeki Δ ile):', {k: (v['hesap'], v['makale'], v['uyumlu']) for k, v in dogrulama.items()})

# ---------------------------------------------------------------- 2) tüm küme, seed başına McNemar
def aile(kiyaslar):
    rows = {}
    per_seed_p = {s: [] for s in range(5)}
    for k, (a, b) in kiyaslar.items():
        for s in range(5):
            x, y = bc(a, b, s, tasks); per_seed_p[s].append(mcnemar_exact(x, y))
    adj = {s: holm(per_seed_p[s]) for s in range(5)}
    for i, (k, (a, b)) in enumerate(kiyaslar.items()):
        seeds = []
        for s in range(5):
            x, y = bc(a, b, s, tasks)
            seeds.append({'b': x, 'c': y, 'p': round(per_seed_p[s][i], 4), 'p_holm': round(adj[s][i], 4)})
        rows[k] = {'kiyas': f'{a} - {b}', 'delta': round(acc(a) - acc(b), 2), 'ga': boot(a, b, tasks),
                   'seedler': seeds,
                   'lehte_holm': sum(1 for z in seeds if z['b'] > z['c'] and z['p_holm'] < 0.05),
                   'aleyhte_holm': sum(1 for z in seeds if z['c'] > z['b'] and z['p_holm'] < 0.05)}
    return rows

out['mcnemar_birincil'] = aile({'P1': ('H04', 'tek-pas'), 'P2': ('H04', 'T08@6'),
                                'P3': ('H03', 'T08@6'), 'P4': ('H01', 'T08@2')})
out['mcnemar_ikincil'] = aile({'S6': ('H04', 'R6@6'), 'S7': ('R6@6', 'tek-pas'), 'S8': ('T08@6', 'tek-pas')})
for nm in ('mcnemar_birincil', 'mcnemar_ikincil'):
    for k, v in out[nm].items():
        print(f"  {k} {v['kiyas']}: Δ={v['delta']:+.2f} GA={v['ga']}  " +
              ' | '.join(f"{z['b']}/{z['c']} pH={z['p_holm']:.3f}" for z in v['seedler']) +
              f"  lehte={v['lehte_holm']}/5")

# ---------------------------------------------------------------- 3) görev türüne göre ayrıştırma
he = {json.loads(l)['task_id']: json.loads(l) for l in open(os.path.join(W, 'data', 'humaneval', 'test.jsonl'), encoding='utf-8')}
vis = json.load(open(os.path.join(W, 'data', 'denetim', 'gorunur_test_cikarim.json'), encoding='utf-8'))['per_problem']['humaneval']

def imza(t):
    p = he[t]['prompt']; ep = he[t]['entry_point']
    m = re.search(r'def\s+' + re.escape(ep) + r'\s*\((.*?)\)\s*(->\s*([^:]+))?:', p, re.S)
    return ((m.group(1) or '') + ' -> ' + (m.group(3) or '')) if m else ''

def kat_tur(t):
    s = imza(t)
    if re.search(r'\bstr\b', s): return 'metin'
    if re.search(r'List|list|Tuple|tuple|Dict|dict', s): return 'liste/dizi'
    if re.search(r'\bint\b|\bfloat\b|\bbool\b', s): return 'sayısal'
    c = he[t]['canonical_solution']
    if re.search(r"str\(|\.join|\.split|\[::-1\]|'|\"", c): return 'metin'
    if re.search(r'\[|for .* in', c): return 'liste/dizi'
    return 'sayısal'

def loc(t):
    return sum(1 for l in he[t]['canonical_solution'].splitlines() if l.strip() and not l.strip().startswith('#'))
L = sorted(loc(t) for t in tasks); q1, q2 = L[len(L) // 3], L[2 * len(L) // 3]
def kat_uzunluk(t):
    n = loc(t)
    return f'kısa (≤{q1})' if n <= q1 else (f'orta ({q1+1}–{q2})' if n <= q2 else f'uzun (>{q2})')

def kat_gorunur(t):
    k = vis.get(t, {}).get('kalan', 0)
    return '0 test' if k == 0 else ('1 test' if k == 1 else '2+ test')

SIRA = {'gorunur': ['2+ test', '1 test', '0 test'], 'tur': ['metin', 'liste/dizi', 'sayısal']}
KIYAS = {'H04 - tek-pas': ('H04', 'tek-pas'), 'H04 - T08@6': ('H04', 'T08@6')}
out['ayristirma'] = {}
for eksen, fn in (('gorunur', kat_gorunur), ('tur', kat_tur), ('uzunluk', kat_uzunluk)):
    cats = {t: fn(t) for t in tasks}
    groups = defaultdict(list)
    for t in tasks:
        groups[cats[t]].append(t)
    labels = SIRA.get(eksen) or sorted(groups, key=lambda l: {'k': 0, 'o': 1, 'u': 2}[l[0]])
    hucre = [(l, kn) for l in labels for kn in KIYAS]
    pmat = {s: [] for s in range(5)}
    for s in range(5):
        for l, kn in hucre:
            a, b = KIYAS[kn]; x, y = bc(a, b, s, groups[l]); pmat[s].append(mcnemar_exact(x, y))
    adj = {s: holm(pmat[s]) for s in range(5)}
    ek = {'n_kategori': {l: len(groups[l]) for l in labels}, 'heterojenlik_p': {}, 'hucreler': []}
    for kn, (a, b) in KIYAS.items():
        ek['heterojenlik_p'][kn] = perm_het(a, b, cats)
    for i, (l, kn) in enumerate(hucre):
        a, b = KIYAS[kn]; ts = groups[l]
        seeds = []
        for s in range(5):
            x, y = bc(a, b, s, ts)
            seeds.append({'b': x, 'c': y, 'p': round(pmat[s][i], 4), 'p_holm': round(adj[s][i], 4)})
        ek['hucreler'].append({'kategori': l, 'kiyas': kn, 'n': len(ts), 'p0': round(acc(b, ts), 2), 'pA': round(acc(a, ts), 2),
                               'delta': round(acc(a, ts) - acc(b, ts), 2), 'ga': boot(a, b, ts),
                               'lehte_duz': sum(1 for z in seeds if z['b'] > z['c'] and z['p'] < 0.05),
                               'lehte_holm': sum(1 for z in seeds if z['b'] > z['c'] and z['p_holm'] < 0.05),
                               'min_p_holm': min(z['p_holm'] for z in seeds), 'seedler': seeds})
    # tek-pas ve kontrol doğrulukları da (tablo için)
    ek['pass1'] = {l: {k: round(acc(k, groups[l]), 2) for k in ('tek-pas', 'R6@6', 'T08@6', 'H04')} for l in labels}
    out['ayristirma'][eksen] = ek
    print(f'\n== {eksen}: n={ek["n_kategori"]}  heterojenlik={ek["heterojenlik_p"]}')
    for h in ek['hucreler']:
        print(f"   {h['kategori']:<12} {h['kiyas']:<13} n={h['n']:3d} {h['p0']:5.1f}->{h['pA']:5.1f} Δ={h['delta']:+5.2f} GA={h['ga']} lehte {h['lehte_duz']}/{h['lehte_holm']} minpH={h['min_p_holm']:.3f}")

# ---------------------------------------------------------------- 4) HumanEval+
if PLUS_JSON != '-' and os.path.exists(PLUS_JSON):
    P = json.load(open(PLUS_JSON, encoding='utf-8'))
    # EvalPlus'in kendi kanonik cozumunun bu ortamda gecemedigi gorevler HumanEval+ analizinden cikarilir
    _den = os.path.join(os.path.dirname(PLUS_JSON), 'humanevalplus_kanonik_denetim.json')
    HARIC = set(json.load(open(_den, encoding='utf-8'))['evalplus_kanonik_gecmeyen']) if os.path.exists(_den) else set()
    tasks_p = [t for t in tasks if t not in HARIC]
    plus = defaultdict(lambda: defaultdict(dict)); base_chk = 0; mism = 0
    for r in P['sonuclar']:
        plus[r['kol']][r['seed']][r['task_id']] = r['plus_gecti']
        base_chk += 1; mism += (r['taban_gecti'] != data[r['kol']][r['seed']][r['task_id']])
    def pacc(k, ts=None):
        ts = ts or tasks_p
        return 100 * sum(plus[k][s][t] for s in range(5) for t in ts) / (5 * len(ts))
    def pbc(a, b, s):
        return (sum(plus[a][s][t] and not plus[b][s][t] for t in tasks_p), sum(plus[b][s][t] and not plus[a][s][t] for t in tasks_p))
    def pboot(a, b, seed=20261202):
        rng = random.Random(seed)
        d = [sum(plus[a][s][t] - plus[b][s][t] for s in range(5)) / 5 for t in tasks_p]; n = len(d)
        vals = sorted(100 * sum(d[rng.randrange(n)] for _ in range(n)) / n for _ in range(B_BOOT))
        return round(vals[int(0.025 * B_BOOT)], 2), round(vals[int(0.975 * B_BOOT) - 1], 2)
    kyas = {'P1': ('H04', 'tek-pas'), 'P2': ('H04', 'T08@6'), 'P3': ('H03', 'T08@6')}
    ps = {s: [mcnemar_exact(*pbc(a, b, s)) for (a, b) in kyas.values()] for s in range(5)}
    adj = {s: holm(ps[s]) for s in range(5)}
    pk = {}
    for i, (k, (a, b)) in enumerate(kyas.items()):
        seeds = [{'b': pbc(a, b, s)[0], 'c': pbc(a, b, s)[1], 'p_holm': round(adj[s][i], 4)} for s in range(5)]
        pk[k] = {'kiyas': f'{a} - {b}', 'delta': round(pacc(a) - pacc(b), 2), 'ga': pboot(a, b), 'seedler': seeds,
                 'lehte_holm': sum(1 for z in seeds if z['b'] > z['c'] and z['p_holm'] < 0.05)}
    # kör nokta: taban testi geçip HumanEval+'ta kalan nihai kodlar
    kor = {k: round(100 * sum(data[k][s][t] and not plus[k][s][t] for s in range(5) for t in tasks_p) /
                    max(1, sum(data[k][s][t] for s in range(5) for t in tasks_p)), 2) for k in ARMS}
    out['humanevalplus'] = {'taban_tutarsizlik': mism, 'kayit': base_chk, 'kanonik_gecmeyen': P['kanonik_gecmeyen'],
                            'pass1_plus': {k: round(pacc(k), 2) for k in ARMS},
                            'pass1_taban': {k: round(acc(k, tasks_p), 2) for k in ARMS}, 'haric': sorted(HARIC), 'n_problem': len(tasks_p),
                            'kiyaslar': pk, 'gecen_kodda_plus_kaybi_yuzde': kor}
    print('\nHumanEval+:', out['humanevalplus']['pass1_plus'], 'taban tutarsızlığı:', mism, 'kanonik geçmeyen:', P['kanonik_gecmeyen'])
    for k, v in pk.items():
        print(f"   {k} {v['kiyas']}: Δ={v['delta']:+.2f} GA={v['ga']} lehte={v['lehte_holm']}/5 " + ' '.join(f"{z['b']}/{z['c']}" for z in v['seedler']))
    print('   taban-geçen kodun HumanEval+ kaybı [%]:', kor)

json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\nyazıldı ->', OUT)

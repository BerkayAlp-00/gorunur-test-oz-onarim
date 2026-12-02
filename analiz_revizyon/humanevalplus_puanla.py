# -*- coding: utf-8 -*-
"""HumanEval+ ile keşifsel yeniden puanlama (yeni model çağrısı YOK).

Kilitli test koşumlarının dondurulmuş nihai kodları (problemler.jsonl -> 'kod'), deneyin kendi
sandbox'ı ve kendi program kurma kuralıyla (gorevler.program_onek) EvalPlus HumanEval+ testlerine
karşı çalıştırılır. Kollar: tek-pas, H04, H03, R6@6, T08@6; 5 seed; 164 problem.

Çalıştırma (deneyin sanal ortamıyla):
  <venv python> -I -X utf8 humanevalplus_puanla.py <deney_workspace> <humanevalplus_test.json> <cikti.json>
"""
import hashlib, json, os, re, sys, glob
from concurrent.futures import ThreadPoolExecutor

W, PLUS, OUT = sys.argv[1:4]
sys.path.insert(0, os.path.join(W, 'scripts'))
from ortak import sandbox as SB          # noqa: E402
from ortak import gorevler as G          # noqa: E402
from pathlib import Path
# EvalPlus testleri numpy kullanir; reliability_guard numpy'nin icindeki os cagrilarini kapattigi icin
# deneyin kosucusunun, numpy'yi koruma ONCESI yukleyen bir kopyasi kullanilir (koruma acik kalir).
SB.KOSUCU = Path(__file__).resolve().with_name('_kosucu_numpy.py')

ARMS = {'tek-pas': 'K5-baseline', 'H04': 'K5-H04_repl_k5_deger', 'H03': 'K5-H03_repl_k5',
        'R6@6': 'K5-baseline_resample6', 'T08@6': 'K5-baseline_resample6_T08'}
ZAMAN = 60.0

he = {json.loads(l)['task_id']: json.loads(l)
      for l in open(os.path.join(W, 'data', 'humaneval', 'test.jsonl'), encoding='utf-8')}
plus = {r['task_id']: r for r in json.load(open(PLUS, encoding='utf-8'))}
assert set(he) == set(plus) and len(he) == 164

def gorev(t):
    r = he[t]
    return {'task_id': t, 'tur': 'humaneval', 'prompt': r['prompt'], 'entry_point': r['entry_point']}

def run_dir(var, s):
    c = [p for p in glob.glob(os.path.join(W, 'runs', f'*_{var}_s{s}'))
         if os.path.basename(p).split('_', 1)[1] == f'{var}_s{s}']
    assert len(c) == 1, (var, s, c)
    return c[0]

# 1) programları topla
isler = {}          # anahtar -> (task, program)
atama = {}          # (kol, seed, task) -> anahtar
taban = {}          # (kol, seed, task) -> orijinal gizli sonuç
for kol, var in ARMS.items():
    for s in range(5):
        for ln in open(os.path.join(run_dir(var, s), 'problemler.jsonl'), encoding='utf-8'):
            r = json.loads(ln); t = r['task_id']; g = gorev(t)
            kod = r['kod'] or ''
            kb = {'kod': kod, 'tanimli': G._ust_duzey_tanimli(G._ayrisir(kod), g['entry_point'])}
            prog = G.program_onek(g, kb)
            k = hashlib.sha256((t + '\x00' + prog).encode('utf-8')).hexdigest()
            isler[k] = (t, prog); atama[(kol, s, t)] = k
            gg = r['gizli_gecti']; taban[(kol, s, t)] = (gg is True) or (gg == 'True')
# kanonik çözümler (kontrol)
for t in he:
    prog = he[t]['prompt'] + he[t]['canonical_solution']
    isler['KANONIK:' + t] = (t, prog)

print(f'benzersiz program: {len(isler)} (kol-seed-problem: {len(atama)})', flush=True)

def kos(item):
    k, (t, prog) = item
    r = SB.calistir(prog, ['check(%s)' % plus[t]['entry_point']], plus[t]['test'], zaman_asimi=ZAMAN)
    return k, r['sinif'], r.get('hata_turu')

sonuc = {}
with ThreadPoolExecutor(max_workers=8) as ex:
    for i, (k, sinif, ht) in enumerate(ex.map(kos, isler.items()), 1):
        sonuc[k] = {'sinif': sinif, 'hata_turu': ht}
        if i % 100 == 0:
            print(f'  {i}/{len(isler)}', flush=True)

kanonik_kalan = [t for t in he if sonuc['KANONIK:' + t]['sinif'] != 'pass']
kayit = {'kanonik_gecmeyen': kanonik_kalan,
         'zaman_asimi_sn': ZAMAN,
         'sonuclar': [{'kol': kol, 'seed': s, 'task_id': t, 'taban_gecti': taban[(kol, s, t)],
                       'plus_gecti': sonuc[atama[(kol, s, t)]]['sinif'] == 'pass',
                       'plus_sinif': sonuc[atama[(kol, s, t)]]['sinif']}
                      for (kol, s, t) in sorted(atama)]}
json.dump(kayit, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('kanonik çözümün geçemediği HumanEval+ görevleri:', kanonik_kalan)
print('bitti ->', OUT)

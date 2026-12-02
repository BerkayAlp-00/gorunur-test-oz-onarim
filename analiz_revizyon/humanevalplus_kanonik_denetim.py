import json, sys, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
W, PLUS, OUTD = sys.argv[1:4]
sys.path.insert(0, os.path.join(W, 'scripts'))
from ortak import sandbox as SB
SB.KOSUCU = Path(OUTD) / '_kosucu_numpy.py'
plus = {r['task_id']: r for r in json.load(open(PLUS, encoding='utf-8'))}
he = {json.loads(l)['task_id']: json.loads(l) for l in open(os.path.join(W, 'data', 'humaneval', 'test.jsonl'), encoding='utf-8')}
def run(t):
    r = SB.calistir(plus[t]['prompt'] + plus[t]['canonical_solution'], ['check(%s)' % plus[t]['entry_point']], plus[t]['test'], zaman_asimi=60)
    return t, r['sinif'], r.get('hata_turu'), round(r['sure_sn'], 1)
with ThreadPoolExecutor(8) as ex:
    res = list(ex.map(run, list(plus)))
bad = [x for x in res if x[1] != 'pass']
print('EvalPlus kanonik cozumu gecemeyen:', len(bad), bad[:10])
diff = [t for t in plus if plus[t]['canonical_solution'].strip() != he[t]['canonical_solution'].strip()]
print('EvalPlus kanonik cozumu ozgunden farkli olan gorev sayisi:', len(diff))
print('max sure:', max(x[3] for x in res))
json.dump({'evalplus_kanonik_gecmeyen': [x[0] for x in bad], 'kanonik_farkli': diff}, open(os.path.join(OUTD, 'sonuc', 'humanevalplus_kanonik_denetim.json'), 'w'), indent=1)

# -*- coding: utf-8 -*-
"""ayristirma.json'daki ana sayıları kısa biçimde yazdırır (README ve kontrol için)."""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
R = json.load(open(sys.argv[1], encoding='utf-8'))
print('hero', R['hero_pass1'])
for fam in ('mcnemar_birincil', 'mcnemar_ikincil'):
    for k, v in R[fam].items():
        print(k, v['kiyas'], v['delta'], v['ga'], [f"{z['b']}/{z['c']}" for z in v['seedler']], 'holm lehte', v['lehte_holm'])
for e in ('gorunur', 'tur', 'uzunluk'):
    E = R['ayristirma'][e]
    print(e, E['n_kategori'], E['heterojenlik_p'])
    for h in E['hucreler']:
        print('  ', h['kategori'], h['kiyas'], h['p0'], h['pA'], h['delta'], h['ga'], h['lehte_duz'], h['lehte_holm'])
P = R['humanevalplus']
print('plus', P['pass1_taban'], P['pass1_plus'], P['gecen_kodda_plus_kaybi_yuzde'])
for k, v in P['kiyaslar'].items():
    print(k, v['delta'], v['ga'], v['lehte_holm'])

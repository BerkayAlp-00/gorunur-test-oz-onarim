# Rakip yamaları (R2)

**Yama yok.** `rakip/human-eval/` (openai/human-eval @ `6d43fb980f9fee3c892a914eda09951f772ad10d`) indirildiği hâliyle durur.
Bütünlüğü `rakip/human-eval.pin.json` dosyasındaki dosya başına sha256 değerleriyle doğrulanır:
`python -I -X utf8 scripts/harness_indir.py --dogrula`.

**Yürütücü dışarıda.** Resmî `human_eval/execution.py` Windows'ta kullanılmıyor. `signal.setitimer`/`SIGALRM` tabanlı
`time_limit`, `multiprocessing` + `reliability_guard` ve `resource` limitleri bu platformda ya hiç yok ya da farklı davranıyor.
(Bu commit'te `exec(check_program, exec_globals)` satırı etkin.) Yürütme bizim sandbox'ımızda yapılıyor:
`scripts/ortak/sandbox.py` + `scripts/ortak/_kosucu.py`. Bu sandbox resmî kodu import etmez, kopyalamaz ve değiştirmez.
Mantık eşdeğerliği `rakip/KURULUM.md` §4'te belgeli. Makinede de sınanıyor: `scripts/ortak/test_sandbox.py` bölüm D
(`check_program` ifadesi resmî AST'den, `reliability_guard` atama kümesi, `exec_globals = {}`), bölüm E ve isteğe bağlı F
(canonical çözümlerde kademeli koşum ile resmî tek-program biçimi aynı sonucu veriyor).

Resmî paket ortama **kurulmaz** (`pip install -e` yapılmaz; bu numpy, tqdm ve fire paketlerini getirirdi). Depo yalnızca
referans için tutuluyor: `check_program` biçimi, `reliability_guard` ve `estimate_pass_at_k`. pass@k kestiricisi
`scripts/ortak/metrik.py` dosyasında numpy'siz ve aynı sayısal biçimle yeniden yazıldı. Bölüm C'de tam C(n,k) formülüne karşı
sınanıyor.

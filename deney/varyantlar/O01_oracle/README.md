# O01_ORACLE_k5_deger — ORACLE üst sınır kolu (şampiyon / K5 dışı)

Ebeveynden (`H04_repl_k5_deger`) farkı: döngünün test kümesi görünür `test_list[0]` → tüm `test_list` (durma =
`G.gizli_degerlendir` pass; geri besleme = ilk kalan assert, H04'ün `geri_besleme()`'si, gerekirse görev kopyasıyla).

```
python -I -X utf8 varyantlar/O01_oracle/oracle_kos.py --kume val --seed S --k-max 5 --geri-besleme deger --test-kaynagi oracle [--limit N] --cikti {RUN_DIR}
```
Çekirdek eki: `dongu_cekirdek.py --test-kaynagi {gorunur,oracle}` (varsayılan `gorunur`; davranış/istekler bit-bit H04).
Oracle kodu yalnız `oracle` kipinde çalışır. Kart: `hipotezler/O01.md`. Kuyruk: `kuyruk/tur3-oracle.jsonl` (ayrı; sızıntı
sayacı burada tasarım gereği > 0). Yalnız `sonuclar/leaderboard-oracle.md` içinde raporlanır.

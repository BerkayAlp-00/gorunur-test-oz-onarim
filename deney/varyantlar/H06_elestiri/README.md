# H06_repl_k5_deger_elestiri

Ebeveynden (`H04_repl_k5_deger`) farkı: görünür test ilk geçtiğinde ve kullanılan çağrı ≤ 4 ise ayrı bir eleştirmen
çağrısı (yalnız problem metni + görünür test + aday kod); `VERDICT: DEFECT` ise tek revizyon turu; revize kod görünürü
geçerse seçilir, aksi H04 kodu korunur. Toplam çağrı tavanı 6.

```
python -I -X utf8 varyantlar/H01_repl_k1/dongu_kos.py --kume val --seed S --k-max 5 --geri-besleme deger --elestirmen gecti [--limit N] --cikti {RUN_DIR}
```
Bu dizinde yalnız sabit metinler (`elestiri_sablon.py`, kartta bayt bayt ön-kayıtlı). Çekirdek eki:
`dongu_cekirdek.py --elestirmen {yok,gecti}` (varsayılan `yok`; bit-bit H04). Eleştirmen ham çıktısı `{RUN_DIR}/elestiri.jsonl`.
Kart: `hipotezler/H06.md`. Kuyruk: `kuyruk/tur3.jsonl`.

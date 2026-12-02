# baseline_resample / baseline_resample6 (eşit-bütçe kontrol kolları, hipotez değil)

Ebeveynden (`baseline`) farkı: aynı prompt'la `ornek_seed(s, j)` seed'leriyle en çok `n_max` örnek çekilir ve görünür testi
geçen ilk örnekte durulur. Hiçbiri geçmezse son örnek kullanılır. `n_max=2` H01/H02'nin, `n_max=6` H03'ün karar kolu.

```
python -I -X utf8 varyantlar/baseline_resample/resample_kos.py --kume val --seed S --n-max 2|6 [--limit N] --cikti {RUN_DIR}
```
Ayrıntı: `varyantlar/KURULUM.md`.

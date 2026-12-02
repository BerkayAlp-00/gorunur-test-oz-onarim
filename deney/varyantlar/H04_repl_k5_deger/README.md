# H04_repl_k5_deger

Ebeveynden (`H03_repl_k5`) farkı: `--geri-besleme iz` → `deger`. H02'nin değer satırları her assertion-fail turunda `{iz}`
bloğunun altına eklenir. k_max=5, birikimli geçmiş, T=0.2 ve seed eşlemesi H03 ile aynıdır. Tur 1 istekleri H02 ile özdeştir
ve önbellekten gelir. Kod değişikliği yok.

```
python -I -X utf8 varyantlar/H01_repl_k1/dongu_kos.py --kume val --seed S --k-max 5 --geri-besleme deger [--limit N] --cikti {RUN_DIR}
```
Bu dizinde kod yok; giriş noktası `H01_repl_k1/dongu_kos.py`. Kart: `hipotezler/H04.md`. Kuyruk: `kuyruk/tur2.jsonl`.

# H01_repl_k1

Ebeveynden (`baseline`) farkı: ilk örnek görünür testi geçemezse görünür testin `iz` metni sabit şablonla aynı sohbete eklenir
ve 1 düzeltme çağrısı yapılır (`GERI_BESLEME_HASH` = `beb364944b654d86`).

```
python -I -X utf8 varyantlar/H01_repl_k1/dongu_kos.py --kume val --seed S --k-max 1 --geri-besleme iz [--limit N] --cikti {RUN_DIR}
```
Aynı betik H02 (`--geri-besleme deger`) ve H03 (`--k-max 5`) için de kullanılır. Ayrıntı: `varyantlar/KURULUM.md`.

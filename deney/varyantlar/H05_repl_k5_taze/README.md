# H05_repl_k5_taze

Ebeveynden (`H03_repl_k5`) farkı: geçmiş politikası `birikir` → `taze`. Tur r ≥ 2 isteği = `G.mesajlar(gorev)` (sistem +
kullanıcı) + yalnız tur r−1'in ham yanıtı + tur r−1'in geri beslemesi (4 mesaj). Geri besleme (`iz`), k_max=5, T=0.2 ve
`ornek_seed(s,r)` H03 ile aynıdır. Tur 1 istekleri H01/H03 ile özdeştir ve önbellekten gelir.

```
python -I -X utf8 varyantlar/H01_repl_k1/dongu_kos.py --kume val --seed S --k-max 5 --geri-besleme iz --gecmis taze [--limit N] --cikti {RUN_DIR}
```
Çekirdek eki: `varyantlar/dongu_cekirdek.py` `--gecmis {birikir,taze}` (varsayılan `birikir`, davranış ve istek gövdeleri
bit-bit aynı). Yalnız `taze` kipte `val_taze_maks_mesaj_sayisi` (beklenen 4) yazılır; repl kolunda `metrics.json`'a
`gecmis_politikasi` eklenir. Geriye uyumluluk kanıtı: kuyruk `tur2` aşama 1–2 `H03-t2` kolu (0 canlı çağrı, tur-1 H03 değerleri).
Kart: `hipotezler/H05.md`.

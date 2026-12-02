# Beklenti Kapısı — kuyruk `tur3` aşama 1 → **GEÇTİ**
*2026-10-18 17:17* · metrik `val_pass1` (max) · beklenti: `tur3.beklenti.json` · 3 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t3-duman | 1 | 1 | 1 | 1.0 |
| H04-t3-duman | 1 | 1 | 1 | 1.0 |
| H06_repl_k5_deger_elestiri-duman | 1 | 1 | 1 | 1.1 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | baseline-t3-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | H04-t3-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | H06_repl_k5_deger_elestiri-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | min_kosum | 3 başarılı koşum (en az 3) |
| 🟢 OK | aralik | H04-t3-duman: ort 1 ∈ [0.9995, 1.0] (tur2 H04_repl_k5_deger-duman = 1.0 (sonuclar/beklenti-tur2-asama1.md satır 8); önbellek determinizmi; --elestirmen/--test-kaynagi eklemesinin geriye uyumluluğu) |
| 🟢 OK | ikincil_aralik | baseline-t3-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-duman/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-duman/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-duman/s0 val_elestiri_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-duman/s0 val_elestiri_geri_donus_ihlali=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-duman/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-duman/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-duman/s0 val_elestiri_toplam_cagri_maks=3 ∈ [1,6] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-duman/s0 val_elestiri_tetiklenen=10 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-duman/s0 val_dongu_onbellek_disi_sayisi=0 ∈ [0,0] |

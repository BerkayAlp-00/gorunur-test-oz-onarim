# Beklenti Kapısı — kuyruk `tur2` aşama 1 → **GEÇTİ**
*2026-10-18 15:15* · metrik `val_pass1` (max) · beklenti: `tur2.beklenti.json` · 4 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t2-duman | 1 | 1 | 1 | 0.9 |
| H03-t2-duman | 1 | 1 | 1 | 0.9 |
| H04_repl_k5_deger-duman | 1 | 1 | 1 | 1.0 |
| H05_repl_k5_taze-duman | 1 | 1 | 1 | 0.9 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | baseline-t2-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | H03-t2-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | H04_repl_k5_deger-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | H05_repl_k5_taze-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | min_kosum | 4 başarılı koşum (en az 4) |
| 🟢 OK | aralik | H03-t2-duman: ort 1 ∈ [0.9995, 1.0] (tur1-k H03_repl_k5-duman = 1.0 (leaderboard-vs-baseline_resample6 satır 8); önbellek determinizmi; --gecmis eklemesinin geriye uyumluluğu) |
| 🟢 OK | ikincil_aralik | baseline-t2-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t2-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t2-duman/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-duman/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-duman/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |

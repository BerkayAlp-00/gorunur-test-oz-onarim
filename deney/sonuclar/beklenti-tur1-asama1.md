# Beklenti Kapısı — kuyruk `tur1` aşama 1 → **GEÇTİ**
*2026-10-17 00:52* · metrik `val_pass1` (max) · beklenti: `tur1.beklenti.json` · 4 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t1-duman | 1 | 1 | 1 | 1.1 |
| baseline_resample-duman | 1 | 1 | 1 | 1.0 |
| H01_repl_k1-duman | 1 | 1 | 1 | 0.9 |
| H02_repl_k1_deger-duman | 1 | 1 | 1 | 1.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | baseline-t1-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | baseline_resample-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | H01_repl_k1-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | H02_repl_k1_deger-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | min_kosum | 4 başarılı koşum (en az 4) |
| 🟢 OK | ikincil_aralik | baseline-t1-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample-duman/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-duman/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-duman/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |

# Beklenti Kapısı — kuyruk `tur2-t08` aşama 1 → **GEÇTİ**
*2026-10-18 14:57* · metrik `val_pass1` (max) · beklenti: `tur2-t08.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t2k-duman | 1 | 1 | 1 | 0.9 |
| baseline_resample6_T08-duman | 1 | 1 | 1 | 1.2 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | baseline-t2k-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | baseline_resample6_T08-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 1) |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-duman/s0 val_ilk_pas_istek_eslesme_orani=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t2k-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-duman/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |

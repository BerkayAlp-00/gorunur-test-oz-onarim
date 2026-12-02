# Beklenti Kapısı — kuyruk `tur1-k` aşama 1 → **GEÇTİ**
*2026-10-17 01:04* · metrik `val_pass1` (max) · beklenti: `tur1-k.beklenti.json` · 3 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t1k-duman | 1 | 1 | 1 | 1.0 |
| baseline_resample6-duman | 1 | 1 | 1 | 1.0 |
| H03_repl_k5-duman | 1 | 1 | 1 | 1.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | baseline-t1k-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | baseline_resample6-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | H03_repl_k5-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | min_kosum | 3 başarılı koşum (en az 3) |
| 🟢 OK | ikincil_aralik | baseline_resample6-duman/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-duman/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |

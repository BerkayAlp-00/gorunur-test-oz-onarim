# Beklenti Kapısı — kuyruk `k3-baseline` aşama 1 → **GEÇTİ**
*2026-10-16 21:27* · metrik `val_pass1` (max) · beklenti: `k3-baseline.beklenti.json` · 1 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-duman | 1 | 1 | 1 | 6.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 1 başarılı koşum (en az 1) |
| 🟢 OK | aralik | baseline-duman: ort 1 ∈ [0.1, 1.0] (vekil çıpa alt sınırı 0.536 (literatur-cipa.md); n=10'da 0.10 altı tesadüf değil boru hattı arızasıdır (binom P(X≤1|n=10,p=0.54)≈0.006)) |
| 🟢 OK | ikincil_aralik | baseline-duman/s0 val_syntax_orani=0 ∈ [0.0,0.5] |
| 🟢 OK | ikincil_aralik | baseline-duman/s0 cagri_per_problem=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | baseline-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-duman/s0 kesik_yanit_orani=0 ∈ [0.0,0.1] |

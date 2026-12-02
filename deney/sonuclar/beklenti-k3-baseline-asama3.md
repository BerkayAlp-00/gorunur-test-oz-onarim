# Beklenti Kapısı — kuyruk `k3-baseline` aşama 3 → **GEÇTİ**
*2026-10-16 21:37* · metrik `val_pass1` (max) · beklenti: `k3-baseline.beklenti.json` · 5 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline | 5 | 0.7292 | 0.7393, 0.7237, 0.7315, 0.7276, 0.7237 | 92.4 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 5 başarılı koşum (en az 5) |
| 🟢 OK | farkli_seedler_farkli | baseline: seed'ler farklı |
| 🟢 OK | aralik | baseline: ort 0.7292 ∈ [0.476, 0.746] (vekil çıpa 0.536–0.686 ± 2×tolerans(0.030) = SARI sınırı (literatur-cipa.md §4); dışı = KIRMIZI bölge, teşhis) |
| 🟢 OK | ikincil_aralik | baseline/s0 cagri_per_problem=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | baseline/s1 cagri_per_problem=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | baseline/s2 cagri_per_problem=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | baseline/s3 cagri_per_problem=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | baseline/s4 cagri_per_problem=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | baseline/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |

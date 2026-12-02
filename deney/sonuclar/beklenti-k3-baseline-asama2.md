# Beklenti Kapısı — kuyruk `k3-baseline` aşama 2 → **GEÇTİ**
*2026-10-16 21:29* · metrik `val_pass1` (max) · beklenti: `k3-baseline.beklenti.json` · 3 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-onucus | 3 | 0.7778 | 0.8, 0.7833, 0.75 | 24.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 3 başarılı koşum (en az 3) |
| 🟢 OK | farkli_seedler_farkli | baseline-onucus: seed'ler farklı |
| 🟢 OK | aralik | baseline-onucus: ort 0.7778 ∈ [0.41, 0.81] (vekil çıpa 0.536–0.686 (literatur-cipa.md, Ministral 3 8B) ± 2×SE(n=60, p≈0.61)=±0.126 — alt küme küçük olduğu için genişletildi) |
| 🟢 OK | ikincil_aralik | baseline-onucus/s0 val_syntax_orani=0 ∈ [0.0,0.25] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s1 val_syntax_orani=0 ∈ [0.0,0.25] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s2 val_syntax_orani=0 ∈ [0.0,0.25] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s0 val_timeout_orani=0 ∈ [0.0,0.1] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s1 val_timeout_orani=0 ∈ [0.0,0.1] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s2 val_timeout_orani=0 ∈ [0.0,0.1] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s0 cagri_per_problem=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s1 cagri_per_problem=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s2 cagri_per_problem=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s1 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | baseline-onucus/s2 kesik_yanit_orani=0 ∈ [0.0,0.05] |

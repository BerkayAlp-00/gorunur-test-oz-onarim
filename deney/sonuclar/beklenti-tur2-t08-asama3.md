# Beklenti Kapısı — kuyruk `tur2-t08` aşama 3 → **GEÇTİ**
*2026-10-18 15:15* · metrik `val_pass1` (max) · beklenti: `tur2-t08.beklenti.json` · 5 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline_resample6_T08 | 5 | 0.7875 | 0.7938, 0.7821, 0.8016, 0.7782, 0.7821 | 177.3 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline_resample6_T08: seed'ler farklı |
| 🟢 OK | min_kosum | 5 başarılı koşum (en az 5) |
| 🟢 OK | aralik | baseline_resample6_T08: ort 0.7875 ∈ [0.729, 0.851] (K01 kartı: alt = K3 baseline 0.72916 (6 filtreli T=0.8 örneği tek T=0.2 örneğinin altında kalamaz → örnekleme kusuru); üst = r 0.45 x 0.2708 + 0.729) |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s0 val_pass1_n1=0.7276 ∈ [0.66,0.755] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s1 val_pass1_n1=0.716 ∈ [0.66,0.755] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s2 val_pass1_n1=0.7082 ∈ [0.66,0.755] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s3 val_pass1_n1=0.716 ∈ [0.66,0.755] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s4 val_pass1_n1=0.7315 ∈ [0.66,0.755] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s0 cagri_per_problem=1.794 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s1 cagri_per_problem=1.942 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s2 cagri_per_problem=1.848 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s3 cagri_per_problem=1.914 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s4 cagri_per_problem=1.852 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s0 val_ek_cagri_sayisi=204 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s1 val_ek_cagri_sayisi=242 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s2 val_ek_cagri_sayisi=218 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s3 val_ek_cagri_sayisi=235 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s4 val_ek_cagri_sayisi=219 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s0 val_ilk_pas_istek_eslesme_orani=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s1 val_ilk_pas_istek_eslesme_orani=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s2 val_ilk_pas_istek_eslesme_orani=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s3 val_ilk_pas_istek_eslesme_orani=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s4 val_ilk_pas_istek_eslesme_orani=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s1 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s2 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s3 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08/s4 val_butce_asimi_sayisi=0 ∈ [0,0] |

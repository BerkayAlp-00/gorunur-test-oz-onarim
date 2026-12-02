# Beklenti Kapısı — kuyruk `tur2-t08` aşama 2 → **GEÇTİ**
*2026-10-18 14:59* · metrik `val_pass1` (max) · beklenti: `tur2-t08.beklenti.json` · 6 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t2k-onucus | 3 | 0.7778 | 0.8, 0.7833, 0.75 | 2.4 |
| baseline_resample6_T08-onucus | 3 | 0.8333 | 0.8333, 0.8167, 0.85 | 49.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline-t2k-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_resample6_T08-onucus: seed'ler farklı |
| 🟢 OK | aralik | baseline-t2k-onucus: ort 0.7778 ∈ [0.777278, 0.778278] (K3 baseline-onucus ort 0.7777777 (kuyruk/tur1-k.beklenti.json ile aynı); önbellek determinizmi) |
| 🟢 OK | aralik | baseline_resample6_T08-onucus: ort 0.8333 ∈ [0.7, 0.9] (aynı 60 problemde baseline-onucus 0.778, resample6-onucus (T=0.2) 0.811; K01 beklentisi T08@6 r 0.13-0.30; 60 problem x 3 seed örnekleme SE ≈ 0.03) |
| 🟢 OK | tavan | baseline_resample6_T08-onucus vs baseline-t2k-onucus: kazanç +0.05556 ≤ tavan 0.122  |
| 🟢 OK | ikincil_aralik | baseline-t2k-onucus/s0 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | baseline-t2k-onucus/s1 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | baseline-t2k-onucus/s2 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s0 cagri_per_problem=1.7 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s1 cagri_per_problem=1.8 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s2 cagri_per_problem=1.717 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s0 val_ek_cagri_sayisi=42 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s1 val_ek_cagri_sayisi=48 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s2 val_ek_cagri_sayisi=43 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s0 val_ilk_pas_istek_eslesme_orani=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s1 val_ilk_pas_istek_eslesme_orani=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s2 val_ilk_pas_istek_eslesme_orani=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t2k-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t2k-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t2k-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s1 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6_T08-onucus/s2 val_butce_asimi_sayisi=0 ∈ [0,0] |

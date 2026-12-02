# Beklenti Kapısı — kuyruk `tur1` aşama 2 → **GEÇTİ**
*2026-10-17 00:53* · metrik `val_pass1` (max) · beklenti: `tur1.beklenti.json` · 12 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t1-onucus | 3 | 0.7778 | 0.8, 0.7833, 0.75 | 2.8 |
| baseline_resample-onucus | 3 | 0.8056 | 0.8167, 0.8, 0.8 | 6.7 |
| H01_repl_k1-onucus | 3 | 0.8556 | 0.8667, 0.85, 0.85 | 8.4 |
| H02_repl_k1_deger-onucus | 3 | 0.8444 | 0.85, 0.85, 0.8333 | 7.7 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline-t1-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_resample-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_repl_k1-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_repl_k1_deger-onucus: seed'ler farklı |
| 🟢 OK | aralik | baseline-t1-onucus: ort 0.7778 ∈ [0.777278, 0.778278] (K3 baseline-onucus (aynı 60 problem, s0-2; ort 0.7777777 = (0.8+0.783333+0.75)/3, runs/20261016-2127*_baseline-onucus_s0..s2); llm_istemci önbellek determinizmi (aynı istek = aynı yanıt)) |
| 🟢 OK | yon_vs | H01_repl_k1-onucus vs baseline-t1-onucus: yönlü fark +0.07778, beklenen + (en az 0.0) |
| 🟢 OK | yon_vs | H02_repl_k1_deger-onucus vs baseline-t1-onucus: yönlü fark +0.06667, beklenen + (en az 0.0) |
| 🟢 OK | yon_vs | baseline_resample-onucus vs baseline-t1-onucus: yönlü fark +0.02778, beklenen + (en az 0.0) |
| 🟢 OK | tavan | H01_repl_k1-onucus vs baseline-t1-onucus: kazanç +0.07778 ≤ tavan 0.108  |
| 🟢 OK | tavan | H02_repl_k1_deger-onucus vs baseline-t1-onucus: kazanç +0.06667 ≤ tavan 0.108  |
| 🟢 OK | tavan | H01_repl_k1-onucus vs baseline_resample-onucus: kazanç +0.05 ≤ tavan 0.08  |
| 🟢 OK | tavan | H02_repl_k1_deger-onucus vs H01_repl_k1-onucus: kazanç -0.01111 ≤ tavan 0.04  |
| 🟢 OK | sure_orani | baseline-t1-onucus/baseline_resample-onucus süre oranı 0.41 ≤ 3.0 |
| 🟢 OK | sure_orani | H01_repl_k1-onucus/baseline_resample-onucus süre oranı 1.25 ≤ 3.0 |
| 🟢 OK | sure_orani | H02_repl_k1_deger-onucus/baseline_resample-onucus süre oranı 1.14 ≤ 3.0 |
| 🟢 OK | ikincil_aralik | baseline-t1-onucus/s0 cagri_per_problem=1 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | baseline-t1-onucus/s1 cagri_per_problem=1 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | baseline-t1-onucus/s2 cagri_per_problem=1 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s0 cagri_per_problem=1.167 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s1 cagri_per_problem=1.167 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s2 cagri_per_problem=1.233 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s0 cagri_per_problem=1.167 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s1 cagri_per_problem=1.167 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s2 cagri_per_problem=1.233 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s0 cagri_per_problem=1.167 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s1 cagri_per_problem=1.167 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s2 cagri_per_problem=1.233 ∈ [1.0,1.5] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s0 val_ek_cagri_sayisi=10 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s1 val_ek_cagri_sayisi=10 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s2 val_ek_cagri_sayisi=14 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s0 val_ek_cagri_sayisi=10 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s1 val_ek_cagri_sayisi=10 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s2 val_ek_cagri_sayisi=14 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s0 val_ek_cagri_sayisi=10 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s1 val_ek_cagri_sayisi=10 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s2 val_ek_cagri_sayisi=14 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline-t1-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t1-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t1-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger-onucus/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |

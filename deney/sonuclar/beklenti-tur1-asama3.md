# Beklenti Kapısı — kuyruk `tur1` aşama 3 → **GEÇTİ**
*2026-10-17 01:04* · metrik `val_pass1` (max) · beklenti: `tur1.beklenti.json` · 15 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline_resample | 5 | 0.7518 | 0.7588, 0.7549, 0.751, 0.7471, 0.7471 | 40.9 |
| H01_repl_k1 | 5 | 0.7821 | 0.7899, 0.7743, 0.7899, 0.7782, 0.7782 | 43.9 |
| H02_repl_k1_deger | 5 | 0.7969 | 0.7977, 0.7938, 0.8093, 0.7899, 0.7938 | 39.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline_resample: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H01_repl_k1: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H02_repl_k1_deger: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | min_kosum | 15 başarılı koşum (en az 15) |
| 🟢 OK | aralik | baseline_resample: ort 0.7518 ∈ [0.738, 0.762] (hata-analizi §2 filtre@2 = 0.7498 (5! permütasyon beklentisi); ±~4 SE (seed std 0.0065/√5)) |
| 🟢 OK | aralik | H01_repl_k1: ort 0.7821 ∈ [0.729, 0.837] (alt: yapı gereği ≥ baseline (K3 0.72916); üst: r_tavan 0.40 x 0.2708) |
| 🟢 OK | aralik | H02_repl_k1_deger: ort 0.7969 ∈ [0.729, 0.837] (aynı) |
| 🟢 OK | tavan | H01_repl_k1 vs baseline_resample: kazanç +0.03035 ≤ tavan 0.08  |
| 🟢 OK | tavan | H02_repl_k1_deger vs baseline_resample: kazanç +0.04514 ≤ tavan 0.08  |
| 🟢 OK | tavan | H02_repl_k1_deger vs H01_repl_k1: kazanç +0.01479 ≤ tavan 0.04  |
| 🟢 OK | ikincil_aralik | baseline_resample/s0 cagri_per_problem=1.21 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | baseline_resample/s1 cagri_per_problem=1.21 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | baseline_resample/s2 cagri_per_problem=1.222 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | baseline_resample/s3 cagri_per_problem=1.218 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | baseline_resample/s4 cagri_per_problem=1.214 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s0 cagri_per_problem=1.21 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s1 cagri_per_problem=1.21 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s2 cagri_per_problem=1.222 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s3 cagri_per_problem=1.218 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s4 cagri_per_problem=1.214 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s0 cagri_per_problem=1.21 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s1 cagri_per_problem=1.21 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s2 cagri_per_problem=1.222 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s3 cagri_per_problem=1.218 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s4 cagri_per_problem=1.214 ∈ [1.0,1.4] |
| 🟢 OK | ikincil_aralik | baseline_resample/s0 val_ek_cagri_sayisi=54 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample/s1 val_ek_cagri_sayisi=54 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample/s2 val_ek_cagri_sayisi=57 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample/s3 val_ek_cagri_sayisi=56 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample/s4 val_ek_cagri_sayisi=55 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s0 val_ek_cagri_sayisi=54 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s1 val_ek_cagri_sayisi=54 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s2 val_ek_cagri_sayisi=57 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s3 val_ek_cagri_sayisi=56 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s4 val_ek_cagri_sayisi=55 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s0 val_ek_cagri_sayisi=54 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s1 val_ek_cagri_sayisi=54 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s2 val_ek_cagri_sayisi=57 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s3 val_ek_cagri_sayisi=56 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s4 val_ek_cagri_sayisi=55 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s3 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s4 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s3 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s4 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s3 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s4 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s3 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample/s4 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s3 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H01_repl_k1/s4 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s3 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s4 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s3 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H02_repl_k1_deger/s4 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |

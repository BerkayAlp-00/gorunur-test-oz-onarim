# Beklenti Kapısı — kuyruk `tur1-k` aşama 2 → **GEÇTİ**
*2026-10-17 01:07* · metrik `val_pass1` (max) · beklenti: `tur1-k.beklenti.json` · 9 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t1k-onucus | 3 | 0.7778 | 0.8, 0.7833, 0.75 | 2.8 |
| baseline_resample6-onucus | 3 | 0.8111 | 0.8167, 0.8, 0.8167 | 22.2 |
| H03_repl_k5-onucus | 3 | 0.8667 | 0.8667, 0.85, 0.8833 | 27.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline-t1k-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_resample6-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03_repl_k5-onucus: seed'ler farklı |
| 🟢 OK | aralik | baseline-t1k-onucus: ort 0.7778 ∈ [0.777278, 0.778278] (K3 baseline-onucus (ort 0.7777777 = (0.8+0.783333+0.75)/3, runs/20261016-2127*_baseline-onucus_s0..s2); önbellek determinizmi) |
| 🟢 OK | yon_vs | H03_repl_k5-onucus vs baseline-t1k-onucus: yönlü fark +0.08889, beklenen + (en az 0.0) |
| 🟢 OK | yon_vs | baseline_resample6-onucus vs baseline-t1k-onucus: yönlü fark +0.03333, beklenen + (en az 0.0) |
| 🟢 OK | tavan | H03_repl_k5-onucus vs baseline-t1k-onucus: kazanç +0.08889 ≤ tavan 0.149  |
| 🟢 OK | tavan | H03_repl_k5-onucus vs baseline_resample6-onucus: kazanç +0.05556 ≤ tavan 0.08  |
| 🟢 OK | sure_orani | baseline-t1k-onucus/baseline_resample6-onucus süre oranı 0.13 ≤ 3.0 |
| 🟢 OK | sure_orani | H03_repl_k5-onucus/baseline_resample6-onucus süre oranı 1.24 ≤ 3.0 |
| 🟢 OK | ikincil_aralik | baseline-t1k-onucus/s0 cagri_per_problem=1 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline-t1k-onucus/s1 cagri_per_problem=1 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline-t1k-onucus/s2 cagri_per_problem=1 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s0 cagri_per_problem=1.767 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s1 cagri_per_problem=1.733 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s2 cagri_per_problem=1.867 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s0 cagri_per_problem=1.567 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s1 cagri_per_problem=1.567 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s2 cagri_per_problem=1.667 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s0 val_ek_cagri_sayisi=46 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s1 val_ek_cagri_sayisi=44 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s2 val_ek_cagri_sayisi=52 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s0 val_ek_cagri_sayisi=34 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s1 val_ek_cagri_sayisi=34 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s2 val_ek_cagri_sayisi=40 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline-t1k-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t1k-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t1k-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample6-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |

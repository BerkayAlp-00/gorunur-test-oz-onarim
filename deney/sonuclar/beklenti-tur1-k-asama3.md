# Beklenti Kapısı — kuyruk `tur1-k` aşama 3 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-18 14:14* · metrik `val_pass1` (max) · beklenti: `tur1-k.beklenti.json` · 6 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline_resample6 | 5 | 0.7626 | 0.7665, 0.7588, 0.7626, 0.7588, 0.7665 | 122.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🔴 İHLAL | mekanik | 1 koşum rc≠0: 20261017-011718_H03_repl_k5_s0(rc=96) |
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline_resample6: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟡 UYARI | min_kosum | 5 başarılı koşum (en az 10) |
| 🟢 OK | aralik | baseline_resample6: ort 0.7626 ∈ [0.755, 0.792] (hata-analizi §2: filtre@5 = 0.7702 (ölçülen), @6 tahmini 0.773-0.775; üst = pass@5 oracle 0.786 + ~1.5 SE) |
| 🟡 UYARI | tavan | H03_repl_k5 veya baseline_resample6 için veri yok |
| 🟢 OK | ikincil_aralik | baseline_resample6/s0 cagri_per_problem=1.879 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s1 cagri_per_problem=1.879 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s2 cagri_per_problem=1.961 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s3 cagri_per_problem=1.918 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s4 cagri_per_problem=1.907 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s0 val_ek_cagri_sayisi=226 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s1 val_ek_cagri_sayisi=226 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s2 val_ek_cagri_sayisi=247 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s3 val_ek_cagri_sayisi=236 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s4 val_ek_cagri_sayisi=233 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s3 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s4 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s3 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | baseline_resample6/s4 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).

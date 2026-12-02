# Beklenti Kapısı — kuyruk `tur2` aşama 3 → **GEÇTİ**
*2026-10-18 15:37* · metrik `val_pass1` (max) · beklenti: `tur2.beklenti.json` · 10 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H04_repl_k5_deger | 5 | 0.8389 | 0.8482, 0.8366, 0.8444, 0.8249, 0.8405 | 111.3 |
| H05_repl_k5_taze | 5 | 0.8109 | 0.821, 0.8016, 0.8132, 0.8171, 0.8016 | 123.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H04_repl_k5_deger: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H05_repl_k5_taze: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | min_kosum | 10 başarılı koşum (en az 10) |
| 🟢 OK | aralik | H04_repl_k5_deger: ort 0.8389 ∈ [0.729, 0.8426] (alt: yapı gereği ≥ baseline (K3 0.72916); üst: M3b, resample6 0.7626 + 0.08 (H04 kartı; vs H03 +4 pp = 0.856'dan sıkı)) |
| 🟢 OK | aralik | H05_repl_k5_taze: ort 0.8109 ∈ [0.729, 0.8426] (H04 ile aynı (H05 kartı)) |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s0 cagri_per_problem=1.642 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s1 cagri_per_problem=1.603 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s2 cagri_per_problem=1.658 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s3 cagri_per_problem=1.673 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s4 cagri_per_problem=1.591 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s0 cagri_per_problem=1.72 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s1 cagri_per_problem=1.735 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s2 cagri_per_problem=1.767 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s3 cagri_per_problem=1.739 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s4 cagri_per_problem=1.712 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s0 val_ek_cagri_sayisi=165 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s1 val_ek_cagri_sayisi=155 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s2 val_ek_cagri_sayisi=169 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s3 val_ek_cagri_sayisi=173 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s4 val_ek_cagri_sayisi=152 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s0 val_ek_cagri_sayisi=185 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s1 val_ek_cagri_sayisi=189 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s2 val_ek_cagri_sayisi=197 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s3 val_ek_cagri_sayisi=190 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s4 val_ek_cagri_sayisi=183 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s3 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s4 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s3 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s4 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s3 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s4 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s3 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s4 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s3 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger/s4 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s0 val_taze_maks_mesaj_sayisi=4 ∈ [4,4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s1 val_taze_maks_mesaj_sayisi=4 ∈ [4,4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s2 val_taze_maks_mesaj_sayisi=4 ∈ [4,4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s3 val_taze_maks_mesaj_sayisi=4 ∈ [4,4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze/s4 val_taze_maks_mesaj_sayisi=4 ∈ [4,4] |

# Beklenti Kapısı — kuyruk `tur3-oracle` aşama 3 → **GEÇTİ**
*2026-10-18 17:49* · metrik `val_pass1` (max) · beklenti: `tur3-oracle.beklenti.json` · 10 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H04-t3o | 5 | 0.8389 | 0.8482, 0.8366, 0.8444, 0.8249, 0.8405 | 83.6 |
| O01_ORACLE_k5_deger | 5 | 0.8903 | 0.9027, 0.8949, 0.8872, 0.8794, 0.8872 | 102.2 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H04-t3o: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | O01_ORACLE_k5_deger: seed'ler farklı |
| 🟢 OK | min_kosum | 10 başarılı koşum (en az 10) |
| 🟢 OK | aralik | H04-t3o: ort 0.8389 ∈ [0.838411, 0.839411] (tur2 H04_repl_k5_deger tam ort 1078/1285 = 0.838911 (tahlil-tur2 §1); önbellek determinizmi; tam regresyon) |
| 🟢 OK | aralik | O01_ORACLE_k5_deger: ort 0.8903 ∈ [0.838411, 0.9325] (O01 kartı, yapısal: alt = H04 (kayıp yok); üst = H04 görünür-pass 0.932 (O01 yalnız H04 kör noktasında ayrılır). Bilimsel beklenti 0.871-0.904 kural değil) |
| 🟢 OK | yon_vs | O01_ORACLE_k5_deger vs H04-t3o: yönlü fark +0.05136, beklenen + (en az 0.0) |
| 🟢 OK | ikincil_aralik | H04-t3o/s0 cagri_per_problem=1.642 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04-t3o/s1 cagri_per_problem=1.603 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04-t3o/s2 cagri_per_problem=1.658 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04-t3o/s3 cagri_per_problem=1.673 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04-t3o/s4 cagri_per_problem=1.591 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s0 cagri_per_problem=1.833 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s1 cagri_per_problem=1.844 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s2 cagri_per_problem=1.86 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s3 cagri_per_problem=1.875 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s4 cagri_per_problem=1.829 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04-t3o/s0 token_per_problem=852.4 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3o/s1 token_per_problem=866.4 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3o/s2 token_per_problem=949.1 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3o/s3 token_per_problem=928.3 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3o/s4 token_per_problem=852.7 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s0 token_per_problem=1074 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s1 token_per_problem=1125 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s2 token_per_problem=1215 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s3 token_per_problem=1157 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s4 token_per_problem=1123 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3o/s0 val_ek_cagri_sayisi=165 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04-t3o/s1 val_ek_cagri_sayisi=155 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04-t3o/s2 val_ek_cagri_sayisi=169 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04-t3o/s3 val_ek_cagri_sayisi=173 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04-t3o/s4 val_ek_cagri_sayisi=152 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s0 val_ek_cagri_sayisi=214 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s1 val_ek_cagri_sayisi=217 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s2 val_ek_cagri_sayisi=221 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s3 val_ek_cagri_sayisi=225 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s4 val_ek_cagri_sayisi=213 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04-t3o/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s3 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s4 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s3 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s4 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s3 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s4 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s3 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s4 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s1 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s2 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s3 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o/s4 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s1 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s2 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s3 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s4 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s0 val_oracle_kaybedilen_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s1 val_oracle_kaybedilen_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s2 val_oracle_kaybedilen_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s3 val_oracle_kaybedilen_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s4 val_oracle_kaybedilen_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s0 val_oracle_gizli_geri_besleme_sayisi=37 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s1 val_oracle_gizli_geri_besleme_sayisi=43 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s2 val_oracle_gizli_geri_besleme_sayisi=36 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s3 val_oracle_gizli_geri_besleme_sayisi=44 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s4 val_oracle_gizli_geri_besleme_sayisi=41 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s0 oracle_kolu=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s1 oracle_kolu=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s2 oracle_kolu=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s3 oracle_kolu=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger/s4 oracle_kolu=1 ∈ [1,1] |

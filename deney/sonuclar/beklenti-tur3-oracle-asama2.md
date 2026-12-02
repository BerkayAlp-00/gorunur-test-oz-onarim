# Beklenti Kapısı — kuyruk `tur3-oracle` aşama 2 → **GEÇTİ**
*2026-10-18 17:33* · metrik `val_pass1` (max) · beklenti: `tur3-oracle.beklenti.json` · 9 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t3o-onucus | 3 | 0.7778 | 0.8, 0.7833, 0.75 | 2.3 |
| H04-t3o-onucus | 3 | 0.8833 | 0.9, 0.8667, 0.8833 | 4.2 |
| O01_ORACLE_k5_deger-onucus | 3 | 0.9167 | 0.9333, 0.9167, 0.9 | 12.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline-t3o-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H04-t3o-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | O01_ORACLE_k5_deger-onucus: seed'ler farklı |
| 🟢 OK | aralik | baseline-t3o-onucus: ort 0.7778 ∈ [0.777278, 0.778278] (K3 baseline-onucus ort 0.7777777; önbellek determinizmi) |
| 🟢 OK | aralik | H04-t3o-onucus: ort 0.8833 ∈ [0.882833, 0.883833] (tur2 H04_repl_k5_deger-onucus ort 0.883333 (sonuclar/beklenti-tur2-asama2.md satır 8); önbellek determinizmi; çekirdek değişikliği sonrası regresyon) |
| 🟢 OK | yon_vs | O01_ORACLE_k5_deger-onucus vs H04-t3o-onucus: yönlü fark +0.03333, beklenen + (en az 0.0) |
| 🟢 OK | tavan | O01_ORACLE_k5_deger-onucus vs baseline-t3o-onucus: kazanç +0.1389 ≤ tavan 0.225  |
| 🟢 OK | ikincil_aralik | baseline-t3o-onucus/s0 cagri_per_problem=1 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline-t3o-onucus/s1 cagri_per_problem=1 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline-t3o-onucus/s2 cagri_per_problem=1 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s0 cagri_per_problem=1.533 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s1 cagri_per_problem=1.517 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s2 cagri_per_problem=1.717 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s0 cagri_per_problem=1.6 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s1 cagri_per_problem=1.583 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s2 cagri_per_problem=1.75 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline-t3o-onucus/s0 token_per_problem=206.1 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | baseline-t3o-onucus/s1 token_per_problem=202.2 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | baseline-t3o-onucus/s2 token_per_problem=210.2 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s0 token_per_problem=722.6 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s1 token_per_problem=801.7 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s2 token_per_problem=997.2 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s0 token_per_problem=810.8 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s1 token_per_problem=840.9 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s2 token_per_problem=1026 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s0 val_ek_cagri_sayisi=32 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s1 val_ek_cagri_sayisi=31 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s2 val_ek_cagri_sayisi=43 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s0 val_ek_cagri_sayisi=36 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s1 val_ek_cagri_sayisi=35 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s2 val_ek_cagri_sayisi=45 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline-t3o-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t3o-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t3o-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s1 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o-onucus/s2 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s1 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s2 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s0 val_oracle_kaybedilen_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s1 val_oracle_kaybedilen_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s2 val_oracle_kaybedilen_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s0 val_oracle_gizli_geri_besleme_sayisi=4 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s1 val_oracle_gizli_geri_besleme_sayisi=3 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s2 val_oracle_gizli_geri_besleme_sayisi=2 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s0 oracle_kolu=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s1 oracle_kolu=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-onucus/s2 oracle_kolu=1 ∈ [1,1] |

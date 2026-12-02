# Beklenti Kapısı — kuyruk `tur3` aşama 2 → **GEÇTİ**
*2026-10-18 17:18* · metrik `val_pass1` (max) · beklenti: `tur3.beklenti.json` · 9 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t3-onucus | 3 | 0.7778 | 0.8, 0.7833, 0.75 | 2.3 |
| H04-t3-onucus | 3 | 0.8833 | 0.9, 0.8667, 0.8833 | 4.2 |
| H06_repl_k5_deger_elestiri-onucus | 3 | 0.8833 | 0.9, 0.8667, 0.8833 | 20.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline-t3-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H04-t3-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H06_repl_k5_deger_elestiri-onucus: seed'ler farklı |
| 🟢 OK | aralik | baseline-t3-onucus: ort 0.7778 ∈ [0.777278, 0.778278] (K3 baseline-onucus ort 0.7777777 (kuyruk/tur1-k.beklenti.json ve tur2 ile aynı); önbellek determinizmi) |
| 🟢 OK | aralik | H04-t3-onucus: ort 0.8833 ∈ [0.882833, 0.883833] (tur2 H04_repl_k5_deger-onucus s0-2 = 0.9 / 0.8667 / 0.8833, ort 0.883333 (sonuclar/beklenti-tur2-asama2.md satır 8); önbellek determinizmi; çekirdek değişikliği sonrası regresyon) |
| 🟢 OK | tavan | H06_repl_k5_deger_elestiri-onucus vs H04-t3-onucus: kazanç +0 ≤ tavan 0.05  |
| 🟢 OK | tavan | H06_repl_k5_deger_elestiri-onucus vs baseline-t3-onucus: kazanç +0.1056 ≤ tavan 0.149  |
| 🟢 OK | ikincil_aralik | baseline-t3-onucus/s0 cagri_per_problem=1 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | baseline-t3-onucus/s1 cagri_per_problem=1 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | baseline-t3-onucus/s2 cagri_per_problem=1 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s0 cagri_per_problem=1.533 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s1 cagri_per_problem=1.517 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s2 cagri_per_problem=1.717 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 cagri_per_problem=2.75 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 cagri_per_problem=2.833 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 cagri_per_problem=3 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | baseline-t3-onucus/s0 token_per_problem=206.1 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | baseline-t3-onucus/s1 token_per_problem=202.2 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | baseline-t3-onucus/s2 token_per_problem=210.2 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s0 token_per_problem=722.6 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s1 token_per_problem=801.7 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s2 token_per_problem=997.2 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 token_per_problem=1313 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 token_per_problem=1425 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 token_per_problem=1610 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s0 val_ek_cagri_sayisi=32 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s1 val_ek_cagri_sayisi=31 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s2 val_ek_cagri_sayisi=43 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_ek_cagri_sayisi=105 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_ek_cagri_sayisi=110 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_ek_cagri_sayisi=120 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline-t3-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t3-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t3-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_elestiri_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_elestiri_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_elestiri_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_elestiri_geri_donus_ihlali=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_elestiri_geri_donus_ihlali=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_elestiri_geri_donus_ihlali=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s1 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3-onucus/s2 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_elestiri_toplam_cagri_maks=6 ∈ [1,6] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_elestiri_toplam_cagri_maks=6 ∈ [1,6] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_elestiri_toplam_cagri_maks=6 ∈ [1,6] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_elestiri_tetiklenen=54 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_elestiri_tetiklenen=55 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_elestiri_tetiklenen=54 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_elestiri_ayristirilamadi_orani=0 ∈ [0.0,0.2] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_elestiri_ayristirilamadi_orani=0 ∈ [0.0,0.2] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_elestiri_ayristirilamadi_orani=0 ∈ [0.0,0.2] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s0 val_dongu_onbellek_disi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s1 val_dongu_onbellek_disi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri-onucus/s2 val_dongu_onbellek_disi_sayisi=0 ∈ [0,0] |

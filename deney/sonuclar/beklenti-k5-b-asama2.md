# Beklenti Kapısı — kuyruk `k5-b` aşama 2 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-18 18:51* · metrik `cagri_per_problem` (max) · beklenti: `k5-b.beklenti.json` · 12 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| K5-H03_repl_k5-onucus | 3 | 1 | 1, 1, 1 | 1.7 |
| K5-H04_repl_k5_deger-onucus | 3 | 1 | 1, 1, 1 | 1.7 |
| K5-baseline_resample6-onucus | 3 | 1 | 1, 1, 1 | 1.7 |
| K5-baseline_resample6_T08-onucus | 3 | 1.017 | 1.025, 1.025, 1 | 17.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 12 başarılı koşum (en az 12) |
| 🟢 OK | aralik | K5-H03_repl_k5-onucus: ort 1 ∈ [1.0, 2.6] (k5-plani.md §4 cagri_per_problem döngü [1.0, 2.6]) |
| 🟢 OK | aralik | K5-H04_repl_k5_deger-onucus: ort 1 ∈ [1.0, 2.6] (k5-plani.md §4 cagri_per_problem döngü [1.0, 2.6]) |
| 🟢 OK | aralik | K5-baseline_resample6-onucus: ort 1 ∈ [1.0, 2.8] (k5-plani.md §4 cagri_per_problem resample [1.0, 2.8]) |
| 🟢 OK | aralik | K5-baseline_resample6_T08-onucus: ort 1.017 ∈ [1.0, 2.8] (k5-plani.md §4 cagri_per_problem resample [1.0, 2.8]) |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s0 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s1 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s2 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s0 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s1 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s2 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s0 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s1 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s2 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s0 cagri_per_problem=1.025 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s1 cagri_per_problem=1.025 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s2 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s1 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s2 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s1 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s2 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s1 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s2 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s1 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s2 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s1 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s2 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s1 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s2 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s1 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s2 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s1 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s2 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s0 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s1 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s2 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s0 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s1 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s2 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s0 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s1 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s2 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s0 mek_ilk_pas_istek_eslesme_orani_farkli_T=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s1 mek_ilk_pas_istek_eslesme_orani_farkli_T=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s2 mek_ilk_pas_istek_eslesme_orani_farkli_T=0 ∈ [0,0] |
| 🔴 İHLAL | ikincil_aralik | K5-H03_repl_k5-onucus/s0 mek_ek_cagri_sayisi=0 ∉ [1,1000000] |
| 🔴 İHLAL | ikincil_aralik | K5-H03_repl_k5-onucus/s1 mek_ek_cagri_sayisi=0 ∉ [1,1000000] |
| 🔴 İHLAL | ikincil_aralik | K5-H03_repl_k5-onucus/s2 mek_ek_cagri_sayisi=0 ∉ [1,1000000] |
| 🔴 İHLAL | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s0 mek_ek_cagri_sayisi=0 ∉ [1,1000000] |
| 🔴 İHLAL | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s1 mek_ek_cagri_sayisi=0 ∉ [1,1000000] |
| 🔴 İHLAL | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s2 mek_ek_cagri_sayisi=0 ∉ [1,1000000] |
| 🔴 İHLAL | ikincil_aralik | K5-baseline_resample6-onucus/s0 mek_ek_cagri_sayisi=0 ∉ [1,1000000] |
| 🔴 İHLAL | ikincil_aralik | K5-baseline_resample6-onucus/s1 mek_ek_cagri_sayisi=0 ∉ [1,1000000] |
| 🔴 İHLAL | ikincil_aralik | K5-baseline_resample6-onucus/s2 mek_ek_cagri_sayisi=0 ∉ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s0 mek_ek_cagri_sayisi=1 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s1 mek_ek_cagri_sayisi=1 ∈ [1,1000000] |
| 🔴 İHLAL | ikincil_aralik | K5-baseline_resample6_T08-onucus/s2 mek_ek_cagri_sayisi=0 ∉ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s1 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s2 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s1 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s2 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s1 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s2 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s1 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s2 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s1 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s2 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s1 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s2 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s1 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s2 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s1 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s2 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s1 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-onucus/s2 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s1 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-onucus/s2 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s1 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-onucus/s2 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s1 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-onucus/s2 skor_kilitli_dosyada=1 ∈ [1,1] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).

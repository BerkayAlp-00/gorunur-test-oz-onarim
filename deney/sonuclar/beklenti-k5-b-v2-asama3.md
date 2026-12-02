# Beklenti Kapısı — kuyruk `k5-b-v2` aşama 3 → **GEÇTİ**
*2026-10-18 19:13* · metrik `cagri_per_problem` (max) · beklenti: `k5-b-v2.beklenti.json` · 20 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| K5-H03_repl_k5 | 5 | 1.194 | 1.226, 1.189, 1.177, 1.177, 1.201 | 25.1 |
| K5-H04_repl_k5_deger | 5 | 1.182 | 1.146, 1.146, 1.262, 1.165, 1.189 | 37.9 |
| K5-baseline_resample6 | 5 | 1.237 | 1.22, 1.262, 1.232, 1.232, 1.238 | 40.4 |
| K5-baseline_resample6_T08 | 5 | 1.255 | 1.274, 1.268, 1.256, 1.244, 1.232 | 105.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 20 başarılı koşum (en az 20) |
| 🟢 OK | aralik | K5-H03_repl_k5: ort 1.194 ∈ [1.0, 2.6] (k5-plani.md §4 cagri_per_problem döngü [1.0, 2.6]) |
| 🟢 OK | aralik | K5-H04_repl_k5_deger: ort 1.182 ∈ [1.0, 2.6] (k5-plani.md §4 cagri_per_problem döngü [1.0, 2.6]) |
| 🟢 OK | aralik | K5-baseline_resample6: ort 1.237 ∈ [1.0, 2.8] (k5-plani.md §4 cagri_per_problem resample [1.0, 2.8]) |
| 🟢 OK | aralik | K5-baseline_resample6_T08: ort 1.255 ∈ [1.0, 2.8] (k5-plani.md §4 cagri_per_problem resample [1.0, 2.8]) |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s0 cagri_per_problem=1.226 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s1 cagri_per_problem=1.189 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s2 cagri_per_problem=1.177 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s3 cagri_per_problem=1.177 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s4 cagri_per_problem=1.201 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s0 cagri_per_problem=1.146 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s1 cagri_per_problem=1.146 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s2 cagri_per_problem=1.262 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s3 cagri_per_problem=1.165 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s4 cagri_per_problem=1.189 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s0 cagri_per_problem=1.22 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s1 cagri_per_problem=1.262 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s2 cagri_per_problem=1.232 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s3 cagri_per_problem=1.232 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s4 cagri_per_problem=1.238 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s0 cagri_per_problem=1.274 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s1 cagri_per_problem=1.268 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s2 cagri_per_problem=1.256 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s3 cagri_per_problem=1.244 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s4 cagri_per_problem=1.232 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s1 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s2 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s3 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s4 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s1 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s2 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s3 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s4 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s1 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s2 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s3 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s4 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s1 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s2 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s3 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s4 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s1 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s2 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s3 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s4 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s1 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s2 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s3 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s4 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s1 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s2 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s3 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s4 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s1 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s2 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s3 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s4 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s0 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s1 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s2 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s3 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s4 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s0 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s1 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s2 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s3 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s4 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s0 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s1 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s2 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s3 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s4 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s0 mek_ilk_pas_istek_eslesme_orani_farkli_T=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s1 mek_ilk_pas_istek_eslesme_orani_farkli_T=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s2 mek_ilk_pas_istek_eslesme_orani_farkli_T=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s3 mek_ilk_pas_istek_eslesme_orani_farkli_T=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s4 mek_ilk_pas_istek_eslesme_orani_farkli_T=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s0 mek_ek_cagri_sayisi=37 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s1 mek_ek_cagri_sayisi=31 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s2 mek_ek_cagri_sayisi=29 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s3 mek_ek_cagri_sayisi=29 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s4 mek_ek_cagri_sayisi=33 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s0 mek_ek_cagri_sayisi=24 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s1 mek_ek_cagri_sayisi=24 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s2 mek_ek_cagri_sayisi=43 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s3 mek_ek_cagri_sayisi=27 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s4 mek_ek_cagri_sayisi=31 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s0 mek_ek_cagri_sayisi=36 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s1 mek_ek_cagri_sayisi=43 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s2 mek_ek_cagri_sayisi=38 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s3 mek_ek_cagri_sayisi=38 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s4 mek_ek_cagri_sayisi=39 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s0 mek_ek_cagri_sayisi=45 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s1 mek_ek_cagri_sayisi=44 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s2 mek_ek_cagri_sayisi=42 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s3 mek_ek_cagri_sayisi=40 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s4 mek_ek_cagri_sayisi=38 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s1 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s2 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s3 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s4 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s1 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s2 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s3 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s4 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s1 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s2 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s3 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s4 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s1 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s2 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s3 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s4 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s1 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s2 kesik_yanit_orani=0.005181 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s3 kesik_yanit_orani=0.01554 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s4 kesik_yanit_orani=0.01015 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s0 kesik_yanit_orani=0.005319 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s1 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s2 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s3 kesik_yanit_orani=0.01047 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s4 kesik_yanit_orani=0.01026 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s1 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s2 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s3 kesik_yanit_orani=0.009901 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s4 kesik_yanit_orani=0.009852 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s1 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s2 kesik_yanit_orani=0.01456 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s3 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s4 kesik_yanit_orani=0.009901 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s0 mek_h02_deger_kapsami=1 ∈ [0.5,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s1 mek_h02_deger_kapsami=1 ∈ [0.5,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s2 mek_h02_deger_kapsami=1 ∈ [0.5,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s3 mek_h02_deger_kapsami=1 ∈ [0.5,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s4 mek_h02_deger_kapsami=1 ∈ [0.5,1.0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s1 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s2 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s3 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5/s4 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s1 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s2 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s3 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger/s4 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s1 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s2 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s3 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6/s4 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s1 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s2 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s3 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08/s4 skor_kilitli_dosyada=1 ∈ [1,1] |

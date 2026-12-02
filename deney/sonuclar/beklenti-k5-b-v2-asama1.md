# Beklenti Kapısı — kuyruk `k5-b-v2` aşama 1 → **GEÇTİ**
*2026-10-18 18:55* · metrik `cagri_per_problem` (max) · beklenti: `k5-b-v2.beklenti.json` · 4 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| K5-H03_repl_k5-duman | 1 | 1 | 1 | 0.9 |
| K5-H04_repl_k5_deger-duman | 1 | 1 | 1 | 0.9 |
| K5-baseline_resample6-duman | 1 | 1 | 1 | 1.0 |
| K5-baseline_resample6_T08-duman | 1 | 1 | 1 | 1.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 4 başarılı koşum (en az 4) |
| 🟢 OK | aralik | K5-H03_repl_k5-duman: ort 1 ∈ [1.0, 2.6] (k5-plani.md §4 cagri_per_problem döngü [1.0, 2.6]) |
| 🟢 OK | aralik | K5-H04_repl_k5_deger-duman: ort 1 ∈ [1.0, 2.6] (k5-plani.md §4 cagri_per_problem döngü [1.0, 2.6]) |
| 🟢 OK | aralik | K5-baseline_resample6-duman: ort 1 ∈ [1.0, 2.8] (k5-plani.md §4 cagri_per_problem resample [1.0, 2.8]) |
| 🟢 OK | aralik | K5-baseline_resample6_T08-duman: ort 1 ∈ [1.0, 2.8] (k5-plani.md §4 cagri_per_problem resample [1.0, 2.8]) |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-duman/s0 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-duman/s0 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-duman/s0 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-duman/s0 cagri_per_problem=1 ∈ [1.0,2.8] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-duman/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-duman/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-duman/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-duman/s0 mek_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-duman/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-duman/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-duman/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-duman/s0 mek_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-duman/s0 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-duman/s0 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-duman/s0 mek_ilk_pas_istek_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-duman/s0 mek_ilk_pas_istek_eslesme_orani_farkli_T=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-duman/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-duman/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-duman/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-duman/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-duman/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-duman/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-duman/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-duman/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-H03_repl_k5-duman/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-H04_repl_k5_deger-duman/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6-duman/s0 skor_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline_resample6_T08-duman/s0 skor_kilitli_dosyada=1 ∈ [1,1] |

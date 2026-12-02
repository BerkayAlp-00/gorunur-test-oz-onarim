# Beklenti Kapısı — kuyruk `tur2` aşama 2 → **GEÇTİ**
*2026-10-18 15:17* · metrik `val_pass1` (max) · beklenti: `tur2.beklenti.json` · 12 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t2-onucus | 3 | 0.7778 | 0.8, 0.7833, 0.75 | 2.3 |
| H03-t2-onucus | 3 | 0.8667 | 0.8667, 0.85, 0.8833 | 3.6 |
| H04_repl_k5_deger-onucus | 3 | 0.8833 | 0.9, 0.8667, 0.8833 | 26.2 |
| H05_repl_k5_taze-onucus | 3 | 0.8722 | 0.8833, 0.8667, 0.8667 | 22.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline-t2-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03-t2-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H04_repl_k5_deger-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H05_repl_k5_taze-onucus: seed'ler farklı |
| 🟢 OK | aralik | baseline-t2-onucus: ort 0.7778 ∈ [0.777278, 0.778278] (K3 baseline-onucus ort 0.7777777 (runs/20261016-2127*_baseline-onucus_s0..s2; kuyruk/tur1-k.beklenti.json ile aynı); önbellek determinizmi) |
| 🟢 OK | aralik | H03-t2-onucus: ort 0.8667 ∈ [0.866167, 0.867167] (tur1-k H03_repl_k5-onucus s0-2 ort 0.8666667 = (0.866667+0.85+0.883333)/3 (runs/20261017-010542, -010547, -010641_H03_repl_k5-onucus_s0..s2; leaderboard ort 0.8667); önbellek determinizmi; çekirdek değişikliği sonrası regresyon) |
| 🟢 OK | yon_vs | H04_repl_k5_deger-onucus vs baseline-t2-onucus: yönlü fark +0.1056, beklenen + (en az 0.0) |
| 🟢 OK | yon_vs | H05_repl_k5_taze-onucus vs baseline-t2-onucus: yönlü fark +0.09444, beklenen + (en az 0.0) |
| 🟢 OK | tavan | H04_repl_k5_deger-onucus vs baseline-t2-onucus: kazanç +0.1056 ≤ tavan 0.149  |
| 🟢 OK | tavan | H05_repl_k5_taze-onucus vs baseline-t2-onucus: kazanç +0.09444 ≤ tavan 0.149  |
| 🟢 OK | tavan | H04_repl_k5_deger-onucus vs H03-t2-onucus: kazanç +0.01667 ≤ tavan 0.04  |
| 🟢 OK | tavan | H05_repl_k5_taze-onucus vs H03-t2-onucus: kazanç +0.005556 ≤ tavan 0.04  |
| 🟢 OK | sure_orani | baseline-t2-onucus/H04_repl_k5_deger-onucus süre oranı 0.09 ≤ 3.0 |
| 🟢 OK | sure_orani | H03-t2-onucus/H04_repl_k5_deger-onucus süre oranı 0.14 ≤ 3.0 |
| 🟢 OK | sure_orani | H05_repl_k5_taze-onucus/H04_repl_k5_deger-onucus süre oranı 0.84 ≤ 3.0 |
| 🟢 OK | ikincil_aralik | baseline-t2-onucus/s0 cagri_per_problem=1 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline-t2-onucus/s1 cagri_per_problem=1 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | baseline-t2-onucus/s2 cagri_per_problem=1 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s0 cagri_per_problem=1.567 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s1 cagri_per_problem=1.567 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s2 cagri_per_problem=1.667 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s0 cagri_per_problem=1.533 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s1 cagri_per_problem=1.517 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s2 cagri_per_problem=1.717 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s0 cagri_per_problem=1.533 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s1 cagri_per_problem=1.567 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s2 cagri_per_problem=1.717 ∈ [1.0,2.6] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s0 val_ek_cagri_sayisi=34 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s1 val_ek_cagri_sayisi=34 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s2 val_ek_cagri_sayisi=40 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s0 val_ek_cagri_sayisi=32 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s1 val_ek_cagri_sayisi=31 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s2 val_ek_cagri_sayisi=43 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s0 val_ek_cagri_sayisi=32 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s1 val_ek_cagri_sayisi=34 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s2 val_ek_cagri_sayisi=43 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | baseline-t2-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t2-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t2-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H03-t2-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.98,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H04_repl_k5_deger-onucus/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s0 val_taze_maks_mesaj_sayisi=4 ∈ [4,4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s1 val_taze_maks_mesaj_sayisi=4 ∈ [4,4] |
| 🟢 OK | ikincil_aralik | H05_repl_k5_taze-onucus/s2 val_taze_maks_mesaj_sayisi=4 ∈ [4,4] |

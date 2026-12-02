# Beklenti Kapısı — kuyruk `tur1-k-tekrar` aşama 3 → **GEÇTİ (uyarılı)**
*2026-10-18 14:14* · metrik `val_pass1` (max) · beklenti: `tur1-k-tekrar.beklenti.json` · 5 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H03_repl_k5 | 5 | 0.8156 | 0.8288, 0.7977, 0.8288, 0.8093, 0.8132 | 107.4 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H03_repl_k5: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟡 UYARI | min_kosum | 5 başarılı koşum (en az 10) |
| 🟢 OK | aralik | H03_repl_k5: ort 0.8156 ∈ [0.729, 0.878] (alt: yapı gereği ≥ baseline (K3 0.72916); üst: r_tavan 0.55 x 0.2708) |
| 🟡 UYARI | tavan | H03_repl_k5 veya baseline_resample6 için veri yok |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s0 cagri_per_problem=1.7 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s1 cagri_per_problem=1.72 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s2 cagri_per_problem=1.728 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s3 cagri_per_problem=1.763 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s4 cagri_per_problem=1.716 ∈ [1.0,2.4] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s0 val_ek_cagri_sayisi=180 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s1 val_ek_cagri_sayisi=185 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s2 val_ek_cagri_sayisi=187 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s3 val_ek_cagri_sayisi=196 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s4 val_ek_cagri_sayisi=184 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s3 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s4 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s3 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H03_repl_k5/s4 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |

## Şef eki (2026-10-18) — birleşik aşama-3 kapısı (tur1-k + tur1-k-tekrar)
- `tavan` kuralı iki kuyruğa bölündüğü için betikte "veri yok" verdi; elle hesap (leaderboard-vs-baseline_resample6.md): H03_repl_k5 0.8156 − baseline_resample6 0.7626 = **+0.0529 ≤ 0.08** → OK. `aralik` H03 0.8156 ∈ [0.729, 0.878] OK; `aralik` baseline_resample6 0.7626 ∈ [0.755, 0.792] OK (beklenti-tur1-k-asama3.md).
- `min_kosum` n=10: iki kuyruk birlikte 5 + 5 = 10 → OK.
- tur1-k raporundaki tek İHLAL `mekanik rc≠0` = 20261017-011718_H03_repl_k5_s0 (rc=96, bellek yetersizliği nedeniyle harness öldürdü; günlük arıza tablosunda). Sonuç değil, altyapı arızası; koşum geçersiz, leaderboard'a girmez.
- **Birleşik karar: GEÇTİ** (şef).

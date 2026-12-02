# Beklenti Kapısı — kuyruk `k5-port` aşama 2 → **GEÇTİ**
*2026-10-18 18:43* · metrik `val_pass1` (max) · beklenti: `k5-port.beklenti.json` · 12 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H04-t5-onucus | 3 | 0.8833 | 0.9, 0.8667, 0.8833 | 4.3 |
| H03-t5-onucus | 3 | 0.8667 | 0.8667, 0.85, 0.8833 | 3.5 |
| T08-t5-onucus | 3 | 0.8333 | 0.8333, 0.8167, 0.85 | 3.7 |
| baseline-t5-onucus | 3 | 0.7778 | 0.8, 0.7833, 0.75 | 2.3 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 12 başarılı koşum (en az 12) |
| 🟢 OK | farkli_seedler_farkli | H04-t5-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | H03-t5-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | T08-t5-onucus: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline-t5-onucus: seed'ler farklı |
| 🟢 OK | aralik | H04-t5-onucus: ort 0.8833 ∈ [0.882833, 0.883833] (tur2 H04_repl_k5_deger-onucus s0-2 = 0.9 / 0.8667 / 0.8833, ort 0.883333 (beklenti-tur2-asama2.md satır 8; k5-plani.md §2)) |
| 🟢 OK | aralik | H03-t5-onucus: ort 0.8667 ∈ [0.866167, 0.867167] (tur1-k H03_repl_k5-onucus s0-2 = 0.8667 / 0.85 / 0.8833, ort 0.866667 (k5-plani.md §2 'tur1-k')) |
| 🟢 OK | aralik | T08-t5-onucus: ort 0.8333 ∈ [0.832833, 0.833833] (tur2-t08 baseline_resample6_T08-onucus s0-2 = 0.8333 / 0.8167 / 0.85, ort 0.833333 (leaderboard-vs-H04 satır 35; k5-plani.md §2)) |
| 🟢 OK | aralik | baseline-t5-onucus: ort 0.7778 ∈ [0.777278, 0.778278] (K3 baseline-onucus s0-2 = 0.8 / 0.7833 / 0.75, ort 0.777778 (k5-plani.md §2 'K3')) |
| 🟢 OK | ikincil_aralik | H04-t5-onucus/s0 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t5-onucus/s1 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t5-onucus/s2 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t5-onucus/s0 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t5-onucus/s1 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t5-onucus/s2 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | T08-t5-onucus/s0 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | T08-t5-onucus/s1 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | T08-t5-onucus/s2 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t5-onucus/s0 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t5-onucus/s1 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | baseline-t5-onucus/s2 api_cagri_sayisi=0 ∈ [0,0] |

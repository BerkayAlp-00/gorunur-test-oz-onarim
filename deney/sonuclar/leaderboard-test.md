# Test leaderboard'u (K5): HumanEval 164 × 5 seed, `test_pass1` (max)

> **Test kilidi bir kez açıldı (2026-10-18), `k5-istatistik.json` bir kez koşuldu.** Bu tablo yeniden koşum ya da yeniden hesap içermez: seed değerleri `runs/*_K5-<kol>_s0–s4/test_kilitli.json`'dan okundu; p, Holm ve bootstrap değerleri `sonuclar/k5-istatistik.json`'dan **aynen** aktarıldı. Ort ± std örneklem std'sidir (n=5); Δ seed-eşleştirilmiş ortalama farktır (pp; seed farkları problem/164).

*Üretim: deney-yurutucu, 2026-10-18 · API çağrısı yok · O01/H05/H06 test kolu değil (K5'e girmedi).*

## 1. Kollar ve önek noktaları

| sıra | kol | kaynak (anahtar) | test_pass1 ort ± std | min | max | s0 / s1 / s2 / s3 / s4 | Δ vs baseline (pp) | seed farkı (problem) |
|---|---|---|---|---|---|---|---|---|
| 1 | **H04 (değer, k5) ŞAMPİYON** | `K5-H04_repl_k5_deger` (`test_pass1`) | 0.8720 ± 0.0161 | 0.8537 | 0.8963 | 0.8659 / 0.8780 / 0.8537 / 0.8659 / 0.8963 | +4.76 | 7/9/6/7/10 |
| 2 | H03 (iz, k5) | `K5-H03_repl_k5` (`test_pass1`) | 0.8622 ± 0.0092 | 0.8476 | 0.8720 | 0.8476 / 0.8659 / 0.8659 / 0.8598 / 0.8720 | +3.78 | 4/7/8/6/6 |
| 3 | R6@6 (T=0.2) | `K5-baseline_resample6` (`test_pass1`) | 0.8488 ± 0.0100 | 0.8415 | 0.8659 | 0.8415 / 0.8476 / 0.8476 / 0.8415 / 0.8659 | +2.44 | 3/4/5/3/5 |
| 4 | T08@6 (T=0.8) | `K5-baseline_resample6_T08` (`test_pass1`) | 0.8488 ± 0.0139 | 0.8354 | 0.8720 | 0.8354 / 0.8476 / 0.8476 / 0.8415 / 0.8720 | +2.44 | 2/4/5/3/6 |
| 5 | H02 (değer, k1) = H04 öneki k1 | `K5-H04_repl_k5_deger` (`test_pass1_k1`) | 0.8415 ± 0.0114 | 0.8293 | 0.8598 | 0.8354 / 0.8415 / 0.8293 / 0.8415 / 0.8598 | +1.71 | 2/3/2/3/4 |
| 6 | H01 (iz, k1) = H03 öneki k1 | `K5-H03_repl_k5` (`test_pass1_k1`) | 0.8390 ± 0.0134 | 0.8232 | 0.8598 | 0.8232 / 0.8354 / 0.8354 / 0.8415 / 0.8598 | +1.46 | 0/2/3/3/4 |
| 7 | R6@2 (T=0.2) = resample6 öneki n2 | `K5-baseline_resample6` (`test_pass1_n2`) | 0.8354 ± 0.0075 | 0.8293 | 0.8476 | 0.8293 / 0.8354 / 0.8354 / 0.8293 / 0.8476 | +1.10 | 1/2/3/1/2 |
| 8 | T08@2 (T=0.8) = öneki n2 | `K5-baseline_resample6_T08` (`test_pass1_n2`) | 0.8317 ± 0.0222 | 0.8110 | 0.8659 | 0.8232 / 0.8171 / 0.8415 / 0.8110 / 0.8659 | +0.73 | 0/-1/4/-2/5 |
| 9 | baseline | `K5-baseline` (`test_pass1`) | 0.8244 ± 0.0067 | 0.8171 | 0.8354 | 0.8232 / 0.8232 / 0.8171 / 0.8232 / 0.8354 | — | — |
| 10 | T08@1 (T=0.8) = öneki n1 | `K5-baseline_resample6_T08` (`test_pass1_n1`) | 0.8122 ± 0.0185 | 0.7927 | 0.8415 | 0.8049 / 0.8049 / 0.8171 / 0.7927 / 0.8415 | -1.22 | -3/-3/0/-5/1 |

- Önek noktaları ayrı koşum değildir: H01/H02 = H03/H04 koşumlarının `test_pass1_k1`'i; R6@2 = resample6 `test_pass1_n2`; T08@1/@2 = T08 `test_pass1_n1/n2` (k5-plani §1; karar.md §1.1 "önek kimliği yapısal").
- Koşum id'leri:
  - `K5-baseline`: `20261018-184348_K5-baseline_s0`, `20261018-184453_K5-baseline_s1`, `20261018-184601_K5-baseline_s2`, `20261018-184725_K5-baseline_s3`, `20261018-184845_K5-baseline_s4`
  - `K5-H03_repl_k5`: `20261018-185531_K5-H03_repl_k5_s0`, `20261018-185610_K5-H03_repl_k5_s1`, `20261018-185630_K5-H03_repl_k5_s2`, `20261018-185646_K5-H03_repl_k5_s3`, `20261018-185712_K5-H03_repl_k5_s4`
  - `K5-H04_repl_k5_deger`: `20261018-185737_K5-H04_repl_k5_deger_s0`, `20261018-185829_K5-H04_repl_k5_deger_s1`, `20261018-185904_K5-H04_repl_k5_deger_s2`, `20261018-185946_K5-H04_repl_k5_deger_s3`, `20261018-190009_K5-H04_repl_k5_deger_s4`
  - `K5-baseline_resample6`: `20261018-190047_K5-baseline_resample6_s0`, `20261018-190125_K5-baseline_resample6_s1`, `20261018-190205_K5-baseline_resample6_s2`, `20261018-190238_K5-baseline_resample6_s3`, `20261018-190321_K5-baseline_resample6_s4`
  - `K5-baseline_resample6_T08`: `20261018-190410_K5-baseline_resample6_T08_s0`, `20261018-190627_K5-baseline_resample6_T08_s1`, `20261018-190741_K5-baseline_resample6_T08_s2`, `20261018-191007_K5-baseline_resample6_T08_s3`, `20261018-191135_K5-baseline_resample6_T08_s4`
- Δ sütunu seed değerlerinden aritmetik farktır (p yok). p/Holm/bootstrap yalnız §2'deki ön-kayıtlı kıyaslarda ve
  yalnız `k5-istatistik.json`'dan. H03 − baseline ve H02/H01 − baseline için ön-kayıtlı p yoktur.

## 2. Ön-kayıtlı kıyaslar (`k5-istatistik.json`, aynen)

Sağlam = Holm p < 0.05 **ve** problem-bootstrap %95 GA alt ucu > 0 (k5-plani §5). Birincil aile P1–P4, ikincil aile S1–S9 ayrı Holm.

| kıyas | Δ (pp) | seed farkları (problem) | p (seed-t) | p_holm | %95 GA seed-t (pp) | bootstrap %95 (pp) | sağlam | val Δ (pp) | test/val |
|---|---|---|---|---|---|---|---|---|---|
| P1 H04 - baseline | +4.756 | 7/9/6/7/10 | 0.000446 | 0.00178 | [+3.512, +6.000] | [+2.317, +7.561] | evet | +10.97 | 0.434 |
| P2 H04 - T08@6 | +2.317 | 5/5/1/4/4 | 0.00665 | 0.0199 | [+1.073, +3.561] | [-0.366, +5.244] | hayır | +5.14 | 0.451 |
| P3 H03 - T08@6 | +1.341 | 2/3/3/3/0 | 0.0196 | 0.0391 | [+0.354, +2.329] | [-1.341, +4.390] | hayır | +2.80 | 0.479 |
| P4 H01 - T08@2 | +0.732 | 0/3/-1/5/-1 | 0.374 | 0.374 | [-1.300, +2.763] | [-1.707, +3.293] | hayır | +2.18 | 0.336 |
| S1 H02 - H01 (deger, k1) | +0.244 | 2/1/-1/0/0 | 0.477 | 0.781 | [-0.619, +1.107] | [-0.610, +1.098] | hayır | +1.48 | 0.165 |
| S2 H04 - H03 (deger, k5) | +0.976 | 3/2/-2/1/4 | 0.195 | 0.781 | [-0.767, +2.719] | [+0.000, +2.195] | hayır | +2.34 | 0.417 |
| S3 H03 - H01 (tur, iz) | +2.317 | 4/5/5/3/2 | 0.00286 | 0.02 | [+1.330, +3.304] | [+0.854, +4.268] | evet | +3.35 | 0.692 |
| S4 H04 - H02 (tur, deger) | +3.049 | 5/6/4/4/6 | 0.000364 | 0.00328 | [+2.292, +3.806] | [+1.220, +5.366] | evet | +4.20 | 0.726 |
| S5 etkilesim (H04-H03)-(H02-H01) | +0.732 | 1/1/-1/1/4 | 0.208 | 0.781 | [-0.623, +2.086] | [-0.122, +1.707] | hayır | +0.86 | 0.851 |
| S6 H04 - R6@6 (T0.2) | +2.317 | 4/5/1/4/5 | 0.00665 | 0.0332 | [+1.073, +3.561] | [+0.488, +4.756] | evet | +7.63 | 0.304 |
| S7 R6@6 - baseline | +2.439 | 3/4/5/3/5 | 0.000864 | 0.00691 | [+1.682, +3.196] | [+0.976, +4.390] | evet | +3.34 | 0.730 |
| S8 T08@6 - baseline | +2.439 | 2/4/5/3/6 | 0.00481 | 0.0289 | [+1.242, +3.636] | [+0.000, +4.878] | hayır | +5.83 | 0.418 |
| S9 DiD (H03-H01)-(T08@6-T08@2) | +0.610 | 2/0/4/-2/1 | 0.374 | 0.781 | [-1.083, +2.303] | [-0.976, +2.561] | hayır | +0.62 | 0.984 |

- p0_test = 0.8244 (baseline). Karar taslağı (`karar.md` §0, §8.1): P1 SAĞLAM, P2 KIRILGAN → ön-kayıtlı eşleme **çıkış B (ANLAŞILDI-GEÇEMEDİ)**.
- `degismezler.baseline_gizli_gecti_gorunur_kaldi` (24/25/25/23/26) sayaç artefaktıdır; düzeltilmiş değer 0 (`karar.md` §1.2). JSON değiştirilmedi.

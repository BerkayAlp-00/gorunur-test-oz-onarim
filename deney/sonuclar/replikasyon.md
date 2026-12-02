# Replikasyon Kapısı — SARI
*2026-10-16 21:37* · metrik `val_pass1` (yüksek iyi)

| | değer |
|---|---|
| Literatür değeri/aralığı | 0.536 – 0.686 |
| Kaynak | VEKIL: Ministral-8B-Instruct-2410 HF karti MBPP 70.0/67.7 (Mistral ic cerceve) - Llama-3.1-8B harness farki [1.4,14.1]pp (Mistral-ic 69.7 vs Arimbur 2026 arXiv:2604.10508 55.6, Wei 2025 arXiv:2501.10979 67.7, EvalPlus 68.3); Ministral 3 8B Base MBPP 3-shot 70.0 (arXiv:2601.08584 Tab.3) - erisim 2026-10-16 |
| Tolerans (mutlak) | ±0.03 → kabul aralığı [0.506, 0.716] |
| Bizim baseline (baseline) | **0.7292 ± 0.00651** (n=5 seed: 0, 1, 2, 3, 4) |
| Seed değerleri | 0.7393, 0.7237, 0.7315, 0.7276, 0.7237 |

**Karar:** SARI — Baseline literatür aralığının dışında ama 2×tolerans içinde. Protokol farkı (split, epoch, önişleme) belgelenmeli; kullanıcı onayıyla devam edilebilir.

Bu tablo makalenin Deneysel Kurulum bölümüne "baseline replikasyonu" olarak girer
(literatür değeri `kaynak: literatur` etiketiyle evidence.json'a alınır).

## Şef kararı — SARI kabul (yetki devri, 2026-10-16)

**Karar: DEVAM (K3.5).** Kullanıcı tüm kapı kararlarını şefe devretti ("hepsini orkestraya göre onayla"); SARI için sözleşmenin istediği protokol farkı belgesi aşağıdadır.

**1. "Literatürden iyi" bir sızıntı mı? — Hayır (ölçüldü).**
- Rakibin şablonuyla yeniden üretilen 257 prompt'un **0**'ında gizli değerlendirme testi (`test_list[1:]`) geçiyor; prompt yalnız görünür `test_list[0]` assert'ini içerir.
- 5 seed'in 5'inde `val_gizli_gecti_gorunur_kaldi_sayisi = 0`; `cagri_per_problem = 1`; seed'ler farklı (0.7237–0.7393).
- Sandbox birim testi 55/55; bozuk kod varyantları pass sayılmıyor (`sonuclar/sandbox-dogrulama.json`).

**2. Aralığın üstünde kalmanın açıklaması (protokol farkı).**
| Fark | Yön | Kaynak |
|---|---|---|
| Vekil aralık ÖNCEKİ nesilden (Ministral-8B-Instruct-**2410**) türetildi; koşulan model **Ministral 3 8B (2512)** | yukarı | literatur-cipa.md §3 (iki varsayımdan biri: "2410→3 geçişinde kayma yok") |
| Aynı nesil çıpa: Ministral 3 8B **Base** MBPP 3-shot pass@1 = **70.0** (arXiv:2601.08584 Tab.3); bizim instruct ölçümümüz 72.9 → fark +2.9 puan ≤ tolerans 3.0 | uyumlu | literatur-cipa.md |
| Kod çıkarıcı üst düzey assert/print/`__main__` bloklarını atar (EvalPlus sanitize benzeri) | yukarı | rakip/KURULUM.md §6 madde 3 |
| Zero-shot chat formatı + prompt'ta görünür 1 assert (isim/imza verir) | belirsiz | rakip/KURULUM.md §6 madde 2 |
| T=0.2 (greedy değil) | aşağı | rakip/KURULUM.md §6 madde 1 |

**3. Sonuç.** Vekil çıpa bu model için bilinen biçimde zayıftı ve aynı nesil tek doğrudan sayı (Base, 70.0) ile ölçümümüz tolerans içinde uyumlu. Baseline "çürük" değil (saman adam riski yok), sızıntı yok. Makalede bu tablo "Baseline replikasyonu: vekil çıpa + aynı nesil Base çıpası" olarak, bu modelin ilk yayımlanan MBPP-sanitized ölçümü diye raporlanır. **Kalan başarısızlık payı 1 − 0.729 = 0.271** (≈70 problem/seed) → öz-düzeltme için yeterli alan.

---
## K5 TEST replikasyonu — HumanEval (şef, 2026-10-18; replikasyon_kapisi.py kuralı elle uygulandı)
Betik skoru metrics.json'dan okur, ama test skorları test_kilitli.json'da (k5-plani §4). Betik ayrıca bu dosyanın üzerine yazacağı için kural elle uygulandı; val kaydı yukarıda korunuyor.

| | değer |
|---|---|
| varyant | K5-baseline (tek-pas zero-shot, ministral-8b-2512, T=0.2) |
| seed değerleri (test_pass1, n=164) | 0.823171, 0.823171, 0.817073, 0.823171, 0.835366 |
| ort ± std (n=5) | **0.8244 ± 0.0067** |
| vekil çıpa | 0.756–0.829 (literatur-cipa §M2.3(b): Ministral-8B-Instruct-2410 HF kartı HumanEval 76.8/77.4 Mistral iç çerçevesi + Llama-3.1-8B harness farkı [−1.2, +5.5] pp), tolerans 0.032 |
| YEŞİL bandı [lit−tol, lit_üst+tol] | [0.724, 0.861] |
| **Karar** | **YEŞİL — vekil bant içinde** (aralığın kendisi içinde, 0.829 üst sınırın 0.005 altında) |

Not: Val replikasyonu SARI'ydı (0.7292, vekil MBPP-san 0.536–0.686'nın üstünde; şef kabulü). Test YEŞİL; bu, vekil çıpanın MBPP tarafının zayıf olduğu yorumunu destekliyor. Makalede "replikasyon" yerine "makul bant içinde" ifadesi kullanılır (K1.5 şef notu).

---
## DÜZELTME — vekil bantlar (şef, 2026-10-19)
Kaynak: literatur-cipa.md "DÜZELTME (2026-10-19)". 77.4 / 67.7 Ministral **3B** satırıdır, 8B kartında ikinci set yoktur.
| küme | düzeltilmiş vekil bant | tolerans | YEŞİL bandı | bizim (5 seed) | sınıf |
|---|---|---|---|---|---|
| val (MBPP-san) | **0.559 – 0.686** | 0.030 | [0.529, 0.716] | 0.7292 | **SARI** (değişmedi; ≤ 0.746) |
| test (HumanEval) | **0.756 – 0.823** | 0.032 | [0.724, 0.855] | 0.8244 | **YEŞİL** (değişmedi) |
Yukarıdaki eski bantlar (0.536 – 0.686; 0.756 – 0.829) denetim izi için korunur ve makalede kullanılmaz.

# Tur 3 Tahlili (K4c): H06 (eleştirmen + hata iletisi) ve O01 (ORACLE üst sınır kolu)

*deney-tahlilci, mod 2 · 2026-10-18 · split: validation (MBPP-sanitized 257) · HumanEval'e dokunulmadı · API çağrısı yapılmadı.*

**Girdiler**
- Kartlar: `hipotezler/H06.md`, `O01.md`, `SIRALAMA.md` "Tur 3" (§T3.1–T3.9; K5-a/b/c §T3.7).
- Leaderboard'lar: `sonuclar/leaderboard-vs-H04_repl_k5_deger.md` (O01 satırı yok, doğru), `leaderboard-oracle.md`,
  `leaderboard.md` (tur 3 satırları henüz yok, §10).
- Kapılar: `beklenti-tur3-asama1..3.md` (aşama 3 İHLAL + şef eki: MBPP/445 `repr` adresi, GEÇTİ koşullu),
  `beklenti-tur3-oracle-asama1..3.md` (GEÇTİ).
- Önceki tahliller: `tahlil-tur1.md`, `tahlil-tur2.md`, `tur2-ek-analiz.json`. Ayrıca `gunluk/deney-gunlugu.md`, `konu.md`,
  `notlar/literatur-cipa.md` §4 M2/M4, §4.M.
- 15 adet `metrics.json`:
  - H06 `20261018-171822 / 172057 / 172242 / 172518 / 172914` (`_H06_repl_k5_deger_elestiri_s0..s4`)
  - O01 `20261018-174009 / 174221 / 174320 / 174532 / 174747` (`_O01_ORACLE_k5_deger_s0..s4`)
  - H04-t3o `20261018-173310 / 173519 / 173534 / 173743 / 173953`
  - Bunlara tur-2 H04 `20261018-151746…152537` (k2–k4 önekleri, `geri_besleme_hash`) eklendi.
- Doğrudan kanıt: H06 `elestiri.jsonl` (5 × ≈232 satır) grep; `problemler.jsonl` ve `geri_besleme.jsonl` örneklemi.

**Hesap yöntemi** (tur 1–2 ile aynı)
- Seed başına eşleştirilmiş fark önce problem sayısı, sonra /257.
- p: iki kuyruklu eşleştirilmiş t, df=4. Kapalı biçimle elle hesaplandı; leaderboard'un scipy p'leriyle aynı
  (H06 0.519, O01 5.6·10⁻⁵).
- r = Δ/(1 − p0), p0 = 937/1285 = 0.72918, 1 − p0 = 0.27082.
- Bütün seed değerleri metrics oranı × 257'den tam sayıya çevrildi; her biri tam problem sayısına denk geliyor.
- Problem düzeyinde yapılması gereken denetimler (plasebo hash'i, karışıklık matrisinin paydası, H06 × O01 kesişimi, bootstrap)
  koşumsuz betiğe bırakıldı (§7). Bash bu oturumda yok.

---

## 0. Özet

| kart | karar kıyası | Δ̄ (pp) | %95 GA (pp) | p | beklenen (kart) | karar |
|---|---|---|---|---|---|---|
| **H06** eleştirmen + hata iletisi | vs H04 | **−0.39** (−1.0 problem/seed) | [−1.92, +1.14] | 0.52 | −2.0…+1.5, merkez ≈ −0.2 | **ÖLDÜR.** Kural satırı 1: Δ̄ < +0.5 pp. "Eleştirmen zararlı" etiketi için Δ̄ ≤ −0.5 ve p < 0.05 gerekiyordu, tutmadı. Etiket: etkisiz, nokta kestirimi negatif |
| **O01** ORACLE (şampiyon dışı) | O01 − H04 (yalnız bilgi) | **+5.14** (+13.2 problem/seed) | [+4.34, +5.93] | 5.6·10⁻⁵ | +3.2…+6.5, merkez +4.6 | **Geçerlilik GEÇTİ.** Raporlama dalı **O-a** (q_O = 0.556 ≥ 0.35) |
| H04-t3o (regresyon) | = tur-2 H04 | 0 | — | — | bit-bit | Skor birebir. s1'de 1 canlı çağrı var; kök neden H06 s1'deki İHLAL ile aynı (§4, D3) |

- **Kırmızı bayrak: 0.**
  - Hiçbir tavan aşılmadı. H06 vs H04 −0.39 < +3. O01 r_O 0.595 < 0.83. O01 val 0.890, yapısal tavan 0.9315'in altında.
  - Bit-bit aynılık yok: H06'da 21 problem değişti (8 düzelten, 13 bozulan); O01'de 66 problem.
  - n = 5.
  - Tek İHLAL (H06 s1 önbellek dışı 1) bilinen kök nedenle kapandı (şef teşhisi, §2.3).
- **Dikkat maddeleri: 9** (§5). En önemli üçü:
  - **D2 (H06):** Eleştirmen beklenenden **az** kusur ilan ediyor: kusur oranı 0.383, beklenti 0.50–0.90. Ama kusur dendiğinde model
    kodu neredeyse her zaman değiştiriyor: değişmeyen oranı 0.081, beklenti 0.20–0.60. Zarar mekanizması bu.
  - **D3:** MBPP/445 `repr` adresi determinizm kusuru H04-t3o s1'de de 1 canlı çağrı üretti. SIRALAMA §T3.6 "api_cagri_sayisi = 0"
    değişmezi 1 ile ihlal edildi; skor birebir aynı.
  - **D8 (K5 için kritik):** Çekirdekte üç MBPP'ye özgü kod yolu var; HumanEval'de koşmadan önce taşınmaları gerekiyor:
    - sızıntı sayacı `gizli_testler[1:]` kullanıyor, HumanEval'de bu liste boş, sayaç hep 0 kalır;
    - değer probu yalnız `gorunur_testler[0]`'a bakıyor;
    - `--kume test` yok.

    Ayrıntı `k5-plani.md` §2.
- **Durma sayacı: 1/2.** Tur 3'ün en iyi geçerli Δ'sı H06 − H04 = −0.39 pp < 1. O01 sayaca girmez.
- **K5 önerisi: GEÇ.** Kural K5-c tutuyor (H06 ÖLDÜR; açık İNCELE yok). Şampiyon **H04**. Test planı `sonuclar/k5-plani.md`.

---

## 1. Ortak doğrulamalar (S: sonuç sağlam mı?)

| kontrol | beklenen | ölçülen | durum |
|---|---|---|---|
| H06 `val_pass1_elestiri_oncesi` = H04 `val_pass1` | 218/215/217/212/216 | 218/215/217/212/216 | OK |
| H06 `val_pass1_k1..k5` = H04 (seed başına) | eşit | 25/25 değer eşit. Örnek s3 k2–k4 0.81323/0.81323/0.821012, iki kolda aynı | OK |
| H06 `cagri_per_problem_k5`, `token_per_problem_k5` = H04-t3o | eşit | 1.642/1.603/1.658/1.673/1.591 ve 852.4/866.4/949.1/928.3/852.7, bayt düzeyinde aynı | OK |
| H06 (düzelten − bozulan) = (H06 − H04) seed başına | eşit | 2−3=−1, 2−1=+1, 0−3=−3, 3−0=+3, 1−6=−5; metrics farkları −1/+1/−3/+3/−5 | OK (5/5) |
| H06 sızıntı (`val_elestiri_gizli_sizinti`, `val_geri_besleme_gizli_sizinti`) | 0 | 0 / 0 (5/5) | OK |
| H06 `val_elestiri_geri_donus_ihlali` | 0 | 0 (5/5) | OK |
| H06 bütçe aşımı / toplam çağrı maks | 0 / ≤ 6 | 0 / 6 (5/5) | OK |
| H06 `val_elestiri_ayristirilamadi_orani` | ≤ 0.20 | 0 (5/5). Ayrıca `elestiri.jsonl`'de iki VERDICT içeren yanıt 3/1162 (s0 MBPP/72: ilk OK, sonra DEFECT; s3 MBPP/228 ve 1 satır daha: ilk DEFECT, sonra OK). Ön-kayıtlı "ilk eşleşme" kuralı uygulandı; sistematik OK yanlılığı yok | OK |
| H06 `val_dongu_onbellek_disi_sayisi` | 0 | s1 = 1 (MBPP/445) | **İHLAL → kabul** (§2.3) |
| H06 / O01 `val_ilk_pas_eslesme_orani`, gizli-geçti ∧ görünür-kaldı | 1.0 / 0 | 1.0 / 0 (10/10) | OK |
| O01 `val_pass1_v_durus` = H04 `val_pass1` | 218/215/217/212/216 | 0.848249/0.836576/0.844358/0.824903/0.840467 → 218/215/217/212/216 | OK |
| O01 kaybedilen / kazanılan ∉ kör nokta | 0 / 0 | 0 / 0 (5/5; `val_oracle_kazanilan_kor_nokta_disi`) | OK |
| O01 = H04 + onarılan | eşit | 218+14=232, 215+15=230, 217+11=228, 212+14=226, 216+12=228 | OK |
| O01 ≤ H04 görünür-pass (yapısal üst sınır) | seed başına | 232≤243, 230≤243, 228≤236, 226≤236, 228≤239 | OK |
| O01 oracle uygulandı | `val_oracle_gizli_geri_besleme_sayisi` ≥ 1, `oracle_kolu` = 1 | 37/43/36/44/41; 1 (5/5) | OK |
| H04-t3o = tur-2 H04 | bit-bit, 0 canlı | `val_pass1` 5/5 eşit; `geri_besleme_hash` `df32b6a287d1ced5` iki sürümde aynı; `api_cagri_sayisi` 0/**1**/0/0/0 | Skor OK; **D3** |
| Model | aynı | 15/15 `ministral-8b-2512`, `model_uyusmazlik` 0 | OK |

**Seed başına ana metrik** (problem / 257):

| seed | baseline | T08@6 | H04 | **H06** | Δ H06−H04 | **O01** (ORACLE) | Δ O01−H04 | H04 kör nokta | O01 onarılan |
|---|---|---|---|---|---|---|---|---|---|
| s0 | 190 | 204 | 218 | **217** | −1 | 232 | +14 | 25 | 14 |
| s1 | 186 | 201 | 215 | **216** | +1 | 230 | +15 | 28 | 15 |
| s2 | 188 | 206 | 217 | **214** | −3 | 228 | +11 | 19 | 11 |
| s3 | 187 | 200 | 212 | **215** | +3 | 226 | +14 | 24 | 14 |
| s4 | 186 | 201 | 216 | **211** | −5 | 228 | +12 | 23 | 12 |
| **ort** | 0.7292 | 0.7875 | 0.8389 | **0.8350** | −0.39 pp | **0.8903** | +5.14 pp | 23.8 (0.0926) | 13.2 |
| r vs baseline | — | 0.216 | 0.405 | 0.391 | | 0.595 | | | |

---

## 2. H06: eleştirmen + hata iletisi (`H06_repl_k5_deger_elestiri`)

### 2.1 Ölçüm okuması
- 0.8350 ± 0.0090 (n=5).
- **vs H04 (karar): −0.39 pp.** Seed farkları −1/+1/−3/+3/−5 problem, ort −1.0, **sd 3.16**, t = −0.71, **p = 0.52**.
  %95 GA [−4.93, +2.93] problem = **[−1.92, +1.14] pp**.
- **Veri kusuru 11 hariç:** H06 ve H04'ün `val_veri_kusuru11_cozulen` değeri seed başına aynı (4/4/5/5/5). Bu yüzden hariç
  tutulan Δ, seed farkları aynı kalarak 246 problem üzerinden −0.41 pp ve p = 0.52 çıkıyor.
  - Kartın beklediği gibi, kusurlu beklentiye uyan kodu "metne göre" düzelten revizyon görünür testi kaybedip geri dönüyor ya
    da hiç dokunmuyor.
- **vs T08@6 (bilgi): +4.75 pp.** Farklar 13/15/8/15/10, p ≈ 0.001. Ama H06 problem başına 2.884 çağrı kullanıyor, T08@6
  1.870. Kart (i) gereği H06 için "eşit bütçede örneklemeyi geçer" iddiası **kurulmaz**.
- **r vs baseline 0.391.** H04'ünkinden (0.405) düşük.
- **Güç (D1):** Fark sd'si 3.16 problem çıktı; kartın muhafazakâr varsayımı 2.6 idi, ölçülen 1.2 katı. GA'nın üst ucu +1.14 pp,
  yani +1 pp'lik gerçek bir yarar n=5'te dışlanamıyor. Ama nokta kestirimi negatif ve TUT eşiği (+0.5 pp) GA'nın içinde değil,
  merkezde de değil. Kart gereği ek seed eklenmez.

### 2.2 Karar kuralı (kart, sırayla)

| koşul | ölçülen | tuttu mu |
|---|---|---|
| Δ̄ < +0.005 → ÖLDÜR | Δ̄ = −0.0039 | **evet** |
| (alt etiket) Δ̄ ≤ −0.005 ve p < 0.05 → "eleştirmen zararlı" | Δ̄ = −0.0039 > −0.005; p = 0.52 | hayır, etiket **etkisiz** |
| Δ̄ ≥ +0.005, p ≥ 0.05 → ÖLDÜR | — | uygulanmaz |
| TUT = Δ̄ ≥ +0.005 ve p < 0.05 | — | hayır |
| Alt yön Δ < −4 pp → geri dönüş/seçim denetimi | −0.39 | tetiklenmedi |

### 2.3 İNCELE değişmezleri (kart + §T3.6)

| değişmez | ölçülen | durum |
|---|---|---|
| tavan: Δ > +3 (dikkat) / +5 (İNCELE); r > 0.55 | −0.39; r 0.391 | yok |
| yapısal: H06 − H04 ≤ H04 kör nokta; kazanılan ⊂ kör nokta | Kazanılan 8 problemin tamamı tanım gereği "önceki gizli-fail ∧ görünür-pass" (`duzelten` tanımı). Liste düzeyi teyit betikte (§7-B3) | OK (tanımsal); betik teyidi bekliyor |
| `elestiri_oncesi` = H04; `k1..5` = H04 | 5/5; 25/25 | OK |
| tetiklenmeyen, OK, geri dönülen problemlerde nihai kod = H04 | Metrics düzeyinde tutarlı: (düzelten − bozulan) = Δ, 5/5. Hash düzeyi betikte (§7-B2) | OK (dolaylı); betik teyidi bekliyor |
| `val_dongu_onbellek_disi_sayisi` = 0 | s1 = 1 | **İHLAL, kök neden bilinen, kabul (aşağıda)** |
| sızıntı (eleştiri + revizyon + geri besleme) = 0 | 0 (5/5) | OK |
| geri dönüş ihlali = 0; ≤ 6 çağrı; bütçe aşımı 0 | 0; maks 6; 0 | OK |
| ilk pas eşleşme ≥ 0.99; gizli-geçti ∧ görünür-kaldı = 0 | 1.0; 0 | OK |
| ayrıştırılamadı ≤ 0.20 | 0 | OK |
| (düzelten − bozulan) = (H06 − H04) × 257 | 5/5 | OK |

**İHLAL teşhisinin tahlilci denetimi** (şef eki, `beklenti-tur3-asama3.md`):
- **Belirti:** s1'de MBPP/445'in 1. denemesinin isteği önbellek dışı.
- **Hipotez:** önceki geri besleme mesajındaki `repr` CPython nesne adresini taşıyor (`<generator object … at 0x…>`).
- **Ölçülen kanıt:**
  - deneme 0 iki kolda aynı;
  - mesaj hash'leri farklı (`b0fb35…` / `4f3da1…`), fark yalnız adreste;
  - üretilen kod aynı (`e2318bb9…`);
  - nihai gizli sonuç iki kolda True.
- Bu tablo, k öneklerinin 25/25 eşitliğiyle ve (düzelten − bozulan) = Δ eşitliğiyle tutarlı. Mekanik bir kusur; H06 mekanizmasıyla,
  sızıntıyla ya da seçimle ilgisi yok; kararı etkilemiyor. **Kabul ediyorum.**
- Aynı kusur H04-t3o s1'de de görüldü (D3). Bu yüzden "tek problem, tek koşum" değil, **tekrarlanabilir bir protokol özelliği**
  olarak sınırlılığa yazılmalı.

### 2.4 Eleştirmen hunisi (5 seed toplamı; seed başına ortalama parantezde)

| adım | sayı | oran | kart beklentisi |
|---|---|---|---|
| H04 görünür-pass (eleştiriye aday) | 1197 (239.4) | 0.932 | — |
| tetiklenen (o ana dek ≤ 4 çağrı) | **1162 (232.4)** | 0.971 / aday | ≈ 0.905 × 257 |
| tetiklenmeyen (görünürü 5. çağrıda geçen) | 35 (7.0) | | |
| VERDICT OK | 717 (143.4) | 0.617 | |
| **VERDICT DEFECT** | **445 (89.0)** | **0.383** (seed 0.366–0.403) | 0.50–0.90 → **altında (D2)** |
| ayrıştırılamadı / boş kusur | 0 / 0 | 0 | ≤ 0.20 |
| revizyon | 445 | | |
| revizyonda kod değişmedi | 36 (7.2) | **0.081** | 0.20–0.60 → **altında (D2)** |
| revize kod görünürü geçti, seçildi (`kabul`; değişmeyenler dahil) | 408 (81.6) | 0.917 / revizyon | |
| görünür regresyon, önceki koda geri dönüldü | **37 (7.4)** | 0.083 / revizyon | 2–12/seed → içinde |
| **düzelten** (önceki gizli-fail → nihai gizli-pass) | **8 (1.6)** | | 1–4.5/seed → içinde |
| **bozulan doğru** (önceki gizli-pass → nihai gizli-fail; görünür kapı yakalayamadı) | **13 (2.6)** | | 0.5–8/seed → içinde |
| net | −5 (−1.0) | | |

Seed başına: DEFECT 85/91/93/89/87; geri dönüş 5/9/6/5/12; düzelten 2/2/0/3/1; bozulan 3/1/3/0/6.

### 2.5 Eleştirmenin kör nokta isabeti ve çıpa kıyası (Jin & Chen 2026)

Karışıklık matrisi. Tetiklenenler 1162. "Doğru" = önceki kod gizli testleri geçiyor.

- Pay: `val_elestiri_kesinlik × DEFECT` = 12/16/12/12/14 → **66**.
- Kör nokta: `val_elestiri_kor_nokta_n` = 25/28/19/24/23 → **119**. Bu, H04'ün kör noktasının tamamına eşit (görünür-pass − pass).
- Tetiklenmeyen 35 problem içinde kör nokta varsa duyarlılık paydası onları da kapsar. Bu ayrım betikte (§7-B5) çıkar; aşağıdaki
  oranlar "kör noktanın tamamı tetiklendi" varsayımıyla verilmiştir.

| | önceki kod gizli-**fail** (kör nokta) | önceki kod gizli-**pass** (doğru) | toplam |
|---|---|---|---|
| **DEFECT** | 66 | 379 | 445 |
| **OK** | 53 | 664 | 717 |
| toplam | 119 | 1043 | 1162 |

| ölçü | değer | yorum |
|---|---|---|
| **kesinlik** (DEFECT → gerçekten gizli-fail) | **0.148** (seed 0.129–0.176) | Taban oran 119/1162 = 0.102. Kaldıraç ×1.45: DEFECT verdict'lerinin %85'i yanlış alarm |
| **duyarlılık** (kör nokta → DEFECT) | **0.555** (seed 0.48–0.63) | Kör noktanın yarısından fazlasını işaretliyor |
| **doğru koda DEFECT oranı** (Jin & Chen'in FNR'si) | **0.363** (379/1043) | Aşağıda |
| olabilirlik oranı LR+ | 0.555 / 0.363 = **1.53** | Zayıf ayırt edicilik |
| gerçek kusur → onarım | 8/66 = **0.12** | İşaretlenen kör noktanın yalnız %12'si onarılıyor |
| yanlış alarm → gizli bozulma | 13/379 = **0.034** (+ 20/379 = 0.053 görünür kapıda yakalandı) | Yanlış alarmların %8.7'si doğru kodu bozuyor; görünür kapı bunların %61'ini (20/33) geri alıyor |

**Çıpa kıyası.** Kaynak Jin & Chen 2026, arXiv:2603.00539, Tab. 2, MBPP. Değerler doğru koda "uymuyor" deme oranı (FNR),
Direct / Explain / Full prompt sırasıyla:

| model | FNR | bizim değerle kıyas |
|---|---|---|
| Llama-3.1-8B | %74.7 / 91.9 / 88.2 | Bizim %36.3 bunun yarısından az |
| Mistral-Small-3.1-24B | %60.9 / 47.8 / 74.3 | Bizim değer altında |
| GPT-4o | %35.9 / 74.1 / 87.9 | Bizim değer GPT-4o Direct (%35.9) düzeyinde |

- **Çıpanın yönü tutuyor:** 8B eleştirmen doğru kodun üçte birinden fazlasını kusurlu ilan ediyor; DEFECT verdict'lerinin %85'i
  yanlış.
- **Çıpanın büyüklüğü tutmuyor:** oran Llama-8B'nin yarısından az.
- **Ölçülmüş açıklamalar** (arıza değil):
  - (i) Şablon somut girdi + beklenen sonuç istiyor ve "Do not rewrite the code" diyor. Jin & Chen'e göre açıklama ve düzeltme
    isteyen promptlar FNR'yi artırıyor; bizim prompt Direct'e yakın.
  - (ii) Aday kod görünür testi zaten geçmiş, yani önceden filtrelenmiş.
  - (iii) Farklı model: Ministral 3 8B.
  - (iv) Bizim "doğru" tanımımız gizli testlere göre (3 assert). Jin & Chen gereksinim uygunluğuna bakıyor. Bizdeki "doğru"
    kodların bir kısmı gereksinime aykırı olabilir; gerçek FNR'miz bu yüzden daha da düşük olabilir.
- **Arıza hipotezi denendi ve reddedildi:** Parse kusuru eleştirmeni OK'ye yatırıyor olabilir mi?
  - İki VERDICT içeren yanıt yalnız 3/1162 ve iki yöne de dağılıyor.
  - Eleştiri çağrılarında kesik yanıt 0 (`val_elestiri_kesik_yanit_sayisi`).
  - Örnek MBPP/12 ve MBPP/19 yanıtları kodu gerçekten problem metniyle karşılaştırıyor.
- **Asıl zarar kanalı FNR değil, revizyonun eleştiriye boyun eğmesi:**
  - Kusur dendiğinde kod %92 oranında değişiyor. GB şablonundaki "The reviewer can be wrong" uyarısı etkisiz.
  - Kartın türetmesinde "kod değişir" olasılığı 0.3–0.7 alınmıştı; ölçülen 0.92.
  - Kartın kazanç ve kayıp kalemleri ayrı ayrı aralıkta kaldı: kazanç 1.6 ∈ 1.3–4.4, kayıp 2.6 ∈ 0.6–8.1. Ama bileşenleri ters
    yönde saptı: işaretleme beklenenden yüksek, onarım çok düşük, değiştirme çok yüksek.

### 2.6 Koşumsuz ablasyon (a): geri dönüş kuralı kapalı (`val_pass1_geri_donussuz`)

| seed | H04 | H06 | geri dönüşsüz | görünür kapının kurtardığı |
|---|---|---|---|---|
| s0 | 218 | 217 | 215 | 2 |
| s1 | 215 | 216 | 212 | 4 |
| s2 | 217 | 214 | 209 | 5 |
| s3 | 212 | 215 | 212 | 3 |
| s4 | 216 | 211 | 205 | 6 |
| ort | 0.8389 | 0.8350 | **0.8195** | 4.0/seed = **+1.56 pp** |

- Geri dönüşsüz kol H04'ün **−1.95 pp** altında (farklar −3/−3/−8/0/−11).
- Görünür kapı 37 görünür regresyonun 20'sinde doğru kodu kurtarıyor. Kalan 17'si zaten gizli-fail olan koddu.
- Kapı zararın yaklaşık 4/5'ini engelliyor; kalan zarar (13 bozulan) görünür testin göremediği yerde.

### 2.7 Maliyet ve marjinal verim (M7, kartın eşit-bütçe tanımları)

| metrik | H04 | H06 | fark |
|---|---|---|---|
| çağrı/problem | 1.634 | **2.884** (eleştiri + revizyon 1.251) | +76.6% |
| token/problem | 890 | **1519** (eleştiri + revizyon 629) | +70.7% |
| maks girdi token | 3.0–5.7k | 3.0–5.7k | ≈ |
| kesik yanıt | 41/2099 (%1.95) | 41/3706 (%1.11); eleştiri çağrılarında 0 | — |
| canlı çağrı (tam) | — | 1379 (s3–s4'te önbellek payı daha düşük: ön-uçuş yalnız s0–s2) | plan 1800–2300 |

**Marjinal verim (MV):**

| adım | pp / 100 token | pp / çağrı |
|---|---|---|
| **H06'nın H04 üstüne ekledikleri** | **−0.062** | **−0.31** |
| T08 n5→n6 | +1.42 | +3.3 |
| H04 k4→k5 | +0.39 | +7.7 |

- H06'nın ek bütçesi negatif getiri veriyor. Aynı bütçe ek döngü turuna ya da ek örneğe harcansaydı daha iyi olurdu.
- Kartın ikincil beklentilerinden üçü sapmayla kaldı (D2): çağrı 2.884 < 2.9 (hafif altında), token 1519 < 1600 ve kör nokta
  mutlak 0.0965 > 0.095 (hafif üstünde). Hepsi daha az DEFECT kaynaklı ve yönü tutarlı.

### 2.8 Kırmızı bayrak taraması

| bayrak | ölçülen | durum |
|---|---|---|
| görülmemiş kadar iyi (> +3 / +5 pp; r > 0.55) | −0.39 pp; r 0.391 | yok |
| bit-bit aynı (değişiklik devreye girmemiş) | 445 revizyon, 408 kabul, 21 problem sonucu değişti | yok |
| n < 3 | 5 | yok |
| ikincil bedel | çağrı +77%, token +71%, kazanç yok | Bayrak değil (karar zaten ÖLDÜR); makalede maliyet satırı |
| beklentinin tersi ve mekanizma açıklanamıyor | Yön kartın merkezinde (≈ 0, negatif). Mekanizma ölçüldü (§2.5) | yok |
| doygun benchmark gürültüsü | Δ seed gürültüsü içinde (sd 3.16) | "ayrım yok" → ÖLDÜR (etkisiz) ile tutarlı |

### 2.9 Karar: **ÖLDÜR** (kural satırı 1; etiket: etkisiz)

*Öğrenilen (başarısız denemeler / ablasyon tablosu):*

> Görünür testi geçen koda aynı 8B modelle yapılan tek eleştiri + revizyon turu, saf hata iletisi döngüsüne (H04) bir şey
> eklemiyor: Δ = −0.39 pp (p = 0.52, %95 GA [−1.9, +1.1]). Maliyeti +1.25 çağrı ve +629 token/problem. Eleştirmen kör noktanın
> %56'sını işaretliyor, ama doğru kodların %36'sını da kusurlu ilan ediyor (kesinlik 0.15, taban oran 0.10). Jin & Chen
> 2026'nın 8B aşırı-düzeltme bulgusu yönce tekrarlanıyor, büyüklükçe yarı düzeyde kalıyor. Model kusur dendiğinde kodu %92 oranında
> değiştiriyor. İşaretlenen gerçek kusurların yalnız %12'si onarılıyor; yanlış alarmların %9'u doğru kodu bozuyor. Görünür kapı
> bu bozulmaların %61'ini geri alıyor; kapı kapatılsa kayıp −1.95 pp olurdu. Dış sinyal olmadan öz-düzeltmenin (Huang 2024;
> Kamoi 2024) kod kör noktasındaki ölçülmüş karşılığı bu.

**M2 / K5-b:** H06 TUT almadığı için H06a (içerik plasebosu) ve K02 (eşit-ortalama-çağrı çoğunluk oyu) **açılmaz**. H06 K5'e
girmez.

---

## 3. O01: ORACLE üst sınır kolu (`O01_ORACLE_k5_deger`)

*Etiket: ORACLE (gizli test geri beslemesi; dağıtılamaz üst sınır). Şampiyon seçimine, durma sayacına ve K5'e girmez (O01 kuralları
1–5). Bu bölümün sayıları makalede yalnız ayrı "görünür testin bilgi sınırı" tablosunda yer alır.*

### 3.1 Ölçüm okuması
- 0.8903 ± 0.0089 (n=5). **O01 − H04 = +5.14 pp.** Farklar 14/15/11/14/12 problem, sd 1.64, t = 17.96, p = 5.6·10⁻⁵, %95 GA
  [+4.34, +5.93].
- Kart beklentisi +3.2…+6.5 (merkez +4.6) ve val 0.871–0.904; ölçülen ikisinin de içinde, merkezin biraz üstünde.
- **q_O** (kör noktanın oracle ile onarılan payı), seed başına:

  | seed | s0 | s1 | s2 | s3 | s4 |
  |---|---|---|---|---|---|
  | q_O | 14/25 = 0.560 | 15/28 = 0.536 | 11/19 = 0.579 | 14/24 = 0.583 | 12/23 = 0.522 |

  Ortalama **0.556**, birleşik 66/119 = 0.555.
- Maliyet: çağrı 1.848/problem (H04 1.634, +0.21); token 1139 (H04 890, +249); canlı çağrı 267 (tam); kesik yanıt 58/2375 (%2.4).
  - Kart beklentisi çağrı için 1.85–2.0, token için 1300–1800, canlı çağrı için 300–420 idi. Ölçülenler alt sınırda ya da
    altında: kör nokta devam turları beklenenden kısa (D6).

### 3.2 Geçerlilik kuralları (kart; seed başına)

| kural | ölçülen | durum |
|---|---|---|
| `val_pass1_v_durus` = H04 | 5/5 | OK |
| problem başına O01 ≥ H04; kaybedilen = ∅ | `kaybedilen` 0 (5/5); O01 − H04 farkları hepsi > 0 | OK |
| kazanılan ⊂ H04 kör nokta | `kazanilan_kor_nokta_disi` 0 (5/5) | OK |
| yapısal üst sınır O01 ≤ H04 + kör nokta (ort ≈ 0.9315; kart 0.9325 yazdı, görünür-pass 0.932'nin yuvarlaması) | 0.8903; seed başına §1 | OK |
| r_O > 0.83 → İNCELE | 0.595 | OK |
| ilk pas eşleşme ≥ 0.99; gizli-geçti ∧ görünür-kaldı = 0; bütçe aşımı 0 | 1.0; 0; 0 | OK |
| oracle uygulandı (`gizli_geri_besleme` ≥ 1) | 201 mesaj | OK |
| `H04-t3o` regresyonu bit-bit | skor 5/5; s1'de 1 canlı çağrı (D3) | OK (skor) / dikkat |
| `val_oracle_tekil_uyumsuz_sayisi` | 0 (5/5) | bilgi |
| test_indeksi = 0 satırlarında mesaj hash'i = H04 | betikte (§7-C2); tek beklenen istisna MBPP/445 | betik teyidi bekliyor |
| sabit kod oranı > 0.30 → dikkat | 3/66 = **0.045** (s0 1/14, s2 2/11) | OK. Kazanç "teste uydurma" değil |

**Geçerlilik: GEÇTİ.**

### 3.3 r_O, r_V/r_O ve k eğrisi; Arimbur 2026 çıpası

| k | H04 (V) val | r_V | **O01 (O) val** | **r_O** | O − V (pp) | r_V / r_O | Arimbur 2026, Llama-3.1-8B MBPP-san, O (r) |
|---|---|---|---|---|---|---|---|
| 1 | 0.7969 | 0.250 | 0.8226 | **0.345** | +2.57 | 0.72 | R1 **0.25** |
| 2 | 0.8140 | 0.313 | 0.8490 | 0.442 | +3.50 | 0.71 | — |
| 3 | 0.8218 | 0.342 | 0.8693 | 0.517 | +4.75 | 0.66 | — |
| 4 | 0.8327 | 0.383 | 0.8817 | **0.563** | +4.90 | 0.68 | R4 **0.36** |
| 5 | 0.8389 | 0.405 | 0.8903 | **0.595** | +5.14 | **0.681** | — |

- **r_O = 0.595.**
  - Kart beklentisi 0.52–0.65, merkez 0.58: içinde.
  - Çıpa merkezi (Arimbur 8B R4 0.36) aşılıyor: R4 karşılığımız 0.563, 1.56 katı.
  - 8B–frontier aralığının (0.25–0.83) içinde.
  - Gerekçeler kartta ön-kayıtlı:
    - (a) O kolu içerik-zengin V döngüsünün üstüne kuruldu. Değer satırları var, Arimbur'da yok.
    - (b) Ministral 3 8B, Llama 3.1 8B değil.
    - (c) Biz T=0.2 kullanıyoruz, Arimbur T=0 tek koşum.
  - Yapısal alt sınır r_O ≥ r_V = 0.405 sağlanıyor.
- **r_V / r_O = 0.681** (beklenti 0.63–0.77). Görünür-test geri beslemesi, aynı bütçedeki oracle kazancının **%68'ini** alıyor.
  Oran k boyunca 0.66–0.72 arasında sabit.
- **Tahlil-tur2 D2'nin yeniden okunuşu:** H04'ün r_V'si (k4 0.383) Arimbur'un 8B oracle R4 değerini (0.36) geçmişti; bu bir sızıntı
  dikkatiydi. Kendi oracle'ımız aynı protokolde r_O(k4) = 0.563 verdi. V kolu kendi oracle tavanının belirgin altında. Dikkat bu
  ölçümle kapanıyor: çıpa farkı model ve protokol farkıdır, sızıntı değil.

### 3.4 Kör nokta tavanı (V-yöntemlerin erişemediği pay)

| pay (seed başına) | problem | pp | yorum |
|---|---|---|---|
| H04 kör noktası (görünür-pass ∧ gizli-fail) | 23.8 | 9.26 | Kalan hatanın %57'si (tahlil-tur2 §6) |
| oracle bilgisiyle kalan bütçede onarılan | **13.2** | **5.14** | **"Bilgi sınırı" payı:** görünür test bu bilgiyi taşımıyor, model bilgiyi alınca onarıyor |
| oracle'la bile onarılamayan | 10.6 | 4.12 | **"Kapasite / bütçe" payı.** İçinde 143 ve 438 var, 0/5 seed'de çözülemedi (D4) |

Sınıf kırılımı (5 seed birleşik):

| gizli hata sınıfı | kör nokta n | oracle onarımı | oran |
|---|---|---|---|
| assertion | 108 | 55 | 0.51 |
| runtime | 9 | 9 | 1.0 |
| timeout | 2 | 2 | 1.0 |

- Arimbur O assertion onarımı MBPP'de ≈ 0.63. Kör nokta assertion'ları, görünür testi zaten geçmiş kod olduğu için daha zor.

### 3.5 Raporlama dalı: **(O-a)** q_O = 0.556 ≥ 0.35

> "Kör noktanın yarısından fazlası (q_O = 0.56) görünür testin bilgi sınırından kaynaklanıyor: gizli testin geri beslemesi
> verildiğinde aynı model aynı ≤ 6 çağrı tavanında bu payı onarıyor. Görünür-test protokolünün bilgi maliyeti
> **5.1 pp** (O01 0.890 vs H04 0.839, ORACLE, dağıtılamaz). Görünür-test geri beslemesi oracle kazancının %68'ini alıyor
> (r_V/r_O = 0.68; r_O = 0.60, Arimbur 2026 8B R4 0.36)."

### 3.6 H06 ile ortak okuma
- **g = (H06 − H04)/(O01 − H04) = −0.39/5.14 = −0.08.** O01 − H04 ≥ 1 pp, yani g tanımlı.
- Bilginin var olduğu, oracle'ın 5.1 pp onarabildiği bir payda, metinden çıkarım yapan eleştirmen bu boşluğun **hiçbir kısmını
  kapatamıyor**.
- Eleştirmen kör noktanın %56'sını işaretliyor (§2.5). Sorun kusuru "görmek" değil; görünür testin taşımadığı **doğru beklentiyi**
  üretememek.
  - Oracle bunu `expected:` satırıyla veriyor; eleştirmen ancak tahmin ediyor.
  - Bunun yanlış alarm maliyeti, 0.15 kesinlikte gerçek onarımlardan büyük.
- O01'in onardığı kör nokta problemlerinde eleştirmenin duyarlılığı (kartın ortak analizi) betikte (§7-D). Beklenti: onarılabilir
  payda duyarlılık, onarılamayan paydakinden yüksek değil. Eleştirmen problemin "bilgiyle onarılabilir" olup olmadığını ayırt
  etmiyor.

### 3.7 Yalıtım teyidi (O01 kuralları 1–5)
- `leaderboard-vs-H04_repl_k5_deger.md`'de O01 satırı **yok**. O01 yalnız `leaderboard-oracle.md`'de görünüyor.
- Ayrı kuyruk ve ayrı kapı raporları kullanıldı (`beklenti-tur3-oracle-*`).
- O01 hiçbir kartın ebeveyni değil; K5 kol listesinde yer almıyor (`k5-plani.md` §1); durma sayacına girmiyor (§8).
- **Orkestratöre:** `leaderboard.md` (vs baseline) tur 3 satırlarını içermiyor. Yeniden üretilirken O01 ya hariç tutulmalı ya da
  "ORACLE, sıralama dışı" etiketiyle gösterilmeli.

---

## 4. Regresyon kolu H04-t3o

- `val_pass1` 0.848249/0.836576/0.844358/0.824903/0.840467, tur-2 H04 ile 5/5 aynı.
- `geri_besleme_hash` aynı (`df32b6a287d1ced5`).
- `veri_kusuru11_cozulen` 4/4/5/5/5, `val_gorunur_pass` 243/243/236/236/239. Bu iki alanda tur-2 değerlerine ilişkin elimde seed
  kaydı yok; H06 öncesiyle eşleşiyorlar.
- **`api_cagri_sayisi` 0/1/0/0/0.** s1'deki 1 canlı çağrı, H06 s1 İHLAL'iyle aynı problemde (MBPP/445) ve aynı nedenle oluşuyor:
  `repr` adresi. SIRALAMA §T3.6 bu kol için "api_cagri_sayisi = 0" diyordu. Kural ihlali tek çağrı ve skor birebir. Kapı
  `beklenti-tur3-oracle` bu kuralı denetlemiyordu, bu yüzden İHLAL üretmedi.
- `orkestrasyon_durumu.md` satır 49'daki "önbellekten … birebir" ifadesi skor için doğru, "0 canlı çağrı" için değil. Günlüğe
  arıza satırı öneriyorum (§10).

---

## 5. Bayrak sayımı

| tür | sayı | maddeler |
|---|---|---|
| **Kırmızı bayrak** (TUT'u engeller) | **0** | — |
| **Dikkat / ödünleşim** (engellemez, makaleye girer) | **9** | aşağıda |

- **D1 (H06, güç):** Fark sd'si 3.16 problem, kartın muhafazakâr değeri 2.6 idi (tahlil-tur2 D7 deseni yineleniyor). +1.1 pp'ye
  kadar gerçek bir etki dışlanamıyor. Makalede "n=5'te ayırt edilemedi; %95 GA [−1.9, +1.1] pp" diye yazılmalı, "eleştirmen
  zararlı" diye değil.
- **D2 (H06, beklenti dışı ikinciller):** kusur oranı 0.383 (beklenti 0.50–0.90); değişmeyen 0.081 (0.20–0.60); çağrı 2.884
  (2.9–3.4); token 1519 (1600–2100); kör nokta 0.0965 (0.075–0.095).
  - Parse denetimi yapıldı ve temiz (§2.5).
  - Yön tutarlı: daha az eleştiri, daha çok boyun eğme.
  - Kartın kusur oranı beklentisi Jin & Chen'in Llama-8B FNR'sinden aktarılmıştı; bu model ve şablonda yarıya düşüyor.
- **D3 (altyapı, determinizm):** MBPP/445 `repr` bellek adresi iki kolda görüldü:
  - H06 s1: önbellek-dışı 1;
  - H04-t3o s1: canlı çağrı 1.

  İki yerde de skor etkisi yok. SIRALAMA §T3.6 değişmezi "0 canlı çağrı" 1 ile ihlal edildi. Makale: tekrarlanabilirlik
  sınırlılığı (adres normalizasyonu `0x[0-9a-f]+ → 0x…` gelecek çalışma). K5'te test istekleri önbellekte olmadığından etkisi yalnız
  H03 ↔ H04 ortak r=1 isteklerinde olası bir ek canlı çağrıdır.
- **D4 (O01):** 143 ve 438 oracle ile de 0/5 çözüldü (beklenti: bazı seed'lerde ≥ 1). Gizli beklentileri canonical
  hatasına dayanıyor (hata-analizi §3), ≤ 5 turda tersine mühendislik yapılamıyor. "Kapasite/bütçe" payına yazıldı (§3.4).
- **D5 (O01, sayaç):** Oracle'ın gizli kaynaklı mesaj sayısı s2'de 36, s4'te 41; sızıntı sayacı aynı seed'lerde 35 ve 40
  sayıyor. İki mesajda gizli test metni sayacın aradığı biçimde geçmiyor; büyük olasılıkla iz kısaltması ya da biçim farkı. Liste
  betikte (§7-C5).
  - Geçerliliği etkilemiyor.
  - Ama **sızıntı sayacının duyarlılığı %100 değil.** V kollarında sızıntı = 0 kanıtı tek başına bu sayaca dayanmamalı; tur-2'deki
    grep tamamlayıcısı K5'te de uygulanmalı (`k5-plani.md` §4).
- **D6 (O01, maliyet):** token 1139 (beklenti 1300–1800), canlı çağrı 267 (300–420): kör nokta devam turları kısa sürüyor. Bilgi
  amaçlı.
- **D7 (O01, gösterim):** O01'in nihai görünür-pass oranı bazı seed'lerde H04'ün altında (s0 239 vs 243). Onarılamayan kör nokta
  problemlerinde son oracle denemesi görünür testi de kaybetmiş. pass@1'i etkilemiyor (bu problemler iki kolda da gizli-fail) ve
  kayıp yok. Ama "O01 görünür-pass" sütunu makalede yanıltıcı olur, raporlanmamalı.
- **D8 (K5 taşıma riski, kritik):** Çekirdekte HumanEval'de yanlış ya da boş çalışacak üç MBPP'ye özgü yol var
  (`varyantlar/dongu_cekirdek.py` satır 150–159 `sizinti_say`, satır 244 `--kume`, satır 295 `baseline_kaydi`;
  `deger_probu.py` satır 88 `gorunur_testler[0]`).
  - HumanEval'de `gizli_testler = ["check(ep)"]` olduğu için sızıntı sayacı yapı gereği hep 0 döner.
  - Değer satırı başarısız olan değil ilk görünür assert'ten hesaplanır.
  - Test kümesi yüklenemez.

  Düzeltme ve regresyon kanıtı K5 ön koşuludur (`k5-plani.md` §2).
- **D9 (aşırı ayar):** Şampiyon H04 val'de 4 ardışık seçimden geçti (H01 → H03 → H04 ve kontrol kolları). Tur 3 şampiyonu
  değiştirmedi, yeni seçim eklenmedi. K5 ön-kaydı val→test düşüşünü ayrıca ölçüyor.

## 6. Hata kütlesi şimdi nerede? (H04 şampiyon; kalan başarısızlık 41.4 problem/seed)

| pay | problem/seed | V-yöntemle erişilebilir mi | tur 3 kanıtı |
|---|---|---|---|
| kör nokta, bilgiyle onarılabilir | 13.2 | **Hayır** (yalnız oracle) | O01 onardı; H06 eleştirmeni onaramadı (g = −0.08) |
| kör nokta, oracle'la bile onarılamayan | 10.6 (2'si veri kusuru) | Hayır | ≤ 5 turda model kapasitesi sınırı |
| görünür-fail (döngünün gördüğü) | 17.6 | Kısmen | k=5'te getiri tükenmedi (+0.6 pp), ama 6 çağrı tavanı eşit-bütçe sınırı (§T3.2) |

**Sonuç.** Görünür-test-içi yöntemlerin bu modelde ve bu bütçede erişebileceği yeni pay kalmadı. Tek yeni sinyal kaynağı (dış
test) protokol gereği yasak. Val araması burada bitirilmeli.

## 7. Koşumsuz ek analiz betiği (K5 öncesi koşulmalı; API ve sandbox yok, birkaç saniye)

`scripts/analiz/tur3_ek_analiz.py` (stdlib):

```
env\.venv\Scripts\python.exe -I -X utf8 scripts\analiz\tur3_ek_analiz.py
```

Çıktı `sonuclar/tur3-ek-analiz.json`. Kartların istediği ama elle yapılamayan problem düzeyi denetimler:
- **A:** sayım tutarlılığı.
- **B:** H06 değişmezleri.
  - B1: önceki kod/sonuç = H04;
  - B2: plasebo, yani revize seçilmeyen her problemde nihai kod = H04;
  - B3: kazanılan ⊂ kör nokta;
  - B4: düzelten/bozulan task listeleri;
  - B5: karışıklık matrisi ve tetiklenmeyen kör nokta sayısı (§2.5'in paydası);
  - B6: geri dönüşsüz ablasyon;
  - B7: problem-düzeyi bootstrap GA.
- **C:** O01.
  - C1: v_durus, kaybedilen, kazanılan ⊂ kör nokta;
  - C2: test_indeksi=0 mesaj hash'i = H04;
  - C3: q_O ve bootstrap;
  - C4: ablasyon (a), H04 durma turuna göre oracle onarımı;
  - C5: sızıntı-0 gizli mesajlar (D5).
- **D:** H06 × O01 kesişimi (kartların ortak analizi).
- **E:** H04-t3o problem düzeyi regresyonu.

**Beklenti** (ihlal → İNCELE, K5-a'nın tek onarım koşumu hakkı):
- B1, B2, B3, C1, E listeleri **boş**.
- C2'de yalnız MBPP/445 (s1) farklı.
- B'deki toplam karışıklık §2.5 ile aynı.
- C3'te bootstrap alt ucu > +3 pp.

Bu dosya K5 karar taslağının (Mod 3) girdisi. **H06 ve O01 K5 kolu olmadığı için bu betikteki bir sapma K5 test kollarını
etkilemez.** Etkileyebilecek tek kalem E (H04 regresyonu); orada da skor zaten 5/5 eşit.

## 8. Durma sayacı ve bütçe

- **Durma kuralı** (`konu.md` satır 63): ardışık 2 tur validation Δ < 1 puan → K5.
  - Tur 3'ün en iyi geçerli Δ'sı: **H06 − H04 (şampiyon) = −0.39 pp < 1** → sayaç **1/2** (tur 2: 0/2).
  - O01 sayaca girmez (oracle; O01 kuralı 1).
  - Sayaç tek başına K5'i tetiklemiyor, ama SIRALAMA §T3.7 K5-c geçişi zaten veriyor.
- **Kullanılan:** 3/6 tur. Duvar saati ≈ 3.4 saat (günlük 2.7 + tur 3 kuyrukları 17:16–17:50 ve hazırlık). Maliyet 0 (Free mode).
- **Tur 3 canlı çağrı (tam):** H06 1379, O01 267, H04-t3o 1. Toplam ≈ 1650; ön-uçuş ve duman hariç. Plan 2150–3000.
- **Kalan:** 3 tur, ≈ 8.5 saat. K5 testi tahmini ≈ 4200 canlı çağrı, duvar saati ≈ 1.5–2 saat (`k5-plani.md` §6). Bütçe yeterli.

## 9. K5 geçiş önerisi (SIRALAMA §T3.7, kurallar sırayla)

| kural | koşul | durum |
|---|---|---|
| **K5-a** (çözülmemiş İNCELE) | H06, O01 ya da regresyon kollarında açık İNCELE | **Yok.** Tek İHLAL (H06 s1) kök nedenle kapandı. §7 betiği hash düzeyinde teyit edecek; bir sapma çıkarsa yalnız o zaman K5-a (1 onarım koşumu). Sapma H06/O01'de çıkarsa K5 kollarını etkilemez |
| K5-b (H06 TUT) | — | Tutmadı |
| **K5-c (H06 ÖLDÜR)** | tüm dallar | **TUTUYOR → doğrudan K5. Şampiyon H04** |
| K5-c istisnası (H01 "Simple" ablasyonu, tur 4) | şef isteğine bağlı, val seçimi değil | **Önermiyorum.** Kanıt paketini güçlendirir ama zorunlu değil. Val'e dokunmadan kalmak test önceliğini korur. Makalede "gelecek çalışma" |

**Öneri: K5'e GEÇ.**
- Test kolları: `baseline`, `H03_repl_k5`, `H04_repl_k5_deger`, `baseline_resample6`, `baseline_resample6_T08`; her biri 5 seed.
- H01, H02, resample@2, T08@2 ve T08@1 bu koşumların önekleridir.
- O01, H05 ve H06 K5'e girmez.
- **Ön koşul:** HumanEval taşıma düzeltmeleri ve val regresyon kanıtı, test kilidi açılmadan önce yapılmalı (D8).
- Ayrıntılı plan, komut şablonları, ön-kayıt beklentileri ve istatistik planı: **`sonuclar/k5-plani.md`**. İstatistik betiği
  test görülmeden yazıldı: `scripts/analiz/k5_istatistik.py`.

---

## 10. Orkestratöre: kart "Sonuç" bölümleri ve günlük için önerilen satırlar

**Kart Sonuç bölümleri** (kart üstü değiştirilmez):

- **H06**
  - Koşumlar: `20261018-171822 / 172057 / 172242 / 172518 / 172914` (`_H06_repl_k5_deger_elestiri_s0..s4`).
  - Ölçülen:
    - 0.8350 ± 0.0090 (n=5). Δ vs H04 −0.39 pp (p = 0.52, %95 GA [−1.92, +1.14]); veri kusuru hariç −0.41 pp.
    - Huni: tetik 1162, DEFECT 445 (0.383), revizyon 445 (değişmeyen 0.081), kabul 408, geri dönüş 37.
    - Düzelten 8, bozulan 13. Kesinlik 0.148, duyarlılık 0.555, doğru koda DEFECT 0.363.
    - Geri dönüşsüz 0.8195.
    - MV −0.062 pp/100 token. Δ vs T08@6 +4.75 pp, ama çağrı 2.884 vs 1.870 (eşit bütçe iddiası yok).
    - g = −0.08.
  - Karar: **ÖLDÜR** (Δ̄ < +0.5 pp; etiket etkisiz, "zararlı" değil).
  - Öğrenilen: §2.9.
- **O01** (ORACLE)
  - Koşumlar: `20261018-174009 / 174221 / 174320 / 174532 / 174747`.
  - Ölçülen:
    - 0.8903 ± 0.0089 ORACLE. O01 − H04 +5.14 pp (GA [+4.34, +5.93]); q_O 0.556.
    - r_O 0.595 (Arimbur 8B R4 0.36; bizim R4 karşılığı 0.563). r_V/r_O 0.681.
    - g −0.08. 143/438: 0/5. Sabit kod 0.045.
  - Raporlama dalı: **(O-a)**. Geçerlilik: **GEÇTİ**.
  - Öğrenilen: §3.5.

**Günlük tur tablosu, tur 3 satırları** (öneri):

| Tur | Tarih | Hipotez | Ebeveyn → Varyant | Koşum id'leri | Ana metrik | Δ vs ebeveyn | Karar | Öğrenilen |
|---|---|---|---|---|---|---|---|---|
| 3 | 2026-10-18 | H06 | H04 → H06_repl_k5_deger_elestiri (görünür-geçti sonrası 1 eleştiri + 1 revizyon, görünür kapılı geri dönüş) | runs/20261018-17*_H06_repl_k5_deger_elestiri_s0–s4 (tur3) | 0.8350 ± 0.0090 (n=5) | −0.39 pp (p = 0.52; GA [−1.9, +1.1]) | ÖLDÜR (etkisiz) | Eleştirmen kör noktanın %56'sını işaretliyor ama doğru kodun %36'sına DEFECT diyor (kesinlik 0.15). Kusur denince kod %92 değişiyor; gerçek kusurun %12'si onarılıyor. Görünür kapı zararın %61'ini geri alıyor. Maliyet +1.25 çağrı, +629 token. Jin & Chen yönü tekrarlandı, büyüklüğü yarıda kaldı |
| 3 | 2026-10-18 | O01 (ORACLE, kol) | H04 → O01_ORACLE_k5_deger (gizli test geri beslemesi) | runs/20261018-174*_O01_ORACLE_k5_deger_s0–s4 (tur3-oracle) | 0.8903 ± 0.0089 ORACLE | +5.14 pp (bilgi) | geçerlilik GEÇTİ; dal O-a | Kör noktanın %56'sı bilgi sınırı. Görünür-test protokolünün bilgi maliyeti 5.1 pp; r_V/r_O = 0.68; r_O 0.60 (Arimbur 8B 0.36) |

**Arıza tablosu, önerilen satır:**

| Tarih | Belirti | Hipotez | Teşhis yöntemi | Kök neden | Düzeltme | Etkilenen koşumlar |
|---|---|---|---|---|---|---|
| 2026-10-18 17:35–17:50 | H04-t3o s1 `api_cagri_sayisi = 1` (SIRALAMA §T3.6 değişmezi "= 0"); `tur3-oracle` kapısı bu kuralı içermiyordu | H06 s1 İHLAL ile aynı kök neden | metrics karşılaştırması (deney-tahlilci); problem: MBPP/445 (betik §7-E/C2 teyit eder) | değer probu `repr` adresi süreçten sürece değişiyor | kod değişmedi (şef kararıyla tutarlı); sınırlılık; K5 beklenti dosyasına "canlı çağrı" kuralı yazılırken bu tolerans açıkça belirtilmeli | yok (skor 5/5 birebir) |

**Bütçe sayacı güncellemesi:**
- Tur 3/6; duvar saati ≈ 3.4 saat; maliyet 0.
- **Durma sayacı 1/2** (tur 3 en iyi −0.39 pp, H06 vs H04; O01 hariç).
- Sonraki adım: **K5** (K5-c).

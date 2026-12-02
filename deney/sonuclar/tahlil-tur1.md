# Tur 1 Tahlili (K4c): H01, H02, H03

*deney-tahlilci, mod 2 · 2026-10-18 · split: validation (MBPP-sanitized 257), HumanEval'e dokunulmadı · API çağrısı yapılmadı.*

**Girdiler**
- `sonuclar/leaderboard*.md` (vs `baseline`, `baseline_resample`, `baseline_resample6`)
- kartlar `hipotezler/H01–H03.md`, `SIRALAMA.md`
- `beklenti-tur1-asama3.md`, `beklenti-tur1-k-asama3.md`, `beklenti-tur1-k-tekrar-asama3.md` (şef eki dahil)
- `hata-analizi.md`, `replikasyon.md`, `notlar/literatur-cipa.md`, `konu.md`, `gunluk/deney-gunlugu.md`
- 30 adet `runs/*/metrics.json`:
  - `baseline` 20261016-212910…213507
  - `baseline_resample` 20261017-005335…005625
  - `H01` 20261017-005700…010009
  - `H02` 20261017-010040…010335
  - `baseline_resample6` 20261017-010705…011513
  - `H03` 20261018-140549…141343
- Yetim koşum `20261017-011718_H03_repl_k5_s0` (rc=96) **dışarıda bırakıldı**.

**Hesap yöntemi.** Tüm Δ'lar seed başına eşleştirilmiş farklardır. Önce problem sayısı olarak hesaplanır, sonra /257 ile oran yapılır.
- p değeri: iki kuyruklu eşleştirilmiş t testi, df=4. Kapalı biçim: `p = 1 − 1.5x + 0.5x³`, burada `x = t/√(t²+4)`.
- %95 güven aralığı: t₀.₉₇₅;₄ = 2.776.
- 1 − p0 = 0.2708, yani 69.6 problem/seed. r = Δ/(1 − p0).

> **Altyapı notu: leaderboard p değerleri.** venv'de scipy yok. Bu yüzden `leaderboard.py` normal yaklaşımına düşüyor (satır 60–67).
> - Bu yaklaşım t → ∞ iken p ≈ **0.0080**'de doyuyor; z_max = (15/16)·√8 = 2.652.
> - Tablolardaki bütün p değerlerinin 0.008–0.011 bandında toplanmasının nedeni bu.
> - Yaklaşım bu turda **konservatif**: kesin p değerleri 10–40 kat küçük. Hiçbir kararın yönü değişmiyor.
> - K5 öncesinde scipy kurulmalı ya da yukarıdaki kesin formül kullanılmalı. Arıza tablosuna satır önerisi §9'da.

---

## 0. Özet

| kart | karar kıyası | Δ̄ (pp) | %95 GA (pp) | p kesin (lb) | beklenen (kart) | tavan | karar önerisi |
|---|---|---|---|---|---|---|---|
| **H01** REPL iz, k=1 | vs `baseline_resample` | **+3.04** | [+2.17, +3.90] | 0.0006 (0.011) | −1.0…+3.5 | +8 | **TUT** |
| **H02** değer satırları, k=1 | vs `H01_repl_k1` | **+1.48** | [+0.85, +2.11] | 0.0029 (—) | +0.5…+2.0 | +4 | **TUT** |
| **H03** k_max=5 | (1) vs `baseline_resample6` | **+5.29** | [+3.90, +6.68] | 0.0005 (0.010) | −2.0…+3.0 | +8 | **TUT** (dikkat notlu, §4.5) |
| | (2) vs `H01_repl_k1` (≥ +1.0 şartı) | **+3.35** | [+2.54, +4.16] | 0.0003 | +0.5…+2.5 | +5.4 | |

- **Kırmızı bayrak: 0.** "Görülmemiş kadar iyi" tavanı aşılmadı. Bit-bit aynı sonuç yok. n=5. Sızıntı sayaçları 0. Yapısal değişmezler tutuyor (§1).
- **Dikkat (sarı) maddeleri: 6.** Ayrıntı §5. En önemlisi şu: T=0.2'deki resample kontrolü doyuyor. Döngü ile resample arasındaki fark k büyüdükçe literatürün tersine **açılıyor**. Bu yüzden T=0.8 resample dayanıklılık kolu tur 2'de zorunlu (SIRALAMA §2).

## 1. Ortak doğrulamalar (S: sonuç sağlam mı?)

| kontrol | beklenen | ölçülen | durum |
|---|---|---|---|
| `val_ilk_pas_eslesme_orani` (6 kol × 5 seed) | ≥ 0.99 | 1.000 (30/30) | OK |
| `val_gizli_gecti_gorunur_kaldi_sayisi` | 0 | 0 (30/30) | OK |
| `val_geri_besleme_gizli_sizinti_sayisi` | 0 | 0 (30/30) | OK |
| H03 `val_pass1_k1` = H01 `val_pass1` (seed başına) | eşit | 203/199/203/200/200 = 203/199/203/200/200 problem | OK |
| resample6 `val_pass1_n2` = resample `val_pass1` | eşit | 195/194/193/192/192 = 195/194/193/192/192 | OK |
| `cagri_per_problem(H01)` = `cagri_per_problem(resample)` | eşit | 1.2101/1.2101/1.2218/1.2179/1.2140 (iki kol aynı) | OK |
| H02 `val_h02_deger_kapsami` | ≥ 0.80 | 1.000 (5/5); denenen 45–47/seed | OK |
| H03 çağrı/problem ≤ resample6 (eşit-bütçe tavanı 6) | ≤ | 1.725 vs 1.909 (H03 her seed'de **daha az** çağrı) | OK |
| Elle örnek: H03 s4 ve H02 s4 `geri_besleme.jsonl` | yalnız görünür assert + iz | MBPP/63, 77, 79 mesajlarında yalnız `test_list[0]` var. H02'de `returned: 6 / expected: 7` görünür assert'ten. H03'ün 5 seed'inde birden fazla assert içeren mesaj: **0** (grep) | OK |
| H03 s0 kaynağı | — | 437/437 çağrı önbellekten geliyor (yetim koşumun yazdığı yanıtlar; `api_cagri_sayisi`=0). k1 = H01 eşleşmesi tutuyor. Geçerli, ama makalede beyan edilmeli | Beyan |

**Seed başına ana metrik** (problem sayısı / 257):

| seed | baseline | resample (n≤2) | resample6 (n≤6) | H01 | H02 | H03 |
|---|---|---|---|---|---|---|
| s0 | 190 | 195 | 197 | 203 | 205 | 213 |
| s1 | 186 | 194 | 195 | 199 | 204 | 205 |
| s2 | 188 | 193 | 196 | 203 | 208 | 213 |
| s3 | 187 | 192 | 195 | 200 | 203 | 208 |
| s4 | 186 | 192 | 197 | 200 | 204 | 209 |
| **ort (oran)** | **0.7292** | **0.7518** | **0.7626** | **0.7821** | **0.7969** | **0.8156** |
| r = Δ/(1−p0) | — | 0.083 | 0.124 | 0.195 | 0.250 | 0.319 |

**İkincil metrikler** (5 seed ortalaması; sınıf onarımları 5 seed birleşik sayımdır):

| metrik | resample | H01 | H02 | resample6 | H03 |
|---|---|---|---|---|---|
| çağrı/problem | 1.215 | 1.215 | 1.215 | 1.909 | 1.725 |
| token/problem | 261 | 313 | 324 | 424 | **922** |
| görünür pass | 0.815 | 0.847 | 0.863 | 0.836 | 0.897 |
| görünür-pass ∧ gizli-fail (mutlak; baseline 0.056) | 0.063 | 0.065 | 0.066 | 0.073 | **0.082** |
| onarım oranı (ilk pasta görünür-fail → gizli pass) | 0.105 | 0.246 | 0.315 | 0.156 | 0.402 |
| onarım: assertion (n=232) | 24 (0.10) | 46 (0.20) | 65 (0.28) | 33 (0.14) | 84 (0.36) |
| onarım: NameError (n=19) | 0 | 10 (0.53) | 10 (0.53) | 0 | 10 (0.53) |
| onarım: TypeError (n=18) | 3 (0.17) | 9 (0.50) | 9 (0.50) | 7 (0.39) | 14 (0.78) |
| `val_onarim_uydurma_orani` | 0.225 | 0.136 | 0.126 | 0.333 | 0.230 |
| `val_onarim_sabit_kod_orani` | 0 | 0 | 0 | 0 | 0.006 (1 vaka, s2) |
| hep-görünür-fail 39'dan çözülen | 0.6 | 8.0 | 11.4 | 0.8 | **14.2** |
| veri kusuru 11'den çözülen | 0 | 0.6 | 1.2 | 0 | 1.6 |
| `val_tekrar_kod_orani` | — | 0.069 | 0.040 | — | 0.055 |
| kesik yanıt (5 seed toplam / çağrı) | 2 / 1561 | 3 / 1561 | 3 / 1561 | 4 / 2453 | **51 / 2217 (2.3 %)** |
| hata sınıfı, assertion / runtime (baseline 0.228 / 0.037) | 0.207 / 0.037 | 0.198 / 0.016 | 0.185 / 0.015 | 0.202 / 0.029 | 0.170 / 0.009 |

Süre ikincil metrik olarak kullanılmıyor. Duvar süresi hız sınırlayıcıya ve önbellek payına bağlı (hata-analizi §4). Bilgi olarak: H03'ün ort. süresi 107 s, resample6'nınki 122 s.

---

## 2. H01: REPL traceback geri beslemesi, k_max=1

**1. Ölçüm okuması**
- 0.7821 ± 0.0073 (n=5).
- vs resample: **+3.04 pp**. Seed farkları 8/5/10/8/8 problem, t=9.75, p=0.0006, %95 GA [+2.17, +3.90].
- vs baseline: +5.29 pp. Farklar 13/13/15/13/14, p≈5·10⁻⁶. r=0.195.
- Çağrı/problem resample ile seed başına özdeş (1.215). Token +%20 (313 vs 261).
- **Token-eşit kıyas:** resample eğrisinde 313 token, n=3 (305 token, 0.7595) ile n=4 (346 token, 0.7611) arasına düşüyor. Enterpolasyonla değer **0.7598**, buna göre H01 **+2.23 pp** önde. İddia "çağrı-eşit" ile sınırlı kalmıyor, token-eşitte de geçerli.

**2. Kırmızı bayrak taraması**
- Tavan: Δ vs baseline 5.29 < 10.8 pp, Δ vs resample 3.04 < 8 pp. val 0.782 < 0.944. **Yok.**
- Dikkat eşikleri (r > 0.25, val > 0.786): r=0.195, val 0.7821 < 0.786. **Tetiklenmedi.**
- Bit-bit aynı değil. Yapı gereği her seed'de H01 ≥ baseline sağlanıyor (+13…+15). İNCELE koşullarının hiçbiri yok.
- Mekanizma tutarlı:
  - Kazancın kaynağı resample'ın ulaşamadığı paydır: 39 problemin 8.0'ı çözülüyor, resample 0.6 çözüyor. Avantajın 7.4/7.8 problemi bu paydan geliyor.
  - Sınıf sıralaması NameError 0.53 > TypeError 0.50 > Assertion 0.20. Bu, literatürdeki M5 sıralama hipoteziyle uyumlu.
  - Resample NameError'u **hiç** onaramıyor (0/19). Bunlar sistematik isim hataları, örn. 233/115 yazım hatalı entry point (hata-analizi §3).

**3. Karar: TUT.**
- Öldürme kuralının TUT kolu sağlanıyor (Δ̄ > 0, p < 0.05). Bayrak yok.
- Δ kart beklentisinin üst yarısında (merkez +1.5, ölçülen +3.0).
- *Öğrenilen:* Görünür test traceback'iyle tek düzeltme turu, aynı çağrı bütçesinde (ve token-eşitte de) T=0.2 görünür-filtreli yeniden örneklemeyi +3.0 pp geçiyor. Kazancın %95'i resample'ın yapısal olarak ulaşamadığı "hep görünür-fail" payından geliyor.

---

## 3. H02: Değer satırları (returned / expected), k_max=1

**1. Ölçüm okuması**
- 0.7969 ± 0.0075 (n=5).
- **vs ebeveyn H01 (karar): +1.48 pp.** Seed farkları 2/5/5/3/4 problem, ort 3.8, sd 1.30, t=6.52, p=0.0029, %95 GA [+0.85, +2.11].
- r = 0.055, kart beklentisinin (0.018–0.074) merkezine yakın.
- vs resample ("örneklemeyi geçer" iddiası): +4.51 pp. Farklar 10/10/15/11/12, p=0.0002.
- vs baseline: +6.77 pp, r=0.250.
- Token +%3.5 (324 vs 313). Çağrı aynı.

**2. Kırmızı bayrak taraması**
- Tavan: vs H01 +1.48 < +4.0 pp, vs baseline r 0.250 < 0.40, vs resample +4.51 < 8. **Yok.**
- **Plasebo kontrolü geçti.** NameError onarımı (10/19), TypeError onarımı (9/18) ve "diğer" sınıfı H01 ile **seed başına birebir aynı**. Bu sınıflarda mesaj aynı, istek aynı, yanıt da önbellekten aynı geliyor; yapı gereği beklenen sonuç bu. Fark **yalnız** assertion payında oluşuyor: 65 − 46 = 19 problem, bu da toplam Δ'nın (19 problem) tamamı. Mekanizma tam olarak kartın öngördüğü yerde.
- Teste uydurma: `uydurma` 0.126 vs H01 0.136. "2× H01" eşiği tetiklenmedi. Sabit kod 0.
- `tekrar_kod` 0.069'dan 0.040'a düştü: değer bilgisi modeli kodu gerçekten değiştirmeye itiyor.
- Kapsam 1.00, sızıntı 0.
- *Dikkat (engellemez):*
  - val 0.7969 > pass@5 oracle 0.786 (M3b dikkat kuralı). Açıklama §4.5'tekiyle aynı: kazanç resample'a kapalı paydan geliyor (39'dan 11.4).
  - r=0.2500, kartın "r > 0.25" dikkat eşiğine eşit ama eşiği aşmıyor (val 0.79689 < 0.797).

**3. Karar: TUT.**
- Δ̄ > 0, p < 0.05. Kartın güç beyanı ("+1 pp n=5'te sınırda") karşılandı: seed varyansı farkta çok küçük (sd 1.3 problem).
- *Öğrenilen:* Boş AssertionError yerine üretilen ve beklenen değeri (repr + tip) vermek, k=1'de assertion onarımını 0.20'den 0.28'e çıkarıyor (+1.5 pp). Etkinin tamamı assertion sınıfında. Değer bilgisi teste uydurmayı artırmıyor.

---

## 4. H03: k_max 1 → 5 (aynı iz geri beslemesi)

**1. Ölçüm okuması**
- 0.8156 ± 0.0134 (n=5).
- **(1) vs resample6: +5.29 pp.** Farklar 16/10/17/13/12, t=10.56, p=0.0005, GA [+3.90, +6.68].
- **(2) vs H01: +3.35 pp.** Farklar 10/6/10/8/9, t=11.49, p=0.0003, GA [+2.54, +4.16]. Ek r = 0.124.
- vs baseline: +8.64 pp, r=0.319.
- Çağrı/problem 1.725, resample6'nın 1.909'undan az. Token/problem 922, resample6'nın **2.17×**'i.

**4.1 k eğrisi ve eşit-bütçe eşlemesi** (döngü@k ↔ resample@(k+1); 5 seed ort)

| k | H03 val | tur artışı (pp) | çağrı | token | ↔ n | resample val | çağrı | token | fark (pp) |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.7292 | — | 1.000 | 210 | 1 | 0.7292 | 1.000 | 210 | 0 |
| 1 | 0.7821 | +5.29 | 1.215 | 313 | 2 | 0.7518 | 1.215 | 261 | +3.04 |
| 2 | 0.7984 | +1.63 | 1.368 | 428 | 3 | 0.7595 | 1.400 | 305 | +3.89 |
| 3 | 0.8078 | +0.93 | 1.497 | 569 | 4 | 0.7611 | 1.574 | 346 | +4.67 |
| 4 | 0.8125 | +0.47 | 1.617 | 735 | 5 | 0.7626 | 1.743 | 386 | +4.98 |
| 5 | 0.8156 | +0.31 | 1.725 | 922 | 6 | 0.7626 | 1.909 | 424 | +5.29 |

- **Eğri biçimi kartla uyumlu.**
  - Tur artışı (ortalamada) monoton azalıyor: +5.29 / +1.63 / +0.93 / +0.47 / +0.31.
  - k=1, toplam kazancın **%61.3**'ünü veriyor (≥ %60 şartı; sınırda).
  - k≥3'te tur başına r 0.034 / 0.017 / 0.011, dikkat eşiği 0.05'in altında.
  - Seed düzeyinde iki küçük monotonluk kırılması var: s2'de k3→k4 artışı (3 problem) k2→k3 artışından (2) büyük; s3'te 0→1. ±1 problemlik gürültü, ortalamada yok.
- **k\*:** Tur artışı k=5'te 0.8 problem/seed ile 1 problem/seed eşiğinin altına iniyor. Önerilen k\* = **4** (H03 ablasyon b maddesine girdi).
- **Marjinal getiri, çağrı başına:**
  - Döngü k1→k2: +1.63 pp için +0.153 çağrı/problem, yani ≈10.7 pp/çağrı. Resample n2→n3: +0.78 pp için +0.185 çağrı/problem, yani ≈4.2 pp/çağrı.
  - k4→k5: +0.31 pp için +0.108 çağrı ve +187 token/problem. 5. tur pratikte değmiyor.
- **Token-eşit kıyas:**
  - H03@k=2 (428 token) ≈ resample@6 (424 token): 0.7984 − 0.7626 = **+3.58 pp**. Seed farkları 11/7/11/10/7.
  - Resample eğrisi n5→n6 aralığında sıfır artışla doyduğu için daha yüksek token bütçesinde de yetişemez. Bu bir **çıkarımdır, ölçüm değildir**.
- **Fark-içinde-fark** (kart ikincili): [H03 − H01] − [resample6 − resample] = 8/5/7/5/4 problem, **+2.26 pp**, p=0.0014, GA [+1.46, +3.05]. Ek düzeltme turu ek örneklemeden her seed'de daha değerli.

**4.2 Kırmızı bayrak taraması**
- Tavanlar: vs H01 +3.35 < +5.4 pp (ek r 0.124 < 0.20); vs baseline r 0.319 < 0.55; vs resample6 +5.29 < +8; val 0.816 < 0.944. **Aşım yok.**
- İNCELE koşulları: k1 = H01 ✓, n2 = resample ✓, sızıntı 0 ✓. **Yok.**
- **Ödünleşim (M7, I-grubu, makale gizlemez):**
  - Token ×2.17 vs resample6, ×2.95 vs H01. Sohbet birikiyor; maks girdi 3.9–5.3k token.
  - Teste uydurma artıyor: `uydurma` 0.136'dan (k1) 0.230'a (k5) çıkıyor. Görünür-pass ∧ gizli-fail 0.065'ten 0.082'ye çıkıyor. Görünür kazancın gizliye aktarımı %77; H01'de %86.
  - Kesik yanıt %2.3, H01'de %0.2. Bunlar başarısız sayıldığı için skoru aşağı çeker; sonucu şişirmez.
  - 1 sabit kod vakası var (s2).

**4.3 Mekanizma.** H03'ün resample6'ya üstünlüğü 13.6 problem/seed. Bunun **13.4**'ü 39 problemlik hep-görünür-fail payından geliyor: H03 14.2/39 çözüyor, resample6 0.8/39. Resample bu paya yapısal olarak ulaşamıyor (hata-analizi Z2). Veri kusuru payından gelen kazanç 1.6 problem (toplam +22.2 problemin %7'si). Bu pay "veri seti konvansiyonuna uyum" diye ayrı etiketlenmeli.

**4.4 Karar: TUT** (iki koşul da sağlanıyor: (1) Δ̄ > 0 ve p < 0.05; (2) Δ̄ ≥ +1.0 pp). Dikkat notları §4.5'te. Makale iddiası T=0.8 kolu gelene dek "aynı-T (0.2) eşit-bütçe protokolünde" ifadesiyle sınırlanmalı.
- *Öğrenilen:* Düzeltme turu üst sınırını 1'den 5'e çıkarmak +3.35 pp ekliyor. Tur başına getiri azalıyor (+1.6/+0.9/+0.5/+0.3) ve k=4 sonrası pratikte biter. Bedeli 2.2× token ve teste uydurmanın 0.14'ten 0.23'e çıkması.

**4.5 Dikkat: beklentinin üstünde, tavanın altında**
1. **Literatür aralığının üstünde.** H03 − resample6 = +5.29 pp. Bu, kart beklentisinin (−2…+3) ve çıpa M3b'nin "−3…+3" aralığının üstünde. Ek r 0.124 ise çıpa M3'ün k=2→5 üst sınırı 0.10'u ve Arimbur'un 8B **oracle** R1→R4 ek r'si 0.106'yı aşıyor. Yine de "görülmemiş" eşiğinin (0.20) altında kalıyor.
2. **Pass@5 oracle aşıldı.** H03 (ve H02) val > pass@5 oracle 0.786; M3b dikkat kuralı tetiklendi. Yapılan denetimler:
   - (a) sızıntı ve "gizli geçti, görünür kaldı" sayaçları 30/30 sıfır;
   - (b) mesaj örnekleri ve grep yalnız görünür assert gösteriyor;
   - (c) üstünlüğün tamamı resample'a kapalı paydan geliyor.

   Pass@k oracle, *örneklemenin* tavanıdır, onarımın değildir. Aşılması bu yüzden sızıntı kanıtı sayılmaz. Mekanizma ölçülmüş ve açıklanmış durumda, İNCELE gerekmiyor.
3. **Beklentinin tersi: fark k ile açılıyor.** Kart ve literatür (Olausson 2024; Arimbur M3b) farkın k ile **daralmasını** bekliyordu. Ölçülen fark k ile açılıyor: +3.04 → +3.89 → +4.67 → +4.98 → +5.29.
   - Açıklama ölçülmüş: T=0.2'de resample doyuyor. n4→n6 arasında toplam +0.16 pp, n5→n6 arasında 0. Hata-analizi Z3'e göre problemlerin %43'ünde 5 seed birebir aynı kodu üretiyor.
   - resample6 n5 = 0.7626, K3'ten çevrimdışı hesaplanan filtre@5 değeri 0.7702'nin 0.76 pp (≈2 problem) altında. Kuyruk aralığı [0.755, 0.792] içinde. Çevrimdışı kestirimin kendi problem-düzeyi örnekleme belirsizliği (≈0.9 pp) içinde olduğundan arıza sayılmaz.
   - Literatürdeki "resample ≥ onarım" bulgusu T=0.8 resample'a dayanıyor (Arimbur: resample r=0.39). Bu yüzden "döngü örneklemeyi geçer" iddiasının dayanıklılığı **T=0.8 kontrol kolu olmadan kurulamaz**. Hakemin saman adam itirazı açık kalıyor.

---

## 5. Bayrak sayımı

| tür | sayı | maddeler |
|---|---|---|
| Kırmızı bayrak (TUT'u engeller) | **0** | — |
| Dikkat / ödünleşim (TUT'u engellemez, makaleye girer) | **6** | D1: H02 ve H03 val > pass@5 oracle (M3b; denetlendi, mekanizma açıklı) · D2: H03 Δ'ları literatür ve kart beklentisinin üstünde (vs resample6 +5.3 > +3; ek r 0.124 > 0.10) · D3: döngü–resample farkı k ile açılıyor (literatürün tersi; T=0.2 doygunluğu ile açıklandı, T=0.8 kolu zorunlu) · D4: H03 ödünleşimi (token ×2.17, uydurma 0.23, görünür-pass ∧ gizli-fail +1.7 pp, kesik yanıt %2.3) · D5: H03 s0 tamamen yetim koşumun önbelleğinden (geçerli, beyan) · D6: leaderboard p'si normal yaklaşımla 0.008'de doyuyor (scipy yok; kararları değiştirmiyor) |

## 6. Hata kütlesi şimdi nerede? (H03 sonrası; kalan başarısızlık 0.184, yani 47.4 problem/seed)

| pay | oran | problem/seed | yorum |
|---|---|---|---|
| görünür-fail (döngünün hâlâ gördüğü) | 0.103 | 26.4 | Çoğu 39 problemlik zor payın çözülemeyen 24.8 problemiyle örtüşüyor: konvansiyon, veri kusuru, algoritma. Tur artışı k=4'te tükeniyor. Kalan kaldıraç geri beslemenin **içeriği** (H02 tipi değer bilgisi), daha fazla tur değil |
| **görünür-pass ∧ gizli-fail (kör nokta)** | **0.082** | 21.0 | Kalan hatanın **%44**'ü. Baseline'da 0.056 idi; döngü bu payı büyüttü (teste uydurma). V-geri besleme buraya dokunamaz. Strateji 4 (eleştirmen) ancak burada iş görebilir |
| bunun içinde: V-yöntemiyle çözülemez 2 veri kusuru (143, 438) | 0.008 | 2 | Tavan kaybı |
| sınıf kırılımı | assertion 0.170 · runtime 0.009 · timeout 0.005 · syntax 0.001 | | Runtime hataları baseline'a göre %75 azaldı. Kalan kütle neredeyse tamamen mantık/assertion |

## 7. Tur 2 önerisi (tasarımcıya; tur başına ≤3 kart; kontrol kolu kart sayılmaz)

| öncelik | kart | ebeveyn → karar kıyası | neden (ölçülmüş pay) | beklenti / tavan (taslak) | maliyet (canlı çağrı ≈) | onay |
|---|---|---|---|---|---|---|
| **1 (zorunlu)** | **`baseline_resample6_T08`**: resample `--n-max 6 --sicaklik 0.8`, eğri n1..n6 (kontrol kolu, hipotez değil) | — → H01 vs T08@2, H03 vs T08@6 (H01/H03 T=0.2'de kalır) | SIRALAMA §2 bunu "H01 veya H03 resample'ı geçerse zorunlu" diye işaretlemişti; ikisi de geçti. D3: T=0.2 resample doygun | T08@6 r ≈ 0.15–0.30 (val ≈ 0.77–0.81; Arimbur T=0.8 oracle-seçimli r=0.39 üst sınır). İNCELE: T08@6 r > 0.45 veya T08 n1 > 0.745 (Chen 2021: pass@1 için T=0.2 en iyi). Sonuç ne olursa olsun makaleye girer: H03 > T08@6 → "çeşitli örneklemeyi de geçer"; değilse iddia "aynı-T protokolü" ile sınırlanır (sınırlılık, başarısız deneme değil) | ≈2500 (j=0 dahil önbellek yok) | **KULLANICI ONAYI GEREKİR** ("tüm kollar aynı T" kuralından sapma) |
| 2 | **H04 `repl_k5_deger`**: H02 içeriği × k_max=5 (birleşim) | H03 → vs H03; ayrıca vs resample6 | M2 şartı sağlandı (H02 ve H03 ikisi de TUT). Kalan görünür-fail kütlesi (10.3 %) içerik sorunu: k=4 sonrası tur getirisi tükendi, assertion onarımı H03'te 0.36 | vs H03: +0.5…+2.0 pp. H02'nin k=1'deki +1.48'inin bir kısmını H03'ün ek turları zaten alıyor. Öldür: Δ̄ < +0.5 veya p ≥ 0.05. Tavan +4 pp. Değişmez: k1 = H02 (seed başına). İzle: uydurma (0.23 → ?), token | ≈650 (k1 önbellekten = H02) | yok |
| 3 | **H05 `repl_k5_taze`**: "fresh start", her turda yalnız son kod + son hata | H03 → vs H03 (val ve token) | H03 ablasyonu (a). Sönüm bağlam birikiminden mi geliyor? H03'ün token ödünleşimi (×2.17) ve kesik yanıt %2.3 doğrudan bağlam uzunluğuyla ilgili | val Δ −1…+1 pp; token/problem −%30…−45; kesik yanıt < %1. Karar kolu: |Δ̄| < 1 pp ve token düşüşü → "geçmiş gereksiz" verimlilik bulgusu; Δ̄ ≤ −1 ve p < 0.05 → "geçmiş gerekli" bulgusu; Δ̄ ≥ +1 → yeni ebeveyn | ≈650 (tur 1 isteği H01 ile aynı, önbellekten) | yok |
| 4 | **H06 eleştirmen + hata iletisi** (konu stratejisi 4): görünürü geçen nihai kodu aynı model spesifikasyona karşı eleştirir; "kusur" derse 1 revizyon yapılır, revizyon görünürü geçmezse eski kod korunur | H03 → vs H03; eşit-bütçe kolu çağrı farkı kadar büyütülür | Kör nokta kalan hatanın %44'ü (0.082) ve döngüyle büyüdü. V-geri besleme buraya ulaşamaz | Çıpa M4: 0…+2 pp; dikkat > +3, tavan > +5. Risk: doğru kodu bozmak (görünür kapı sınırlar). Yürütmesiz saf eleştirmen ≈0 beklenir | ≈1500 (görünür-pass problemlerin ≈%90'ına 1 eleştiri çağrısı) | yok; pahalı. Bütçe sıkışırsa tur 3'e |
| (tur 3) | Oracle üst sınır kolu, k=5, gizli test geri beslemesi | H03 → V–O farkı | Görünür testin bilgi sınırını ölçer; ana iddiaya girmez | r 0.25–0.83 (çıpa §4.M) | ≈700 | **KULLANICI ONAYI GEREKİR** |

Koşumsuz analizler (tasarımcı ya da tahlilci):
- (i) H01 ablasyonu (c) ve H02 ablasyonu (c): sınıf ve nitel kırılım. Mevcut metriklerden çıkar, §1 tablosunda kısmen verildi.
- (ii) K5 için problem-düzeyi eşleştirilmiş bootstrap ya da McNemar. Seed-düzeyi GA problem örneklemesini içermez, bu yüzden dar kalır.

## 8. Bütçe görüşü
- **Kullanılan:** 1/6 tur.
  - Canlı çağrı ≈1960: resample 242, H01 242, H02 207, resample6 784, H03 480. Yetim koşum ve duman/ön-uçuş çağrıları buna dahil değil.
  - Plan ≈2350'ydi. Free mode'da maliyet 0 (liste fiyatıyla < 0.2 USD).
  - Duvar saati ≈1 saat, ~12 saatlik bütçenin ≈%8'i. Darboğaz hız sınırı ve bellek (Ollama `llama-server` arızası). H03 gibi uzun kuyruklardan önce yerel Ollama'nın kapalı olduğu doğrulanmalı.
- **Durma kuralı** (ardışık 2 tur Δ < 1 pp): Tur 1 en iyi Δ = +8.64 pp (H03 vs baseline), sayaç **0/2**.
  - Tur 2'nin en olası kazancı (H04, +0.5…+2.0) eşiğe yakın, yani sayaç 1/2'ye çıkabilir.
  - H05 ve T=0.8 kolu skor artırmaya değil dayanıklılık ve verimliliğe yönelik. Durma sayacını beslemeleri doğaldır. Sayaç doğrudan K5'e götürse bile makalenin kanıt paketini tamamlarlar.
- **Önerilen harcama:** Tur 2 = T=0.8 kontrolü + H04 + H05 (+ bütçe izin verirse H06), ≈4–5k çağrı. Tur 3 = H06 ya da oracle. Durma tetiklenmezse en geç tur 4 sonunda K5'e geçilmesi öneriliyor. Kalan turlar ablasyonla (simple geri besleme, önceki kodsuz yeniden üretim) kanıt paketine harcanmalı, yeni aile aramasına değil.
- **K5 adayı (şimdilik):** H03, ya da TUT alırsa H04. Kıyas kolları baseline, baseline_resample6 ve (onaylanırsa) T08. HumanEval kilitli kalır.

## 9. Orkestratöre: kart "Sonuç" bölümleri ve günlük için önerilen satırlar

**Kart Sonuç bölümleri** (kart üstü değiştirilmez):
- **H01**
  - Koşumlar: 20261017-005700 / 005753 / 005819 / 005912 / 010009.
  - Ölçülen: 0.7821 ± 0.0073 (n=5). Δ vs resample +3.04 pp (p=0.0006 kesin, lb 0.011). Δ vs baseline +5.29 pp (r=0.195).
  - Karar: **TUT**.
- **H02**
  - Koşumlar: 20261017-010040 / 010129 / 010154 / 010244 / 010335.
  - Ölçülen: 0.7969 ± 0.0075. Δ vs H01 +1.48 pp (p=0.0029). Δ vs resample +4.51 pp (p=0.0002).
  - Karar: **TUT**.
- **H03**
  - Koşumlar: 20261018-140549 / 140758 / 140852 / 141115 / 141343. Yetim 20261017-011718 geçersiz.
  - Ölçülen: 0.8156 ± 0.0134. Δ vs resample6 +5.29 pp (p=0.0005). Δ vs H01 +3.35 pp (p=0.0003).
  - Eğri: k1–k5 = 0.782 / 0.798 / 0.808 / 0.812 / 0.816; n1–n6 = 0.729 / 0.752 / 0.760 / 0.761 / 0.763 / 0.763.
  - Karar: **TUT** (dikkat: T=0.2 resample doygunluğu; ödünleşim: token ×2.17, uydurma 0.23).

**Günlük tur tablosu, tur 1 satırları** (öneri):

| Tur | Tarih | Hipotez | Ebeveyn → Varyant | Koşum id'leri | Ana metrik | Δ vs ebeveyn | Karar | Öğrenilen |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-10-17 | H01 | baseline → H01_repl_k1 (kıyas: baseline_resample) | 20261017-005700…010009 | 0.7821 ± 0.0073 (n=5) | +5.29 (vs resample +3.04, p<0.001) | TUT | Tek traceback turu eşit çağrıda (ve token-eşitte) resample'ı geçer; kazanç resample'a kapalı 39 problemlik paydan |
| 1 | 2026-10-17 | H02 | H01 → H02_repl_k1_deger | 20261017-010040…010335 | 0.7969 ± 0.0075 (n=5) | +1.48 (p=0.003) | TUT | Değer satırları assertion onarımını 0.20'den 0.28'e çıkarır; etki yalnız assertion'da (plasebo sınıfları özdeş), uydurma artmıyor |
| 1 | 2026-10-18 | H03 | H01 → H03_repl_k5 (kıyas: baseline_resample6) | 20261018-140549…141343 | 0.8156 ± 0.0134 (n=5) | +3.35 (vs resample6 +5.29, p<0.001) | TUT (dikkat) | Tur getirisi azalıyor, k\*≈4; fark k ile açılıyor çünkü T=0.2 resample doyuyor → T=0.8 kontrolü zorunlu; bedel ×2.2 token |

**Arıza tablosu satır önerisi:**

| Tarih | Belirti | Hipotez | Teşhis yöntemi | Kök neden | Düzeltme | Etkilenen koşumlar |
|---|---|---|---|---|---|---|
| 2026-10-18 | Tüm leaderboard p'leri 0.008–0.011'de topaklanıyor | p hesabı doyuyor | `leaderboard.py` satır 60–84 okundu; venv'de scipy yok (Glob) | Normal yaklaşımı t → ∞ iken p → 0.0080 | K5 öncesi venv'e scipy kur ya da df'ye özgü kesin t-CDF kullan; tur 1 kesin p'leri bu tahlilde (§0) | yok (yaklaşım konservatif, kararlar değişmez) |

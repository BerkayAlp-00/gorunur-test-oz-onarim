# K5 Karar Taslağı (Mod 3): HumanEval test, bir kez

*deney-tahlilci · 2026-10-18 · split: **test** (HumanEval 164 × 5 seed). Kararı ben vermiyorum. Çıkışı kullanıcı seçer (yetki devriyle şef).*

**Girdiler**
- Plan ve ön-kayıt: `sonuclar/k5-plani.md` §5 istatistik, §7 görünür testsiz 35 problem, §8 beklentiler, §9 çıkış eşlemesi, §10 D5, §11 sınırlılıklar.
- Ön-kayıtlı betik çıktısı: `sonuclar/k5-istatistik.json`. Betik `scripts/analiz/k5_istatistik.py` bir kez koşuldu.
- Val tahlilleri: `tahlil-tur1/2/3.md`, `tur2-ek-analiz.json`, `tur3-ek-analiz.json`.
- Diğer: `replikasyon.md`, `hata-analizi.md`, `tesis-k5-b-asama2.md`, `beklenti-k5-b-v2-asama3.md`, `leaderboard*.md`, `gunluk/deney-gunlugu.md`, `orkestrasyon_durumu.md`, `notlar/literatur-cipa.md` §M2.3(b), §4.M, `data/data_manifest.md`, `hipotezler/*.md`.
- Test koşumları (25 tam koşum, rc=0):
  - `runs/20261018-1843–1848_K5-baseline_s0–s4`
  - `runs/20261018-1855–1857_K5-H03_repl_k5_s0–s4`
  - `runs/20261018-1857–1900_K5-H04_repl_k5_deger_s0–s4`
  - `runs/20261018-1900–1903_K5-baseline_resample6_s0–s4`
  - `runs/20261018-1904–1911_K5-baseline_resample6_T08_s0–s4`
  - Her biri için `metrics.json`, `test_kilitli.json`, `problemler.jsonl`, `geri_besleme.jsonl`.

**Kilit kuralına uyum (k5-plani §4.3–4.4)**
- `k5-istatistik.json`'daki sayılar aşağıya **olduğu gibi** girdi.
- Kol, seed ya da eşik eklemedim. Yeniden koşum önermiyorum.
- "**[keşifsel]**" etiketli her sayı ön-kayıt dışıdır. Bunlar kaynak dosyalardan elle okunup hesaplandı ve karar kuralına girmez.
- Bash bu oturumda yok. `replikasyon_kapisi.py` koşulamadı; sınıflandırmayı elle yaptım (§6).

---

## 0. Özet

| | |
|---|---|
| **Ön-kayıtlı çıkış eşlemesi (§9)** | **B ANLAŞILDI-GEÇEMEDİ tetikleniyor.** P1 sağlam; P2 sağlam değil (Holm p < 0.05, ama bootstrap GA'nın alt ucu −0.37 < 0, yani §5'e göre "kırılgan"). A'nın tek eksik koşulu P2'nin sağlamlığı. C'nin hiçbir koşulu tetiklenmiyor |
| p0_test (tek-pas) | **0.8244 ± 0.0067** (n=5). Val 0.7292 |
| P1 H04 − baseline | **+4.76 pp**, r = 0.271. Holm p = 0.0018. Bootstrap [+2.32, +7.56] → **SAĞLAM** |
| P2 H04 − T08@6 | **+2.32 pp**, 5/5 seed pozitif. Holm p = 0.020. Bootstrap [−0.37, +5.24] → **KIRILGAN** |
| P3 H03 − T08@6 | **+1.34 pp**. Holm p = 0.039. Bootstrap [−1.34, +4.39] → **KIRILGAN** |
| P4 H01 − T08@2 | +0.73 pp. Holm p = 0.37 → ayırt edilemedi (§5 güç beyanıyla uyumlu) |
| Replikasyon (vekil çıpa) | **YEŞİL**: 0.8244 ∈ [0.756, 0.829] (§6) |
| Val→test, aşırı-ayar | r_test/r_val = 0.271/0.405 = **0.669**, ön-kayıtlı [0.25, 0.85] bandında. S2 > 0. İşaret dönmesi yok. **Aşırı-ayar işareti yok** (§4) |
| Kırmızı bayrak | **Açık: 0.** Bir İNCELE açıldı ve kapandı: baseline'da gizli-geçti ∧ görünür-kaldı 23–26 görünüyordu, bu bir sayaç artefaktı; gerçek değer 0 (§1.2). Dikkat maddesi 9 (§7) |
| Önerilen çıkış | **B** (en güçlü ve ön-kayıtlı eşlemenin verdiği çıkış). Tez cümlesi §8.2'de |

---

## 1. Geçerlilik (S): sonuç sağlam mı?

### 1.1 Mekanik değişmezler

| kontrol | beklenen | ölçülen | durum |
|---|---|---|---|
| Tam koşum / rc / aşama-3 kapısı | 25 / 0 / GEÇTİ | 25/25 rc=0. `beklenti-k5-a-asama3`, `beklenti-k5-b-v2-asama3` GEÇTİ | OK |
| İlk pas = baseline (H03, H04, R6) | 0 uyuşmaz | 0/0/0 (5/5). `test_ilk_pas_eslesme_orani` 1.0 | OK |
| Önek kimliği (H01 = H03@k1, H02 = H04@k1) | yapısal | aynı koşum öneki | OK |
| Sızıntı sayacı (T-3 sonrası) | 0 | 0 (20/20 döngü ve resample koşumu) | OK |
| **Sızıntı grep tamamlayıcısı** [keşifsel] (tahlil-tur3 D5: sayacın duyarlılığı %100 değil) | 0 | H03 + H04 `geri_besleme.jsonl`, 308 mesaj: `candidate` / `def check` / `METADATA` eşleşmesi **0**. Mesajlar yalnız `<testN>` görünür assert'lerini taşıyor (ör. HE/77 `assert iscube(1) == True`) | OK |
| Bütçe aşımı / model uyuşmazlığı | 0 / 0 | 0 / 0 (20/20) | OK |
| Kesik yanıt | ≤ 0.05 | 0–0.016 | OK |
| Bozulan doğru (baseline gizli-pass → H03/H04 gizli-fail) | 0–2/seed | **0/0/0/0/0** (iki kol) | OK |
| Yok alt grubu: döngü − baseline | [−1, +1] problem/seed | **0** (5/5, iki kol) | OK. Döngü bu 35 problemde baseline koduyla bit-bit aynı; derleme hatası 0 |
| `mek_h02_deger_kapsami` (H04) | 0.50–0.95 | **1.0** (5/5) | Aralığın üstünde. Dikkat D6 |

### 1.2 İNCELE: `baseline_gizli_gecti_gorunur_kaldi` = 24/25/25/23/26 (ön-kayıt: > 8 → İNCELE). **Kapandı, sayaç artefaktı**

**Belirti.** JSON'da baseline için seed başına 23–26 problem "gizli testi geçti ama görünür testte kaldı" görünüyor. Aynı sayı H04 ve T08@6'da 0. Bu doğruysa HumanEval docstring testleri ile `check()` çelişiyor demektir (T-6). Döngünün gizli-doğru kodu "düzeltip" bozma riski doğar.

**Hipotezler ve ölçülebilir testler**

| # | hipotez | test | sonuç |
|---|---|---|---|
| a | Gerçek T-6 çelişkisi: docstring örneği `check()` ile uyuşmuyor | Rakibin kendi sayacı, `test_kilitli.json` → `test_gizli_gecti_gorunur_kaldi_sayisi` | **0** (s0–s4, 5/5) → **çürütüldü** |
| b | Betik artefaktı: rakip, görünür testi olmayan problemde `gorunur_gecti: null` yazıyor; `k5_istatistik.py` satır 92 `bool(r.get("gorunur_gecti"))` bunu False sayıyor | (1) `K5-baseline_s0` ve `s1` `problemler.jsonl`'da `"gorunur_gecti": null` sayısı. (2) JSON değerlerini yok alt grubunun gizli-pass sayısıyla karşılaştır | (1) **35/164** (= görünür testsiz problem sayısı); `false` 9 (= 129 − 120 görünür-pass). (2) Yok grubu baseline oranları 0.6857/0.7143/0.7143/0.6571/0.7429 × 35 = **24/25/25/23/26**, JSON değerleriyle birebir → **doğrulandı** |
| c | Döngü kollarında 0 çıkması sayaç farkı mı? | H04 `problemler.jsonl`'da `null` sayısı | 0. Döngü/resample çekirdeği görünür testsiz problemde derleme geçince `gorunur_gecti = True` yazıyor (`gorevler.py` satır 247, k5-plani §7). Bu kollarda sayaç doğru ölçüyor |

**Kök neden.** Analiz betiğinde `None → False` dönüşümü var. Sayaç görünür testi **olmayan** ve gizli testi geçen problemleri sayıyor. Ölçüm ya da protokol kusuru değil.

**Düzeltilmiş değer:** gizli-geçti ∧ görünür-kaldı = **0/seed** (baseline, H04, T08; 5/5). Ön-kayıt aralığı 0–3 içinde.

**Kullanıcının sorusu: "Döngünün görünür teste uyması gizliyi bozdu mu?" Hayır.**
- Hiçbir seed'de gizli testi geçen bir baseline kodu görünür testte kalmıyor. Döngü yalnız görünür-fail problemlere girdiği için gizli-doğru bir koda hiç dokunmadı. Bu yüzden `bozulan_dogru = 0` hem yapısal olarak beklenen hem ölçülen değer (H03 ve H04, 5/5).
- "Uyma" yalnız şu biçimde var: görünürü onarılan ama gizlide hâlâ kalan kod. Bu kodlar zaten ilk pasta gizli-fail'di.
  - H04: görünür-onarılan **43**, gizli-onarılan **39**, yani uydurma **4/43**. Seed başına 0/1/2/1/0; `test_onarim_uydurma_orani` 0/0.10/0.25/0.125/0.
  - H03: 38 / 31, yani uydurma 7/38.
- Görünür testi olan 129 problemde kör nokta (görünür-pass ∧ gizli-fail): baseline 7.6/seed, H04 8.4/seed. Fark +0.8, uydurma sayısına birebir eşit.

**JSON değiştirilmedi** (ön-kayıt). Düzeltme yalnız bu dosyada ve aşağıdaki arıza satırında.

> **Günlük arıza tablosuna önerilen satır:** 2026-10-18 ~19:15 · `k5-istatistik.json` `baseline_gizli_gecti_gorunur_kaldi` 23–26 (§8 İNCELE > 8) · H-a: T-6 docstring/`check()` çelişkisi; H-b: `None → False` sayaç · rakip sayacı 0 (5/5); `null` 35/164; değerler yok-grubu gizli-pass sayılarına birebir eşit · rakip `problemler.jsonl` görünür testsiz problemde `gorunur_gecti: null` yazıyor, `k5_istatistik.py:92` bunu False sayıyor · JSON değiştirilmedi (ön-kayıt); `karar.md` §1.2'de düzeltilmiş değer 0. Gelecek sürüm: `None` → "görünür test yok" ayrı sınıf · etkilenen koşum yok (skor ve P/S kıyasları bu sayacı kullanmıyor).

---

## 2. Birincil sonuçlar (D2; Holm, α = 0.05, seed-t p'leri üzerinde)

Birimler: seed farkı = problem sayısı (/164). Bootstrap: B = 10 000, 164 problem, tohum 20261018. "Sağlam" = Holm p < 0.05 **ve** bootstrap alt ucu > 0; ikisi ayrışırsa "kırılgan".

| # | kıyas | Δ (pp) | seed farkları (problem) | sd | p (seed-t) | **p_holm** | %95 GA (seed-t) | **bootstrap %95** | etiket | val Δ | test/val | ön-kayıt beklentisi (§8) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | H04 − baseline | **+4.76** | 7/9/6/7/10 | 1.64 | 4.5·10⁻⁴ | **0.0018** | [+3.51, +6.00] | **[+2.32, +7.56]** | **SAĞLAM** | +10.97 | 0.434 | r 0.10–0.35 (merkez 0.22) → ölçülen **r = 0.271**, içinde |
| P2 | H04 − T08@6 | **+2.32** | 5/5/1/4/4 | 1.64 | 0.0066 | **0.020** | [+1.07, +3.56] | **[−0.37, +5.24]** | **KIRILGAN** | +5.14 | 0.451 | −1.0…+5.0 (+2.0) → içinde |
| P3 | H03 − T08@6 | +1.34 | 2/3/3/3/0 | 1.30 | 0.020 | 0.039 | [+0.35, +2.33] | [−1.34, +4.39] | KIRILGAN | +2.80 | 0.479 | −2.0…+3.0 (+0.5) → içinde |
| P4 | H01 − T08@2 | +0.73 | 0/3/−1/5/−1 | 2.68 | 0.37 | 0.37 | [−1.30, +2.76] | [−1.71, +3.29] | ayırt edilemedi | +2.18 | 0.336 | −1.5…+2.5 (+0.5) → içinde |

**Alt grup Δ'leri** (ön-kayıt §7.2 raporlama zorunluluğu; mekanizma cümleleri 129'luk alt grupta verilir):

| kıyas | görünür testi var (129) | bootstrap | görünür testi yok (35) | not |
|---|---|---|---|---|
| P1 | +6.05 (p 4.5·10⁻⁴), r_var = **0.424** | [+2.95, +9.61] | 0.00 | Seyreltme 164/129 = 1.27, ön-kayıtla birebir |
| P2 | **+3.26** (p 0.008) | **[+0.47, +6.51]** | −1.14 (seed 0/+3/−3/−3/+1; p 0.75) | Yok grubunda döngü = baseline. Fark yalnız T08'in bağımsız T=0.8 örneğinin gürültüsü |
| P3 | +2.02 (p 0.15) | [−0.93, +5.27] | −1.14 | |
| P4 | +1.24 (p 0.41) | [−1.24, +3.88] | −1.14 | |

**Kollar: mutlak pass@1, r = Δ/(1 − p0_test), maliyet (M7)**

| kol | test pass@1 | r | çağrı/problem | token/problem | val pass@1 (r) |
|---|---|---|---|---|---|
| baseline | 0.8244 ± 0.0067 | — | 1.000 | 349 | 0.7292 |
| H01 (iz, k1) | 0.8390 | 0.083 | 1.066 | 388 | 0.7821 (0.195) |
| H02 (değer, k1) | 0.8415 | 0.097 | 1.066 | 390 | 0.7969 (0.250) |
| H03 (iz, k5) | 0.8622 | 0.215 | 1.194 | 539 | 0.8156 (0.319) |
| **H04 (değer, k5)** | **0.8720** | **0.271** | **1.182** | **535** | 0.8389 (0.405) |
| R6@6 (T=0.2) | 0.8488 | 0.139 | 1.237 | 434 | 0.7626 (0.124) |
| T08@6 (T=0.8) | 0.8488 | 0.139 | 1.255 | 445 | 0.7875 (0.216) |
| T08@2 | 0.8317 | 0.042 | 1.078 | 377 | 0.7603 (0.115) |
| T08@1 | 0.8122 | −0.069 | 1.000 | 347 | 0.7198 (−0.035) |

- **Bütçe denkliği** (P2 için konservatif):
  - H04, T08@6'dan **daha az** çağrı kullanıyor: 1.182 vs 1.255, yani −%6.
  - Token farkı val'e göre çok daha küçük: test **×1.20** (535/445), val ×2.14 (890/415).
- [keşifsel] **Token-eşit nokta.** T08@6'nın 445 token'ı H04@k2 (431) ile H04@k3 (467) arasında kalıyor.
  - H04@k2 − T08@6 = +0.73 pp (seed +4/+2/−2/+1/+1).
  - H04@k3 − T08@6 = +1.46 pp (+4/+5/−2/+2/+3).
  - İkisinde de p hesaplanmadı. Ön-kayıt dışı.
- **Canlı çağrı** (tam koşumlar): baseline 810, H03 159, H04 142, R6 194, T08 907. Toplam ≈ 2210; plan ≈ 4150. Maliyet 0 (ücretsiz katman).

---

## 3. İkincil aile (ayrı Holm; ablasyon raporu, karar değil)

| # | kıyas | Δ (pp) | seed farkları | p_holm | bootstrap | etiket | val | test/val | beklenti (§8) |
|---|---|---|---|---|---|---|---|---|---|
| S1 | H02 − H01 (değer, k1) | +0.24 | 2/1/−1/0/0 | 0.78 | [−0.61, +1.10] | — | +1.48 | 0.165 | 0…+2.0 (+0.7) → içinde |
| S2 | **H04 − H03** (değer, k5; son val seçimi) | **+0.98** | 3/2/−2/1/4 | 0.78 | [0.00, +2.20] | — | +2.34 | 0.417 | **+0.5…+2.0 (+1.0) → merkezde** |
| S3 | H03 − H01 (tur, iz) | **+2.32** | 4/5/5/3/2 | 0.020 | [+0.85, +4.27] | **SAĞLAM** | +3.35 | 0.692 | +0.5…+3.0 (+1.5) → içinde |
| S4 | H04 − H02 (tur, değer) | **+3.05** | 5/6/4/4/6 | 0.0033 | [+1.22, +5.37] | **SAĞLAM** | +4.20 | 0.726 | — |
| S5 | 2×2 etkileşim | +0.73 | 1/1/−1/1/4 | 0.78 | [−0.12, +1.71] | — | +0.86 | 0.851 | — |
| S6 | H04 − R6@6 (T=0.2) | **+2.32** | 4/5/1/4/5 | 0.033 | **[+0.49, +4.76]** | **SAĞLAM** | +7.63 | 0.304 | +1…+7 (+3.5) → içinde |
| S7 | R6@6 − baseline | +2.44 | 3/4/5/3/5 | 0.0069 | [+0.98, +4.39] | SAĞLAM | +3.34 | 0.730 | — |
| S8 | T08@6 − baseline | +2.44 | 2/4/5/3/6 | 0.029 | [0.00, +4.88] | kırılgan | +5.83 | 0.418 | +1…+6 (+3.0) → içinde; r 0.139 < 0.45 |
| S9 | DiD (H03−H01) − (T08@6−T08@2) | +0.61 | 2/0/4/−2/1 | 0.78 | [−0.98, +2.56] | — | +0.62 | 0.984 | — |

**Okuma**
- **Tur sayısının etkisi (k1 → k5) iki geri besleme türünde de sağlam** (S3, S4). Bu iddia testte de ayakta.
- **Değer satırının katkısı testte ayırt edilemiyor** (S1, S2). S2'nin nokta kestirimi ön-kayıt merkezinde (+0.98 / +1.0).
  - [keşifsel] Fark tamamen assertion sınıfından geliyor. H04, 54 görünür-fail problem-seed'in 39'unu onarıyor, H03 31'ini. Fark 8 = S2 seed farklarının toplamı (3+2−2+1+4). Assertion onarımı H04'te 34/48 = 0.71, H03'te 26/48 = 0.54.
- S6 ve P2 aynı nokta kestirimini veriyor (+2.32), ama S6 sağlam, P2 kırılgan. Fark yok alt grubundan geliyor:
  - Bu 35 problemde R6 baseline'la aynı kod (j=0, filtre boş geçer).
  - T08 ise bağımsız bir T=0.8 örneği; problem düzeyindeki varyansı bu ekliyor (§8.2).
- **2×2 faktöriyel** ({iz, değer} × {k1, k5}):

  | | k1 | k5 |
  |---|---|---|
  | iz | 0.8390 | 0.8622 |
  | değer | 0.8415 | 0.8720 |

  Ana etkiler: tur +2.32 / +3.05; değer +0.24 / +0.98. Etkileşim +0.73 (ns). Val ile aynı yönde; büyüklükler §4'te.
- **k eğrisi** (test, tur başına artış, pp):

  | kol | k1 | k2 | k3 | k4 | k5 | R1 payı |
  |---|---|---|---|---|---|---|
  | H03 | +1.46 | +0.98 | +0.61 | +0.49 | +0.24 | **%39** |
  | H04 | +1.71 | +1.46 | +0.73 | +0.37 | +0.49 | **%36** |
  | val H04 | +6.77 | +1.71 | +0.78 | +1.09 | +0.62 | %62 |

  k ≥ 3'te tur başına r: H04 0.042 / 0.021 / 0.028; H03 0.035 / 0.028 / 0.014. Hepsi < 0.05, yani M3 İNCELE yok. Sapmalar için D2 ve D3.
- **n eğrisi** (test, [keşifsel] n3–n5 `test_kilitli.json`'dan):

  | n | 1 | 2 | 3 | 4 | 5 | 6 |
  |---|---|---|---|---|---|---|
  | T08 | 0.8122 | 0.8317 | 0.8439 | 0.8476 | 0.8488 | 0.8488 |
  | R6 | 0.8244 | 0.8354 | 0.8439 | 0.8476 | 0.8488 | 0.8488 |

  **İki kontrol kolu da n=5'te doydu** (n5 → n6: +0.00). Val'de T08 n=6'da doymamıştı (+0.47 pp). Testte ek resample bütçesinin farkı kapatmayacağına işaret ediyor. Bu bir çıkarım, ölçülmüş bir n>6 değil.

---

## 4. Val → test düşüşü ve aşırı-ayar değerlendirmesi

### 4.1 Ön-kayıtlı ölçütler (§5)

| ölçüt | ön-kayıt | ölçülen | sonuç |
|---|---|---|---|
| (a) r_test(H04) / r_val(H04) | 0.25–0.85; < 0.25 dikkat; < 0 İNCELE | 0.271 / 0.405 = **0.669** | Bandın içinde, aşırı-ayar işareti yok |
| (b) S2 ≤ 0 → "son val seçimi genellemedi" | — | S2 = +0.98 > 0 | Tetiklenmedi. S2 anlamlı değil (p_holm 0.78), bu yüzden "genelledi" de denemez. Doğru ifade: "yön korundu, büyüklük ayırt edilemedi" |
| (c) işaret dönmesi (test/val < 0) | — | 13 kıyasın hiçbirinde yok (oranlar 0.165–0.984) | yok |

### 4.2 Tavan etkisi: mutlak Δ yerine r

- Testte p0 yüksek, kalan pay küçük: 1 − p0 = 0.1756 (28.8 problem/seed), val'de 0.2708.
- Payda oranı 0.1756/0.2708 = **0.648**. Mutlak Δ'deki düşüşün bu kadarı yalnız tavan etkisinden gelir.
- r oranı = (test/val Δ oranı) / 0.648.

| kıyas | test/val (Δ) | **test/val (r)** | yorum |
|---|---|---|---|
| P1 H04 − baseline | 0.434 | **0.669** | Ana iddia r ölçeğinde %67 korunuyor |
| P2 H04 − T08@6 | 0.451 | 0.696 | |
| P3 H03 − T08@6 | 0.479 | 0.739 | |
| P4 H01 − T08@2 | 0.336 | 0.518 | k1 avantajı en çok küçülen birincil kıyas |
| S1 değer @k1 | 0.165 | **0.254** | En büyük göreli kayıp: val'deki değer etkisinin bir kısmı MBPP veri kusurlarına uyumdu (tahlil-tur2 D1) |
| S2 değer @k5 | 0.417 | 0.643 | |
| S3 tur (iz) | 0.692 | **1.067** | Tam korunuyor |
| S4 tur (değer) | 0.726 | **1.120** | Tam korunuyor |
| S6 H04 − R6@6 | 0.304 | 0.469 | T=0.2 resample testte görece güçlü (S7 r oranı 1.13) |
| S8 T08@6 − baseline | 0.418 | 0.645 | |
| S9 DiD | 0.984 | 1.518 | Val ile neredeyse aynı Δ (+0.61 / +0.62), ikisi de ns |

**Okuma.** Val'deki dört ardışık seçimden (H01 → H03 → H04 ve kontroller):
- **tur sayısı bileşeni tam genelleşti** (r oranı ≥ 1.0);
- **değer satırı bileşeni kısmen genelleşti** (k1'de 0.25, k5'te 0.64).

Bu, tahlil-tur2 D1'in ön-kayıtlı öngörüsüyle uyumlu ("S2'nin yarısı veri kusuru"). Aşırı-ayar varsa yalnız değer satırı bileşeninde ve D1 ile açıklanıyor.

### 4.3 [keşifsel] r'nin ayrıştırılması: r = q · π

- **π** = döngünün görebildiği hata payı: ilk pasta görünür-fail olan problemlerin kalan hataya oranı.
- **q** = bu havuzda gizli onarım oranı.

Döngü yalnız görünür-fail problemlere girer, bozulan doğru 0'dır. Bu yüzden Δ = q · havuz, r = q · π tam olarak sağlanır.

| | val (MBPP-san 257) | test (HumanEval 164) | oran |
|---|---|---|---|
| p0 | 0.7292 | 0.8244 | |
| 1 − p0 | 0.2708 (69.6 problem/seed) | 0.1756 (28.8/seed) | 0.648 |
| görünür-fail havuzu | 0.215 (55.2/seed; `hata-analizi.md` §Z2) | **0.0659** (54/820; 9/11/12/10/12) | 0.31 |
| π = havuz / (1 − p0) | 0.794 | **0.375** | **0.47** |
| q(H04) gizli onarım | 0.511 (`tahlil-tur2` §1) | **0.722** (39/54; 7/9, 9/11, 6/12, 7/10, 10/12) | **1.41** |
| q(H03) | 0.402 | 0.574 (31/54) | 1.43 |
| r(H04) = q · π | 0.406 ≈ 0.405 | 0.271 | 0.669 |

- Val → test r düşüşünün **tamamı π'nin küçülmesinden** geliyor. Görünür-fail havuzu yaklaşık üçte bire indi.
- Havuz içinde döngünün verimi **arttı** (q ×1.41).
- Aşırı-ayarlanmış bir yöntem tersini gösterirdi: havuz içi verim düşerdi. **Aşırı-ayar işareti yok.**
- Ön-kayıtlı alt grup okuması (§7.2) aynı sonucu veriyor: görünür testi olan 129 problemde r_var(H04) = **0.424**, val r = 0.405. H03 0.337, val 0.319.

**Testte hata kütlesi** (baseline, 28.8 problem/seed):

| pay | problem/seed | oran | V-döngü erişebilir mi |
|---|---|---|---|
| görünür-fail (havuz) | 10.8 | %37.5 | evet. H04 7.8'ini onarıyor (%72) |
| kör nokta (görünür-pass ∧ gizli-fail, 129 içinde) | 7.6 | %26.4 | hayır |
| görünür testi çıkarılamayan 35 problemdeki hatalar | 10.4 | %36.1 | hayır (yalnız derleme hatası; test kümesinde 0) |

Val'de bu dağılım %79 / %21 / – idi. **HumanEval'de döngünün sinyali olan pay val'in yarısından az.** B çıkışının ana mekanizması bu (§8.2).

- [keşifsel] **Etkili problem sayısı küçük.** H04'ün 5 seed boyunca döngüye soktuğu 54 problem-seed yalnız **17 farklı problemden** geliyor:
  - HE/77, 93, 121, 54, 127, 102 her seed'de;
  - 146, 134 dört seed'de;
  - 126, 163, 140 üç seed'de;
  - 161 iki seed'de;
  - 26, 110, 130, 73, 138 birer seed'de.

  P1/P2'nin bootstrap GA'larının seed-t GA'larından geniş olmasının nedeni bu yoğunlaşma.

---

## 5. Ön-kayıt beklentileri (§8) ve ölçülenler

| büyüklük | ön-kayıt (aralık; merkez) | ölçülen | durum |
|---|---|---|---|
| p0_test | 0.70–0.84; 0.77. İNCELE < 0.60 | 0.8244 | içinde (merkezin üstünde); YEŞİL bandında |
| P1 r(H04) | 0.10–0.35; 0.22. Dikkat > 0.30; İNCELE > 0.73 | 0.271 (Δ +4.76; p0=0.79 senaryosunda merkez +4.6) | içinde, dikkat yok |
| r(H01) | 0.05–0.25; 0.13. Dikkat > 0.19 | 0.083 | içinde |
| P2 / P3 / P4 | −1…+5 / −2…+3 / −1.5…+2.5 | +2.32 / +1.34 / +0.73 | üçü de içinde |
| S1 / S2 / S3 | 0…+2 / +0.5…+2 / +0.5…+3 | +0.24 / +0.98 / +2.32 | içinde |
| S6 / S8 | +1…+7 / +1…+6 | +2.32 / +2.44 | içinde |
| k eğrisi | R1 payı ≥ %60; k ≥ 3'te tur r < 0.05 | R1 **%36–39**; tur r ≤ 0.042 | R1 payında **sapma** (D2); İNCELE yok. H04'te R5 > R4 artışı (D3) |
| yok alt grubu | döngü [−1, +1]; T08 [−4, +2] problem/seed | döngü 0; T08 0/−3/+3/+3/−1 | döngü OK. T08 iki seed'de +3: **sapma** (D5). İNCELE kuralı yalnız döngüler için |
| var alt grubu | Δ ≈ 1.27 × tüm-164 Δ | P1 6.05 / 4.76 = 1.27 | OK |
| bozulan doğru | 0–2/seed | 0 | OK |
| gizli-geçti ∧ görünür-kaldı (baseline) | 0–3; İNCELE > 8 | JSON 23–26 → **düzeltilmiş 0** (§1.2) | İNCELE açıldı, **kapandı** |
| `mek_h02_deger_kapsami` | 0.50–0.95 | 1.0 | aralığın üstünde (D6) |
| sızıntı | 0 | 0 (sayaç) + 0/308 (grep) | OK |
| çağrı/problem | H04 1.3–1.7; T08 1.5–1.9 | H04 1.182; T08 1.255 | **aralığın altında** (D4) |
| r_test/r_val | 0.25–0.85 | 0.669 | içinde |

---

## 6. Replikasyon: test referansı (zayıf, vekil çıpa)

| | değer |
|---|---|
| Literatür (vekil) | **0.756 – 0.829**. Ministral-8B-Instruct-2410 HF kartı HumanEval 76.8/77.4 (Mistral iç çerçevesi) + Llama-3.1-8B harness farkı [−1.2, +5.5] pp (Mistral-iç 67.1 vs Meta 72.6, EvalPlus 69.5, Wei 2025 70.7, Arimbur 2026 67.1/65.9). `literatur-cipa.md` §M2.2–M2.3(b), erişim 2026-10-16 |
| Tolerans | ±0.032 (n=164, p≈0.79 binom SE) → YEŞİL bandı [0.724, 0.861] |
| Bizim baseline | **0.8244 ± 0.0067** (n=5; 0.8232, 0.8232, 0.8171, 0.8232, 0.8354) |
| **Sınıf (elle)** | **YEŞİL**: literatür aralığının kendisinin içinde, üst uca 0.46 pp |

- **Yorum kuralı** (`literatur-cipa` §M2.3): Doğrudan bir literatür değeri yok. YEŞİL burada "replikasyon" değil, **"vekil bant içinde"** demektir.
- Değer, 2410 neslinin Mistral-iç 76.8/77.4'ünün +4.8…+5.6 pp üstünde, yani harness-farkı aralığının üst ucunda.
- Val'de de aynı yön görülmüştü: MBPP-san 0.7292, vekil üst ucunun +4.3 pp üstü, SARI. **İki kümede tutarlı:** bu protokol (zero-shot chat, kod çıkarıcı, görünür testli prompt) vekilin üst ucunda ölçüyor.
- Testi geçersiz kılan bir sapma yok.
- **Orkestratöre:** `replikasyon.md`'ye test satırı eklemek için k5-plani §3'teki komut koşulmalı (bu oturumda Bash yok):
  ```
  python SK/replikasyon_kapisi.py --kok WS --metrik test_pass1 --yon max --lit 0.756 --lit-ust 0.829 --tolerans 0.032 --kaynak "VEKIL: Ministral-8B-Instruct-2410 HF karti HumanEval 76.8/77.4 (Mistral ic cerceve) + Llama-3.1-8B harness farki [-1.2,+5.5]pp (Mistral-ic 67.1 vs Meta 72.6, EvalPlus 69.5, Wei 2025 70.7, Arimbur 2026 67.1/65.9) - erisim 2026-10-16"
  ```
  Beklenen çıktı: YEŞİL. Betik `test_pass1`'i `metrics.json`'da bulamazsa (skor `test_kilitli.json`'da) değer elle girilmeli; bu tablo kullanılabilir.

---

## 7. Kırmızı bayrak taraması (test)

| bayrak | ölçülen | durum |
|---|---|---|
| Görülmemiş kadar iyi | r(H04) 0.271 < 0.30 (dikkat) < 0.73 (İNCELE). H04 − R6@6 = +2.32 < +8 (M3b). Assertion onarımı 0.71 < 0.80 (M5 tavanı) | yok |
| Bit-bit aynı (değişiklik devreye girmedi) | 54 problem-seed döngüye girdi, `mek_ek_cagri_sayisi` 24–43, değer probu 23–40 kez denendi. Yok grubundaki bit-bit aynılık yapısal ve ön-kayıtlı | yok |
| n < 3 | n = 5 | yok |
| İkincil bedel | Token ×1.54 vs baseline, ×1.20 vs T08@6. Çağrı T08'den az. Kesik ≤ %1.6. Alt grupta çöküş yok (yok grubu Δ = 0). Süre: H04 37.9 s, T08 105.8 s/koşum | yok. Maliyet satırı makaleye |
| Beklentinin tersi | Hiçbir büyüklük beklentinin tersine dönmedi | yok |
| Doygun benchmark gürültüsü | P4, S1, S2, S5, S9 seed gürültüsü içinde → "ayırt edilemedi" | Karar dışı ikincil |
| İNCELE (ön-kayıt §8) | gizli-geçti ∧ görünür-kaldı 23–26 | **açıldı → kapandı** (§1.2) |

**Açık kırmızı bayrak: 0.**

**Dikkat maddeleri (makaleye girer, sonucu engellemez)**

- **D1 (sayaç artefaktı, kapandı).** `k5_istatistik.py:92`'de `None → False`. Düzeltilmiş değer 0. JSON değiştirilmedi.
- **D2 (k eğrisi, R1 payı %36–39; beklenti ≥ %60).** Val'de %62, Arimbur HumanEval'de %62.
  - Ölçülmüş katkı: testte havuz 10.8 problem/seed. Tur artışları problem cinsinden 2.8 / 2.4 / 1.2 / 0.6 / 0.8, yani gürültü ölçeğinde.
  - Hipotez (ölçülmedi): HumanEval görünür testleri problem başına ortalama 2.8 assert içeriyor. Geri besleme her turda ilk başarısız assert'i taşıyor. Çok assert'li problemler birden fazla tur gerektirebilir.
  - Test önerisi (koşum gerektirmez): `geri_besleme.jsonl`'da problem başına farklı `<testN>` indekslerinin tur boyunca sayımı.
  - Makalede "testte kazanç turlara daha yayık" diye yazılmalı.
- **D3 (H04'te R5 artışı > R4 artışı).** +0.49 vs +0.37 pp, fark 0.2 problem/seed. M3 dikkat koşulu biçimsel olarak tutuyor; büyüklük gürültü ölçeğinde.
- **D4 (çağrı/problem beklentinin altında).** H04 1.18, T08 1.25. Kök neden `tesis-k5-b-asama2.md` ile aynı: HumanEval'de ilk deneme görünür testi çoğunlukla geçiyor (görünür-fail %6.6, val %21.5). Bütçe aşımı 0.
- **D5 (T08 yok grubu +3 iki seed'de; beklenti ≤ +2).** T=0.8'in bağımsız tek örneği, 35 problemde normal binom gürültüsü (fark sd 2.6 problem). P2 kırılganlığının kaynağı bu (§8.2).
- **D6 (`mek_h02_deger_kapsami` = 1.0; beklenti ≤ 0.95).** HumanEval görünür assert'leri docstring örneklerinden `==` biçiminde çıkarıldı. T-4 portu başarısız assert'i probe'a taşıdı. Float `abs(..)<1e-6` biçimi bu problemlerde tetiklenmedi. Mekanizma testte tam çalıştı. Yani S1/S2'nin küçüklüğü "probe çalışmadı" ile açıklanamaz.
- **D7 (assertion onarımı H04 0.71, H03 0.54).**
  - Kıyas değerleri: Arimbur 2026'da AssertionError onarım oranı HumanEval'de ≈ %45 (oracle geri besleme; 7 modelin ortak ifadesi, `literatur-cipa.md` §M5). Val H04 0.49.
  - M5 tavanı %80'in altında, sızıntı denetimi temiz.
  - Olası katkılar: üretilen/beklenen değer satırı; docstring örneklerinin basitliği; küçük ve tekrarlı örneklem (17 problem).
- **D8 (etkili örneklem).** Döngü etkisi 17 problemde yoğunlaşıyor; seed'ler T=0.2'de büyük ölçüde aynı problemleri hatalı üretiyor. Bootstrap GA'ları bu yüzden geniş. P2, P3 ve S8 "kırılgan".
- **D9 (veri manifesti).** `data_manifest.md` satır 137'deki test kirliliği beyanı eski taban modeli anıyor ("Llama-3.1-8B-Instruct ... Aralık 2023"). Koşulan model `ministral-8b-2512` (Ministral 3 8B, Aralık 2025). Beyan güncellenmeli; anlamı değişmez, çünkü iki veri seti de 2021'de yayımlandı.

---

## 8. Üç çıkış için kanıt tablosu ve tez taslakları

### 8.1 Kanıt tablosu (§9 ön-kayıtlı koşullar)

| koşul | A GEÇTİ | B ANLAŞILDI-GEÇEMEDİ | C TEKRARLANAMADI | ölçülen |
|---|---|---|---|---|
| P1 sağlam | gerekli | gerekli ("P1 sağlam ama P2 değil") | — | **SAĞLAM** (Holm 0.0018; boot [+2.32, +7.56]) |
| P2 sağlam | **gerekli** | **sağlam değil** | — | **KIRILGAN** (Holm 0.020; boot [−0.37, +5.24]) |
| İNCELE yok | gerekli | — | yapısal ihlal çözülemiyorsa C | 1 açıldı, ölçümle kapandı → açık 0 |
| Ablasyon yönleri tutarlı (S1 > 0 ve S3 > 0) | gerekli | — | — | S1 +0.24, S3 +2.32 → tutarlı |
| p0_test KIRMIZI + harness kusuru | — | — | C | YEŞİL → hayır |
| Yapısal değişmez: yok alt grubu | — | — | C | 0 → ihlal yok |
| Yapısal değişmez: bozulan doğru > 4/seed | — | — | C | 0 → ihlal yok |
| Yapısal değişmez: sızıntı > 0 | — | — | C | 0 (+ grep 0) → ihlal yok |
| **Tetiklenen** | ✗ (yalnız P2 eksik) | **✓** | ✗ | → **B** |

**A için gevşetme yapılamaz** (çıpa ilkesi). "Sağlam" tanımı (Holm **ve** bootstrap) test görülmeden yazıldı. Yalnız seed-t'ye dayanıp A demek, sonuç geldikten sonra ölçütü değiştirmek olur.

### 8.2 B: ANLAŞILDI-GEÇEMEDİ ← **en güçlü; ön-kayıtlı eşlemenin verdiği çıkış**

**Tez cümlesi taslağı (uzun):**
> "Görünür-test REPL geri beslemeli kapalı döngü (traceback + üretilen/beklenen değer satırları, k ≤ 5) Ministral 3 8B'de
> HumanEval'de tek-pas üretimi **+4.8 pp** geçer: 0.824 → 0.872, r = 0.27, Holm p = 0.002, problem-bootstrap %95 GA
> [+2.3, +7.6]. Aynı ≤ 6 çağrı tavanında, daha az ortalama çağrıyla, T=0.8 görünür-filtreli yeniden örneklemeye karşı **+2.3 pp**
> üstünlüğü beş seed'in beşinde aynı yönde ve seed düzeyinde anlamlı (Holm p = 0.020). Ama problem düzeyinde kırılgan:
> bootstrap %95 GA [−0.4, +5.2]. Ayrışmanın mekanizması ölçüldü: HumanEval'de döngünün işleyebileceği görünür-fail havuzu
> problemlerin yalnız %6.6'sı (MBPP'de %21.5) ve kalan hatanın %36'sı görünür testi çıkarılamayan problemlerde. Havuz içinde
> onarım verimi val'den yüksek (0.72 vs 0.51), r'deki düşüş tümüyle havuzun küçülmesinden geliyor."

**Kısa sürüm:**
> "Görünür-test REPL döngüsü HumanEval'de tek-pası sağlam biçimde geçer (+4.8 pp). Eşit çağrı tavanındaki T=0.8 yeniden
> örneklemeye karşı üstünlüğü (+2.3 pp) tutarlı ama problem düzeyinde kırılgandır. Sınırlayıcı etken yöntemin verimi değil,
> HumanEval'de görünür test sinyalinin az olması."

**Mekanizma açıklaması** (B'nin şartı: "anlaşıldı"):
1. **Sinyal havuzu (ölçüldü, §4.3).** π val'de 0.79, testte 0.375. Döngü yalnız görünür-fail payına erişebiliyor. Testte bu pay 10.8 problem/seed ve 17 farklı problem.
2. **Protokol asimetrisi (ölçüldü, §2–3).** Görünür testsiz 35 problemde döngü ve R6 baseline koduyla aynı; T08 ise bağımsız bir T=0.8 örneği. P2'nin problem düzeyi varyansını bu 35 problem şişiriyor:
   - yok grubu P2 −1.14 pp [−8.0, +5.7];
   - var grubu P2 +3.26 pp, bootstrap **[+0.47, +6.51]**, 0'ı dışlıyor;
   - aynı nokta kestirimli S6 (vs R6) sağlam.

   Var grubu sonucu ön-kayıtlı raporlamadır, karar ölçütü değildir (§7.1: karar 164 üzerinden).
3. **Varyans > etki (güç beyanı §5).** Holm'un 2. adımında df=4 için saptanabilir Δ yaklaşık 2.3–2.7 pp. P2 tam bu eşikte; P3 (+1.34) ve P4 (+0.73) altında. Ön-kayıt "sağlam değil" sonucunu P3/P4 için yüksek olasılık olarak öngörmüştü.
4. **Kontrol doygun** [keşifsel]. T08 ve R6 n=5'te doydu (n5 = n6). Ek resample bütçesi farkı kapatmıyor; döngü üstünlüğünü daha az çağrıyla kuruyor.

**Katkı listesi (B):**
1. `ministral-8b-2512` için ilk açık HumanEval (0.824 ± 0.007) ve MBPP-sanitized (0.729 ± 0.007) pass@1 ölçümü. 5 seed, vekil çıpa belgeli (YEŞİL / SARI).
2. Görünür-test V-döngünün **val ve testte ön-kayıtlı** ablasyonu:
   - tur sayısı etkisi iki kümede sağlam (S3/S4, r oranı ≥ 1.0);
   - değer satırının katkısı val'de anlamlı (+2.34, p = 0.006), testte ayırt edilemedi (+0.98, ön-kayıt merkezi). Göreli kayıp val veri kusurlarıyla açıklanıyor.
3. **Eşit-çağrı kontrollerine karşı kalibre edilmiş iddia:**
   - val'de T=0.2 ve T=0.8'e karşı sağlam;
   - testte T=0.2'ye karşı sağlam (+2.3, boot [+0.5, +4.8]), T=0.8'e karşı kırılgan.
   - Token maliyeti testte ×1.20, val'de ×2.14.
4. **Kurtarma oranı ayrıştırması r = q · π.** Val→test düşüşünü "aşırı-ayar" ile "sinyal havuzu" arasında ayıran, koşumsuz ve tekrar üretilebilir bir tanı. Bu çalışmada aşırı-ayar işareti yok.
5. **Negatif ve sınır sonuçları (val):**
   - taze başlangıç (H05) eşdeğerlik kurulamadı;
   - 8B eleştirmen etkisiz (H06; kesinlik 0.15, doğru kodun %36'sına DEFECT);
   - görünür-test protokolünün bilgi maliyeti 5.1 pp (O01 ORACLE, r_V/r_O = 0.68).
6. **Yöntemsel:**
   - test görülmeden yazılmış istatistik betiği;
   - iki birimli (seed / problem) çıkarım, Holm, "kırılgan" etiketi;
   - skor görmeyen mekanik kapı;
   - bir İNCELE'nin ölçümle kapatılması (§1.2).

### 8.3 A: GEÇTİ (koşul karşılanmadı; kayıt için)

**Tez iskeleti (§9):**
> "Görünür-test REPL geri beslemeli döngü (iz + değer satırları, k=5) HumanEval'de tek-pası +4.8 pp ve aynı çağrı tavanındaki T=0.8
> yeniden örneklemeyi +2.3 pp geçer."

- **Kanıt lehine:** P1 sağlam; P2 Holm p = 0.020, 5/5 seed pozitif; ablasyon yönleri tutarlı; İNCELE yok; çağrı-eşit kıyasta kontrol daha fazla çağrı kullanıyor.
- **Kanıt aleyhine (belirleyici):** P2'nin problem-bootstrap alt ucu −0.37. Ön-kayıtlı "sağlam" tanımı tutmuyor. Cümle bu haliyle yazılırsa problem evrenine genelleme iddia edilmiş olur ve bu desteklenmiyor.
- **Katkılar:** B ile aynı. 3. madde "T=0.8'e karşı da sağlam" olurdu.
- **Durum:** **Önerilmez.** A'ya geçmek için "sağlam" tanımını gevşetmek gerekir; kırmızı çizgi.

### 8.4 C: TEKRARLANAMADI (koşul karşılanmadı)

**Tez iskeleti:**
> "Val bulgusu HumanEval protokolüne taşınamadı; ölçülmüş protokol farkı …"

**Kanıt aleyhine:**
- p0 YEŞİL;
- P1 sağlam, r bandın içinde;
- hiçbir yapısal değişmez ihlal edilmedi;
- tek İNCELE harness kusuru değil, analiz sayacı çıktı ve kapandı;
- 13 kıyasın hiçbirinde işaret dönmesi yok.

Protokol farkı (görünür test çıkarımı, 35 problem) **ölçüldü**, ama bulguyu geçersiz kılmıyor, yalnız küçültüyor. Bu B'nin içeriği.

**Durum:** **Önerilmez.**

**En güçlü çıkış: B.** Karar kullanıcının (yetki devriyle şefin). A ve C için tez cümleleri yalnız kayıt amaçlı.

---

## 9. Deney kanıt paketi (D5) kontrolü

| bileşen | durum | eksik / kim, K6 öncesi |
|---|---|---|
| Deney günlüğü | Tur 0–3 satırları ve k5-b arıza satırı var | **K5 satırları yok.** k5-port (regresyon 14/14), k5-a, k5-b → k5-b-v2 ve test sonucu satırı eklenmeli. **§1.2 arıza satırı** eklenmeli. Orkestratör |
| Replikasyon tablosu | Val SARI (`replikasyon.md`); test YEŞİL (bu dosya §6, elle) | `replikasyon_kapisi.py` test komutu koşulup `replikasyon.md`'ye eklenmeli. Orkestratör (PowerShell) |
| Ablasyon | **`sonuclar/ablasyon.csv` üretildi.** Val ve test; 2×2, iki k eğrisi, R6 ve T08 n eğrileri, başarısız kollar, ORACLE (sıralama dışı), birincil/ikincil kıyaslar, alt grup satırları | Tamam. Makale yazıcı figür için kullanır |
| ≥ 3 seed istatistik | Val: 5 seed, seed-t + bootstrap (`tur2/3-ek-analiz.json`). Test: `k5-istatistik.json` (5 seed, seed-t + bootstrap + Holm) | Tamam |
| Başarısız denemeler tablosu | **Bu dosyada §10** | Makale yazıcı aktarır |
| Leaderboard | `leaderboard.md` tur 3'ü (H06, O01) içermiyor; test leaderboard'u yok | Val leaderboard yeniden üretilmeli (O01 "ORACLE, sıralama dışı"). Test tablosu `k5-istatistik.json`'dan üretilmeli; §2 tablosu da kullanılabilir. Orkestratör |
| Test kirliliği beyanı | `data_manifest.md` satır 137 | **Model adı ve tarihi eski** (D9). Veri-hazırlayıcı / orkestratör |
| Kart "Sonuç" bölümleri | H01–H06, K01, O01'de val sonuçları var | H03, H04 ve K01'e test satırı eklenmeli (P1–P4, S1–S4) |
| Hata kırılımı önce/sonra (K3.5 sözleşmesi: kazanan için aynı betik) | `scripts/analiz/hata_analizi.py` var; H04 için koşulmadı | İsteğe bağlı, koşumsuz: H04 (val) için koşulursa önce/sonra figürü çıkar. Test için betimsel sınıf dağılımı `test_kilitli.json` → `hata_gizli`'de zaten var. Şef |
| `k5_istatistik.py` sayaç notu | Ön-kayıt dosyası değiştirilmemeli | Makale ekinde "D1" notu; gelecekte `None` ayrı sınıf |

---

## 10. Başarısız denemeler tablosu (makale için)

| # | deneme | küme | sonuç | karar | öğrenilen (tek cümle) | kaynak |
|---|---|---|---|---|---|---|
| 1 | **H05** taze başlangıç (geçmişsiz, k=5) | val | 0.8109; vs H03 −0.47 pp (p 0.36; %90 GA [−1.43, +0.49]); token −%35 | ÖLDÜR (sonuçsuz) | Token tasarrufu gerçek, ama ±1 pp eşdeğerlik kurulamadı. Geçmişsiz model aynı hatalı kodu tekrar üretiyor (döngüsel tekrar 0.26 vs 0.105) | tahlil-tur2 |
| 2 | **H06** eleştirmen + tek revizyon | val | 0.8350; vs H04 −0.39 pp (p 0.52; GA [−1.92, +1.14]); +1.25 çağrı, +629 token | ÖLDÜR (etkisiz) | 8B eleştirmen kesinliği 0.148 (taban 0.102), doğru kodun %36'sına DEFECT. Kusur dendiğinde kod %92 değişiyor, gerçek kusurun %12'si onarılıyor; görünür kapı olmasa −1.95 pp | tahlil-tur3 |
| 3 | **K01** kapsam: "ek tur, ek örnekten değerli" | val | T=0.2'de DiD +2.26 (p 0.001); T=0.8'de +0.62 (p 0.28); testte +0.61 (ns) | İddia daraltıldı | T=0.2'deki açılma, örneklemenin doymasından gelen bir artefakttı. Döngü avantajı büyük ölçüde ilk düzeltme turunda kuruluyor | tahlil-tur2 §2.3 |
| 4 | K01b (T08@1 kaybı ≥ 1.4 pp ise ek kol) | val | T08@1 kaybı 0.94 pp < 1.4 | Açılmadı | Ön-kayıtlı koşul tutmadı | tahlil-tur2 §2.1 |
| 5 | H06a (içerik plasebosu), K02 (çoğunluk oyu) | — | H06 TUT almadı | Açılmadı (koşullu ön-kayıt) | — | tahlil-tur3 §2.9 |
| 6 | O01 ORACLE (ayrı "bilgi sınırı" tablosu; başarısız değil, sıralama dışı) | val | 0.8903; +5.14 pp vs H04; q_O 0.556; r_V/r_O 0.681 | Geçerli (O-a) | Kör noktanın %56'sı bilgi sınırı. Görünür-test protokolünün bilgi maliyeti 5.1 pp | tahlil-tur3 §3 |
| 7 | P4 H01 − T08@2 (k=1 döngü vs T=0.8 resample@2) | **test** | +0.73 pp (p_holm 0.37) | Ayırt edilemedi | Val'de +2.18 (p 0.0004). Testte k1 avantajı r ölçeğinde %52'ye indi ve gürültü içinde. Testte kazanç turlara yayık (D2) | k5-istatistik.json |
| 8 | Değer satırı katkısı (S1/S2) | **test** | +0.24 / +0.98 pp (ns) | Ayırt edilemedi | Mekanizma tam devredeydi (kapsam 1.0). Val etkisinin bir kısmı MBPP veri kusurlarına uyumdu (D1, ön-kayıtlı) | k5-istatistik.json |

**Arızalar ve ihlaller** (makalenin "deney kaydı" bölümü; hiçbiri skoru etkilemedi):

| tarih | belirti | kök neden | düzeltme | etkilenen |
|---|---|---|---|---|
| 10-16 | Sandbox birim testi 52/55 | `setattr(os,'fork',None)` Windows'ta özniteliği yaratıyor | yalnız var olan öznitelikler kapatıldı | yok (model koşumu öncesi) |
| 10-17 01:17 | tur1-k kanalları öldürüldü | yerel Ollama 7.15 GB RAM tutuyordu | yetim damgası; `tur1-k-tekrar` | H03_s0 (01:17) geçersiz |
| 10-18 | leaderboard p'leri kümelenmiş | scipy yok → normal yaklaşımı | scipy venv'e kuruldu | yok (konservatif yön) |
| 10-18 17:35 | tur3 a3 İHLAL: önbellek-dışı 1 (MBPP/445) | değer probunda `repr` bellek adresi | kod değişmedi; sınırlılık | yok (skor birebir) |
| 10-18 hazırlık | k5-b a1'de `mek_ek_cagri ≥ 1` sahte İHLAL riski | val dumanlarında ek çağrı 0 | REV1 (koşumdan önce) | yok |
| 10-18 18:51 | **k5-b a2 İHLAL**: `mek_ek_cagri = 0` (10/12) | beklenti varsayımı yanlış (HE ilk-40'ta T=0.2 ilk deneme görünür testi geçiyor); kod sağlam, 3 hipotez çürütüldü | REV2; `k5-b-v2` dumandan baştan; skor görülmedi | k5-b koşumları analize girmedi |
| 10-18 ~19:15 | **k5-istatistik sayacı** 23–26 (İNCELE > 8) | `None → False` (§1.2) | JSON korunur; düzeltme `karar.md`'de | yok |

---

## 11. Sınırlılıklar taslağı

1. **Test bir kez**, 5 seed (df=4).
   - Holm'un ilk adımında saptanabilir Δ yaklaşık 2.7 pp.
   - P2 eşikte, P3/P4 altında.
   - "Kırılgan" ve "ayırt edilemedi" sonuçları "etki yok" diye okunmamalı.
2. **Etkili örneklem küçük.** Testte döngü etkisi 17 farklı problemde yoğunlaşıyor (görünür-fail havuzu %6.6). Problem düzeyi GA'lar geniş.
3. **Görünür test çıkarımı sezgisel.**
   - 35/164 problemde görünür test yok; döngü bu problemlerde etkisiz. 31'inde docstring'de örnek ipucu var ama çıkarıcı ayrıştıramadı.
   - Çıkarıcı K2'de donduruldu, test görüldükten sonra yeniden çıkarılmadı.
   - Kalan hatanın %36'sı bu payda.
4. **Tek model.** `ministral-8b-2512`, API üzerinden. Ağırlık hassasiyeti bilinmiyor; `random_seed` determinizmi garanti değil. Önbellek yanıtları donduruyor.
5. **Val'de dört ardışık seçim.** Aşırı-ayar r = q·π ayrıştırmasıyla ölçüldü, işaret yok. Değer satırı bileşeni testte r ölçeğinde %25–64 korundu.
6. **Sıcaklık yalnız 0.2 ve 0.8.**
   - Eşit-bütçe iddiası ≤ 6 çağrı tavanıyla sınırlı.
   - Testte kontrol kolları n=5'te doydu; val'de T08 doymamıştı.
7. **Token-eşit iddia yok.** Döngü token'ı testte T08@6'nın ×1.20'si, val'de ×2.14'ü. Token-eşit noktalar yalnız keşifsel (§2).
8. **Veri kusurları.** MBPP-sanitized'da 11 kusurlu problem var; val kazancının bir kısmı bunlara uyumdan geliyor (D1). HumanEval görünür testleri canonical çözümle doğrulandı.
9. **Determinizm.** `repr` bellek adresi (MBPP/445; D3). Adres normalizasyonu gelecek çalışma.
10. **Sandbox** Windows'ta süreç düzeyinde; ağ ve dosya sistemi yalıtımı yok.
11. **Test kirliliği dışlanamıyor.** HumanEval/MBPP 2021'de yayımlandı, model Aralık 2025'te. Bu yüzden iddialar göreli Δ üzerine kurulu. Kirlilik ölçümü yapılmadı. `data_manifest` beyanı güncellenmeli (D9).
12. **Replikasyon çıpası vekil.** Önceki nesil (2410) + harness farkı. YEŞİL "makul bant" demek, "replikasyon" değil.
13. **k eğrisi testte val'den farklı.** R1 payı %36–39 (val %62). Çok-assert'li görünür testler hipotezi ölçülmedi.
14. **Analiz sayacı kusuru.** `k5_istatistik.py` görünür testsiz problemleri "görünür-kaldı" sayıyor (D1). Etkilediği tek alan bir değişmez raporu; kıyasları etkilemiyor.
15. **Kapsam dışı:**
    - H06 (tek eleştirmen şablonu, tek tur), H05 (güç yetersiz), K01b, H06a, K02;
    - yürütmesiz saf eleştirmen; öz-üretimli testler;
    - oracle yalnız val'de ve ayrı tabloda;
    - "Simple" geri besleme ablasyonu (gelecek çalışma).

---

## 12. Orkestratöre: günlük satırı önerisi (tur tablosu)

| Tur | Tarih | Hipotez | Ebeveyn → Varyant | Koşum id'leri | Ana metrik | Δ | Karar | Öğrenilen |
|---|---|---|---|---|---|---|---|---|
| K5 | 2026-10-18 | H04 (şampiyon) + H03, R6, T08 kontrolleri | baseline → K5-H04_repl_k5_deger (test) | runs/20261018-18*/19*_K5-*_s0–s4 (k5-a, k5-b-v2) | test_pass1 0.8720 (H04) vs 0.8244 (baseline), n=5 | P1 +4.76 pp (Holm 0.002, sağlam); P2 vs T08@6 +2.32 (Holm 0.020, kırılgan); P3 +1.34 (kırılgan); P4 +0.73 (ns) | §9 → **B önerisi** (kullanıcı/şef seçer) | r_test/r_val 0.67; havuz içi onarım 0.51 → 0.72; düşüşün tamamı görünür-fail havuzunun küçülmesinden (π 0.79 → 0.38). Tur etkisi genelleşti, değer satırı etkisi ayırt edilemedi. Replikasyon YEŞİL (vekil) |

# Tur 2 Tahlili (K4c): K01 (T=0.8 kontrol kolu), H04, H05

*deney-tahlilci, mod 2 · 2026-10-18 · split: validation (MBPP-sanitized 257) · HumanEval'e dokunulmadı · API çağrısı yapılmadı.*

**Girdiler**
- Kartlar: `hipotezler/K01.md`, `H04.md`, `H05.md`, `SIRALAMA.md` "Tur 2" (§T2.1–T2.6).
- Leaderboard'lar: `sonuclar/leaderboard.md`, `-vs-baseline_resample.md`, `-vs-baseline_resample6.md`, `-vs-baseline_resample6_T08.md`, `-vs-H03_repl_k5.md`. Bu tabloların p değerleri artık scipy ile hesaplanıyor (kesin t testi, df=4). Elle yaptığım kapalı biçim hesabı her satırda leaderboard'la aynı çıktı.
- Kapılar: `beklenti-tur2-t08-asama1..3.md`, `beklenti-tur2-asama1..3.md`. Hepsi **GEÇTİ**.
- `tahlil-tur1.md`, `konu.md`, `gunluk/deney-gunlugu.md`, `notlar/literatur-cipa.md` §4/§4.M, `varyantlar/ortak/altkumeler.json`, `varyantlar/dongu_cekirdek.py` (satır 289–331, 497–504).
- 20 adet `metrics.json`:
  - T08 `20261018-145953 / 150230 / 150516 / 150758 / 151125`
  - H04 `151746 / 151956 / 152058 / 152314 / 152537`
  - H05 `152703 / 152930 / 153119 / 153344 / 153618`
  - H03 tur-1 `140549…141343`

  Bunlara H01, H02, resample, resample6 ve baseline tur-1 değerleri (`tahlil-tur1.md` §1) eklendi.
- Doğrudan kanıt için `geri_besleme.jsonl` ve `problemler.jsonl` üzerinde grep yapıldı (§1, §3.4).

**Hesap yöntemi** (tur 1 ile aynı)
- Seed başına eşleştirilmiş farklar önce problem sayısı olarak, sonra /257 ile oran olarak hesaplandı.
- p: iki kuyruklu eşleştirilmiş t, df=4, `p = 1 − 1.5x + 0.5x³`, `x = t/√(t²+4)`.
- %95 GA için t = 2.776; %90 GA (H05 TOST) için t = 2.132.
- r = Δ/(1 − p0), 1 − p0 = 0.2708.
- Bütün seed değerleri metrics.json'daki oran × 257'den tam sayıya çevrildi; her biri tam problem sayısına denk geliyor.

---

## 0. Özet

| kart | karar kıyası | Δ̄ (pp) | GA (pp) | p | beklenen (kart) | tavan | karar önerisi |
|---|---|---|---|---|---|---|---|
| **K01** T=0.8 resample@6 (kontrol) | (i) H03 − T08@6 | **+2.80** | %95 [+1.87, +3.73] | 0.0011 | +0.5…+5.0 (merkez +2.9) | T08 r > 0.45 | **İddia (i) korunur**: döngü T=0.8 örneklemeyi de geçer |
| | (ii) H01 − T08@2 | **+2.18** | %95 [+1.63, +2.73] | 0.0004 | +1.0…+4.0 (merkez +2.7) | | **İddia (ii) korunur** |
| **H04** değer satırları × k=5 | vs H03 | **+2.34** | %95 [+1.10, +3.57] | 0.0063 | +0.5…+2.0 | +4.0 (vs H03); val 0.8426 (vs resample6 +8) | **TUT** (dikkat notlu, §3.6) → yeni şampiyon |
| **H05** taze geçmiş, k=5 | vs H03 (TOST ±1 pp ve token q) | **−0.47** | %90 [−1.43, +0.49] | 0.36 | −1.0…+1.5 ve q ≈ 0.58–0.70 | token düşüşü > %60 | **ÖLDÜR** (karar satırı 5: SONUÇSUZ). q = 0.647 hedefi tuttu, ama eşdeğerlik kurulamadı |

- **Kırmızı bayrak: 0.**
  - "Görülmemiş" tavanlarının hiçbiri aşılmadı.
  - Bit-bit aynı sonuç yok. n = 5.
  - Sızıntı sayaçları 15/15 sıfır. Yapısal değişmezlerin hepsi tutuyor (§1).
- **Dikkat maddeleri: 8** (§5). En önemli üçü:
  - **D1:** H04 kazancının yarısı (3.0/6.0 problem/seed) 9 görünür veri kusuru probleminden geliyor. Bu problemler çıkarılınca Δ = +1.17 pp, p = 0.058.
  - **D2:** H04 val 0.8389, M3b tavanına (0.8426) 0.37 pp mesafede. r = 0.405, M2 dikkat eşiği 0.36'yı geçiyor; bu eşik 8B modelin oracle R4 değeri. Sızıntı denetimi yapıldı ve temiz çıktı.
  - **D6:** T=0.8'de "ek düzeltme turu, ek örneklemeden değerli" iddiası kurulamıyor (fark-içinde-fark +0.62 pp, p = 0.28). Tur-1'in "fark k ile açılıyor" bulgusu T=0.2 doygunluğundan kaynaklanıyordu.
- **Durma sayacı: 0/2.** Tur 2'nin en iyi Δ'sı (yeni şampiyon H04 vs önceki şampiyon H03) +2.34 pp, yani ≥ 1 pp (§7).

## 1. Ortak doğrulamalar (S: sonuç sağlam mı?)

| kontrol | beklenen | ölçülen | durum |
|---|---|---|---|
| `val_gizli_gecti_gorunur_kaldi_sayisi` (T08, H04, H05 × 5) | 0 | 0 (15/15) | OK |
| `val_geri_besleme_gizli_sizinti_sayisi` (H04, H05) | 0 | 0 (10/10) | OK |
| `val_ilk_pas_eslesme_orani` (H04, H05) | ≥ 0.99 | 1.000 (10/10) | OK |
| **H04 `val_pass1_k1` = H02 `val_pass1`** | eşit | 205/204/208/203/204 = 205/204/208/203/204 | OK |
| **H05 `val_pass1_k1` = H01 `val_pass1` = H03 `k1`** | eşit | 203/199/203/200/200 (üçü aynı); `token_per_problem_k1` H03 ile bayt bayt aynı (310.41 / 303.0 / …) | OK |
| H05 tur r=1 istekleri H03 önbelleğinden mi | evet (çekirdek satır 319: tur 2 isteği iki kipte de `G.mesajlar + [yanıt₁, gb₁]`) | s1: bütün `"r": 1` denemeleri `onbellek: true`, `false` 0 (grep). Örnek istek hash'i `379fd5…` H03 s1 ile aynı | OK |
| `val_taze_maks_mesaj_sayisi` (H05) | 4 | 4 (5/5); maks girdi 1349–1392 token | OK, taze politika uygulanmış |
| `H03-t2` regresyonu (çekirdeğe `--gecmis` eklendikten sonra) | tur-1 ile aynı, 0 canlı çağrı | duman 1.0 = 1.0; ön-uçuş 0.8667 = 0.8667; `api_cagri_sayisi` 0/0/0/0 | OK, geriye uyumlu |
| H04 `val_h02_deger_kapsami` | ≥ 0.80 | 1.000 (5/5); denenen 140–154/seed | OK |
| **H04 mesaj grep'i** (5 seed, 814 geri besleme) | yalnız `test_list[0]` | `<test[1-9]>` / `hidden` / `<gizli` eşleşmesi: **0**. Aynı mesajda iki `assert ` geçen satır: **0**. Örnek MBPP/79: `call / returned: True / expected: False` görünür assert'ten geliyor | OK |
| **Kısmi plasebo** (H04 kartı), örneklem | hiç assertion'a düşmeyen problemde mesaj hash'leri H03 ile aynı | s1 MBPP/126 (4 tur TypeError): hash dizisi `e2a3d0… / 61219d… / e2a3d0… / 69c98e…` iki kolda aynı. Tam denetim betikle yapılacak (§8) | OK (örneklem) |
| Sınıf düzeyinde plasebo (5 seed birleşik) | NameError / diğer aynı; fark assertion'da | NameError 10 = 10, diğer 3 = 3, TypeError 15 vs 14, assertion 113 vs 84 | OK (aşağıdaki not) |
| T08 `val_ilk_pas_istek_eslesme_orani` | 0 (T uygulanmış) | 0 (5/5) | OK |
| T08 `val_butce_asimi_sayisi` | 0 | 0 (5/5) | OK |
| Model / sağlayıcı | aynı | 20/20 koşum `ministral-8b-2512`, `model_uyusmazlik` = 0 | OK |

TypeError'daki +1 fark (s1) kısmi plaseboyu bozmuyor. s1'de ilk turu TypeError olan MBPP/251 ve MBPP/307, sonraki turlarda assertion'a düşüp değer satırı aldı (`geri_besleme.jsonl`, tur 2–5). Bu problemler kartın plasebo tanımının dışında kalıyor. Toplam fark 30 problem (6.0 × 5): bunun 29'u assertion sınıfından, 1'i assertion'a düşen bir TypeError probleminden geliyor.

**Seed başına ana metrik** (problem sayısı / 257):

| seed | baseline | resample6 (T0.2) | **T08 n1 / n2 / n6** | H01 | H02 | H03 | **H04** | **H05** |
|---|---|---|---|---|---|---|---|---|
| s0 | 190 | 197 | 187 / 198 / 204 | 203 | 205 | 213 | **218** | 211 |
| s1 | 186 | 195 | 184 / 192 / 201 | 199 | 204 | 205 | **215** | 206 |
| s2 | 188 | 196 | 182 / 197 / 206 | 203 | 208 | 213 | **217** | 209 |
| s3 | 187 | 195 | 184 / 196 / 200 | 200 | 203 | 208 | **212** | 210 |
| s4 | 186 | 197 | 188 / 194 / 201 | 200 | 204 | 209 | **216** | 206 |
| **ort** | 0.7292 | 0.7626 | 0.7198 / 0.7603 / **0.7875** | 0.7821 | 0.7969 | 0.8156 | **0.8389** | 0.8109 |
| r vs baseline | — | 0.124 | −0.035 / 0.115 / **0.216** | 0.195 | 0.250 | 0.319 | **0.405** | 0.302 |

**İkincil metrikler** (5 seed ortalaması; sınıf onarımları 5 seed birleşik sayımdır):

| metrik | T08@6 | H03 | **H04** | **H05** |
|---|---|---|---|---|
| çağrı/problem | 1.870 | 1.725 | 1.634 (−%5) | 1.735 |
| token/problem | 415 | 922 | 890 (−%3.4) | **595 (−%35.4)** |
| maks girdi token | 263 | 3.9–5.3k | 3.0–5.7k | **1.35–1.39k** |
| görünür pass | 0.865 | 0.897 | **0.932** | 0.889 |
| görünür-pass ∧ gizli-fail (mutlak) | 0.077 | 0.082 | **0.093** | 0.078 |
| onarım oranı (ilk pasta görünür-fail → gizli pass) | 0.296 | 0.402 | **0.511** | 0.380 |
| onarım: assertion (n=232) | — | 84 (0.36) | **113 (0.49)** | 79 (0.34) |
| `val_onarim_uydurma_orani` | 0.274 | 0.230 | 0.249 | 0.210 |
| `val_onarim_sabit_kod_orani` | 0 | 0.006 | **0** (5/5) | 0 |
| hep-görünür-fail 39'dan çözülen | 5.8 | 14.2 | **19.6** | 13.0 |
| veri kusuru 11'den çözülen | 0.4 | 1.6 | **4.6** | 1.8 |
| `val_tekrar_kod_orani` (ardışık) | — | 0.055 | 0.022 | **0.098** |
| kesik yanıt (5 seed toplam / çağrı) | 4 / 2403 (%0.17) | 51 / 2217 (%2.3) | 41 / 2099 (%1.95) | 36 / 2229 (%1.6) |
| hata sınıfı assertion / runtime | 0.180 / 0.027 | 0.170 / 0.009 | 0.147 / 0.009 | 0.173 / 0.012 |

---

## 2. K01: T=0.8 resample kontrol kolu (`baseline_resample6_T08`)

### 2.1 Ölçüm okuması: n eğrisi (5 seed ortalaması)

| n | T08 val | artış (pp) | çağrı | token | T=0.2 resample (tur 1) | T08 − T0.2 (pp) |
|---|---|---|---|---|---|---|
| 1 | 0.7198 | — | 1.000 | 212 | 0.7292 | −0.94 |
| 2 | 0.7603 | +4.05 | 1.228 | 266 | 0.7518 | +0.85 |
| 3 | 0.7696 | +0.93 | 1.409 | 308 | 0.7595 | +1.01 |
| 4 | 0.7798 | +1.01 | 1.575 | 347 | 0.7611 | +1.87 |
| 5 | 0.7829 | +0.31 | 1.727 | 382 | 0.7626 | +2.03 |
| 6 | **0.7875** | +0.47 | 1.870 | 415 | 0.7626 | **+2.49** (p=0.0034, lb) |

- **Kart beklentileri birebir tuttu** (S: çıpa sağlam).
  - T08@6 0.7875: aralık 0.765–0.810, merkez 0.787.
  - T08@2 0.7603: aralık 0.740–0.770, merkez 0.755.
  - T08@1 0.7198: aralık 0.700–0.735, merkez 0.715.
  - Eğri n=6'ya kadar doymadı (n5→n6 +0.47 pp > 0).
  - Hep-görünür-fail 39'dan çözülen 5.8: aralık 1.5–6, üst uca yakın.
- **İNCELE koşulları: yok.**
  - r 0.216 < 0.45; T08@1 0.7198 < 0.745; T08@6 > 0.729.
  - İstek eşleşmesi 0; gizli-geçti ∧ görünür-kaldı 0; bütçe aşımı 0.
- Çeşitlilik: T=0.8 ilk örneklerin %49.2'si T=0.2 baseline koduyla aynı (`val_ilk_pas_eslesme_orani` 0.459–0.514). 5 seed'de birebir aynı ilk-örnek payı betikte hesaplanıyor (§8-E; T=0.2'de %43.2).
- **K01b açılmıyor.** Ön-kayıtlı koşul T08@1 ≤ 0.715 idi; ölçülen 0.7198, yani tek-örnek kaybı 0.94 pp < 1.4 pp. Seed s2 tek başına 0.708, ama kural ortalamaya göre işliyor.

### 2.2 İddia-kapsam kuralları (kart, sırayla)

| kural | seed farkları (problem) | Δ̄ | GA %95 | p | dal |
|---|---|---|---|---|---|
| **(i) H03 − T08@6** | 9 / 4 / 7 / 8 / 8 | **+2.80 pp** (7.2 problem) | [+1.87, +3.73] | **0.0011** | Δ̄ > 0 ve p < 0.05 → **"k=5 döngü, eşit çağrı tavanında çeşitli (T=0.8) örneklemeyi de geçer"** |
| **(ii) H01 − T08@2** | 5 / 7 / 6 / 4 / 6 | **+2.18 pp** (5.6 problem) | [+1.63, +2.73] | **0.0004** | Δ̄ > 0 ve p < 0.05 → **"k=1 döngü, eşit çağrı tavanında T=0.8 resample@2'yi de geçer"** |
| (iii) bilgi: H04 − T08@6 | 14 / 14 / 11 / 12 / 15 | +5.14 pp | [+4.34, +5.93] | 5.7·10⁻⁵ | — |
| (iii) bilgi: H05 − T08@6 | | +2.33 pp | | 0.0071 (lb) | — |
| (bilgi) H02 − T08@6 | | +0.93 pp | | 0.0039 (lb) | k=1 ve 1.215 çağrıyla bile T08@6'yı (1.870 çağrı) geçiyor |
| (bilgi) H01 − T08@6 | | −0.54 pp | | 0.052 (lb) | Eşit bütçe kıyası değil (1.215 vs 1.870 çağrı) |

- **Bütçe denkliği** (kartın sınırı (i), raporlanır):
  - T08@2 çağrısı 1.228, H01'inki 1.215: kontrol kolu +0.013 çağrı/problem fazla harcıyor.
  - T08@6 çağrısı 1.870, H03'ünkü 1.725: kontrol kolu +0.145 fazla harcıyor.
  - Yani iki kıyasta da bütçe farkı kontrol kolunun lehine. Kıyaslar konservatif.
- **Eşit-bütçe eğrisi** (döngü@k ↔ T08@(k+1)):

  | k | H03 − T08 (pp) | H04 − T08 (pp) | H03 çağrı / T08 çağrı |
  |---|---|---|---|
  | 1 | +2.18 | +3.66 | 1.215 / 1.228 |
  | 2 | +2.88 | +4.44 | 1.368 / 1.409 |
  | 3 | +2.80 | +4.20 | 1.497 / 1.575 |
  | 4 | +2.96 | +4.98 | 1.617 / 1.727 |
  | 5 | +2.80 | +5.14 | 1.725 / 1.870 |

  T=0.8'de H03 ile resample arasındaki fark **k=2'den sonra düz** (+2.8…+3.0). T=0.2'de fark +3.04'ten +5.29'a açılıyordu; T=0.8'de açılmıyor.
- **Token-eşit** (kart kuralı): H03'ün 922 token'ı T08 eğrisinin dışında kalıyor (T08@6 = 415). Doğrudan token-eşit kıyas yapılamadı. Token'ı T08@6 ile eşleşen nokta H03@k2: 428 token, 1.368 çağrı.
  - H03@k2 − T08@6 = **+1.09 pp**, seed farkları 4/1/1/5/3, p = 0.025, GA [+0.23, +1.95]. Döngü bunu %3 fazla token ve %27 az çağrıyla elde ediyor.
  - H01 (313 token) ile T08 n3–n4 enterpolasyonu (0.7709) arasındaki fark +1.12 pp. Bu bir çıkarımdır, doğrudan ölçüm değildir.
- **Fark-içinde-fark** (T=0.8): [H03 − H01] − [T08@6 − T08@2].
  - Seed değerleri 4/−3/1/4/2 → **+0.62 pp**, p = 0.28, GA [−0.77, +2.01].
  - Tur 1'de T=0.2 ile aynı ölçüm +2.26 pp idi (p = 0.0014).

### 2.3 Saman adam itirazı kapandı mı? Makale iddiasının kapsamı

**Sıcaklık ekseninde kapandı.** T=0.8, literatürdeki eşit-bütçe kıyaslarının standart ayarı (Olausson vd. 2024: tüm kollar T=0.8; Arimbur 2026 resample T=0.8). Bu daha güçlü kontrol karşısında:
- k=1'de döngünün üstünlüğü +3.04'ten +2.18 pp'ye **daraldı**, k=5'te +5.29'dan +2.80 pp'ye.
- Fark daralsa da her iki kıyas da p < 0.002 ile ayakta.
- Daralmanın yönü literatürle uyumlu: çeşitli örnekleme T=0.2'den güçlü (T08@6 resample6'yı +2.49 pp geçiyor). Ama 8B modelde "resample ≥ onarım" bulgusu (Arimbur: r 0.39 > 0.30) bu kurulumda tekrarlanmadı.

**Makale iddiası şöyle yazılabilir:**

> "Görünür-test REPL geri beslemeli döngü, eşit çağrı tavanında (≤ k+1 çağrı/problem), görünür-filtreli yeniden örneklemeyi hem T=0.2'de hem T=0.8'de geçer: k=1'de +2.2 pp, k=5'te +2.8 pp (T=0.8). Döngü bunu daha az ortalama çağrıyla yapar. Token-eşit noktada (≈ 420 token/problem) fark +1.1 pp'dir."

**Kapsam sınırları** (makalede yazılmalı):
- (a) Yalnız T ∈ {0.2, 0.8} denendi. T taraması bilinçli olarak yapılmadı (K01 ablasyon gerekçesi: kontrol kolunu val'de aşırı ayarlamamak için).
- (b) T08 eğrisi n=6'da hâlâ yükseliyor (+0.47 pp). Daha yüksek bütçede (n > 6) farkın kapanıp kapanmadığı ölçülmedi. İddia "≤ 6 çağrı tavanı" ile sınırlı.
- (c) T=0.8'de **ek düzeltme turlarının (k=2–5) değeri ek örneklemeninkinden ayırt edilemiyor** (fark-içinde-fark +0.62 pp, p = 0.28). Döngünün avantajı büyük ölçüde ilk düzeltme turunda kuruluyor. Tur-1 tahlilindeki "fark k ile açılıyor" (D3) ve "ek tur, ek örnekten değerli" (fark-içinde-fark +2.26) bulguları **yalnız T=0.2'ye** aittir. Makalede bu ayrım yazılmalı.
- (d) Tek model (ministral-8b-2512), tek val kümesi. Kıyas HumanEval'de K5'te tekrarlanmalı.
- (e) Token ekseninde döngü pahalı: H03 922 token, T08@6'nın 2.2 katı. Bu yüzden iddia "token-eşit" değil, "çağrı-eşit" diye kurulmalı. Token-eşit tek ölçülmüş nokta H03@k2 vs T08@6.

*Öğrenilen (sınırlılık/dayanıklılık paragrafı):* T=0.8 kontrol kolu eşit çağrı tavanında T=0.2 kolundan +2.5 pp güçlü. Döngünün resample'a üstünlüğü bu koldan sonra da sürüyor (k=1'de +2.2, k=5'te +2.8 pp), ama k ile açılmıyor. T=0.2'deki açılma, örneklemenin doymasından kaynaklanan bir artefakttı.

---

## 3. H04: değer satırları × k_max=5 (`H04_repl_k5_deger`)

### 3.1 Ölçüm okuması
- 0.8389 ± 0.0090 (n=5).
- **vs H03 (karar): +2.34 pp.** Seed farkları 5/10/4/4/7 problem, ort 6.0, sd 2.55, t = 5.26, **p = 0.0063**, %95 GA [+1.10, +3.57].
- Ek r (H03'ün kalan başarısızlığına göre) = 0.02335/0.1844 = **0.127**. Kart beklentisi 0.027–0.109 idi.
- vs resample6: **+7.63 pp** (21/20/21/17/19). vs T08@6: +5.14 pp. vs baseline: +10.97 pp, r = 0.405. vs H02: +4.20 pp.
- Maliyet:
  - Çağrı/problem 1.634, H03'ünkinden 0.092 az.
  - Token/problem 890, H03'ten %3.4 az. Kart 900–980 bekliyordu.
  - Canlı çağrı 437 (kart tahmini ≈ 600).

### 3.2 k eğrisi (5 seed ortalaması)

| k | H04 val | tur artışı (pp) | H03 val | H03 tur artışı | H04 − H03 (pp) | H04 çağrı | H04 token |
|---|---|---|---|---|---|---|---|
| 1 | 0.7969 | +6.77 | 0.7821 | +5.29 | +1.48 (= H02 − H01, yapısal) | 1.215 | 324 |
| 2 | 0.8140 | +1.71 | 0.7984 | +1.63 | +1.56 | 1.352 | 447 |
| 3 | 0.8218 | +0.78 | 0.8078 | +0.93 | +1.40 | 1.458 | 578 |
| 4 | 0.8327 | **+1.09** | 0.8125 | +0.47 | +2.02 | 1.553 | 730 |
| 5 | 0.8389 | +0.62 | 0.8156 | +0.31 | **+2.33** | 1.634 | 890 |

- **R1 payı:** k1 kazancı 17.4, toplam kazanç 28.2 problem/seed → %61.7. Çıpa M3'ün ≥ %60 şartı sağlanıyor (sınırda).
- **k=2→5 ek r = 0.155.** Çıpa M3 beklentisi ≤ 0.10 idi; H03'te 0.124 ölçülmüştü.
- **Tur başına r** (tur-1 ile aynı tanım, artış/(1 − p0)): k3 0.029, k4 0.040, k5 0.023. Hepsi 0.05 eşiğinin altında.
- **Fark k ile açılıyor:** +1.48 → +2.33. Bu kartın dikkat maddesi ("k ile açılması beklenmez"). Çıpa M3 dikkatini de tetikliyor: k3→k4 artışı (+1.09) k2→k3 artışından (+0.78) büyük; seed düzeyinde bu 3/5 seed'de görülüyor.
  - Ölçülmüş açıklama: H03'te 2.–5. turlar boş AssertionError görüyor ve getiri k=4'te tükeniyor (+0.47 / +0.31). H04'te kod her değiştiğinde `returned` değeri de değişiyor, yani her tur yeni bilgi taşıyor.
  - Sonuç olarak getiri k=5'te de tükenmiyor: k4→k5 artışı 1.6 problem/seed (3/2/2/1/0). Tur-1'deki k\* kuralına (artış < 1 problem/seed) göre H04 için **k\* ≥ 5**.
  - Sayılar küçük (seed başına 2–4 problem). Monotonluk kırılması gürültüyle de uyumlu. Mekanizma yönünde tutarlı, ama ayrı bir bulgu olarak satılmamalı.
- **2×2 faktöriyel** ({iz, değer} × {k1, k5}): etkileşim = (H04 − H03) − (H02 − H01).
  - Seed değerleri 3/5/−1/1/3 → **+0.86 pp**, p = 0.097, GA [−0.25, +1.96].
  - Kart alt-toplamsallık bekliyordu (etki ≤ H02'nin k=1 etkisi). Nokta kestirimi toplamsallığın üstünde, ama anlamlı değil. Makalede "etkiler en az toplamsal; üst-toplamsallık n=5'te ayırt edilemiyor" diye yazılmalı.

### 3.3 Mekanizma (kartın asıl etki yeri)
- **Assertion onarımı 0.36'dan 0.49'a çıktı** (84 → 113 / 232). Kart 0.40–0.46 bekliyordu, ölçülen üstünde. Sınıf düzeyindeki farkın tamamı burada (§1).
- Hep-görünür-fail 39'dan çözülen 14.2'den **19.6**'ya çıktı (kart 15–17 bekliyordu).
- Veri kusuru 11'den çözülen 1.6'dan **4.6**'ya çıktı (§3.5).
- `tekrar_kod` 0.055'ten 0.022'ye düştü (kart 0.03–0.05 bekliyordu). Değer bilgisi modeli kodu gerçekten değiştirmeye itiyor; H02'nin k=1'deki etkisiyle aynı yönde.

### 3.4 Kırmızı bayrak taraması

| bayrak | eşik (kart / çıpa) | ölçülen | durum |
|---|---|---|---|
| Görülmemiş: vs H03 | Δ > +4.0 pp | +2.34 | yok |
| Görülmemiş: vs resample6 (M3b) | Δ > +8.0 pp (val > 0.8426) | +7.63 (val 0.8389). Seed s0 (218) ve s2 (217) tek başına 0.8426'nın üstünde (216.5); kural ortalamaya göre işliyor, kapı da ortalamayla GEÇTİ | yok. **Dikkat D2** |
| Görülmemiş: vs baseline | r > 0.55 | 0.405 | yok |
| Mutlak | val > 0.944 | 0.839 | yok |
| Çıpa M2 dikkati (sızıntı denetimi tetikler) | r_V > 0.36 (k ≤ 4; 8B oracle R4, Arimbur 2026 MBPP-san) | k4'te 0.382, k5'te 0.405 | **Tetiklendi → denetim yapıldı:** sızıntı 0/814 mesaj; gizli-geçti ∧ görünür-kaldı 0; grep'te `<test1+>` / çift `assert` / `hidden` 0; kısmi plasebo örneklemi tutarlı. Ayrıca Ministral'ın p0'ı ve onarım yeteneği Llama 8B'den farklı; r'nin 8B oracle değerini geçmesi tek başına sızıntı kanıtı değil (çıpa §4.M: "yönü bilinmiyor"). **Temiz.** |
| Bit-bit aynı | — | k1 = H02 (yapısal), k5 farklı (30 problem) | yok |
| n | ≥ 3 | 5 | yok |
| İkincil bedel | süre ×2, alt-grup çöküşü vb. | Token −%3.4, çağrı −%5. Kör nokta (görünür-pass ∧ gizli-fail) 0.082'den 0.093'e (+1.1 pp; görünür kazancın gizliye aktarımı %68, H03'te %77). Uydurma 0.230'dan 0.249'a (dikkat eşiği 0.30; s0 tam 0.300). Sabit kod 0. Kesik yanıt %1.95 | yok. **Ödünleşim D5** |
| Beklentinin tersi | — | Yön beklenen yönde, büyüklük üst ucun üstünde | yok. **Dikkat D3** |
| İNCELE (kart) | k1 ≠ H02, kapsam < 0.80, sızıntı > 0, eşleşme < 0.99, gizli-geçti ∧ görünür-kaldı > 0 | hiçbiri | yok |

### 3.5 Kazancın ayrıştırılması: veri seti konvansiyonu (kartın ayrı etiket şartı)

| pay | H04 − H03 (problem/seed) | seed farkları |
|---|---|---|
| **veri kusuru 11** (9'u görünür testte; 143 ve 438 V-yöntemle çözülemez) | **+3.0** (H04 4.6/11, H03 1.6/11) | 3 / 3 / 3 / 3 / 3 |
| hep-görünür-fail 39'un veri kusuru dışındaki kısmı | +2.4 (fail39 toplamı +5.4 eksi 3.0) | — |
| diğer | +0.6 | — |
| **toplam** | **+6.0** | 5 / 10 / 4 / 4 / 7 |
| **veri kusuru 11 hariç** | **+3.0 → +1.17 pp**, sd 2.55, **p = 0.058**, %95 GA [−0.06, +2.40] | 2 / 7 / 1 / 1 / 4 |

**Yorum.**
- Kazancın **yarısı** dokuz problemden geliyor. Bu problemlerde görünür test, ifadeyle çelişen kusurlu beklentiyi açıkça taşıyor; örneğin MBPP/443'te "en büyük negatif" isteniyor, −6 bekleniyor (hata-analizi §3). Değer satırı (`expected: …`) bu beklentiyi modele doğrudan veriyor.
- Bu protokolde meşru: görünür test spesifikasyonun parçası ve gizli testler aynı konvansiyonu taşıyor. Ancak makalede **"veri seti konvansiyonuna uyum"** diye ayrı etiketlenmeli.
- Bu pay çıkarılınca kalan +1.17 pp, kartın öldürme eşiğinin (+0.5) üstünde, ama n=5'te p = 0.058 ile **sınırda**.
- TUT kararı ön-kayıtlı ana metriğe (tam val) göre veriliyor ve geçerli. Yine de HumanEval'de kusurlu-test payı farklı olduğundan (görünür test docstring örneği), **H04'ün H03'e test üstünlüğü val'dekinden küçük çıkabilir.** Bu K5 için önceden yazılmış bir risk (§10).

### 3.6 Karar: **TUT** (yeni şampiyon; dikkat notları D1–D5)
- Öldürme kuralının TUT kolu sağlanıyor: Δ̄ = +0.0234 ≥ +0.005 ve p = 0.0063 < 0.05. Kırmızı bayrak yok, İNCELE koşulu yok.
- İkinci satır (iddia, karar değil): vs resample6 +7.63 pp, p < 0.001. vs T08@6 +5.14 pp, p < 10⁻⁴.
- *Öğrenilen:* k=5 döngüsünün her turunda boş AssertionError yerine üretilen/beklenen değeri vermek, H03'ün üstüne +2.3 pp ekliyor. Etki tamamen assertion sınıfında (onarım 0.36 → 0.49) ve turlar boyunca sürüyor; H03'te k=4'te tükenen getiri H04'te k=5'te hâlâ +0.6 pp. Kazancın yarısı görünür testte açıkça görünen veri seti kusurlarına uyumdan geliyor; bu pay hariç Δ +1.2 pp (p = 0.06). Bedel küçük: token −%3, kör nokta +1.1 pp, uydurma 0.23 → 0.25.

---

## 4. H05: taze geçmiş politikası, k_max=5 (`H05_repl_k5_taze`)

### 4.1 Ölçüm okuması
- 0.8109 ± 0.0090 (n=5).
- **vs H03: −0.47 pp.** Seed farkları −2 / +1 / −4 / +2 / −3 problem, ort −1.2, **sd 2.59**, t = −1.04, p = 0.36.
- %90 GA **[−1.43, +0.49] pp**; %95 GA [−1.72, +0.78].

**Token oranı q_s = token/problem (H05) / token/problem (H03):**

| seed | H05 | H03 | q_s |
|---|---|---|---|
| s0 | 596.49 | 866.42 | 0.688 |
| s1 | 590.17 | 916.65 | 0.644 |
| s2 | 588.75 | 890.02 | 0.662 |
| s3 | 595.37 | 994.13 | 0.599 |
| s4 | 604.82 | 940.25 | 0.643 |
| **ort** | **595.1** | **921.5** | **0.647** (−%35.3); maks 0.688 |

Kart beklentisi −%30…−%42 (merkez −%37) idi; ölçülen bu aralıkta. Token düşüşü %60'ın altında, İNCELE yok. Çağrı/problem 1.735, H03'ün 1.725'i ile aynı: turlar gerçekten yapıldı.

### 4.2 Karar kuralları (kart; ilk tutan satır uygulanır)

| # | koşul | ölçülen | tuttu mu |
|---|---|---|---|
| 1 ÜSTÜN | Δ̄ ≥ +0.010 ve p < 0.05 | Δ̄ = −0.0047 | hayır |
| 2 EŞDEĞER + VERİMLİ | %90 GA ⊂ [−0.010, +0.010] **ve** ort q ≤ 0.75 **ve** her q_s ≤ 0.85 | GA alt ucu **−0.0143 < −0.010** (token koşulları tutuyor: 0.647 ≤ 0.75; maks 0.688 ≤ 0.85) | **hayır** (yalnız GA koşulu düştü) |
| 3 EŞDEĞER ama VERİMSİZ | GA ⊂ [−0.010, +0.010], token koşulu tutmuyor | GA ⊄ | hayır |
| 4 GEÇMİŞ GEREKLİ | Δ̄ ≤ −0.010 ve p < 0.05 | Δ̄ = −0.0047, p = 0.36 | hayır |
| **5 SONUÇSUZ** | diğer her durum | — | **evet → ÖLDÜR** |

Kart gereği ek seed **eklenmez** (opsiyonel durdurma yasak). "Başarısız denemeler" tablosuna "güç yetersiz, n=5" notuyla girer.

**İNCELE koşulları: yok.**
- Tavanlar aşılmadı: vs H03 +4, vs H01 +5.4 (ölçülen +2.88), resample6 tavanı 0.8426 (ölçülen 0.8109).
- k1 = H01 tutuyor; mesaj sayısı = 4; sızıntı 0; eşleşme 1.0; `H03-t2` regresyonu tutuyor.

### 4.3 Neden sonuçsuz? (D: güç ve mekanizma)
- **Güç beyanı tutmadı.** Kart, fark sd'sini H03 − H01'deki 1.64 problem varsaymıştı (%90 GA yarı genişliği ≈ 0.61 pp). Ölçülen sd **2.59** problem, yarı genişlik **0.96 pp**. Bu genişlikle ±1 pp eşdeğerliği ancak |Δ̄| ≲ 0.04 pp iken kurulabilirdi. Kartın P(eşdeğerlik) ≈ 0.45 beyanı gerçekte daha düşüktü. Taze ve birikimli kolların ayrıştığı problemler seed'den seed'e değişiyor; bu da farkın varyansını H03 − H01'dekinden büyütüyor.
- **Tur getirisi profili** (kartın sönüm testi):

  | tur | H05 artışı (pp) | H03 artışı (pp) |
  |---|---|---|
  | k1→k2 | +1.40 | +1.63 |
  | k2→k3 | +0.70 | +0.93 |
  | k3→k4 | +0.47 | +0.47 |
  | k4→k5 | +0.31 | +0.31 |

  Kartın hipotezine göre sönüm geçmiş birikiminden geliyorsa H05'te daha yavaş olmalıydı. **Bu gözlenmedi.** Sönüm geçmişten bağımsız. H05'in açığı (−1.2 problem) tamamen 2.–3. turlarda oluşuyor; bunlar önceki denemenin bilgisinin ilk kez silindiği turlar.
- **Bilgi kaybı göstergesi:** ardışık tekrar oranı 0.055'ten **0.098**'e çıktı (×1.8). Model yalnız son denemeyi görünce aynı kodu daha sık yeniden üretiyor. Döngüsel tekrar (A → B → A) betikte hesaplanıyor (§8-D).
- **Kesik yanıt beklentisi tutmadı:** %1.6 ölçüldü; kart < %1 bekliyordu (H03 %2.3, H01 %0.2). Kesiklerin ana nedeni bağlam uzunluğu değil. Düzeltme turundaki yanıt uzunluğu da (açıklamalı yeniden yazım) bir etken olabilir; bu ölçülmedi.
- **Token-eşit okuma:**
  - H05@k5 (595 token, 1.735 çağrı) 0.8109. H03 eğrisinde 595 token k3 ile k4 arasına düşüyor; enterpolasyonla 0.8085. Fark +0.24 pp: token başına doğruluk iki politikada **aynı cephede**. Seed düzeyinde H05@k5 − H03@k3 = 0/2/0/3/−1, ort +0.31 pp. Taze politika aynı token'la H03'ü k=3'te kesmekten daha iyi değil, ve %16 daha çok çağrı harcıyor.
  - **H04@k3 (578 token, 1.458 çağrı) 0.8218.** H05@k5'i hem token hem çağrı hem doğrulukta (+1.09 pp) geçiyor.

### 4.4 Karar: **ÖLDÜR** (satır 5, SONUÇSUZ)
*Öğrenilen (başarısız denemeler tablosu):* k=5 döngüsünde geçmişi yalnız son kod ve son hataya indirmek token'ı %35 azaltıyor (q 0.60–0.69, bütün seed'lerde ≤ 0.85) ve maks girdiyi 1.4k'ya sabitliyor. Ama doğrulukta ±1 pp eşdeğerlik n=5'te kurulamadı: Δ = −0.47 pp, %90 GA [−1.43, +0.49]. Fark sd'si varsayılanın 1.6 katıydı (güç yetersiz). Açık 2.–3. turlarda oluşuyor ve ardışık kod tekrarı ×1.8 artıyor; yani geçmiş az da olsa bilgi taşıyor. Token başına doğrulukta taze politika, birikimli döngüyü erken kesmekle aynı cephede. Asıl token tasarrufu "k\*'de kesmek" ve "değer satırı" yoluyla geliyor (H04@k3).

**M2 sonucu:** H05 TUT almadığı için **H04+taze birleşim kartı açılamaz** (M2 kırmızı çizgisi). Ayrıca §4.3'e göre bu birleşimin token gerekçesi de zayıf.

---

## 5. Bayrak sayımı

| tür | sayı | maddeler |
|---|---|---|
| **Kırmızı bayrak** (TUT'u engeller) | **0** | — |
| **Dikkat / ödünleşim** (engellemez, makaleye girer) | **8** | aşağıda |

- **D1 (H04, kritik):** Kazancın 3.0/6.0 problemi veri kusuru 11'den geliyor (görünür testteki kusurlu beklentiye uyum). Hariç tutulunca +1.17 pp, p = 0.058. "Veri seti konvansiyonuna uyum" diye ayrı etiketlenmeli. K5'te HumanEval kazancının küçük çıkma riski var.
- **D2 (H04):** val 0.8389, M3b tavanına (0.8426) 0.37 pp mesafede; iki seed tek başına üstünde. r = 0.405, M2 dikkatini (0.36, 8B oracle R4) geçiyor. Sızıntı denetimi yapıldı, temiz (§3.4).
- **D3 (H04):** Δ vs H03 kart aralığının üstünde (+2.34 > +2.0); ek r 0.127 > 0.109; k=2→5 ek r 0.155 > 0.10 (M3).
- **D4 (H04):** H04 − H03 farkı k ile açılıyor (+1.48 → +2.33). M3 dikkati: k3→k4 artışı k2→k3 artışından büyük. Mekanizma açıklı: her turda yeni değer bilgisi geliyor. Sayılar küçük.
- **D5 (H04, ödünleşim):** Kör nokta 0.082'den 0.093'e; uydurma 0.249 (s0 0.300, eşikte); kesik yanıt %1.95; maks girdi 5.7k.
- **D6 (K01):** T=0.8'de fark-içinde-fark +0.62 pp (p = 0.28). "Ek tur, ek örnekten değerli" ve "fark k ile açılıyor" tur-1 bulguları yalnız T=0.2'ye ait; makalede kapsamları düzeltilmeli. T08 eğrisi n=6'da doymadı; iddia "≤ 6 çağrı tavanı" ile sınırlı.
- **D7 (H05):** Güç beyanının sd varsayımı (1.64) gerçekleşmedi (2.59). Kesik yanıt beklentisi (< %1) tutmadı (%1.6). Tasarımcıya not: eşdeğerlik kartlarında sd, ilgili kolların tur-1 fark dağılımından değil, daha muhafazakâr bir üst sınırdan alınmalı.
- **D8 (genel):** T08@1 0.7198 K01b eşiğinin (0.715) 0.48 pp üstünde. Koşul tutmadığı için K01b açılmadı. Karma resample (j=0 T=0.2) en sıkı kontrol olarak kapsam dışı kaldı; sınırlılık olarak yazılmalı.

## 6. Hata kütlesi şimdi nerede? (H04 sonrası; kalan başarısızlık 0.161, yani 41.4 problem/seed)

| pay | oran | problem/seed | yorum |
|---|---|---|---|
| **görünür-pass ∧ gizli-fail (kör nokta)** | **0.093** | **23.8** | Kalan hatanın **%57'si** (H03'te %44). V-geri besleme buraya ulaşamıyor. İçeriği zenginleştirdikçe döngü bu payı büyütüyor. Ulaşabilecek tek strateji eleştirmen (konu stratejisi 4). İçinde 2 veri kusuru (143, 438) var; bunlar tavan kaybı |
| görünür-fail (döngünün hâlâ gördüğü) | 0.069 | 17.6 | 39'luk zor paydan 19.4 problem hâlâ çözülmüyor (bir kısmı artık görünürü geçip gizlide kalıyor). k=5'te getiri tükenmedi (+0.6 pp), ama 6 çağrı tavanı eşit-bütçe kuralının sınırı |
| sınıf kırılımı | assertion 0.147 · runtime 0.009 · timeout 0.004 · syntax 0.001 | | Runtime baseline'a göre %75 azaldı. Kalan kütle mantık ve assertion |

## 7. Durma sayacı ve bütçe

- **Durma kuralı** (`konu.md` satır 63): ardışık 2 tur validation Δ < 1 puan → K5.
  - Tur 2 en iyi Δ = **H04 vs H03 (önceki şampiyon) = +2.34 pp ≥ 1** → sayaç **0/2**, tur 1'de de 0/2 idi.
  - Baseline'a göre ölçülse +10.97 pp; sonuç aynı.
  - SIRALAMA'nın "sayaç büyük olasılıkla 1/2'ye çıkar" öngörüsü gerçekleşmedi.
- **Kullanılan bütçe:** 2/6 tur, toplam ≈ 2.5 saat (12 saatlik bütçenin ≈ %21'i), maliyet 0 (Mistral ücretsiz).
  - Tur 2 duvar saati ≈ 42 dk: `tur2-t08` 14:57–15:15, `tur2` 15:14–15:38.
  - Tam koşumlarda canlı çağrı: T08 2090, H04 437, H05 593 → **3120**. Ön-uçuş ve duman hariç; plan ≈ 3760.
- **Kalan:** 4 tur, ≈ 9.5 saat. Darboğaz bütçe değil. Asıl risk **val'e aşırı ayar**: şampiyon artık 4 ardışık seçimden geçti (H01 → H03 → H04 ve kontrol kolları). Kalan turlar yeni aile aramasına değil, kanıt paketine harcanmalı.
- **Önerim:** Tur 3 tek ve son arama turu olsun (§9), ardından K5. Durma kuralı tetiklenmese de K5'e gönüllü geçiş öneriyorum. Gerekçe:
  - (a) Konu kartının 5 stratejisinden yalnız 4. (eleştirmen) koşulmadı.
  - (b) Kalan hata kütlesinin çoğu V-geri beslemenin erişemediği kör noktada.
  - (c) Her ek val seçimi test düşüşü riskini büyütüyor.

## 8. Koşumsuz ek analiz betiği (K5 öncesi koşulmalı)

`scripts/analiz/tur2_ek_analiz.py`: stdlib + scipy kullanıyor; API ve sandbox yok, süre birkaç saniye. Komut:

```
env\.venv\Scripts\python.exe -I -X utf8 scripts\analiz\tur2_ek_analiz.py
```

Çıktısı `sonuclar/tur2-ek-analiz.json`. Kartların istediği ama elle yapılamayan denetimleri yapıyor:
- **A:** problemler.jsonl'daki sayımın metrics ile tutarlılığı.
- **B:** H04 vs H03 kazanılan/kaybedilen problem listesi (veri kusuru, fail39 ve diğer kırılımı), veri kusuru hariç eşleştirilmiş t, **problem-düzeyi bootstrap GA**. Seed-düzeyi GA problem örneklemesini içermiyor (tur-1 §7-ii).
- **C:** **tam kısmi plasebo**. Hiç değer satırı denenmemiş problemlerde mesaj-hash dizisi ve sonuç H03 ile aynı mı.
- **D:** **döngüsel tekrar** (H03, H04, H05).
- **E:** T08'de 5 seed'de aynı ilk-örnek payı.
- **F:** §2–§4'teki seed-düzeyi hesapların scipy ile tekrarı (TOST, fark-içinde-fark, 2×2 etkileşim).

**Beklenti:**
- C'de ayrışan problem = 0. Ayrışan varsa → İNCELE (önbellek veya şablon kusuru).
- B'de veri kusuru hariç bootstrap GA'nın alt ucu 0 civarında olmalı (§3.5).
- D'de H05 döngüsel tekrarı H03'ten yüksek olmalı.

Bu dosya K5 karar taslağının (Mod 3) girdisi.

## 9. Tur 3 önerisi (tasarımcıya; tur başına ≤ 3 kart; kontrol ve üst sınır kolları kart sayılmaz)

| öncelik | kart | ebeveyn → karar kıyası | neden (ölçülmüş pay) | beklenti / tavan (taslak) | maliyet (canlı çağrı ≈) | onay |
|---|---|---|---|---|---|---|
| **1** | **H06 eleştirmen + hata iletisi** (konu stratejisi 4; konu kartının koşulmamış tek stratejisi) | **H04** → vs H04 (Δ̄ ≥ +0.5 pp, p < 0.05). Bilgi satırı olarak T08 eğrisi | **Kör nokta 0.093 = kalan hatanın %57'si** ve döngüyle büyüyor (0.056 → 0.082 → 0.093). Eleştirmen yalnız görünürü geçen nihai koda uygulanır (spesifikasyon + kod, gizli teste erişim yok). "Kusur" derse 1 revizyon yapılır; revizyon görünürü geçmezse eski kod korunur. Tavan kaybı: 2 veri kusuru (143, 438). Plasebo payı: görünür-fail ile biten problemler H04 ile aynı kalmalı | Çıpa M4: **0…+2 pp**. Dikkat > +3, tavan > +5 (vs H04). Yürütmesiz saf eleştirmen ≈ 0 beklenir (Huang 2024, Kamoi 2024). Risk: doğru kodu bozmak; görünür kapı bunu sınırlar, ölçülecek ikincil metrik "bozulan doğru" sayısı. Eşit bütçe: ek ≈ 0.93 çağrı/problem eleştiri + revizyon. 6 çağrı tavanı aşılırsa eşit-bütçe kontrolü T08 n_max'ı aynı ortalama çağrıya büyütülerek kurulur, ya da iddia "ablasyon (eleştirmen vs saf hata iletisi)" ile sınırlanır. Bu, konu kartının istediği ablasyon biçimi | ≈ 1500 | yok (protokol değişmiyor; ek çağrı eşit-bütçe sorusunu açıyor, kartta yazılmalı) |
| **2 (kol)** | **Oracle üst sınır kolu**: H04 içeriği, k=5, geri besleme **gizli** testlerden. **Etiketli, yalnız üst sınır, ana iddiaya girmez** | H04 → V–O farkı | Görünür testin bilgi sınırını ölçer: kör noktanın ne kadarı "görünür test yetersizliği", ne kadarı model kapasitesi. D1/D2 için de dolaylı denetim; V kolu O'ya çok yaklaşıyorsa görünür testin bilgi taşıdığı paylar açıklanır | r 0.25–0.83 (çıpa §4.M). H04 r = 0.405 olduğundan O kolunun r'si **≥ 0.405** olmalı. Altında kalırsa → İNCELE (O kolu ya da V kolu kusurlu) | ≈ 700 | **KULLANICI ONAYI GEREKİR** (şef kısıtı 1) |
| 3 (koşumsuz) | **k\* seçimi**: koşum gerektirmez, H04 öneklerinden okunur | — | §3.2: tur artışı k=5'te 1.6 problem/seed > 1 → **k\* = 5 (k_max değişmez)**. Maliyet–kazanç noktası olarak **k = 3** (0.8218, 578 token, 1.458 çağrı; H03@k5'i %37 az token ve %15 az çağrıyla +0.6 pp geçiyor) raporlanır | — | 0 | yok |
| — (açılmaz) | H04 + taze birleşimi | — | M2: H05 TUT almadı. Ayrıca token tasarrufu H04@k3 ile zaten elde ediliyor (§4.3) | — | — | — |
| — (açılmaz) | K01b karma resample | — | Ön-kayıtlı koşul tutmadı (T08@1 0.7198 > 0.715) | — | — | — |
| (isteğe bağlı, tur 3'ün 2. kartı) | H01 ablasyonu (a) "Simple" geri besleme (yalnız geçti/kaldı), k=1 | H01 → vs H01 | Makale kanıt paketi: "iz içeriği" ile "yalnız yeniden deneme sinyali" ayrımı. Self-Debugging'deki UT − Simple karşılaştırmasının bu modeldeki karşılığı | −1…−3 pp vs H01 (Self-Debugging StarCoder UT − Simple +1.6) | ≈ 250 | yok |

**K5'e doğrudan geçiş alternatifi.** Kullanıcı tur 3'ü atlamak isterse gerekçe şu olur: durma kuralı tetiklenmedi, ama kanıt paketi (§10) H06 olmadan da A çıkışını destekliyor. Bu durumda konu stratejisi 4 "kapsam dışı / gelecek çalışma" diye yazılır. Önerim yine de **tur 3 = H06 (+ onay gelirse oracle), ardından K5**.

## 10. K5 hazırlığı: şampiyon adayı ve ablasyon zinciri

**Şampiyon adayı: `H04_repl_k5_deger`** (val 0.8389 ± 0.0090). H06 TUT alırsa H06 aday olur, H04 bir ablasyon adımına iner.

**Ablasyon zinciri** (val'de ölçülmüş; hepsi seed-eşleştirilmiş, n=5):

```
baseline 0.7292
  └─ H01 (iz, k=1)            0.7821   +5.29 vs baseline;  +3.04 vs resample@2 (T0.2);  +2.18 vs T08@2
       ├─ H02 (değer, k=1)    0.7969   +1.48 vs H01  (p=0.003)
       └─ H03 (iz, k=5)       0.8156   +3.35 vs H01  (p<0.001);  +2.80 vs T08@6
            └─ H04 (değer, k=5) 0.8389 +2.34 vs H03 (p=0.006);  +4.20 vs H02;  +5.14 vs T08@6
  [2×2 faktöriyel: içerik ana etkisi (k1 +1.48, k5 +2.34); tur ana etkisi (iz +3.35, değer +4.20); etkileşim +0.86 (p=0.10)]
  [H05 (iz, k=5, taze) 0.8109: geçmiş ablasyonu, sonuçsuz; token −%35]
```

**Test (HumanEval 164, bir kez) için önerilen kollar:**
- `baseline` (5 seed).
- **H04** (k=5, öneklerle; `k1` yapı gereği H02'nin test karşılığını verir).
- **H03** (öneklerle; `k1` = H01). İkisi birlikte 2×2'nin dört hücresini ve k eğrisini tek koşumda verir.
- `baseline_resample6` (T=0.2) ve **`baseline_resample6_T08`** (T=0.8; n1..n6 önekleri @2 ve @6'yı verir).
- Toplam 5 kol × 5 seed × 164 problem. Çağrı ≈ val'in %64'ü.

**K5 için ön-kayıt önerileri** (Mod 3 girdisi; çıpa ilkesi gereği **test görülmeden** yazılmalı):
1. Ana iddia testleri:
   - H04 vs baseline;
   - H04 vs T08@6 (çağrı-eşit, T=0.8);
   - H03 vs T08@6 ve H01 vs T08@2 (iddia kapsamının testte korunması).
2. **D1 riski:** H04 − H03 farkının testte val'deki +2.34'ten küçük çıkması beklenir. Ön-kayıtlı beklenti +0.5…+2.0 pp olmalı; testte görünür veri-kusuru payı bilinmiyor. Val → test düşüşü raporlanır.
3. Problem-düzeyi eşleştirilmiş bootstrap (veya McNemar) ve seed-düzeyi t birlikte raporlanır.
4. Test kirliliği beyanı (HumanEval ön-eğitimde olabilir; `konu.md` kısıt 3).

**Deney kanıt paketi (D5) durumu:**
- günlük: tur 2 satırları eklenmeli (§11);
- replikasyon: SARI kabul, mevcut;
- ablasyon: zincir yukarıda; `ablasyon.csv` K5 öncesi orkestratör tarafından üretilmeli;
- ≥ 3 seed istatistik: mevcut;
- başarısız denemeler tablosu: H05 ve K01 (D6 kapsam düzeltmesi) eklenecek;
- §8 betiğinin çıktısı.

---

## 11. Orkestratöre: kart "Sonuç" bölümleri ve günlük için önerilen satırlar

**Kart Sonuç bölümleri** (kart üstü değiştirilmez):

- **K01**
  - Koşumlar: 20261018-145953 / 150230 / 150516 / 150758 / 151125 (`_baseline_resample6_T08_s0..s4`).
  - Ölçülen: n1..n6 = 0.7198 / 0.7603 / 0.7696 / 0.7798 / 0.7829 / 0.7875 (± 0.0098 @6).
  - Kıyaslar: H03 − T08@6 +2.80 pp (p = 0.0011); H01 − T08@2 +2.18 pp (p = 0.0004).
  - Çağrı @2 1.228, @6 1.870. Token @6 415.
  - İddia kapsamı: (i) ve (ii) **korunur**. Döngü çeşitli örneklemeyi de geçiyor.
  - Öğrenilen: T=0.8 kontrolü T=0.2'den +2.5 pp güçlü. Döngünün üstünlüğü daralıyor ama sürüyor. T=0.8'de fark k ile açılmıyor (fark-içinde-fark +0.6, p = 0.28). Ek turların değeri ek örneklerden ayırt edilemiyor.
- **H04**
  - Koşumlar: 20261018-151746 / 151956 / 152058 / 152314 / 152537.
  - Ölçülen: 0.8389 ± 0.0090 (n=5). Δ vs H03 +2.34 pp (p = 0.0063, GA [+1.10, +3.57]). Δ vs resample6 +7.63. Δ vs T08@6 +5.14.
  - Eğri k1..k5: 0.797 / 0.814 / 0.822 / 0.833 / 0.839.
  - Karar: **TUT** (dikkat: kazancın yarısı veri kusuru uyumu, hariç +1.17 pp p = 0.058; val tavana 0.37 pp mesafede).
  - Öğrenilen: §3.6.
- **H05**
  - Koşumlar: 20261018-152703 / 152930 / 153119 / 153344 / 153618.
  - Ölçülen: 0.8109 ± 0.0090. Δ vs H03 −0.47 pp (p = 0.36, %90 GA [−1.43, +0.49]).
  - q ort 0.647 (0.599–0.688). Kesik yanıt %1.6. Eğri 0.782 / 0.796 / 0.803 / 0.808 / 0.811.
  - Karar: **ÖLDÜR** (satır 5, SONUÇSUZ; güç yetersiz, n=5).
  - Öğrenilen: §4.4.

**Günlük tur tablosu, tur 2 satırları** (öneri):

| Tur | Tarih | Hipotez | Ebeveyn → Varyant | Koşum id'leri | Ana metrik | Δ vs ebeveyn | Karar | Öğrenilen |
|---|---|---|---|---|---|---|---|---|
| 2 | 2026-10-18 | K01 (kontrol) | resample6 → baseline_resample6_T08 (T=0.8) | 20261018-145953…151125 | 0.7875 ± 0.0098 (n=5) | +2.49 vs resample6 (T0.2) | iddia (i)(ii) korunur | H03 − T08@6 +2.80 (p = 0.001); H01 − T08@2 +2.18 (p < 0.001). Fark k ile açılmıyor (fark-içinde-fark +0.6, p = 0.28); T=0.2'deki açılma doygunluk artefaktı |
| 2 | 2026-10-18 | H04 | H03 → H04_repl_k5_deger | 20261018-151746…152537 | 0.8389 ± 0.0090 (n=5) | +2.34 (p = 0.006) | TUT (dikkat) | Değer satırları her turda bilgi taşıyor: assertion onarımı 0.36 → 0.49, getiri k=5'te tükenmiyor. Yarısı veri kusuru uyumu (hariç +1.17, p = 0.06). Token −%3 |
| 2 | 2026-10-18 | H05 | H03 → H05_repl_k5_taze | 20261018-152703…153618 | 0.8109 ± 0.0090 (n=5) | −0.47 (p = 0.36) | ÖLDÜR (sonuçsuz) | Token −%35 (q ≤ 0.69), ama ±1 pp eşdeğerlik kurulamadı (%90 GA [−1.43, +0.49]; sd varsayımın 1.6 katı). Tekrar ×1.8. Token başına doğrulukta erken kesmeyle aynı cephe |

**Bütçe sayacı güncellemesi:**
- Duvar saati ≈ 2.5 saat; maliyet 0.
- Tur 2/6.
- **Durma sayacı 0/2** (tur 2 en iyi +2.34 pp, H04 vs H03).
- Kalan 4 tur, ≈ 9.5 saat.

**Arıza tablosu:** Bu turda arıza yok; bütün kapılar GEÇTİ ve değişmezler tutuyor. Yalnız tasarım notu (arıza değil): H05 güç beyanında sd varsayımı ölçülen sd'nin altında kaldı (1.64 vs 2.59). Sonraki eşdeğerlik kartlarında muhafazakâr sd kullanılmalı.

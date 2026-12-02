# K3.5 Hata Analizi — tek-pas zero-shot baseline (Ministral 3 8B, MBPP-sanitized VAL 257)

*deney-tahlilci, mod 1 · 2026-10-16 · girdi: `runs/20261016-212910_baseline_s0`, `…213034_s1`, `…213159_s2`, `…213322_s3`,
`…213507_s4` (n=5 seed, 257 problem, n_ornek=1, T=0.2) · betik: `scripts/analiz/hata_analizi.py` · tablo: `sonuclar/hata-kirilim.csv`.
API çağrısı yapılmadı. HumanEval'e dokunulmadı. Kalan oranlar seed başına ort±std; "problem" sayıları 5 seed birleşik.*

Yeniden üretim (K5'te kazanan için `--desen "*_<varyant>_s[0-9]"`):
```powershell
& "$WS\env\.venv\Scripts\python.exe" -I -X utf8 "$WS\scripts\analiz\hata_analizi.py" --ws "$WS" --dokum <yol.jsonl>
```

## 0. Özet: ölçülmüş zayıflıklar

| # | Zayıflık | Ölçüm | Hedefleyen strateji (konu.md) |
|---|---|---|---|
| Z1 | Başarısızlığın büyük kısmı **mantık/assertion** hatası; syntax neredeyse yok | assertion 22.80±0.59 % · runtime 3.74±0.21 % · syntax 0.16±0.21 % · timeout 0.39±0.28 % (başarısızlıkların %84'ü assertion) | 2 (REPL), 5 (sınıflandırma) |
| Z2 | Başarısızlığın **%79.4±2.6**'sı görünür testte de görünüyor; ama **39 problem (%15.2)** 5 örneğin hiçbirinde görünür testi geçmiyor, yani yeniden örnekleme bunlara ulaşamıyor | görünür-fail ∧ gizli-fail 21.48±0.51 %; hep-görünür-fail 39/257 | 2, 3 (döngünün resample'dan **ayrıştığı tek pay**) |
| Z3 | Örnekleme çeşitliliği düşük, resample hızla doyuyor | problemlerin %43.2'sinde 5 seed **birebir aynı kod**; pass@5 (oracle) 0.786; görünür filtreli resample @5 0.770 (+4.1 pp, r=0.15) | eşit bütçe kolu (şef kısıtı 2) |
| Z4 | Görünür geri beslemenin **göremediği** pay | görünür-pass ∧ gizli-fail 5.60±0.81 % / seed; 7 problemde 5 örneğin 5'i de görünürü geçip gizlide kalıyor | 4 (eleştirmen); V-döngü bu payı hedefleyemez |
| Z5 | Assertion geri beslemesi bilgi açısından fakir | görünür AssertionError mesajı **%100 boş** (232/232). Model yalnız assert satırını (girdi + beklenen) görüyor, ürettiği değeri görmüyor | 2, 4 (geri besleme içeriği) |
| Z6 | İsim/imza hatası küçük ama ucuz bir pay | NameError (entry point tanımsız) 1.48±0.17 % / seed (≈3.8 problem); hep-kalan 55 problemin 7'si isim/imza/argüman | 2, 5 (literatürde NameError onarımı ≈%77) |

Kapı (≥2 somut ölçülmüş zayıflık): **GEÇTİ** (6 zayıflık).

## 1. Hata sınıfı kırılımı (gizli değerlendirme = skor)

| sınıf | oran (ort±std, n=5) | problem/seed |
|---|---|---|
| pass | **0.7292 ± 0.0065** | 187.4 |
| assertion_fail | 0.2280 ± 0.0059 | 58.6 |
| runtime_error (toplam) | 0.0374 ± 0.0021 | 9.6 |
| · TypeError | 0.0179 ± 0.0044 | 4.6 |
| · NameError (tamamı entry_point tanımsız) | 0.0148 ± 0.0017 | 3.8 |
| · IndexError / RecursionError / ValueError | 0.0031 / 0.0008 / 0.0008 | <1 |
| syntax_error | 0.0016 ± 0.0021 | 0.4 |
| timeout | 0.0039 ± 0.0028 | 1.0 |

- **Syntax hataları gerçek değil:** 5 seed × 257 = 1285 örnekte 2 syntax hatası var. İkisi de MBPP/440'ta, sağlayıcının
  `finish_reason=error` ile kestiği yanıtlar. 1 örnek de `length` (1024 token) ile kesildi (s2, MBPP/286). Modelin kendi
  ürettiği syntax hatası **0**. Konunun 5. stratejisindeki "syntax" kolu bu modelde boş kalır.
- Timeout'ların çoğu MBPP/260'tan geliyor (veri seti kusuru, §3): model "NSW asal" arıyor, testler NSW sayısı bekliyor ve
  sonsuz döngü oluşuyor.

### 1b. Görünür × gizli (şef kısıtı 1: geri besleme yalnız görünür testten)

| | gizli pass | gizli fail |
|---|---|---|
| **görünür pass** | 0.7292 ± 0.0065 | **0.0560 ± 0.0081** (geri beslemenin göremediği) |
| **görünür fail** | 0.0000 (MBPP'de beklenen; sızıntı yok) | **0.2148 ± 0.0051** (geri beslemenin görebildiği) |

- **Görünür-fail oranı = 0.215**, yani görünür-test geri beslemesinin teorik kurtarma tavanı. Başarısızlıkların
  **%79.4 ± 2.6**'sı görünür. Tek örnekten kusursuz V-onarımın tavanı 1 − 0.056 = **0.944**.
- Görünür testteki hata türleri (5 seed toplam 276 görünür-fail örnek): AssertionError 232 (%84.1), NameError 19,
  TypeError 18, Timeout 3, SyntaxError 2, ValueError 1, RecursionError 1. Geri beslemeye gidecek mesajların büyük kısmı
  assertion. Bu assertion'ların **hepsinde** `hata_mesaji` boş (Z5).
- Görünür-pass ∧ gizli-fail payının sınıfları: assertion 4.75 %, runtime 0.70 %, timeout 0.16 %.
- Gizli assertion hatalarında ortalama gizli test geçme oranı **0.229 ± 0.005**. Bunların **%53.6**'sı 3 testin hiçbirini
  geçmiyor. Yani "yakın ıska" az; hataların çoğu yanlış yorumlanmış spesifikasyon (§3).

## 2. Seed'ler arası tutarlılık, pass@k, eşit bütçeli resample

**Problem başına 5 seed'de gizli testi geçen sayısı c:**

| c | 0 (hep kalan) | 1 | 2 | 3 | 4 | 5 (hep geçen) |
|---|---|---|---|---|---|---|
| problem | **55** | 11 | 5 | 3 | 8 | **175** |

- Yalnız **27 problem (%10.5)** "bazen geçiyor". Resample'ın kazanç devşirebileceği pay bu kadar.
- Hep kalan 55 problemin **39**'unda görünür test 5 örnekte de kalıyor; **16**'sında en az bir örnek görünürü geçiyor
  (bunların 7'sinde 5/5).
- Çeşitlilik (Z3): 5 seed'de birebir aynı kod üretilen problemlerin payı tümünde **%43.2**, hep-geçenlerde %54.9,
  hep-kalanlarda %27.3, bazen-geçenlerde %0. Farklı kod sayısı ortalaması 2.14. T=0.2 dar bir dağılım veriyor.
  R5 ihlali yok: seed'ler farklı skor veriyor (0.7237–0.7393) ve bazen-geçenlerin hepsinde kodlar farklı.

**pass@k (Chen 2021 tarafsız kestirici, `ortak/metrik.pass_at_k`, n=5) ve görünür-test filtreli resample.** Filtreli
resample şöyle hesaplandı: 5! permütasyon üzerinden kesin beklenti; ilk k örnekten görünür testi geçen ilki seçilir;
görünür geçince örnekleme durur.

| bütçe k (en fazla çağrı) | pass@k (oracle seçim, üst sınır) | **resample + görünür filtre** (dağıtılabilir) | ort. çağrı/problem | Δ vs tek-pas | r = Δ/(1−p0) |
|---|---|---|---|---|---|
| 1 | 0.7292 | 0.7292 | 1.000 | — | — |
| 2 | 0.7533 | **0.7498** | 1.215 | +2.06 pp | 0.076 |
| 3 | 0.7669 | **0.7593** | 1.398 | +3.01 pp | 0.111 |
| 4 | 0.7774 | **0.7655** | 1.566 | +3.62 pp | 0.134 |
| 5 | 0.7860 | **0.7702** | 1.725 | +4.10 pp | 0.151 |

- Filtre seçim kaybı @5: pass@5 − filtre = **1.58 pp**. Görünürü geçen ama gizlide kalan örnek seçiliyor (Z4'ün
  resample'daki karşılığı).
- **Eşit bütçe eşlemesi:** k düzeltme turlu döngü en fazla k+1 çağrı kullanır, görünür geçince durur (resample+filtre de
  öyle). Kıyas noktaları: döngü k=1 ↔ filtre@2 = **0.750**; döngü k=4 ↔ filtre@5 = **0.770**. Döngü k=5 ↔ filtre@6 ölçülmedi
  (5 seed var). Eğriden ~0.773–0.775 dolayı **tahmin edilir; ölçüm değildir**.
- **Token eşitliğinde resample daha avantajlı.** Onarım çağrısının girdisi prompt + önceki kod + hata iletisi içerir
  (baseline girdi 149 token + çıktı ~61). Kaba tahminle onarım çağrısı resample çağrısından ~1.3–1.5× pahalı (**tahmin**).
  Token-eşit kıyasta resample'a daha çok örnek düşer. M7 gereği iki eşleme de (çağrı-eşit ve token-eşit) raporlanmalı.
- Literatürle uyum (D): filtre@5 r=0.15 değeri literatür-cipa §4.M M3b ile tutarlı. Orada 8B'de resample oracle r=0.39
  bildiriliyor ama T=0.8'de; T=0.2'nin düşük çeşitliliği r'yi düşürüyor (Z3).

### 2d. Alt-grup ve uzunluk
- Prompt uzunluğu tersilleri (39–69 / 69–91 / 91–252 karakter): pass@1 0.737 / 0.726 / 0.726. **Uzunluk etkisi yok.**
- `test_imports` dolu (math.isclose kayan nokta testleri, n=13): pass@1 **0.554 ± 0.034** (genel 0.729). Küçük n, zayıf
  sinyal. Bu 13 problemin 5'i hep-kalan listesinde.
- Çıktı uzunluğu: başarısız örnekler ortalama **91.4** çıktı token'ı, başarılılar **49.8** token. Uzun ve karmaşık
  çözüm başarısızlıkla ilişkili.

## 3. Hep kalan 55 problemin nitel kodlaması (tamamı; elle, prompt + test_list + canonical + 5 örnek)

| neden | n | görünür hiç geçmeyen | örnekler (kısa gerekçe) |
|---|---|---|---|
| **Belirtilmemiş konvansiyon** (test, ifadede olmayan bir kural taşıyor) | 16 | 11 | 310 boşlukları atma; 442 `round(…,2)`; 400/237 sırasız tuple eşitliği; 87 birleştirmede ilk-sözlük-kazanır; 431 ortak eleman yoksa `None`; 83 a=1 kodlaması; 295 sayının kendisi hariç bölenler; 434 alt dizgi eşleşmesi |
| **Algoritma / alan bilgisi** | 10 | 6 | 125 Kadane sıfırlama eksik; 268 yıldız sayısı formülü; 448 Perrin başlangıç değerleri (3,0,2); 103 Euler sayısı yinelemesi; 245 bitonik DP; 300 kombinatorik formül |
| **Veri seti kusuru** (test/canonical ifadeyle çelişiyor) | 11 | 9 | 443 "en büyük negatif" → en küçük bekleniyor; 461 canonical'da `return` döngü içinde ('PYthon'→1); 468 "alt dizi" ama canonical bitişik; 248 "n−1" ama H(n); 260 "NSW asal" ama NSW sayısı; 430 geçersiz doğrultman formülü; 102/411 "camel" ama PascalCase; 229 "sıra korunur" ama canonical takas sırası; 143 `([9,…])` tuple değil liste; 438 hatalı canonical koşulu |
| **Spesifikasyonu yanlış okuma** (ifade açık) | 9 | 8 | 79 tek/çift ters; 450 `>=` yerine `==`; 137 sıfır/toplam yerine sıfır/sıfır-olmayan; 108 girdilerin sıralı olduğu varsayımı; 255 `product` yerine `combinations_with_replacement` (görünür n=1 bunu ayırt edemiyor); 415 en büyük iki eleman yerine en büyük çarpım |
| **İsim / imza / argüman anlamı** | 7 | 5 | 233 ve 115 veri setindeki yazım hatalı ismi (`lateralsuface`, `empty_dit`) model "düzeltiyor" → NameError; 59/279 isim **ve** formül yanlış; 126 entry point `sum` yerleşik `sum`'ı gölgeliyor → TypeError; 286/228 argüman sırası/anlamı yanlış |
| **Gizli kenar durum** | 2 | 0 | 398 iç içe liste ve dizgi elemanı; 407 daha büyük sayı yoksa `False` |

Çıkarımlar:
- 55 problemin **11'i (%4.3 VAL) veri seti kusuru**. Bunların 9'unda görünür test kusurlu beklentiyi açıkça gösteriyor
  (ör. 443'te −6 bekleniyor). V-döngü bu problemleri "teste uydurarak" çözebilir. Bu meşru (görünür test spesifikasyonun
  parçası), ama kazanç makalede "veri seti konvansiyonlarına uyum" diye ayrıca etiketlenmeli. Kalan 2 kusur (143, 438)
  görünür testte görünmüyor ve hiçbir V-yöntemi bunları çözemez.
- **Belirtilmemiş konvansiyon + veri seti kusuru = 27/55.** Hep-kalanların yarısı modelin "yanlış bildiği" değil, testin
  ifadeden fazlasını istediği problemler. Görünür assert'in somut girdi→beklenen çifti bu problemlerde tek bilgi kaynağı.
  Bu yüzden Z5 (geri bildirimde üretilen değerin eksik olması) burada doğrudan önemli.
- Saf eleştirmenin (yürütmesiz) hedefleyebileceği "spesifikasyonu yanlış okuma" payı 9 problem. Bunların 8'i görünür
  testte zaten yakalanıyor, yani eleştirmenin REPL'e üstünlük sağlayabileceği alan dar.

## 4. Maliyet profili (M7 tabanı)

| metrik | ort ± std (n=5) |
|---|---|
| çağrı/problem | 1.000 |
| token/problem (girdi + çıktı) | **210.2 ± 2.3** (girdi 149.1 sabit, çıktı 61.1 ± 2.3) |
| toplam token/seed | girdi 38 311 · çıktı 15 699 ± 579 |
| ort. API gecikmesi | **1.09 ± 0.12 s**/çağrı |
| duvar süresi | 92.3 ± 11.8 s/seed (0.36 s/problem, 8 işçi) |
| kesik yanıt | 1 `length` + 2 `error` / 1285 örnek |

- Duvar süresi hız sınırlayıcıya bağlı, model özelliği değil. İstekler arası ≥0.4 s: 197 API çağrısı × 0.4 ≈ 79 s ölçülen
  84 s'ye yakın, 257 × 0.4 ≈ 103 s ölçülen 105 s'ye yakın. Bu yüzden s0 ile s1 (84.1 s) ve s3 ile s4 (105.2 s) birebir
  aynı süreyi veriyor (s0–s2'nin ilk 60 problemi önbellekten geldi). Süre karşılaştırması yerine **çağrı ve token**
  ikincil metrik olmalı.
- 5 seed toplam ≈270k token, liste fiyatıyla ($0.15/M) ≈ $0.04. Bütçe (~10 USD) bağlayıcı değil, darboğaz hız sınırı.

## 5. Strateji listesine bağlama: hedeflenebilir hata payı

p0 = 0.729, 1 − p0 = 0.271 (≈69.6 problem/seed başarısız).

| Strateji (konu.md) | Hedeflediği ölçülmüş pay | Eşit bütçede resample'ın zaten aldığı | Döngünün ayrışabileceği pay | Not / risk |
|---|---|---|---|---|
| **2. REPL hata geri beslemesi (V)** | görünür-fail **21.5 %** (55.2 problem/seed). Tavan 0.944 | filtre@2 +2.06 pp (k=1 eşdeğeri), filtre@5 +4.10 pp. Bunlar "bazen geçen" 27 problemden geliyor | **hep-görünür-fail 39 problem = %15.2.** Resample'ın hiç ulaşamadığı, yalnız geri beslemenin ulaşabildiği pay | Literatür r_V 0.07–0.29 → Δ +1.9…+7.9 pp. Resample'ı geçmek için k=1'de r>0.076, k≤4'te r>0.151 gerekir. 39'un 9'u veri seti kusuru, 11'i konvansiyon |
| **3. k taraması 1→5** | aynı pay. Tur başına artış | filtre eğrisi tur başına +2.06 / +0.95 / +0.62 / +0.47 pp | — | Resample eğrisi de azalan getirili. Döngü eğrisi bunun **üstünde** kalmalı. k=5 için eşit-bütçe noktası (filtre@6) ölçülmedi; varyant koşumunda seed+100000·j örnekleriyle ölçülmeli |
| **4. Eleştirmen vs saf hata mesajı** | (a) görünür-pass ∧ gizli-fail **5.6 %**: V-döngünün kör noktası; (b) içerik: assertion iletisinin %100'ü boş | filtre kaybı 1.58 pp (resample de bu payda yanılıyor) | 7 problemde (2.7 %) 5/5 görünür-pass gizli-fail. Eleştirmen ancak burada ek değer üretebilir | Literatür: yürütmesiz eleştirmen ≈0; eleştirmen + hata iletisi 0…+2 pp. "Spesifikasyonu yanlış okuma" payı küçük (9 problem). Eleştirmen gizli teste erişmemeli |
| **5. Hata sınıflandırması** | assertion 22.8 % · runtime 3.7 % (TypeError 1.8, NameError 1.5) · syntax 0.16 % (gerçekte 0) · timeout 0.39 % | runtime/NameError hataları bazen-geçen problemlerde resample'la kısmen düzeliyor | NameError 3.8 problem/seed. Bunun 2–3'ü yalnız yeniden adlandırma istiyor | Sınıf-başına onarım oranı (M5 sıralama hipotezi NameError > Syntax > Assertion) syntax'ta **ölçülemez** (n≈0). Kart yalnız NameError/TypeError ile assertion kıyasına daraltılmalı |

## 6. Hipotez tasarımcısı için hedeflenebilir hata payı özeti

1. **Resample'a kapalı, geri beslemeye açık pay: 39 problem (%15.2).** 5 örneğin hiçbiri görünür testi geçmiyor.
   Eşit bütçeli resample+filtre buradan **0** alır. V-döngünün resample'ı geçme iddiası yalnız bu paydan gelebilir.
   Eşik: k=1'de r>0.076 (>0.750), k≤4'te r>0.151 (>0.770).
2. **Eşit bütçe çubuğu (ücretsiz, ölçülmüş):** filtre@2 = 0.750, filtre@5 = 0.770, oracle pass@5 = 0.786.
   Çeşitlilik düşük (%43 problemde 5 seed aynı kod), yani resample bu modelde ve T=0.2'de zayıf bir rakip. V-döngü pass@5
   oracle'ı (0.786) geçerse M3b dikkat kuralı tetiklenir: sızıntı denetimi.
3. **Geri besleme içeriği kaldıracı (Z5):** başarısızlıkların %84'ü assertion ve iletilerin %100'ü boş. 27/55
   hep-kalan problem ifadede olmayan konvansiyon ya da veri seti kusuru taşıyor. "Üretilen değer ≠ beklenen" bilgisini
   ekleyen tek değişkenli bir kart yalnız görünür testten gelir, dolayısıyla meşru. Kart, geri besleme metninin içeriğini
   tek değişken olarak almalı.
4. **Ucuz pay (NameError):** 1.48 %/seed (≈3.8 problem). Literatürde onarım oranı ≈%77, buna göre beklenti ≈+1 pp.
   Sınıf-başına onarım oranı kartında syntax kolu boş (gerçek syntax hatası 0). Kıyas NameError/TypeError ile assertion
   arasında yapılmalı.
5. **Kör nokta (eleştirmen kartının alanı):** görünür-pass ∧ gizli-fail 5.6 %/seed. 7 problemde (%2.7) beş örneğin
   beşi de görünürü geçiyor. V-döngü buna dokunamaz. Eleştirmenin ek kazanç beklentisi bu payla sınırlı (≤ ~+2 pp,
   literatürle uyumlu). 2 veri seti kusuru (143, 438) hiçbir V-yöntemle çözülemez.

## 7. Kırmızı bayrak / S-D-I notları
- **S:** sızıntı yok (görünür-fail ∧ gizli-pass = 0, 5/5 seed). Seed bağlı (R5). Sandbox ile sınıf sayımları
  `hata_ozeti.json` ile tutarlı.
- **D:** baseline replikasyon kapısında SARI (şef kabulü). Hata profili literatürle uyumlu: assertion baskın
  (Arimbur 2026, literatur-cipa §4 M5).
- **I:** (i) 2 `finish_reason=error` ve 1 `length` örneği başarısız sayıldı. Varyantlarda sağlayıcı hatası yeniden
  denenip baseline'da denenmezse asimetri oluşur; tüm kollarda aynı politika uygulanmalı. (ii) Veri seti kusurlu 11
  problemde döngünün kazancı "teste uyum" niteliğinde; makalede ayrı raporlanmalı. (iii) Duvar süresi hız
  sınırlayıcıya bağlı; süre bedeli yerine çağrı ve token raporlanmalı.
- Kırmızı bayrak: **0**.

## 8. Önce/sonra (baseline → H04, kazanan)

*deney-yurutucu · 2026-10-18 · API çağrısı yok. Baseline satırları `hata-kirilim.csv`'den (varsayılan desen
`*_baseline_s[0-9]`, §başlık komutu). H04 satırları aynı betikle: `--desen "20261018-15*_H04_repl_k5_deger_s?"
--cikti sonuclar/hata-kirilim-H04.csv` → `runs/20261018-151746 / 151956 / 152058 / 152314 / 152537_H04_repl_k5_deger_s0–s4`.*

**Okuma notu (betik değiştirilmedi).** Döngü kollarının `problemler.jsonl` kaydında `cikarim`, `finish_reason`, `usage`
alanları yok; betik bu yüzden doğrudan `KeyError: 'cikarim'` verdi. Betik, scratchpad'deki bir sarmalayıcıyla koşuldu. Sarmalayıcı
yalnız eksik alanları doldurdu: `finish_reason` son denemeden, `usage.completion_tokens` denemelerin `token_cikti` toplamından,
`cikarim = {}`. Sonuç olarak H04 CSV'sinde üç satır baseline ile kıyaslanamaz:
`NameError&entry_point_tanimsiz` (ölçülemedi, 0 yazıyor), `assertion: hata_mesaji bos payi` (nihai görünür kaydın alanı; H04'ün
değer satırı ayrı probdan geliyor) ve `2_resample_gorunur_filtre` (seed'ler arası yeniden seçim, H04 için anlamsız).
`3_hep_kalan_nitel` sayıları baseline'ın 55'lik listesini sayar. H04'ün 28 hep-kalanının hepsi bu listede (KODLANMAMIS satırı yok).

### 8.1 Val (MBPP-sanitized 257; ort ± std, n=5)

| sınıf / pay | baseline | H04 | fark |
|---|---|---|---|
| pass | 0.7292 ± 0.0065 | 0.8389 ± 0.0090 | +0.1097 |
| assertion_fail | 0.2280 ± 0.0059 | 0.1471 ± 0.0111 | −0.0809 |
| runtime_error | 0.0374 ± 0.0021 | 0.0093 ± 0.0021 | −0.0281 (%75 azalma) |
| · NameError | 0.0148 ± 0.0017 | 0.0008 ± 0.0017 | −0.0140 |
| · TypeError | 0.0179 ± 0.0044 | 0.0054 ± 0.0021 | −0.0125 |
| syntax_error | 0.0016 ± 0.0021 | 0.0008 ± 0.0017 | −0.0008 |
| timeout | 0.0039 ± 0.0028 | 0.0039 ± 0.0028 | 0 |
| **görünür-fail ∧ gizli-fail** (döngünün gördüğü) | 0.2148 ± 0.0051 | 0.0685 ± 0.0136 | −0.1463 |
| **görünür-geç ∧ gizli-kal** (kör nokta) | 0.0560 ± 0.0081 | 0.0926 ± 0.0127 | **+0.0366** |
| · içinde assertion / runtime / timeout | 0.0475 / 0.0070 / 0.0016 | 0.0840 / 0.0070 / 0.0016 | yalnız assertion büyüdü |
| gizli-geç ∧ görünür-kal | 0 | 0 | — |
| görünür-fail payı / tüm gizli-fail | 0.7935 ± 0.0260 | 0.4246 ± 0.0786 | −0.369 |
| hep-kalan problem (5/5 seed gizli-fail) | 55 | 28 | −27 |
| · görünür testi hiç geçmeyen | 39 | 6 | −33 |
| · en az bir seed görünürü geçen | 16 | 22 | +6 |
| assertion_fail'de ort. geçen gizli test oranı | 0.2287 ± 0.0050 | 0.3572 ± 0.0483 | kalan hatalar "yakın ıska"ya kaydı |
| token/problem · çağrı/problem | 210.2 · 1.000 | 889.8 · 1.634 | ×4.2 · +0.63 |

- Döngü görünür-fail kütlesini üçte birin altına indiriyor (0.215 → 0.069). Kalan hatanın çoğu artık kör noktada:
  gizli-fail'lerin yalnız %42'si görünür testte görünüyor (baseline %79).
- Kör nokta 0.056 → 0.093. Artışın tamamı assertion sınıfında. Bu, görünürü onarılıp gizlide kalan koddur (uydurma).
  Runtime ve timeout kör noktası değişmedi (tahlil-tur2 §6 ile aynı değerler).
- Runtime hataları %75 azaldı. Kalan kütle neredeyse tümüyle mantık/assertion.

### 8.2 Test (HumanEval 164; bilgi amaçlı, betik koşulamadı)

`hata_analizi.py` test koşumlarını **okuyamıyor**: veri tablosunu sabit olarak `data/mbpp_sanitized/test.jsonl`'dan alıyor
(HumanEval task_id'leri için `veri[t]` KeyError) ve K5-baseline kayıtlarında görünür testi olmayan 35 problemde
`gorunur_gecti: null` var. Bu yüzden `hata-kirilim-test-H04.csv` ve `hata-kirilim-test-baseline.csv` **üretilmedi**. Aşağıdaki
oranlar betikten değil, koşumların `test_kilitli.json` dosyalarından (ort ± std, n=5) ve `karar.md`'den aynen alındı.

| sınıf / pay | K5-baseline | K5-H04 | kaynak |
|---|---|---|---|
| pass | 0.8244 ± 0.0067 | 0.8720 ± 0.0161 | `test_kilitli.json` |
| assertion_fail | 0.1598 ± 0.0051 | 0.1183 ± 0.0147 | `test_assertion_orani` |
| runtime_error | 0.0159 ± 0.0033 | 0.0098 ± 0.0033 | `test_runtime_orani` |
| syntax_error / timeout | 0 / 0 | 0 / 0 | `test_syntax_orani`, `test_timeout_orani` |
| görünür-fail (ilk pas → nihai) | 54/820 = 0.0659 (10.8/seed) | 11/820 = 0.0134 (2/1/4/2/2) | `karar.md` §4.3; H04 = 164 × (1 − `test_gorunur_pass`) |
| görünür-geç ∧ gizli-kal, görünür testi olan 129 problemde | 7.6/seed | 8.4/seed (+0.8 = uydurma 4/43) | `karar.md` §1.2 |
| görünür testi olmayan 35 problemdeki hata | 10.4/seed | 10.4/seed (yok grubu Δ = 0) | `karar.md` §4.3, §1.1 |
| gizli-geç ∧ görünür-kal | 0 (düzeltilmiş; JSON 23–26 sayaç artefaktı) | 0 | `karar.md` §1.2 |

- Testte de aynı desen var: assertion −4.2 pp, runtime −0.6 pp; görünür-fail havuzu yaklaşık beşte bire iniyor.
- Fark şu: testte görünür-fail havuzu baştan küçük (val 0.215, test 0.066) ve kalan hatanın %36'sı görünür testi olmayan
  35 problemde. Döngü bu paya dokunmuyor (`karar.md` §4.3, π 0.79 → 0.375).

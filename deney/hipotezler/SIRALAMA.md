# Hipotez Sıralaması — Tur 1 (K4a)

*hipotez-tasarimcisi · 2026-10-17 · girdi: `konu.md` (strateji 1–5 ve şef kısıtları 1–4), `sonuclar/hata-analizi.md` ve
`hata-kirilim.csv`, `notlar/literatur-cipa.md` §4/§4.M, `sonuclar/replikasyon.md` (SARI kabul), `rakip/KURULUM.md`,
`scripts/ortak/*`. Kapanmış kart yok, leaderboard yok (ilk tur). Bütçe: ≤6 tur, tur başına ≤3 kart, ücretsiz API (ölçülen
188 istek/dk; istemci ≤150).*

## 1. Bu turun kartları ve öncelik

Öncelik = E[kazanç] × P(TUT) / maliyet. E[kazanç] kartın **karar kıyasına** göre alınır: eşit-bütçe kolu ya da ebeveyn.
Kazanç pp cinsinden. Maliyet göreli: H01 = 1.0 (döngü ve resample betikleri sıfırdan yazılıyor, ≈ 550 canlı çağrı).

| sıra | kart | hedeflenen ölçülmüş hata payı | karar kıyası | E[Δ] (pp) | P(TUT) | maliyet | skor | protokol/veri değişikliği |
|---|---|---|---|---|---|---|---|---|
| 1 | **H01** REPL traceback, k=1 | görünür-fail 21.5 %/seed; ayrışma payı 39 problem (15.2 %) | `baseline_resample` (filtre@2 ≈ 0.750) | +1.5 | 0.55 | 1.0 | **0.83** | yok |
| 2 | **H02** üretilen vs beklenen değer, k=1 | görünür assertion-fail 18.1 %/seed (iletilerin 232/232'si boş) | `H01_repl_k1` | +1.0 | 0.40 | 0.5 | **0.80** | yok |
| 3 | **H03** k_max 1→5 | H01 sonrası kalan görünür-fail; konu hedefi olan k-eğrisi | `baseline_resample6` + Δ vs H01 ≥ 1 pp | +0.5 | 0.35 | 0.7 | **0.25** | yok |

**Neden bu sıra:**
- **H01 önce.** En büyük, en doğrudan ölçülmüş hata kütlesini hedefliyor (görünür-fail 0.215). Makalenin ana iddiası ("görünür
  test geri beslemesi eşit bütçede örneklemeyi geçer mi") bu karttır. H02 ve H03 onun altyapısını (döngü betiği, resample kolu)
  kullanır.
  - P(TUT) 0.55 olarak alındı. Bunu yukarı çeken: resample bu modelde ve T=0.2'de ölçülmüş biçimde zayıf (Z3: problemlerin
    %43'ünde 5 seed aynı kod; @2'de r=0.076). Döngünün ulaşabildiği ama resample'ın ulaşamadığı 39 problem var.
  - Aşağı çeken: literatürde 8B'de eşit bütçede resample ≥ onarım (Arimbur M3b) ve assertion iletisi boş (Z5).
- **H02 ikinci.** Skoru H01'e çok yakın, maliyeti yarısı. Hata analizinin en özgül bulgusunu (Z5) tek değişkenle hedefliyor, bu
  yüzden makale katkısı açısından en ayırt edici kart. P düşük, çünkü beklenen +1 pp n=5 seed'de p<0.05 için sınırda (güç beyanı
  kartta).
- **H03 üçüncü.** Eşit bütçede kazanma olasılığı en düşük kart, çünkü literatürde döngü ile resample arasındaki fark k ile
  daralıyor. Yine de konu kartının açık hedefi olan "döngü sayısı–kazanç eğrisi"ni ve bunun resample eğrisiyle eşit bütçeli
  kıyasını TUT/ÖLDÜR sonucundan bağımsız olarak üretiyor. Prefix özelliği sayesinde k=1..5 ve n=1..6 eğrileri iki koşumdan çıkıyor.
  Marjinal maliyet düşük (≈1500 çağrı, ~10 dk API).
- **Üçü aynı turda koşulur.** H02 ve H03 ön-kayıtlı ebeveynleri H01'e göre ölçülür. H01'in TUT almasını beklemek bir tur harcatır
  (bütçe 6 tur). Kartların karar kuralları H01'in sonucundan bağımsız yazıldı.

**Kapanmış / öldürülmüş kart:** yok (ilk tur).

## 2. Bu tura alınmayanlar (sonraki 4a için not, gerekçeli)

| aday | neden şimdi değil | ne zaman / koşul |
|---|---|---|
| **Eleştirmen ajanı vs saf hata mesajı** (strateji 4) | Hedef pay küçük. Görünür-pass ∧ gizli-fail 5.6 %/seed; 5/5 örnekte görünürü geçen yalnız 7 problem. Çıpa M4: ek kazanç 0…+2 pp; yürütmesiz eleştirmen ≈0. Görünür-pass örneklere de çağrı harcar (problemlerin ~%78'i). Eşit-bütçe resample kolu bu yüzden büyür, kart pahalılaşır | Tur 2–3. Yalnız H01 veya H02 TUT alırsa, eleştirmen + hata iletisi biçiminde. Kör noktayı (5.6 %) hedefleyen kart ayrı yazılır |
| **Hata sınıfı başına onarım oranları** (strateji 5) | Manipülasyon değil, analiz. H01/H03'ün ikincil metriklerinden (`val_onarim_orani_{assertion,nameerror,typeerror,diger}`) koşumsuz çıkar. Syntax kolu ölçülemez (gerçek syntax hatası 0) | Tahlilci, tur 1 tahlilinde (4c) |
| **Resample kolu T=0.8** (daha güçlü eşit-bütçe kontrolü) | Hakemin "T=0.2 resample saman adam" itirazına karşı en önemli kontrol. Z3 düşük çeşitliliği ölçtü; Arimbur'da resample T=0.8'de r=0.39. Ama yalnız kontrol kolunun örnekleme protokolünü değiştirir ("tüm kollar aynı T" kuralı) → **KULLANICI ONAYI GEREKİR** | Tur 2. H01 veya H03 resample'ı geçerse zorunlu dayanıklılık kartı: `baseline_resample_T08` (yalnız ek kontrol; ana karşılaştırma T=0.2 kalır) |
| **Oracle geri besleme üst sınır kolu** | Gizli testle geri besleme (şef kısıtı 1). Yalnız etiketli üst sınır olarak raporlanabilir, ana iddiaya giremez → **KULLANICI ONAYI GEREKİR** | İsteğe bağlı, tur 3+. Beklenti: çıpa §4.M, r 0.25–0.83 |
| **"Fresh start" geçmiş politikası** | H03'ün ablasyonu. Tek değişken kuralı nedeniyle H03'ten sonra gelir | H03 TUT alırsa |
| **Birleşim H02 içeriği × k*** | M2: yalnız iki bileşen de tek başına TUT alırsa, açık "birleşim" kartı olarak | Tur 2+ |
| A8/A9 son itme (ör. görünür-filtreli çoğunluk oyu) | Ucuz-kesin aile. Makale katkısı değil | Son tur |

## 3. Kuyruk beklenti kuralı önerileri (`kuyruk/<ad>.beklenti.json`, şef yazar; koşumdan ÖNCE)

Genel notlar:
- **Referans kolu.** `beklenti_kontrol.py` yalnız aynı kuyruk ve aynı aşamanın koşumlarını görür. Bu yüzden aşama 1–2'ye
  önbellekten gelen bir referans baseline kolu eklenir (0 canlı çağrı). Aşama 3'te baseline yeniden koşulmaz: `baseline` adıyla
  K3 koşumlarına karışırdı. "H ≥ baseline" değişmezi aşama 3'te `val_ilk_pas_eslesme_orani` ile denetlenir.
- **`sure_orani`.** Referansı canlı çağrı yapan resample koludur. Önbellekten gelen baseline'ın süresi anlamsızdır
  (hata-analizi §4).
- **`ikincil_aralik`.** Bu kurallar tüm koşumlara uygulanır. Metriği yazmayan koşum atlanır.
- **`kollar_farkli` yalnız aşama 3'te.** Ön-uçuşta (60 problem, ~13 görünür-fail/seed) iki döngü kolu ya da döngü ile ebeveyni,
  üç seed'de de tesadüfen aynı skoru verebilir. Kural bu yüzden sahte İHLAL üretirdi. Ön-uçuşta yerine mekanik kanıt aranır:
  - `val_ek_cagri_sayisi` ≥ 1: ilk pastan sonra en az bir çağrı yapıldı (yalnız döngü ve resample kolları yazar).
  - `val_h02_deger_kapsami` ≥ 0.80: H02'nin değer satırları gerçekten üretildi.
- 1 − p0 = 0.2708 (p0 = 0.72916, K3, n=5). Alt sınırlar yuvarlama payıyla 0.729 yazıldı.

### 3a. Kuyruk `tur1`: kollar `baseline_resample`, `H01_repl_k1`, `H02_repl_k1_deger` (+ aşama 1–2'de `baseline-t1`)
```json
{
  "metrik": "val_pass1", "yon": "max",
  "asama": {
    "1": {"aciklama": "DUMAN --limit 10, s0", "kurallar": [
      {"tur": "sonlu"},
      {"tur": "aralik", "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı"},
      {"tur": "min_kosum", "n": 4},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0}
    ]},
    "2": {"aciklama": "ÖN-UÇUŞ --limit 60, s0-2, bütün kollar", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"},
      {"tur": "aralik", "varyant": "baseline-t1-onucus", "alt": "<K3 baseline-onucus ort - 0.0005>", "ust": "<K3 baseline-onucus ort + 0.0005>",
       "kaynak": "K3 baseline-onucus (aynı 60 problem, s0-2); llm_istemci önbellek determinizmi (aynı istek = aynı yanıt)"},
      {"tur": "yon_vs", "varyant": "H01_repl_k1-onucus", "referans": "baseline-t1-onucus", "beklenen": "+", "en_az": 0.0},
      {"tur": "yon_vs", "varyant": "H02_repl_k1_deger-onucus", "referans": "baseline-t1-onucus", "beklenen": "+", "en_az": 0.0},
      {"tur": "yon_vs", "varyant": "baseline_resample-onucus", "referans": "baseline-t1-onucus", "beklenen": "+", "en_az": 0.0},
      {"tur": "tavan", "varyant": "H01_repl_k1-onucus", "referans": "baseline-t1-onucus", "en_cok": 0.108,
       "kaynak": "r_tavan 0.40 x 0.2708; en yüksek V r=0.35 (Zhong 2024 LDB Tab.1 GPT-3.5 HE), 8B oracle R1 r=0.25 (Arimbur 2026)"},
      {"tur": "tavan", "varyant": "H02_repl_k1_deger-onucus", "referans": "baseline-t1-onucus", "en_cok": 0.108, "kaynak": "H01 ile aynı"},
      {"tur": "tavan", "varyant": "H01_repl_k1-onucus", "referans": "baseline_resample-onucus", "en_cok": 0.08,
       "kaynak": "literatur-cipa §4.M M3b: V-döngü − resample > +8 pp görülmemiş"},
      {"tur": "tavan", "varyant": "H02_repl_k1_deger-onucus", "referans": "H01_repl_k1-onucus", "en_cok": 0.04,
       "kaynak": "Self-Debugging Tab.2c MBPP UT−Simple max r=0.066 (GPT-4) x ~2.2"},
      {"tur": "sure_orani", "referans": "baseline_resample-onucus", "en_cok": 3.0},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 1.5},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_eslesme_orani", "alt": 0.98, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_h02_deger_kapsami", "alt": 0.80, "ust": 1.0}
    ]},
    "3": {"aciklama": "TAM 257 x s0-4", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}, {"tur": "min_kosum", "n": 15},
      {"tur": "aralik", "varyant": "baseline_resample", "alt": 0.738, "ust": 0.762,
       "kaynak": "hata-analizi §2 filtre@2 = 0.7498 (5! permütasyon beklentisi); ±~4 SE (seed std 0.0065/√5)"},
      {"tur": "aralik", "varyant": "H01_repl_k1", "alt": 0.729, "ust": 0.837, "kaynak": "alt: yapı gereği ≥ baseline (K3 0.72916); üst: r_tavan 0.40 x 0.2708"},
      {"tur": "aralik", "varyant": "H02_repl_k1_deger", "alt": 0.729, "ust": 0.837, "kaynak": "aynı"},
      {"tur": "tavan", "varyant": "H01_repl_k1", "referans": "baseline_resample", "en_cok": 0.08, "kaynak": "literatur-cipa §4.M M3b"},
      {"tur": "tavan", "varyant": "H02_repl_k1_deger", "referans": "baseline_resample", "en_cok": 0.08, "kaynak": "literatur-cipa §4.M M3b"},
      {"tur": "tavan", "varyant": "H02_repl_k1_deger", "referans": "H01_repl_k1", "en_cok": 0.04, "kaynak": "Self-Debugging Tab.2c UT−Simple max r=0.066 x ~2.2"},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 1.4},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_eslesme_orani", "alt": 0.99, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_h02_deger_kapsami", "alt": 0.80, "ust": 1.0}
    ]}
  }
}
```
Not: aşama 2'deki `yon_vs ... en_az 0.0` kuralları ve aşama 3'teki 0.729 alt sınırı bilimsel bir beklenti değil,
**yapısal değişmezdir**. Döngü ve resample yalnız zaten gizli-fail olan örneklere dokunur. İhlal, ilk pasın baseline'dan
saptığını gösterir (önbellek/şablon/seed kusuru). Bilimsel karar kuyrukta değil, kartlardaki öldürme kuralıyla 4c'de verilir.

### 3b. Kuyruk `tur1-k`: kollar `baseline_resample6`, `H03_repl_k5` (+ aşama 1–2'de `baseline-t1k`)
```json
{
  "metrik": "val_pass1", "yon": "max",
  "asama": {
    "1": {"aciklama": "DUMAN --limit 10, s0", "kurallar": [
      {"tur": "sonlu"}, {"tur": "aralik", "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı"}, {"tur": "min_kosum", "n": 3},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0}
    ]},
    "2": {"aciklama": "ÖN-UÇUŞ --limit 60, s0-2", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"},
      {"tur": "aralik", "varyant": "baseline-t1k-onucus", "alt": "<K3 baseline-onucus ort - 0.0005>", "ust": "<K3 baseline-onucus ort + 0.0005>",
       "kaynak": "K3 baseline-onucus; önbellek determinizmi"},
      {"tur": "yon_vs", "varyant": "H03_repl_k5-onucus", "referans": "baseline-t1k-onucus", "beklenen": "+", "en_az": 0.0},
      {"tur": "yon_vs", "varyant": "baseline_resample6-onucus", "referans": "baseline-t1k-onucus", "beklenen": "+", "en_az": 0.0},
      {"tur": "tavan", "varyant": "H03_repl_k5-onucus", "referans": "baseline-t1k-onucus", "en_cok": 0.149,
       "kaynak": "r_tavan 0.55 x 0.2708; 1.5 x Arimbur 2026 Llama-3.1-8B MBPP-san oracle R4 r=0.36"},
      {"tur": "tavan", "varyant": "H03_repl_k5-onucus", "referans": "baseline_resample6-onucus", "en_cok": 0.08, "kaynak": "literatur-cipa §4.M M3b"},
      {"tur": "sure_orani", "referans": "baseline_resample6-onucus", "en_cok": 3.0},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 2.6},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_eslesme_orani", "alt": 0.98, "ust": 1.0}
    ]},
    "3": {"aciklama": "TAM 257 x s0-4", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}, {"tur": "min_kosum", "n": 10},
      {"tur": "aralik", "varyant": "baseline_resample6", "alt": 0.755, "ust": 0.792,
       "kaynak": "hata-analizi §2: filtre@5 = 0.7702 (ölçülen), @6 tahmini 0.773-0.775; üst = pass@5 oracle 0.786 + ~1.5 SE"},
      {"tur": "aralik", "varyant": "H03_repl_k5", "alt": 0.729, "ust": 0.878, "kaynak": "alt: yapı gereği ≥ baseline (K3 0.72916); üst: r_tavan 0.55 x 0.2708"},
      {"tur": "tavan", "varyant": "H03_repl_k5", "referans": "baseline_resample6", "en_cok": 0.08, "kaynak": "literatur-cipa §4.M M3b"},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 2.4},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_eslesme_orani", "alt": 0.99, "ust": 1.0}
    ]}
  }
}
```
Kuyruklar arası değişmezler. `beklenti_kontrol.py` bunları denetleyemez, tahlilci 4c'de seed başına kontrol eder:
- H03 `val_pass1_k1` = H01 `val_pass1`
- `baseline_resample6` `val_pass1_n2` = `baseline_resample` `val_pass1`
- `cagri_per_problem(H01)` = `cagri_per_problem(baseline_resample)`

Uyuşmazlık → İNCELE.

## 4. Toplam tahmini bütçe (tur 1)

| kol | canlı API çağrısı (≈) | token (≈) |
|---|---|---|
| `baseline_resample` (n_max=2) | 276 | 60k |
| `H01_repl_k1` | 276 | 100k |
| `H02_repl_k1_deger` | 276 | 110k |
| `baseline_resample6` (j=2..5) | 850 | 180k |
| `H03_repl_k5` (tur 2..5) | 650 | 550k |
| duman ve referans kollar (önbellekten) | ~20 | ~5k |
| **toplam** | **≈ 2350** | **≈ 1.0M** (liste fiyatıyla ≈ 0.15 USD; Free mode'da 0) |

Hız sınırı ≤150/dk'da yalnız API süresi ≈ 16 dk. Sandbox ve kademeli kapılarla birlikte iki kuyruk paralel koşarsa duvar saati
≈ 45–60 dk. Bu, ~12 saatlik toplam bütçenin ≈ %8'i, 6 turdan 1'i. Bütçe darboğazı hız sınırıdır, maliyet değil. İki kuyruk aynı
istemci sınırını paylaşmıyorsa (ayrı süreç) toplam istek hızı 188/dk'yı aşabilir. Şef ya kuyrukları ardışık koşar ya da her
sürecin RPM'ini 75'e indirir.

## 5. Kullanıcı onayı
- H01, H02, H03 protokol, split, metrik veya veri değiştirmiyor. `baseline_resample` ve `baseline_resample6` şef kısıtı 2'nin
  zorunlu kollarıdır, hipotez değildir.
- dongu-pipeline §4a gereği **ilk turda kullanıcı onayı yine de zorunludur** (şef `AskUserQuestion` ile alır).
- §2'deki T=0.8 resample kolu ve oracle kolu ileride **KULLANICI ONAYI GEREKİR** olarak işaretlidir. Bu turda yoktur.

---
---

# Tur 2 (K4a)

*hipotez-tasarimcisi · 2026-10-18 · girdi: `sonuclar/tahlil-tur1.md` (§0–§8, özellikle §6 hata kütlesi ve §7 tur-2 önerisi),
`hipotezler/H01–H03.md`, `sonuclar/leaderboard-vs-baseline_resample6.md`, `sonuclar/hata-analizi.md`,
`notlar/literatur-cipa.md` §4/§4.M, `orkestrasyon_durumu.md` (2026-10-18 "Tur 2 kapsamı" satırı), `varyantlar/dongu_cekirdek.py`.
Ek kaynak: Adnan & Kuhn 2025 Tab. 2 (arXiv:2506.18403v2, erişim 2026-10-18). Leaderboard'da o anki en iyi TUT: **H03_repl_k5**
0.8156 ± 0.0134. Kalan bütçe: 5/6 tur, ≈ 11 saat. Kartlar koşumdan ÖNCE yazıldı. HumanEval'e dokunulmadı.*

## T2.1 Bu turun kartları ve öncelik

**Kapanmış / öldürülmüş kart:** yok. H01, H02 ve H03 TUT aldı (tahlil §2–§4). Bu turun iki hipotez kartının ebeveyni H03, yani o
anki en iyi TUT. K01 bir kontrol kolu kartıdır ve ≤3 kart sayımına girmez. Kart id'leri: H04, H05 (ardışık), K01 (kontrol serisi).

Öncelik = E[kazanç] × P(TUT) / maliyet. Maliyet ölçeği tur 1 ile aynı (H01 = 1.0 ≈ 550 canlı çağrı).

| sıra | kart | hedeflenen ölçülmüş pay | karar kıyası | E[Δ] | P(TUT / iddia korunur) | maliyet | skor | protokol/veri |
|---|---|---|---|---|---|---|---|---|
| **1 (zorunlu)** | **K01** `baseline_resample6_T08`: resample n_max=6, T=0.8, @1/@2/@6 aynı koşumdan | Döngünün resample'a üstünlüğünün 13.4/13.6 problemi 39'luk hep-görünür-fail payından geliyor, bu pay T=0.2'de resample'a kapalı. T=0.2 resample doygun (D3) | H03 vs T08@6; H01 vs T08@2 (iddia-kapsam kuralı) | H03 − T08@6 ≈ +2.9 pp (aralık +0.5…+5.0) | 0.75 (H03 iddiası T=0.8'e karşı da korunur) | 4.5 | zorunlu (skorlanmaz) | **KULLANICI ONAYI GEREKİR** (yalnız kontrol kolunda T sapması; şef yetki devri kaydı 2026-10-18) |
| 2 | **H04** `H04_repl_k5_deger` (BİRLEŞİM: H02 içeriği × k=5) | H03 sonrası görünür-fail 0.103 (26.4 problem/seed); kalan kütlenin içerik sorunu (assertion; boş AssertionError) | `H03_repl_k5` (Δ̄ ≥ +0.5 pp, p < 0.05) | +1.0 pp (+0.5…+2.0) | 0.55 | 1.1 | **0.50** | yok |
| 3 | **H05** `H05_repl_k5_taze` (geçmiş politikası: taze) | H03'ün maliyet ödünleşimi: token ×2.17 vs resample6, kesik yanıt %2.3 (tahlil D4) | `H03_repl_k5`: TOST ±1 pp **ve** token ≤ %75 | doğruluk ≈ 0 (−1.0…+1.5 pp); token −%37 (−%30…−%42) | 0.50 (eşdeğer + verimli 0.45; üstün 0.05) | 1.3 | pp-skoru tanımsız; M7 bulgusu | yok |

**Neden bu sıra:**
- **K01 önce, zorunlu.** Tur 1'in en ciddi açık itirazı budur. Tahlil D3'e göre döngü–resample farkı literatürün tersine k ile
  açılıyor. Bunun ölçülmüş açıklaması T=0.2'de resample doygunluğu (n5→n6 = 0). "Döngü örneklemeyi geçer" iddiası T=0.8 kolu
  olmadan hakeme karşı kurulamaz. Tur-1 SIRALAMA §2 bu kolu "H01 veya H03 resample'ı geçerse zorunlu" diye ön-kaydetmişti; ikisi
  de geçti. Bu kart skoru artırmaz, ama sonucu her dalda makaleye girer (K01 "iddia-kapsam kuralları"). @2 değeri aynı koşumun
  öneki olduğu için H01 için ayrı kol gerekmez (K01 kartı, "@2" satırı). En pahalı kol (≈ 2500 çağrı), ama kod değişikliği
  istemiyor, hemen kuyruğa girebilir.
- **H04 ikinci.** En yüksek beklenen pp kazancı ve K5 aday adayı. Tahlil §6: kalan görünür-fail kütlesinde tur getirisi k=4'te
  tükeniyor, kalan kaldıraç geri beslemenin içeriği. M2 şartı sağlandı (H02 ve H03 tek başına TUT). Kod değişikliği yok, ucuz
  (≈ 600 çağrı). P 0.55: beklenen +1.0 pp, H02'nin n=5'teki küçük fark sd'si (1.3 problem) sayesinde p<0.05 için yeterli
  güçte. Ama H02 kazancının bir kısmı H03'ün ek turlarıyla örtüşüyor. Bu yüzden Δ̄ ≥ +0.5 pp eşiği sınırda kalabilir.
- **H05 üçüncü.** Doğruluk artışı beklenmiyor. Makale katkısı maliyet ekseninde (M7): H03'ün ×2.2 token bedeli ve uydurma ile
  kesik yanıt ödünleşimi. H03 kartı bunu ablasyon (a) olarak ön-kaydetmişti. Eşdeğerlik ölçütü (TOST ±1 pp, %90 GA) ve beş dallı
  karar tablosu kartta. Güç sınırda (P(eşdeğerlik) ≈ 0.45) ve beyan edildi. Ek seed eklenmez. Çekirdeğe küçük bir bayrak
  (`--gecmis taze`) ve regresyon kanıtı (`H03-t2`) gerektirdiği için maliyet H04'ten biraz yüksek.
- **Üçü aynı turda.** H04 ve H05'in ebeveyni zaten TUT almış H03. Birbirlerine bağlı değiller. K01'in sonucu ikisinin karar
  kuralını değiştirmez, yalnız iddia kapsamını belirler. Bir tur beklemek bütçe harcatır.
- **Koşum sırası (öneri):** önce `tur2-t08` (K01; kod değişikliği yok). O koşarken yürütücü `--gecmis` bayrağını ekler ve
  regresyonu hazırlar. Ardından `tur2` (H04 + H05). Ardışık koşum, hız sınırı 188/dk'yı paylaşmamak için. Paralel koşulacaksa her
  süreç RPM ≤ 75. H03 tekrarında olduğu gibi, uzun kuyruktan önce yerel Ollama'nın kapalı olduğu doğrulanır (tahlil §8).

## T2.2 Bu tura alınmayanlar / ertelenenler (gerekçeli)

| aday | neden şimdi değil | ne zaman / koşul |
|---|---|---|
| **H06 eleştirmen + hata iletisi** (konu stratejisi 4) | Hedef pay büyüdü ve artık anlamlı: kör nokta (görünür-pass ∧ gizli-fail) 0.082, kalan hatanın %44'ü; döngü bu payı büyüttü (tahlil §6). V-geri besleme bu paya ulaşamaz. Yine de bu tura alınmadı. (i) Pahalı: görünür-pass problemlerin ≈%90'ına 1 eleştiri çağrısı, ≈ 1500 canlı çağrı. Eşit-bütçe kolu çağrı farkı kadar büyütülmeli. (ii) Ebeveyni tur-2 sonucuna bağlı: H04 TUT alırsa ebeveyn H04 olur, almazsa H03. Önceden yazılırsa ebeveyni belirsiz bir kart olurdu. (iii) Çıpa M4: 0…+2 pp, yürütmesiz eleştirmen ≈ 0. Doğru kodu bozma riski görünür kapıyla sınırlanır | **Tur 3**, tur-2 tahlilinden sonra o anki en iyi TUT üzerine. Kör-nokta payı (0.082) ve onun 2 veri kusuru tavanı (143, 438) kartın hedef satırına yazılır |
| **Oracle üst sınır kolu** (gizli test geri beslemesi, k=5) | Şef kısıtı 1: yalnız etiketli üst sınır, ana iddiaya girmez → **KULLANICI ONAYI GEREKİR**. V–O farkı görünür testin bilgi sınırını ölçer. Ebeveyn (H03/H04) tur 2'de netleşir. ≈ 700 çağrı. Beklenti r 0.25–0.83 (çıpa §4.M) | **Tur 3**, onay ve ebeveyn netleşince |
| **K01b karma resample** (j=0 T=0.2, j≥1 T=0.8) | Koşullu ön-kayıt (K01 ablasyon satırı): yalnız T08@1 ≤ 0.715 ise açılır. Çekirdeğe `--sicaklik-ilk` gerekir | Tur 3, koşul tutarsa. **KULLANICI ONAYI GEREKİR** (K01 ile aynı sapma ailesi) |
| H01 ablasyonları (a) "Simple" geri besleme, (b) önceki kodsuz yeniden üretim | Kanıt paketi. Yeni aile değil. Tahlil §8 önerisi: kalan turlar ablasyona | Tur 4 (durma kuralı tetiklenmezse) |
| H04 ablasyon (b), H05 ablasyonları (a, b) | Ebeveyn kartların TUT/ÖLDÜR sonucuna bağlı | Tur 3+ |
| A8/A9 son itme (görünür-filtreli çoğunluk oyu vb.) | Makale katkısı değil | Son tur |

**Durma sayacı notu.** Kural: ardışık 2 tur Δ < 1 pp → K5. Tur 1 sayacı 0/2. Tur 2'nin skor artırabilecek tek kartı H04, merkez
beklentisi +1.0 pp ve tam eşikte. H05 ve K01 doğası gereği skor artırmaz. Sayaç büyük olasılıkla 1/2'ye çıkacak. Bu bilinçli bir
tercihtir: kalan bütçe yeni aile aramasına değil, kanıt paketine harcanır (tahlil §8).

## T2.3 Kuyruk `tur2`: kollar `H04_repl_k5_deger`, `H05_repl_k5_taze` (+ aşama 1–2'de önbellekten `baseline-t2`, `H03-t2`)

Notlar:
- **`H03-t2`.** H03 komutu (`--k-max 5 --geri-besleme iz`, `--gecmis` verilmeden), H05 için eklenen çekirdek değişikliğinden
  **sonra** koşulur. Tamamen önbellekten gelmeli (0 canlı çağrı) ve tur-1 değerlerini birebir vermelidir. Bu, geriye uyumluluk
  kanıtıdır. Aşama 3'te koşulmaz: `H03_repl_k5` adıyla tur-1 koşumlarına karışmasın diye ayrı ad kullanılır.
- **`sure_orani`.** Referans canlı kol `H04_repl_k5_deger-onucus`. Önbellekten gelen iki referansın oranı anlamsız, ama ≤ 3 kuralını
  bozmaz.
- **Aşama 3'te tavan vs H03.** H03 bu kuyrukta değil. Kartlardaki "vs resample6 +8 pp" (M3b) tavanı ölçülmüş resample6 ortalamasıyla
  `aralik` üst sınırına çevrildi: 0.7626 + 0.08 = 0.8426. Bu, H04 ve H05'in kendi "vs H03 +4 pp" tavanından (0.856) daha sıkı.
  "vs H03" kıyasını tahlilci 4c'de yapar.
- `val_taze_maks_mesaj_sayisi` yalnız H05'te yazılır (H05 uygulama notu). `val_h02_deger_kapsami` yalnız H04'te.
- Aşama 2'deki `<…>` yer tutucuyu yürütücü, `runs/*_H03_repl_k5-onucus_s0..s2` `val_pass1` ortalamasından doldurur. Leaderboard
  ortalaması 0.8667 (3 seed); beklenen tam değer 0.866667.

```json
{
  "metrik": "val_pass1", "yon": "max",
  "asama": {
    "1": {"aciklama": "DUMAN --limit 10, s0 (H04, H05, baseline-t2, H03-t2)", "kurallar": [
      {"tur": "sonlu"}, {"tur": "aralik", "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı"}, {"tur": "min_kosum", "n": 4},
      {"tur": "aralik", "varyant": "H03-t2-duman", "alt": 0.9995, "ust": 1.0,
       "kaynak": "tur1-k H03_repl_k5-duman = 1.0 (leaderboard-vs-baseline_resample6 satır 8); önbellek determinizmi; --gecmis eklemesinin geriye uyumluluğu"},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_taze_maks_mesaj_sayisi", "alt": 4, "ust": 4}
    ]},
    "2": {"aciklama": "ÖN-UÇUŞ --limit 60, s0-2, bütün kollar", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"},
      {"tur": "aralik", "varyant": "baseline-t2-onucus", "alt": 0.777278, "ust": 0.778278,
       "kaynak": "K3 baseline-onucus ort 0.7777777 (runs/20261016-2127*_baseline-onucus_s0..s2; kuyruk/tur1-k.beklenti.json ile aynı); önbellek determinizmi"},
      {"tur": "aralik", "varyant": "H03-t2-onucus", "alt": "<tur1-k H03_repl_k5-onucus ort - 0.0005>", "ust": "<tur1-k H03_repl_k5-onucus ort + 0.0005>",
       "kaynak": "tur1-k H03_repl_k5-onucus s0-2 (leaderboard ort 0.8667); önbellek determinizmi; çekirdek değişikliği sonrası regresyon"},
      {"tur": "yon_vs", "varyant": "H04_repl_k5_deger-onucus", "referans": "baseline-t2-onucus", "beklenen": "+", "en_az": 0.0},
      {"tur": "yon_vs", "varyant": "H05_repl_k5_taze-onucus", "referans": "baseline-t2-onucus", "beklenen": "+", "en_az": 0.0},
      {"tur": "tavan", "varyant": "H04_repl_k5_deger-onucus", "referans": "baseline-t2-onucus", "en_cok": 0.149,
       "kaynak": "r_tavan 0.55 x 0.2708; 1.5 x Arimbur 2026 8B MBPP-san oracle R4 r=0.36 (H03 ile aynı)"},
      {"tur": "tavan", "varyant": "H05_repl_k5_taze-onucus", "referans": "baseline-t2-onucus", "en_cok": 0.149, "kaynak": "H04 ile aynı"},
      {"tur": "tavan", "varyant": "H04_repl_k5_deger-onucus", "referans": "H03-t2-onucus", "en_cok": 0.04,
       "kaynak": "H04 kartı: Self-Debugging Tab.2c MBPP UT−Simple max r=0.066 x 0.2708 = 1.8 pp, x ~2.2"},
      {"tur": "tavan", "varyant": "H05_repl_k5_taze-onucus", "referans": "H03-t2-onucus", "en_cok": 0.04,
       "kaynak": "H05 kartı: H03'ün tüm k2-5 katkısı vs H01 +3.35 pp (tahlil-tur1 §4); Adnan & Kuhn 2025 farklı müdahale, aktarılmaz"},
      {"tur": "sure_orani", "referans": "H04_repl_k5_deger-onucus", "en_cok": 3.0},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 2.6},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_eslesme_orani", "alt": 0.98, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_h02_deger_kapsami", "alt": 0.80, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_taze_maks_mesaj_sayisi", "alt": 4, "ust": 4}
    ]},
    "3": {"aciklama": "TAM 257 x s0-4 (H04, H05)", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "kollar_farkli"}, {"tur": "min_kosum", "n": 10},
      {"tur": "aralik", "varyant": "H04_repl_k5_deger", "alt": 0.729, "ust": 0.8426,
       "kaynak": "alt: yapı gereği ≥ baseline (K3 0.72916); üst: M3b, resample6 0.7626 + 0.08 (H04 kartı; vs H03 +4 pp = 0.856'dan sıkı)"},
      {"tur": "aralik", "varyant": "H05_repl_k5_taze", "alt": 0.729, "ust": 0.8426, "kaynak": "H04 ile aynı (H05 kartı)"},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 2.4},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_eslesme_orani", "alt": 0.99, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_h02_deger_kapsami", "alt": 0.80, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_taze_maks_mesaj_sayisi", "alt": 4, "ust": 4}
    ]}
  }
}
```
Not (tur 1 ile aynı): `yon_vs ... en_az 0.0` ve 0.729 alt sınırı yapısal değişmezdir, bilimsel beklenti değildir. H04 ve H05'in
ilk pası baseline'dır ve döngü yalnız görünür-fail, yani zaten gizli-fail örneklere dokunur.

## T2.4 Kuyruk `tur2-t08`: kol `baseline_resample6_T08` (+ aşama 1–2'de önbellekten `baseline-t2k`)

Notlar:
- Ayrı kuyruk (K01 uygulama notu). Bu kolda `val_ilk_pas_eslesme_orani` ≥ 0.99 kuralı **yoktur**. Yerine
  `val_ilk_pas_istek_eslesme_orani` = 0 kuralı konur: T'nin gerçekten uygulandığının mekanik kanıtı (istek hash'i T içerir).
- `sure_orani` yok: tek canlı kol var, referans önbellekten geliyor.
- `yon_vs` vs baseline yok: j=0 T=0.8'de, yapı gereği ≥ baseline **değildir**. T08@1 < baseline beklenir.

```json
{
  "metrik": "val_pass1", "yon": "max",
  "asama": {
    "1": {"aciklama": "DUMAN --limit 10, s0", "kurallar": [
      {"tur": "sonlu"}, {"tur": "aralik", "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı"}, {"tur": "min_kosum", "n": 1},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_istek_eslesme_orani", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_butce_asimi_sayisi", "alt": 0, "ust": 0}
    ]},
    "2": {"aciklama": "ÖN-UÇUŞ --limit 60, s0-2 (T08 + baseline-t2k)", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"},
      {"tur": "aralik", "varyant": "baseline-t2k-onucus", "alt": 0.777278, "ust": 0.778278,
       "kaynak": "K3 baseline-onucus ort 0.7777777 (kuyruk/tur1-k.beklenti.json ile aynı); önbellek determinizmi"},
      {"tur": "aralik", "varyant": "baseline_resample6_T08-onucus", "alt": 0.70, "ust": 0.90,
       "kaynak": "aynı 60 problemde baseline-onucus 0.778, resample6-onucus (T=0.2) 0.811; K01 beklentisi T08@6 r 0.13-0.30; 60 problem x 3 seed örnekleme SE ≈ 0.03"},
      {"tur": "tavan", "varyant": "baseline_resample6_T08-onucus", "referans": "baseline-t2k-onucus", "en_cok": 0.122,
       "kaynak": "K01 kartı: r_tavan 0.45 x 0.2708; 8B T=0.8 oracle pass@5 r=0.39 (Arimbur 2026), görünür filtre oracle'ın altında"},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 2.8},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_istek_eslesme_orani", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_butce_asimi_sayisi", "alt": 0, "ust": 0}
    ]},
    "3": {"aciklama": "TAM 257 x s0-4", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "min_kosum", "n": 5},
      {"tur": "aralik", "varyant": "baseline_resample6_T08", "alt": 0.729, "ust": 0.851,
       "kaynak": "K01 kartı: alt = K3 baseline 0.72916 (6 filtreli T=0.8 örneği tek T=0.2 örneğinin altında kalamaz → örnekleme kusuru); üst = r 0.45 x 0.2708 + 0.729"},
      {"tur": "ikincil_aralik", "metrik": "val_pass1_n1", "alt": 0.66, "ust": 0.755},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 2.6},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_istek_eslesme_orani", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_butce_asimi_sayisi", "alt": 0, "ust": 0}
    ]}
  }
}
```
`val_pass1_n1` aralığı seed başınadır (K01: ortalama beklenti 0.700–0.735; seed std ≈ 0.007 ve T=0.8 ek varyansı için pay).
Kaynak: Chen 2021 §3.3, K3 0.7292. Ortalamanın 0.745'i aşması kartta ayrıca İNCELE'dir; bunu tahlilci denetler.

**Kuyruklar arası değişmezler** (tahlilci 4c'de seed başına kontrol eder; uyuşmazlık → İNCELE):
- H04 `val_pass1_k1` = H02 `val_pass1`
- H05 `val_pass1_k1` = H01 `val_pass1` = H03 `val_pass1_k1`
- `H03-t2` (duman/ön-uçuş) = tur-1 H03 (duman/ön-uçuş), `api_cagri_sayisi` = 0
- K01: `cagri_per_problem_n2` ≤ 2 ve `val_pass1_n2` ile H01 kıyasındaki çağrı farkı raporlanır (eşit tavan, özdeş profil değil)
- H05/H03 token oranı q_s ve %90 GA (H05 karar tablosu)

## T2.5 Toplam tahmini bütçe (tur 2)

| kol | canlı API çağrısı (≈) | canlı token (≈) | not |
|---|---|---|---|
| K01 `baseline_resample6_T08` (duman + ön-uçuş + tam) | 2500 | 0.6M | önbellek isabeti yok (T hash'te) |
| H04 `H04_repl_k5_deger` | 600 | 0.8M | tur 1 önbellekten (= H02); + ≈ 350 değer-probu sandbox süreci |
| H05 `H05_repl_k5_taze` | 660 | 0.35M | tur 1 önbellekten (= H01/H03) |
| referanslar `baseline-t2`, `H03-t2`, `baseline-t2k` | 0 | 0 | tamamı önbellekten |
| **toplam** | **≈ 3760** | **≈ 1.75M** (liste fiyatıyla ≈ 0.26 USD; Free mode'da 0) | |

Duvar saati: ardışık iki kuyruk ≈ 70–90 dk (API ≈ 25 dk + sandbox + kademeli kapılar). Birikimli: tur 1 ≈ 1 sa + tur 2 ≈ 1.5 sa,
yani ~12 saatlik bütçenin ≈ %21'i, 6 turdan 2'si. Bütçe tavanı (ücretsiz katman, ≤ 12 sa) aşılmıyor.

## T2.6 Kullanıcı onayı
- **K01: KULLANICI ONAYI GEREKİR** (yalnız kontrol kolunda T=0.8; protokol sapması). Onay kaydı `orkestrasyon_durumu.md`'de
  2026-10-18 "Tur 2 kapsamı (şef, yetki devri)" satırında. Şef kuyruğa almadan önce doğrular.
- H04 ve H05 protokol, split, metrik veya veri değiştirmiyor. H05 çekirdeğe varsayılanı geriye uyumlu bir bayrak ekliyor
  (`--gecmis`, varsayılan `birikir`). Rakip koduna ve `scripts/ortak/`'a dokunulmuyor.
- Tur 3'e ertelenen oracle kolu ve koşullu K01b de **KULLANICI ONAYI GEREKİR** olarak işaretli.

---
---

# Tur 3 (K4a)

*hipotez-tasarimcisi · 2026-10-18 · girdi: `sonuclar/tahlil-tur2.md` (§0–§11; özellikle §6 hata kütlesi, §7 bütçe, §9 tur-3
önerisi, §5 dikkat maddeleri D1–D8), `sonuclar/tur2-ek-analiz.json` (B: H04 vs H03 kazanılan/kaybedilen, veri kusuru hariç
bootstrap GA [+0.31, +2.18]; C: kısmi plasebo 30/30 aynı), `sonuclar/tahlil-tur1.md`, `hipotezler/H01–H05.md`, `K01.md`,
`sonuclar/hata-analizi.md`, `notlar/literatur-cipa.md` §4 M2/M4 ve §4.M, `konu.md` (şef kısıtı 1: geri besleme yalnız görünür
testten, oracle yalnız etiketli üst sınır), `orkestrasyon_durumu.md` (2026-10-18 "Tur 3 kapsamı (şef, yetki devri)" satırı =
kapsam onayı), `varyantlar/dongu_cekirdek.py`, `H01_repl_k1/dongu_kos.py`, `H02_repl_k1_deger/deger_probu.py`.
Ek kaynak (bu tur): Jin & Chen 2026, arXiv:2603.00539 Tab. 2/4 (erişim 2026-10-18). Leaderboard'da o anki en iyi TUT:
**H04_repl_k5_deger** 0.8389 ± 0.0090. Kullanılan: 2/6 tur, ≈ 2.5 sa. Kalan: 4 tur, ≈ 9.5 sa. Kartlar koşumdan ÖNCE yazıldı.
HumanEval'e dokunulmadı, API çağrısı yapılmadı.*

## T3.1 Bu turun kartları ve öncelik

**Kapanmış / öldürülmüş kartlar ve sonuçları:**
- **H05 öldü** (satır 5, SONUÇSUZ). ±1 pp eşdeğerlik n=5'te kurulamadı: %90 GA [−1.43, +0.49]. Fark sd'si varsayımın 1.6
  katıydı (2.59'a karşı 1.64). Bu yüzden **H04 + taze birleşim kartı açılmaz** (M2: iki bileşenin de tek başına TUT alması
  gerekir). Token gerekçesi de zayıf: H04@k3 aynı token'la daha iyi (tahlil §4.3). H05 ablasyonları düşer.
- **K01b açılmadı.** Ön-kayıtlı koşul T08@1 ≤ 0.715 idi; ölçülen 0.7198.
- H01–H04 TUT. Şampiyon **H04**. K01 iddia kapsamını korudu (H03 − T08@6 +2.80 pp, p = 0.001).

**Bu turun kapsamı** şef onayıyla sabitlendi (orkestrasyon_durumu 2026-10-18 "Tur 3 kapsamı"):
- **Tek hipotez kartı H06.** Tur başına ≤ 3 kart sınırının altında bilinçli olarak kalındı. Gerekçe tahlil §7: şampiyon dört
  ardışık val seçiminden geçti, her ek seçim test düşüşü riskini büyütüyor.
- **O01** bir üst sınır koludur, kart sayımına girmez.
- **k\*** koşumsuz sabitlenir (§T3.2).

Öncelik = E[kazanç] × P(TUT) / maliyet. Maliyet ölçeği öncekiyle aynı: H01 = 1.0 ≈ 550 canlı çağrı, kod işi dahil.

| sıra | kart / kol | hedeflenen ölçülmüş pay | karar kıyası | E[Δ] (pp) | P(TUT) | maliyet | skor | protokol/veri |
|---|---|---|---|---|---|---|---|---|
| **1** | **H06** `H06_repl_k5_deger_elestiri`: görünür-geçti sonrası tek eleştiri + revizyon, görünür kapılı geri dönüş | **Kör nokta 0.093 = 23.8 problem/seed, kalan hatanın %57'si**; döngüyle büyüyor (0.056 → 0.082 → 0.093) | `H04_repl_k5_deger` (Δ̄ ≥ +0.5 pp, p < 0.05) | **−2.0…+1.5, merkez ≈ −0.2**; E[Δ \| TUT] ≈ +1.5 | 0.15 | 4.7 (≈ 2300 çağrı + çekirdek bayrağı + şablon + ≈ 15 metrik) | **0.05** | yok (çağrı tavanı 6 korunur; ortalama çağrı ≈ 3.1'e çıkar, kartta beyanlı) |
| **2 (kol)** | **O01** `O01_ORACLE_k5_deger`: H04 döngüsü, test kümesi = tüm `test_list` | Aynı kör nokta. Görünür testin bilgi sınırı ile model kapasitesini ayırır | Yok (yalnız bilgi): O01 − H04, r_O, r_V / r_O, g = (H06 − H04)/(O01 − H04) | O01 − H04 = +3.2…+6.5, merkez +4.6 (r_O 0.52–0.65) | — (TUT/ÖLDÜR almaz) | 1.6 (≤ 700 çağrı + çekirdek bayrağı) | skorlanmaz | **KULLANICI ONAYI GEREKİR** (şef kısıtı 1; onay kaydı 2026-10-18 "Tur 3 kapsamı") |
| 3 (koşumsuz) | **k\* = 5 sabit** (§T3.2) | — | — | — | — | 0 | — | yok |
| ref | `H04-t3`, `H04-t3o` (H04 komutu, bayraksız, önbellekten) | Çekirdeğe eklenen iki bayrağın geriye uyumluluk kanıtı | Tur-2 H04 değerleriyle bit-bit eşitlik | — | — | 0 canlı çağrı | — | yok |

**Neden bu sıra ve neden H06'nın düşük skoru kabul ediliyor:**
- **H06 önce, skoru düşük olsa da.**
  - (i) Kalan hata kütlesinin çoğunluğu kör noktada, V-geri besleme buraya yapısal olarak ulaşamıyor. Konu kartının koşulmamış
    tek stratejisi (4) tam bu payı hedefliyor.
  - (ii) Literatür ve ölçüm prior'ı nötr ya da negatif. Çıpa M4'ün "yürütmesiz saf eleştirmen ≈ 0 veya negatif" satırı kör
    noktaya uygulanıyor. Jin & Chen 2026'da 8B eleştirmenin doğru MBPP kodunu reddetme oranı %75–92. Kart bu yüzden yön
    beklentisini dürüstçe ≈ 0 yazıyor. P(TUT) 0.15.
  - (iii) Sonuç TUT da ÖLDÜR de makaleye girer: ya "eleştirmen kör noktayı kısmen onarır (ablasyon)" ya da "dış sinyalsiz
    eleştirmen kör noktada işe yaramaz ya da zarar verir", ki ikincisi Huang 2024 / Kamoi 2024 bulgusunun kodda, kör nokta
    payında ölçülmüş hâlidir. O01 ile birlikte, kör noktanın "bilgi var ama eleştirmen bulamıyor" mu yoksa "bilgi verilse de
    model onaramıyor" mu olduğu ayrışır.
- **O01 ikinci (kol).**
  - Ucuz: yalnız H04'ün kör nokta problemlerinde canlı çağrı yapar.
  - H06'nın sonucunu yorumlanabilir kılar. g = (H06 − H04)/(O01 − H04) eleştirmenin oracle boşluğunun ne kadarını kapattığını
    verir.
  - Makaleye "görünür-test protokolünün bilgi maliyeti" satırını ekler (r_V / r_O).
  - Ana iddiaya, şampiyon seçimine ve K5'e girmez (O01 etiket kuralları 1–5).
- **Kuyruk sırası (öneri):**
  1. Yürütücü iki bayrağı (`--elestirmen`, `--test-kaynagi`) **birlikte** ekler. Böylece tek bir çekirdek sürümü olur ve iki
     regresyon kolu aynı sürümü sınar.
  2. Önce `tur3` (H06) koşulur, ardından `tur3-oracle` (O01). Ardışık koşum hız sınırını (188/dk) paylaşmamak içindir. Paralel
     koşulacaksa her süreç RPM ≤ 75.
  3. Ön-kayıt sırası: kart mtime < beklenti < kuyruk < başlatma. Uzun kuyruktan önce yerel Ollama'nın kapalı olduğu doğrulanır
     (tahlil-tur1 §8).

## T3.2 k\* = 5'in koşumsuz sabitlenmesi (gerekçe)

- **Ön-kayıtlı kural** (tahlil-tur1 k\* kuralı): son tur artışı < 1 problem/seed olan ilk k, k\*'dir. H04'te k4→k5 artışı
  **1.6 problem/seed** (3/2/2/1/0; tahlil-tur2 §3.2). Kural tetiklenmiyor, yani **k\* ≥ 5**. k_max=5 değişmez.
- **k_max > 5 kartı açılmaz:**
  - (a) Eşit-bütçe çerçevesi problem başına ≤ 6 çağrı tavanına bağlı. T08 kontrol eğrisi n=6'da bitiyor. k=6+ için eşit
    tavanlı kontrol yok, yeni bir T08@7+ kolu gerekir.
  - (b) k araması val'de yapılan bir ayar olur. Şampiyon zaten dört ardışık seçimden geçti (aşırı ayar riski, tahlil §7).
  - (c) Getiri azalıyor: tur başına r k3 0.029, k4 0.040, k5 0.023, hepsi 0.05'in altında.
- **Maliyet–kazanç noktası (raporlanır, karar değil):** H04@k3 = 0.8218, 578 token, 1.458 çağrı. H03@k5'i %37 az token ve
  %15 az çağrıyla +0.6 pp geçiyor. Önekten okunur, koşum gerektirmez.
- **H06 ve O01 k_max=5'i miras alır.** H06'nın eleştiri ve revizyonu aynı 6 çağrı tavanının içinde kalır (kart, tetik
  koşulu). O01 de aynı tavanı kullanır.

## T3.3 Bu tura alınmayanlar (gerekçeli)

| aday | neden şimdi değil | ne zaman / koşul |
|---|---|---|
| H04 + taze birleşimi | M2: H05 TUT almadı. Token tasarrufu H04@k3 ile zaten var | Açılmaz |
| K01b karma resample | Ön-kayıtlı koşul tutmadı (T08@1 0.7198 > 0.715) | Açılmaz |
| H01 ablasyonu (a) "Simple" geri besleme, k=1 | Tahlil §9 isteğe bağlı 2. kart. Şef kapsamı tur 3'ü H06 + O01 ile sınırladı | K5 öncesi ek tur açılırsa (§T3.7, kural K5-c) ya da makalede "gelecek çalışma" |
| H04 ablasyonu (b): değer satırı yalnız tur 1'de | Kanıt paketi. Yeni aile değil. Val seçimi eklemez ama tur harcar | Aynı koşul |
| **H06a** içerik plasebosu, **K02** eşit-ortalama-çağrı çoğunluk oyu | H06 kartında **koşullu ön-kayıt**: yalnız H06 TUT alırsa | Tur 4 (§T3.7, kural K5-b) |
| Yürütmesiz saf eleştirmen; eleştirmen-test yürütücüsü (Reflexion S) | Konu stratejisi 4'ün diğer kolu. Çıpa ≈ 0, Reflexion MBPP −3 pp. Bütçe ve aşırı-ayar riski | Gelecek çalışma |
| A8/A9 son itme | Makale katkısı değil; val'e yeni seçim ekler | Açılmaz (K5'e geçiliyor) |

## T3.4 Kuyruk `tur3`: kol `H06_repl_k5_deger_elestiri` (+ aşama 1–2'de önbellekten `baseline-t3`, `H04-t3`)

Notlar:
- **`H04-t3`** = H04 komutu (`--k-max 5 --geri-besleme deger`, `--elestirmen` ve `--test-kaynagi` verilmeden). İki bayrak
  eklendikten **sonra** koşulur. Tamamen önbellekten gelmeli (`api_cagri_sayisi` = 0) ve tur-2 H04 duman/ön-uçuş değerlerini
  birebir vermelidir: duman 1.0 (`beklenti-tur2-asama1.md` satır 8), ön-uçuş 0.9 / 0.8667 / 0.8833, ort 0.883333
  (`beklenti-tur2-asama2.md` satır 8). Aşama 3'te koşulmaz. Tam koşumda H06'nın döngü kısmının H04 ile özdeşliği zaten
  `val_dongu_onbellek_disi_sayisi` = 0 ile mekanik olarak kanıtlanır.
- **`yon_vs` H06 vs baseline yok.** H06 yapı gereği ≥ baseline **değildir**: eleştirmen, baseline'ın doğru bulduğu ilk-pas
  kodunu revize edip bozabilir. Bilimsel karar kartın öldürme kuralıyla verilir.
- **`kollar_farkli` yok.** Eleştirmen hiç DEFECT demezse H06 = H04 olur. Bu gerçek bir sonuçtur, kusur değil. Yerine mekanik
  kanıt aranır: `val_elestiri_tetiklenen` ≥ 1, `val_elestiri_ayristirilamadi_orani` ≤ 0.20.
- **`sure_orani` yok.** Tek canlı kol var, referanslar önbellekten.
- **Aşama 3 üst sınırı 0.878** (r 0.55 × 0.2708 + 0.72916). M3b'nin 0.8426'sı bu kolda kural değil, kartta beyanlı bir dikkat
  eşiğidir (H06 kartı, "görülmemiş" satırı). Gerekçe: M3b döngü–resample farkı için türetildi. H06'nın etkisi resample'ın hiç
  dokunmadığı görünür-pass payında. H04 zaten 0.37 pp mesafede olduğundan kural olarak bırakılsa anlamlı her sonucu sahte
  İHLAL yapardı. Alt sınır 0.799 (Δ vs H04 < −4 pp): geri dönüş/seçim kuralının denetimini tetikler.
- `val_elestiri_*`, `val_dongu_onbellek_disi_sayisi` ve `val_pass1_elestiri_oncesi` yalnız H06'da yazılır; diğer koşumlar
  atlanır. `val_butce_asimi_sayisi` H06'da eleştiri ve revizyon dahil toplam çağrıyı sayar.

```json
{
  "metrik": "val_pass1", "yon": "max",
  "asama": {
    "1": {"aciklama": "DUMAN --limit 10, s0 (H06, H04-t3, baseline-t3)", "kurallar": [
      {"tur": "sonlu"}, {"tur": "aralik", "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı"}, {"tur": "min_kosum", "n": 3},
      {"tur": "aralik", "varyant": "H04-t3-duman", "alt": 0.9995, "ust": 1.0,
       "kaynak": "tur2 H04_repl_k5_deger-duman = 1.0 (sonuclar/beklenti-tur2-asama1.md satır 8); önbellek determinizmi; --elestirmen/--test-kaynagi eklemesinin geriye uyumluluğu"},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_geri_donus_ihlali", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_butce_asimi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_toplam_cagri_maks", "alt": 1, "ust": 6},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_tetiklenen", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_dongu_onbellek_disi_sayisi", "alt": 0, "ust": 0}
    ]},
    "2": {"aciklama": "ÖN-UÇUŞ --limit 60, s0-2, bütün kollar", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"},
      {"tur": "aralik", "varyant": "baseline-t3-onucus", "alt": 0.777278, "ust": 0.778278,
       "kaynak": "K3 baseline-onucus ort 0.7777777 (kuyruk/tur1-k.beklenti.json ve tur2 ile aynı); önbellek determinizmi"},
      {"tur": "aralik", "varyant": "H04-t3-onucus", "alt": 0.882833, "ust": 0.883833,
       "kaynak": "tur2 H04_repl_k5_deger-onucus s0-2 = 0.9 / 0.8667 / 0.8833, ort 0.883333 (sonuclar/beklenti-tur2-asama2.md satır 8); önbellek determinizmi; çekirdek değişikliği sonrası regresyon"},
      {"tur": "tavan", "varyant": "H06_repl_k5_deger_elestiri-onucus", "referans": "H04-t3-onucus", "en_cok": 0.05,
       "kaynak": "H06 kartı: çıpa §4.M M4 tavanı, eleştirmen ek kazancı > +5 pp görülmemiş"},
      {"tur": "tavan", "varyant": "H06_repl_k5_deger_elestiri-onucus", "referans": "baseline-t3-onucus", "en_cok": 0.149,
       "kaynak": "r_tavan 0.55 x 0.2708 (H03/H04 ile aynı)"},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 4.0},
      {"tur": "ikincil_aralik", "metrik": "token_per_problem", "alt": 100, "ust": 3000},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_eslesme_orani", "alt": 0.98, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_h02_deger_kapsami", "alt": 0.80, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_geri_donus_ihlali", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_butce_asimi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_toplam_cagri_maks", "alt": 1, "ust": 6},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_tetiklenen", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_ayristirilamadi_orani", "alt": 0.0, "ust": 0.20},
      {"tur": "ikincil_aralik", "metrik": "val_dongu_onbellek_disi_sayisi", "alt": 0, "ust": 0}
    ]},
    "3": {"aciklama": "TAM 257 x s0-4 (H06)", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "min_kosum", "n": 5},
      {"tur": "aralik", "varyant": "H06_repl_k5_deger_elestiri", "alt": 0.799, "ust": 0.878,
       "kaynak": "H06 kartı: alt = H04 0.8389 - 0.04 (Δ < -4 pp → geri dönüş/seçim denetimi); üst = r_tavan 0.55 x 0.2708 + 0.72916 (M3b 0.8426 bu kolda dikkat, kural değil)"},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 4.0},
      {"tur": "ikincil_aralik", "metrik": "token_per_problem", "alt": 100, "ust": 3000},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_geri_besleme_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_eslesme_orani", "alt": 0.99, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_h02_deger_kapsami", "alt": 0.80, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_gizli_sizinti_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_geri_donus_ihlali", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_butce_asimi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_toplam_cagri_maks", "alt": 1, "ust": 6},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_tetiklenen", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_elestiri_ayristirilamadi_orani", "alt": 0.0, "ust": 0.20},
      {"tur": "ikincil_aralik", "metrik": "val_dongu_onbellek_disi_sayisi", "alt": 0, "ust": 0}
    ]}
  }
}
```

## T3.5 Kuyruk `tur3-oracle`: kol `O01_ORACLE_k5_deger` (+ aşama 1–2'de `baseline-t3o`, aşama 1–3'te `H04-t3o`, önbellekten)

Notlar:
- **Ayrı kuyruk.** Bu kolda `val_geri_besleme_gizli_sizinti_sayisi` tasarım gereği > 0'dır. Ana kuyrukların `= 0` kuralı
  burada **yoktur**, aynı kuyrukta olsaydı sahte İHLAL üretirdi. Yerine oracle'ın uygulandığının mekanik kanıtı aranır:
  `val_oracle_gizli_geri_besleme_sayisi` ≥ 1 ve `oracle_kolu` = 1.
- **`H04-t3o` aşama 3'te de koşulur** (önbellekten, 0 canlı çağrı; yalnız sandbox süresi, ≈ 5–10 dk). Gerekçe: yapısal
  `O01 ≥ H04` kuralı (`yon_vs`) aynı kuyrukta ve aşamada denetlenebilsin. Ayrıca çekirdeğin varsayılan davranışı 257 × 5'te
  tam olarak sınanmış olur. Ad `H04-t3o`'dur, tur-2 H04 koşumlarına ve `tur3`'teki `H04-t3`'e karışmaz.
- O01 aralığı **yapısaldır**: alt = H04 (O01, H04'ün kazandığı hiçbir problemi kaybedemez), üst = H04 + H04 kör noktası
  (görünür-pass oranı 0.932; O01 yalnız kör noktada H04'ten ayrılır). Bilimsel beklenti (0.871–0.904) kural değildir, O01 kartının
  raporlama dallarında kullanılır.
- O01 hiçbir leaderboard sıralamasına girmez (O01 etiket kuralı 3). Bu kuyruğun kapı raporları da `beklenti-tur3-oracle-*`
  adıyla ayrı tutulur.

```json
{
  "metrik": "val_pass1", "yon": "max",
  "asama": {
    "1": {"aciklama": "DUMAN --limit 10, s0 (O01, H04-t3o, baseline-t3o) — ORACLE kolu, yalnız etiketli üst sınır", "kurallar": [
      {"tur": "sonlu"}, {"tur": "aralik", "alt": 0.0, "ust": 1.0, "kaynak": "metrik tanımı"}, {"tur": "min_kosum", "n": 3},
      {"tur": "aralik", "varyant": "H04-t3o-duman", "alt": 0.9995, "ust": 1.0,
       "kaynak": "tur2 H04_repl_k5_deger-duman = 1.0 (sonuclar/beklenti-tur2-asama1.md satır 8); önbellek determinizmi; --test-kaynagi eklemesinin geriye uyumluluğu"},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_butce_asimi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_oracle_kaybedilen_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "oracle_kolu", "alt": 1, "ust": 1}
    ]},
    "2": {"aciklama": "ÖN-UÇUŞ --limit 60, s0-2, bütün kollar", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"},
      {"tur": "aralik", "varyant": "baseline-t3o-onucus", "alt": 0.777278, "ust": 0.778278,
       "kaynak": "K3 baseline-onucus ort 0.7777777; önbellek determinizmi"},
      {"tur": "aralik", "varyant": "H04-t3o-onucus", "alt": 0.882833, "ust": 0.883833,
       "kaynak": "tur2 H04_repl_k5_deger-onucus ort 0.883333 (sonuclar/beklenti-tur2-asama2.md satır 8); önbellek determinizmi; çekirdek değişikliği sonrası regresyon"},
      {"tur": "yon_vs", "varyant": "O01_ORACLE_k5_deger-onucus", "referans": "H04-t3o-onucus", "beklenen": "+", "en_az": 0.0,
       "kaynak": "O01 kartı: yapı gereği problem başına O01 ≥ H04 (oracle yalnız H04'ün görünür-pass ∧ gizli-fail durduğu yerde devam eder)"},
      {"tur": "tavan", "varyant": "O01_ORACLE_k5_deger-onucus", "referans": "baseline-t3o-onucus", "en_cok": 0.225,
       "kaynak": "r_tavan 0.83 x 0.2708; literatürde en yüksek oracle R4 r (Gemini 2.5 Flash MBPP-san, Arimbur 2026; çıpa §4 M2)"},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 2.6},
      {"tur": "ikincil_aralik", "metrik": "token_per_problem", "alt": 100, "ust": 3000},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_eslesme_orani", "alt": 0.98, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_h02_deger_kapsami", "alt": 0.80, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_butce_asimi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_oracle_kaybedilen_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_oracle_gizli_geri_besleme_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "oracle_kolu", "alt": 1, "ust": 1}
    ]},
    "3": {"aciklama": "TAM 257 x s0-4 (O01, H04-t3o) — ORACLE kolu, şampiyon/K5 dışı", "kurallar": [
      {"tur": "sonlu"}, {"tur": "farkli_seedler_farkli"}, {"tur": "min_kosum", "n": 10},
      {"tur": "aralik", "varyant": "H04-t3o", "alt": 0.838411, "ust": 0.839411,
       "kaynak": "tur2 H04_repl_k5_deger tam ort 1078/1285 = 0.838911 (tahlil-tur2 §1); önbellek determinizmi; tam regresyon"},
      {"tur": "aralik", "varyant": "O01_ORACLE_k5_deger", "alt": 0.838411, "ust": 0.9325,
       "kaynak": "O01 kartı, yapısal: alt = H04 (kayıp yok); üst = H04 görünür-pass 0.932 (O01 yalnız H04 kör noktasında ayrılır). Bilimsel beklenti 0.871-0.904 kural değil"},
      {"tur": "yon_vs", "varyant": "O01_ORACLE_k5_deger", "referans": "H04-t3o", "beklenen": "+", "en_az": 0.0,
       "kaynak": "O01 kartı: yapı gereği O01 ≥ H04"},
      {"tur": "ikincil_aralik", "metrik": "cagri_per_problem", "alt": 1.0, "ust": 2.6},
      {"tur": "ikincil_aralik", "metrik": "token_per_problem", "alt": 100, "ust": 3000},
      {"tur": "ikincil_aralik", "metrik": "val_ek_cagri_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "val_gizli_gecti_gorunur_kaldi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_ilk_pas_eslesme_orani", "alt": 0.99, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_h02_deger_kapsami", "alt": 0.80, "ust": 1.0},
      {"tur": "ikincil_aralik", "metrik": "val_butce_asimi_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_oracle_kaybedilen_sayisi", "alt": 0, "ust": 0},
      {"tur": "ikincil_aralik", "metrik": "val_oracle_gizli_geri_besleme_sayisi", "alt": 1, "ust": 100000},
      {"tur": "ikincil_aralik", "metrik": "oracle_kolu", "alt": 1, "ust": 1}
    ]}
  }
}
```

## T3.6 Kuyruklar arası değişmezler (tahlilci 4c'de seed başına; uyuşmazlık → İNCELE)

- **H06:**
  - `val_pass1_elestiri_oncesi` = H04 `val_pass1` (218 / 215 / 217 / 212 / 216).
  - `val_pass1_k{1..5}` = H04 `val_pass1_k{1..5}`.
  - Tetiklenmeyen, OK denen, ayrıştırılamayan ve geri dönülen problemlerde nihai kod hash'i H04 nihai kod hash'iyle aynı
    (plasebo payı).
  - (düzelten − bozulan) = (H06 − H04) × 257.
  - Kazanılan problemler ⊂ H04 kör nokta kümesi.
- **O01:**
  - `val_pass1_v_durus` = H04 `val_pass1`.
  - O01 − H04 ≤ H04'ün kör nokta sayısı.
  - Kazanılan ⊂ H04 kör nokta kümesi; kaybedilen = ∅.
  - Görünür testin kaldığı turlarda O01 geri besleme mesajı hash'i H04 ile aynı (`test_indeksi` = 0 satırları).
- **Regresyon:**
  - `H04-t3` (duman/ön-uçuş) = tur-2 H04; `api_cagri_sayisi` = 0.
  - `H04-t3o` (duman/ön-uçuş/tam) = tur-2 H04; `api_cagri_sayisi` = 0.
  - İkisinde de `GERI_BESLEME_HASH["deger"]` tur 2 ile aynı.
- **Ortak (yalnız rapor):** O01'in onardığı kör nokta problemlerinde H06 eleştirmeninin DEFECT duyarlılığı; g = (H06 − H04)/(O01 − H04).

## T3.7 Tur 3 sonrası K5'e gönüllü geçiş ölçütü (ön-kayıt)

Durma kuralı (ardışık 2 tur Δ < 1 pp) tetiklenmese de tur 3 tahlilinden sonra **K5'e geçilir**. Gerekçe tahlil-tur2 §7:
konu stratejilerinin hepsi kapanmış olur, kalan hata kütlesi V-yöntemlerin erişemediği kör noktada kalır ve her ek val seçimi
test düşüşü riskini büyütür. Kurallar sırayla uygulanır, ilk tutan geçerlidir:

- **K5-a (İNCELE açık):** H06, O01 ya da regresyon kollarında çözülmemiş bir İNCELE varsa K5 bekler. En çok **1 onarım
  koşumu** yapılır; bu tur sayılır ama yeni hipotez açılmaz. Onarım sonrası K5-b/c'ye dönülür.
- **K5-b (H06 TUT):** H06 şampiyon adayı olur, H04 ablasyon adımına iner. Tur 4'te H06 kartında koşullu ön-kayıtlı iki kol
  koşulur, sonra K5'e geçilir. Bu kollar şampiyonu değiştirmez, yalnız H06 iddiasının kapsamını belirler:
  - **H06a** (içerik plasebosu, zorunlu): "eleştiri içeriği" ile "ek bakış/şans" etkisini ayırır.
  - **K02** (görünür-filtreli çoğunluk oyu, eşit ortalama çağrı; önerilir): eşit örnekleme bütçesi kontrolü.
  - K5 kollarına H06 eklenir; HumanEval'deki ek çağrı maliyeti beyan edilir.
- **K5-c (H06 ÖLDÜR, tüm dallar):** doğrudan K5'e geçilir. Şampiyon **H04**.
  - Konu stratejisi 4 makalede "başarısız denemeler / ablasyon" satırı olarak yazılır, O01 ile birlikte yorumlanır (O01
    raporlama dalı O-a/b/c).
  - İsteğe bağlı tek istisna: şef H01 "Simple" ablasyonunu kanıt paketine eklemek isterse tur 4'te koşulabilir. Val seçimi
    değildir, şampiyonu değiştirmez.
- **Durma sayacı:** tur 3'ün en iyi Δ'sı = H06 − H04. O01 sayaca **girmez** (oracle). Δ < 1 pp ise sayaç 1/2 olur. Bu tek
  başına K5'i tetiklemez, ama K5-c kuralı zaten geçişi verir.
- **K5 test kolları** (tahlil-tur2 §10, değişmeden): baseline, H04 (önekleriyle), H03 (önekleriyle), resample6 (T=0.2),
  `baseline_resample6_T08`. K5-b'de buna H06 eklenir. **O01 hiçbir dalda K5'e girmez.** H04 − H03 test farkı için ön-kayıtlı
  beklenti +0.5…+2.0 pp (D1 riski).

## T3.8 Toplam tahmini bütçe (tur 3)

| kol | canlı API çağrısı (≈) | canlı token (≈) | not |
|---|---|---|---|
| H06 `H06_repl_k5_deger_elestiri` (duman + ön-uçuş + tam) | 1800–2300 | 1.1–1.4M | döngü kısmı H04 önbelleğinden (0 canlı); yalnız eleştiri + revizyon canlı |
| O01 `O01_ORACLE_k5_deger` | 350–500 (tavan 700) | 0.8–1.0M | yalnız H04 kör nokta problemlerinde devam turları |
| referanslar `baseline-t3`, `H04-t3`, `baseline-t3o`, `H04-t3o` | 0 | 0 | tamamı önbellekten; `H04-t3o` tam koşum yalnız sandbox süresi |
| **toplam** | **≈ 2150–3000** | **≈ 1.9–2.4M** (liste fiyatıyla ≈ 0.35 USD; Free mode'da 0) | |

Duvar saati: ardışık iki kuyruk ≈ 60–80 dk (API ≈ 20 dk + sandbox + kademeli kapılar). Birikimli ≈ 3.5–4 sa, yani 12 saatlik
bütçenin ≈ %33'ü, 6 turdan 3'ü. Bütçe tavanı (ücretsiz katman, ≤ 12 sa, para harcanmaz) aşılmıyor.

## T3.9 Kullanıcı onayı

- **O01: KULLANICI ONAYI GEREKİR** (şef kısıtı 1: gizli test geri beslemesi = oracle; yalnız etiketli üst sınır). Onay kaydı
  `orkestrasyon_durumu.md`'de 2026-10-18 "Tur 3 kapsamı (şef, yetki devri)" satırında. Şef kuyruğa almadan önce doğrular. Bu
  dosya ve O01 kartı onayı kendileri vermez.
- **H06** protokol, split, metrik veya veri değiştirmiyor. Eleştirmen ve revizyon yalnız problem metnini, görünür testi ve aday
  kodu görür. Çağrı tavanı (6) korunur. Ortalama çağrı ve token artışı kartta beyanlı. Eşit-bütçe iddiası H06 için kurulmaz;
  karşılaştırma ablasyon olarak raporlanır.
- Çekirdeğe varsayılanı geriye uyumlu iki bayrak eklenir: `--elestirmen` (varsayılan `yok`) ve `--test-kaynagi` (varsayılan
  `gorunur`). Kanıtları `H04-t3` ve `H04-t3o`. Rakip koduna, `scripts/ortak/`'a ve `deger_probu.py`'ye dokunulmaz.
- Koşullu tur-4 kolları (H06a, K02) protokol değiştirmez. K02 bir eşit-bütçe kontrol koludur ve T=0.2'de kalır.

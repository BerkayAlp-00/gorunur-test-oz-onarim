# Literatür Çıpası (K1.5, çıpa modu): 11.2 Kapalı Döngü Öz-Düzeltme (REPL geri beslemesi)

*Hazırlayan: literatur-arastirmacisi (çıpa modu) · Tarih: 2026-10-16 (rev. 2: taban model değişikliği) · BibTeX: `notlar/references-cekirdek.bib`*
*Kapsam (GÜNCEL): **Ministral 3 8B Instruct** (Mistral API, `ministral-8b-2512`, ücretsiz katman / Free mode) ·
Val = MBPP-sanitized test (257) · Test = HumanEval (164, kilitli)*
*Önceki taban model Llama-3.1-8B-Instruct (Groq) kullanıcı kararıyla 2026-10-16'da terk edildi. Llama çıpası silinmedi, dosyanın
sonundaki **"Önceki model (terk, 2026-10-16)"** bölümüne taşındı.*

> **En önemli uyarı:** Ministral 3 8B Instruct için **yayımlanmış bir HumanEval veya MBPP pass@1 değeri yok**. Ne Mistral'ın
> resmî kaynaklarında (model kartı, docs, teknik rapor arXiv:2601.08584) ne de bağımsız bir ölçümde (EvalPlus leaderboard,
> arXiv taramaları) bulunamadı. Aşağıdaki çıpa bu yüzden **vekil (proxy) çıpadır**. Kaynağı, emekliye ayrılmış önceki nesil
> Ministral 8B (2410) ile Ministral 3 8B Base değerleridir. Bunlara, harness farkı Llama-3.1-8B üzerinde ölçülerek aktarıldı
> (§M2). Kendi baseline ölçümümüz bu model için **ilk açık HumanEval/MBPP-sanitized pass@1 ölçümü** olacak. Bu, makalede bir
> katkı satırı olarak yazılabilir.
>
> **Katalog çıpası güncellenmeli:** `konu.md`'deki "7–8B yerel modellerde ~%30–40 bandı" ifadesi güncel 8B instruct modeller için
> geçersiz. Vekil aralık MBPP-sanitized için %54–69, HumanEval için %76–83.

---

## M0. Taban model ve API (Mistral, güncel)

### M0.1 Model kimliği
| Kimlik | Model | Durum (docs.mistral.ai, erişim 2026-10-16) | Öneri |
|---|---|---|---|
| **`ministral-8b-2512`** | Ministral 3 8B, v25.12, çıkış 2025-12-02, Apache 2.0, bağlam 256k, $0.15/M token | **Aktif.** Kullanımdan kaldırma tarihi yok | **ÖNERİLEN.** Tarihli kimlik olduğu için sürüm sabit kalır. Config'e yazılır |
| `ministral-8b-latest` | Takma ad. Model sayfası `ministral-8b-2512` yanında "+1" ek takma ad gösteriyor. Yalnız üçüncü taraf bir sayfa (cloudprice.net) bunu 2512'ye eşliyor | **Resmî olarak doğrulanamadı** | Kullanmayın. Takma ad sessizce yeni sürüme kayabilir, bu da deney ortasında model değişmesi demek. Koşum başında `GET /v1/models` yanıtı loglanmalı |
| `ministral-8b-2410` | Ministral 8B (24.10, önceki nesil) | **Kullanımdan kaldırıldı 2025-12-02, emekli 2025-12-31.** Docs'taki yerine geçen model: Ministral 3 8B | Erişilemez. Yalnız literatür vekili olarak kullanılır |
| Alternatif | Ministral 3 14B veya 3B (docs v25.12, aktif. API adları doğrulanmadı; model sayfalarından teyit edin) | Aktif | Yalnız 8B'ye Free mode'da erişim yoksa. Kapsamdaki "8B dışı modeller hariç" kısıtına takılır, kullanıcı onayı gerekir |

- **Varyant ve hassasiyet:** API'deki modelin Instruct varyantı olduğu varsayılıyor. HF'de Ministral 3 8B'nin Base (BF16),
  Instruct (FP8) ve Reasoning (BF16) varyantları var. API'nin hangi ağırlık ve hassasiyetle sunduğu yazılmıyor, bu beyan edilir.
- **Mistral'ın önerdiği sıcaklık:** HF Instruct kartı "a temperature below 0.1" öneriyor (örnek kodda `TEMP = 0.15`). Protokolümüz
  5 seed için T>0 istiyor. Öneri **T=0.2** (Chen 2021'de pass@1 için en iyi değer), tüm kollarda aynı. Bu, üreticinin önerisinden
  sapmadır ve beyan edilir. T=0.1 de seçilebilir, ama o zaman seed'ler arası çeşitlilik azalır ve yeniden örnekleme kolu zayıflar.

### M0.2 Ücretsiz katman ("Experiment plan", artık "Free mode"): rate limit ve veri kullanımı
- **Ad değişikliği:** Mistral'ın güncel resmî dokümanları "Experiment plan" ifadesini artık kullanmıyor, **"Free mode"** diyor.
  Studio quickstart'tan iki alıntı: "Free mode: API access is enabled by default with no credit card required" ve
  "You are in Free mode with limited usage and rate limits". Eski Experiment plan yardım sayfası (help.mistral.ai/…/455206)
  2026-10-16'da **404** döndü.
- **Resmî rate limit bilgisi** (help.mistral.ai makale 698531, tarih 2026-08-12, ve docs "Usage and limits"):
  - "Free mode (the default) has the lowest limits, intended for evaluation and prototyping."
  - "Rate limits are applied per model."
  - Limitler organizasyon düzeyinde: "set at the organization level and apply across all your workspaces".
  - Limit türleri: istek/sn ("Requests per second: the request throughput limit for the model"), token/dk ve aylık dahil kullanım.
  - Kesin değerler için: "See your current limits, usage, and tier on the Limits page of the Admin panel."
  - **Mistral sayısal değer YAYIMLAMIYOR.**
- **Eski, doğrulanamamış üçüncü taraf değerleri:** Experiment plan dönemi için ~1 istek/sn, ~500K token/dk ve model başına
  ~1B token/ay bildiriliyor (cheahjs/free-llm-api-resources). unified.to "~2 RPM" diyor, yani kaynaklar çelişkili. aifreeapi.com
  (2026-10-09) bu değerlerin "no longer current" olduğunu söylüyor. **Bu değerler hız sınırlayıcıya yazılmaz.**
- **Eylem:** Kullanıcı, Admin panel > Limits sayfasındaki `ministral-8b-2512` satırını (RPS, TPM, aylık) `env/ortam-yerel.md`'ye
  kaydetmeli. İstemcinin 429 geri çekilmesi korunur.
- **Bütçe hesabı (ölçüm değil, hesap):** ~15k çağrı × ~1.5k token ≈ 22M token. Eski 1B/ay değeri geçerliyse bu aylık sınırın çok
  altında kalır. Darboğaz büyük olasılıkla **istek/sn** olur. 1 RPS'de 15k çağrı ≈ 4.2 saat duvar saati. Ücretsiz katmanda API
  maliyeti 0. Ücretli olursa $0.15/M token ile ≈ 3.3 USD, tavan 10 USD'nin altında.
- **Veri kullanımı** (resmî, help.mistral.ai makale 347617, tarih 2026-08-31):
  - Free mode'da Mistral "may use your data (input and output)" ile modellerini eğitebilir.
  - Pay-as-you-go'da "Customers retain full control over this processing and have the right to opt out at any time".
  - Makale "You have the right to opt out of this program at any time" diyor ve ayrı bir opt-out makalesine bağlantı veriyor.
  - Üçüncü taraf bir kılavuz (aifreeapi.com), Admin panel > Privacy altında "Anonymous improvement data" seçeneğinin kapatılmasını
    öneriyor. **Bu adım resmî kaynakta doğrulanamadı.**
  - **Etki:** Gönderilenler yalnız kamuya açık HumanEval/MBPP metinleri ve model çıktıları, kişisel veri yok. Anahtar
    `MISTRAL_API_KEY` olarak `env/.env`'de, Groq anahtarıyla aynı kurallarla (.gitignore, loga yazılmaz) tutulur.
  - **Beyan:** Gönderilen benchmark verisi gelecekteki Mistral eğitimlerine girebilir. Bu, gelecekteki kirlilik riskini artırır,
    ama bu çalışmanın ölçümünü etkilemez.

---

## M2. Literatür değeri ve aralığı: Ministral 3 8B (GÜNCEL replikasyon çıpası)

### M2.1 Bulunan değerler
| # | Kaynak | Model | Küme | pass@1 (%) | Protokol | Bağımsız mı |
|---|---|---|---|---|---|---|
| X1 | Ministral 3 teknik raporu, arXiv:2601.08584, Tablo 3 (`liu_2026_ministral3`) | **Ministral 3 8B Base** | MBPP (sürüm belirtilmemiş) | **70.0** | **3-shot** pass@1, base model | Hayır |
| X2 | Aynı rapor, Tablo 5, ve HF kartı | Ministral 3 8B **Reasoning** | LiveCodeBench v6 | 61.6 (rapor metni "pass@5" diyor) | Farklı benchmark ve varyant | Hayır. Çıpa için kullanılmaz |
| X3 | HF `Ministral-8B-Instruct-2410` kartı, Code & Math tablosu (`mistral_2024_ministral8bcard`) | Ministral 8B Instruct **2410** (önceki nesil, emekli) | HumanEval / MBPP | **76.8 / 70.0** | Mistral iç değerlendirme çerçevesi. Blog (2024-10-16): "re-evaluated all models with our internal framework" | Hayır |
| X3' | Aynı kartın özet bloğu | Aynı | HumanEval / MBPP | 77.4 / 67.7 | Aynı kartta **çelişkili** ikinci değer seti | Hayır |
| X4 | Aynı tablo (Mistral iç çerçevesi) | **Llama 3.1 8B Instruct** | HumanEval / MBPP | **67.1 / 69.7** | Mistral'ın iç harness'ı | Llama için bağımsız (harness kalibrasyonu) |
| — | EvalPlus results.json (2026-10-16) | Ministral (hiçbir sürüm) | — | **Kayıt yok** | — | — |
| — | arXiv ve web taraması | Ministral 3 8B Instruct | HumanEval / MBPP | **Bulunamadı** | — | — |

### M2.2 Vekil çıpanın türetilmesi (harness farkının aktarımı)
Mistral'ın iç çerçevesi aynı tabloda Llama-3.1-8B-Instruct'ı da ölçmüş (X4). Llama için bağımsız ölçümler de var (Önceki model
bölümü, A.1). Böylece **Mistral-iç değerler ile bizim protokolümüze yakın ölçümler arasındaki fark** kalibre edilebiliyor.

**MBPP:**
- Mistral-iç Llama MBPP değeri: 69.7.
- Llama'nın sanitized ailesindeki bağımsız ölçümleri: 55.6 (Arimbur, 257 görev), 67.7 (ControlLLM, MS), 68.3 (EvalPlus).
- Fark = 69.7 − {55.6, 67.7, 68.3} = **{14.1, 2.0, 1.4} pp**.
- Ministral 8B (2410) MBPP değerleri: 70.0 (X3) ve 67.7 (X3'). Farklar çıkarılınca:
  - 70.0'dan: {55.9, 68.0, 68.6}
  - 67.7'den: {53.6, 65.7, 66.3}
- **Vekil aralık: 53.6 – 68.6.**

**Nesil farkı (2410 → Ministral 3):** Ministral 3 8B Base'in 3-shot MBPP değeri (70.0, X1), 2410 Instruct değeriyle aynı. Yönü
bilinen bir kayma kanıtı yok, ek düzeltme uygulanmadı. **Bu varsayım doğrulanamaz ve beyan edilir.**

**HumanEval:**
- Mistral-iç Llama HumanEval değeri: 67.1. Llama'nın Mistral dışı ölçümleri: 65.9–72.6.
- Fark (dış − iç): **−1.2 ile +5.5 pp**.
- Ministral 8B 2410'un 76.8 / 77.4 değerlerine uygulanınca **vekil aralık 75.6 – 82.9**.

### M2.3 Replikasyon kapısı argümanları (HAZIR, Ministral 3 8B)
Değerler oran (0–1) biçiminde. Metrikler yüzde ise ×100.

**(a) K3 kapısı, MBPP-sanitized val (257):**
```
python SK/replikasyon_kapisi.py --kok WS --metrik val_pass1 --yon max \
  --lit 0.536 --lit-ust 0.686 --tolerans 0.030 \
  --kaynak "VEKIL: Ministral-8B-Instruct-2410 HF karti MBPP 70.0/67.7 (Mistral ic cerceve) - Llama-3.1-8B harness farki [1.4,14.1]pp (Mistral-ic 69.7 vs Arimbur 2026 arXiv:2604.10508 55.6, Wei 2025 arXiv:2501.10979 67.7, EvalPlus 68.3); Ministral 3 8B Base MBPP 3-shot 70.0 (arXiv:2601.08584 Tab.3) — erisim 2026-10-16"
```
- **Tolerans 0.030 gerekçesi:** 257 görevde p≈0.61 için tek koşumun binom SE'si √(0.61·0.39/257)=0.030. Vekil belirsizliği zaten
  aralık genişliğine (15 pp) yansıtıldı. Toleransı ayrıca büyütmek R4'e aykırı olur. Mistral API'sinin determinizmsizliği için
  literatürde değer yok. 5 seed'in kendi std'si K3'te ölçülür ve `replikasyon.md`'ye yazılır.
- YEŞİL [0.506, 0.716] · SARI [0.476, 0.746].
- **Yorum kuralı (önemli):** Bu model için doğrudan bir literatür değeri olmadığından YEŞİL sonuç "replikasyon" değil, **"makul
  bant içinde"** anlamına gelir. `replikasyon.md`'ye "vekil çıpa, protokol farkı belgesi ekli" notu zorunludur. Böylece R4'teki
  SARI belge şartı peşinen karşılanır. 0.476'nın altı (KIRMIZI) büyük olasılıkla prompt, fonksiyon adı ayrıştırma veya kod çıkarma
  hatasıdır ve teşhis için rakip-kurucuya gider.

**(b) K5 referansı, HumanEval 164 (yalnız K5'te):**
```
python SK/replikasyon_kapisi.py --kok WS --metrik test_pass1 --yon max \
  --lit 0.756 --lit-ust 0.829 --tolerans 0.032 \
  --kaynak "VEKIL: Ministral-8B-Instruct-2410 HF karti HumanEval 76.8/77.4 (Mistral ic cerceve) + Llama-3.1-8B harness farki [-1.2,+5.5]pp (Mistral-ic 67.1 vs Meta 72.6, EvalPlus 69.5, Wei 2025 70.7, Arimbur 2026 67.1/65.9) — erisim 2026-10-16"
```
- Tolerans: n=164, p≈0.79 için √(0.79·0.21/164)=0.032. YEŞİL [0.724, 0.861].
- **Zayıf çıpa:** Yalnız ikincil bir geçerlilik kontrolüdür ve önceki nesil modele dayanır. Sapma bulunursa makalede "vekil
  çıpadan sapma" olarak raporlanır. Test sonucunu geçersiz kılmaz.

---

## 1. Rakip ve protokol kaynakları (modelden bağımsız)

### 1.1 HumanEval (test, kilitli)
- **Künye:** Chen, M. vd. (2021). *Evaluating Large Language Models Trained on Code.* arXiv:2107.03374. `chen_2021_humaneval`
- **İçerik:** 164 el yazımı Python problemi. Her problemde imza, docstring, gövde ve birim testleri var (ortalama 7.7 test/problem,
  §2.2). Codex-12B pass@1 %28.8. Problem başına 100 örnekle %70.2 (özet).
- **Resmî depo:** https://github.com/openai/human-eval
  - **Sabitlenecek commit:** `6d43fb980f9fee3c892a914eda09951f772ad10d` (master, 2025-01-17, "Merge PR #54 fix-running").
  - Bir önceki kararlı commit: `312c5e5532f0e0470bf47f77a6243e02a61da530` (2021-11-30).
  - Kendi sandbox'ımızı kullandığımız için depo yalnız **veri ve `estimate_pass_at_k`** referansı olarak sabitlenir (R1).
- **Görünür testler:** HumanEval'de ayrı bir görünür test kümesi yok. LDB (Zhong vd. 2024) bunları görev metninden çıkarır:
  "we extract the given visible test cases from the task description" (docstring örnekleri). Şef kısıtı 1 bununla uyumlu: geri
  besleme yalnız docstring `>>>` örneklerinden gelir, `test` alanındaki `check()` gizli kalır.
- **Sandbox:** Orijinal çalışma gVisor container ve eBPF ağ engeli kullanır (§2.3). Bizdeki karşılığı: her yürütme ayrı süreçte,
  zaman aşımıyla ve geçici dizinde (şef kısıtı 4). Arimbur (2026) test başına 15 sn zaman aşımı kullanır.

### 1.2 Tarafsız pass@k kestiricisi (Chen vd. 2021, Denk. 1)
Problem başına n örnek üretilir, c tanesi testleri geçer:

    pass@k = E_problems [ 1 - C(n-c, k) / C(n, k) ]

- Sayısal olarak kararlı NumPy uygulaması (Şekil 3): `if n - c < k: return 1.0; return 1 - np.prod(1 - k / np.arange(n - c + 1, n + 1))`.
- `1-(1-p̂)^k` kestiricisi makaleye göre **aşağı yanlıdır**, kullanılmaz.
- Orijinal çalışmada n=200, k≤100. Bizde n=5 seed örneği var: pass@1 = ortalama c/n, pass@5 ise yukarıdaki formülle. Not: 5
  baseline seed'i, eşit bütçeli yeniden örnekleme kıyası için **pass@5 oracle tavanını** ek maliyetsiz verir (§4.M).
- **Sıcaklık:** 679M modelde pass@1 için en iyi T=0.2, pass@100 için T=0.8 (§3.3). Önerimiz: ana pass@1 için **T=0.2**,
  top_p=1.0, tüm kollarda aynı. Mistral önerisinden sapma için bkz. M0.1.

### 1.3 MBPP ve sanitized ayrımı (val)
- **Künye:** Austin, J. vd. (2021). *Program Synthesis with Large Language Models.* arXiv:2108.07732. `austin_2021_mbpp`.
  974 görev. En büyük model (137B) few-shot ile %59.6.
- **Split tanımı (resmî README, google-research/mbpp):** test = task_id 11–510, validation = 511–600, train = 601–974, few-shot
  prompt = 1–10. Sanitized alt küme ("hand-verified", `sanitized-mbpp.json`) bu bölmeleri aynen devralır: "inherited from the
  above groupings".
- **HF `google-research-datasets/mbpp`, sanitized config sayıları (datasets-server, 2026-10-16):** train 120 · validation 43 ·
  **test 257** · prompt 7 = 427. Full config: 374/90/500/10 = 974. Lisans CC-BY-4.0.
- **Görünür test kuralı (literatürde standart):**
  - Self-Debugging ilk testi prompta koyar: "keeping the remaining 2 unit tests hidden for full evaluation".
  - LDB: "we use the first test case of each problem as the visible test case and use the rest as hidden".
  - Şef kısıtı 1 ile birebir uyumlu. **Final değerlendirme `test_list`'in tamamıyla (3 assert) ve `test_imports` ile yapılır.**
- **EvalPlus ilişkisi:** EvalPlus MBPP/MBPP+, sanitized'dan (427) türetilen 399 görevlik bir alt küme kullanır. v0.2.0'da
  (2024-04-17) bozuk görevler çıkarıldı ve küme 378'e indi. README: "~4pp pass@1 improvement could be expected". Bu sayılar
  257'lik sanitized-test ile aynı küme değildir.

---

## 2. Literatür değeri ve aralığı
GÜNCEL çıpa: **§M2** (Ministral 3 8B). Llama-3.1-8B çıpası (eski §2.1–2.2) dosya sonundaki **"Önceki model (terk, 2026-10-16)"**
bölümüne taşındı. Llama ölçümleri, M2.2'deki harness farkı kalibrasyonunun girdisi olarak geçerli.

---

## 3. Değerlendirme protokolü ayrıntıları ve bilinen tuzaklar

| Tuzak | Kanıt / kaynak | Bu çalışmadaki önlem |
|---|---|---|
| **Gizli testle geri besleme (oracle sızıntısı)** | Olausson 2024: "We assume access to the full set of tests in executable form". Arimbur 2026'da geri besleme ve skor aynı test hattından gelir. Reflexion, Self-Debugging/AlphaCode/CodeRL için "rely upon ground truth test cases that invalidate pass@1 eligibility" der | Ana kol yalnız görünür testi kullanır (MBPP ilk assert, HumanEval docstring örneği). Oracle kolu ayrıca etiketlenir ve üst sınır olarak raporlanır. **Arimbur ve Olausson'un kazanç sayıları oracle sayılır** (§4) |
| **Eşit bütçe** | Olausson 2024: kazançlar "often modest", küçük bütçede örneklemeye eşit ya da altında. Öneri n_fr=1, bütçe ilk örneklere harcanmalı. Arimbur 2026: Llama 3.1 8B HumanEval'de yeniden örnekleme pass@5 79.9, öz-onarım 76.8 | Aynı çağrı ve token bütçesiyle yeniden örnekleme kolu zorunlu. **Konuşlandırılabilir kıyas:** k+1 örnek üret, görünür testi geçen ilkini seç (resample + filtre). pass@k (oracle seçim) yalnız üst sınırdır |
| **Görünür testin yanlış pozitifi** | Reflexion: kendi ürettiği testlerde yanlış pozitif oranı MBPP'de %16.3, HumanEval'de %1.4. Stroebl vd. 2024: kusurlu doğrulayıcı (birim test) doğruluğa tavan koyar, zayıf modelde yanlış pozitif oranı daha yüksektir, optimum örnek sayısı çoğu zaman <10 | Hem baseline hem döngü için "görünürü geçti, gizlide kaldı" oranı raporlanır (K3.5 hata analizine girdi) |
| **MBPP'deki bozuk görevler** | EvalPlus v0.2.0: bozuk test listeleri nedeniyle 399'dan 378'e | 257'lik sanitized'da bozuk görevler kalır ve tavanı düşürür. Literatür kıyasında küme farkı beyan edilir |
| **Prompt hassasiyeti** | Önceki model A.1: aynı modelde MBPP değerleri 55.6–72.8 arasında. Arimbur'da aynı model, T=0, R0: ana koşum 67.1, ablasyon 65.9 | Prompt sürümü hash'lenir (alan-protokolleri §09). Tüm kollarda aynı sistem promptu. Prompt varyantı ayrı bir manipülasyondur |
| **Sıcaklık karışıklığı** | Arimbur'da öz-onarım T=0, yeniden örnekleme T=0.8, kendisi de "confounds error feedback with decoding temperature" diyor. Olausson tüm kollarda T=0.8. Chen 2021: pass@1 için T=0.2 en iyi. Mistral kartı T<0.1 öneriyor | Tüm kollar aynı T (öneri 0.2). İkinci bir duyarlılık noktası (T=0.8) ancak bütçe kalırsa |
| **API determinizmsizliği ve model sürümü** | Groq'ta T=0'da bile 1.2 pp oynama ölçülmüş (Arimbur). Mistral için ölçüm yok. alan-protokolleri §09: "API modeli değişir". Mistral `-latest` takma adı sürüm kaydırabilir | 5 seed. Tarihli kimlik `ministral-8b-2512` kullanılır. Sağlayıcı ve tarih config'e yazılır. Kollar aynı gün ve aynı hız sınırlayıcıyla koşar |
| **Ücretsiz katman koşulları** | Mistral Free mode: sayısal limitler yayımlanmıyor, limitler model başına uygulanıyor. Girdi/çıktı eğitimde kullanılabilir (help.mistral.ai 347617) | Limits sayfası değerleri `env/`'e kaydedilir. 429 geri çekilmesi korunur. Veri kullanımı beyan edilir (M0.2) |
| **Test kirliliği** | Riddell vd. 2024 (ACL): kod benchmark'ları ile açık ön-eğitim korpusları arasında "substantial overlap" var. Benzer çözümü görülmüş alt kümelerde performans anlamlı ölçüde yüksek. HumanEval ve MBPP 2021'de yayımlandı, Ministral 3 Aralık 2025'te çıktı | Beyan zorunlu. Ana iddia mutlak pass@1 değil, **aynı model içindeki göreli Δ** olur |
| **Küçük modelde öz-düzeltme yeteneği** | Reflexion Tablo 4: starchat-beta 0.26 → 0.26, kazanç yok; yazarlar "emergent quality of stronger, larger models" diyor. Huang vd. 2024: dış geri besleme olmadan öz-düzeltme performansı düşürebilir. Kamoi vd. 2024 (TACL): güvenilir dış geri besleme varsa öz-düzeltme işler. Ding vd. 2024 CYCLE: 350M–3B modeller prompt ile zayıf, ince ayar gerekir. Arimbur 2026: modern 8B instruct modeli yalnız prompt ile onarım yapabiliyor | Yürütmesiz saf "eleştirmen" kolu ile REPL kolu ayrılır. Hipotez: kazancı dış sinyal (hata mesajı) taşır |

---

## 4. Manipülasyon başına literatürde bildirilen etki büyüklükleri

Kısaltmalar: **V** = görünür testle geri besleme (ana protokolümüz), **O** = oracle (gizli testle) geri besleme, **S** = modelin
kendi ürettiği testler. Δ'lar mutlak pp'dir. **Ministral 3 8B için hiçbir öz-onarım ölçümü bulunamadı.** Aşağıdaki tablolar
literatürdeki ham sayılardır. Ministral'a uyarlanmış beklentiler ve tavanlar **§4.M**'de.

### M1. Tek-pas baseline: bkz. §M2

### M2. REPL hata mesajı geri beslemesi (k=1… tur)
| Çalışma | Model | Benchmark | Geri besleme | Baseline → sonuç | Δ | Kurtarma oranı r = Δ/(100−p0) |
|---|---|---|---|---|---|---|
| Self-Debugging (Chen vd. 2024), Tablo 2c, ≤10 tur, greedy | Codex | MBPP-500 | V (1 görünür assert), UT | 61.4 → 69.4 | **+8.0** | 0.21 |
| | GPT-3.5 | MBPP | V, UT | 67.6 → 72.2 | +4.6 | 0.14 |
| | GPT-4 | MBPP | V, UT | 72.8 → 80.6 | +7.8 | 0.29 |
| | **StarCoder-15B** | MBPP | V, UT | 47.2 → 52.2 | **+5.0** | 0.09 |
| | StarCoder-15B | MBPP | V, "Simple" (yalnız doğru/yanlış) | 47.2 → 50.6 | +3.4 | 0.06 |
| LDB (Zhong vd. 2024), Tablo 1, ≤10 tur | CodeLlama-34B | HumanEval / MBPP | V, SD+Trace | 49.4 → 54.3 / 51.2 → 57.2 | +4.9 / +6.0 | 0.10 / 0.12 |
| | StarCoder-15B | HumanEval / MBPP | V, SD+Trace | 39.0 → 39.0 / 51.6 → 54.8 | **0.0** / +3.2 | 0.00 / 0.07 |
| | StarCoder-15B | HumanEval / MBPP | V, LDB (ara değişken izleri) | 39.0 → 39.6 / 51.6 → 55.4 | +0.6 / +3.8 | 0.01 / 0.08 |
| | GPT-3.5 | HumanEval / MBPP | V, LDB | 73.8 → 82.9 / 67.6 → 76.0 | +9.1 / +8.4 | 0.35 / 0.26 |
| Arimbur 2026 | Llama 3.1 8B | HumanEval | **O**, minimal prompt, R1 / R4 | 67.1 → 73.2 / 76.8 | +6.1 / +9.8 | 0.19 / 0.30 |
| | Llama 3.1 8B | MBPP-san 257 | **O**, R1 / R4 | 55.6 → 66.9 / 71.6 | +11.3 / +16.0 | 0.25 / 0.36 |
| | Llama 3.3 70B | MBPP-san / HumanEval | O, R4 | 67.7 → 90.7 / 82.9 → 93.3 | +23.0 / +10.4 | 0.71 / 0.61 |
| | Llama 4 Scout | MBPP-san / HumanEval | O, R4 | 65.4 → 83.3 / 75.6 → 89.6 | +17.9 / +14.0 | 0.52 / 0.57 |
| | Llama 4 Maverick | MBPP-san / HumanEval | O, R4 | 72.0 → 92.6 / 87.2 → 93.9 | +20.6 / +6.7 | 0.74 / 0.52 |
| | Qwen3 32B | MBPP-san / HumanEval | O, R4 | 70.8 → 88.3 / 87.8 → 92.7 | +17.5 / +4.9 | 0.60 / 0.40 |
| | Gemini 2.5 Flash | MBPP-san / HumanEval | O, R4 | 63.8 → 93.8 / 86.6 → 96.3 | +30.0 / +9.8 | **0.83 / 0.73** |
| | Gemini 2.5 Pro | MBPP-san / HumanEval | O, R4 | 66.5 → 92.2 / 73.2 → 90.2 | +25.7 / +17.1 | 0.77 / 0.64 |
| Reflexion (Shinn vd. 2023), Tablo 2 | GPT-4 | HumanEval / MBPP (Py) | S (kendi ürettiği testler) | 0.80 → 0.91 / 0.80 → 0.77 | +11 / **−3** | 0.55 / <0 |
| Adnan & Kuhn 2025 ("fresh start") | llama3.1:8b | HumanEval | Belirtilmemiş (oracle olabilir), 6 deneme | 72.56 → 82.32 | +9.8 | 0.36 |
| Olausson vd. 2024 | Code Llama / GPT-3.5 / GPT-4 | HumanEval / APPS | O, T=0.8, eşit bütçe | HumanEval'de göreli kazanç Code Llama için "up to 10%", GPT-3.5 için "up to 3%" | Düşük bütçede ≤0 | — |

r değerleri tablodaki sayılardan tarafımızca hesaplanmıştır. Kaynaklarda r diye bir metrik yok.

### M3. Maksimum düzeltme turu taraması (k = 1 → 5): azalan getiri
- Arimbur 2026 (O): "two repair rounds capture 76–95% of achievable gains".
  - Llama 3.1 8B MBPP kümülatif değerleri: 55.6 / 66.9 / 69.6 / 70.8 / 71.6. Tur başına artış +11.3, +2.7, +1.2, +0.8.
    Yani R1, toplam R4 kazancının %71'ini veriyor.
  - HumanEval: +6.1, +2.4, +0.6, +0.6. R1'in payı %62.
- Self-Debugging: başarılı hata ayıklama "mostly end within 3 turns" (≤10 tur izinli).
- Adnan & Kuhn 2025: hata ayıklama etkinliği üstel olarak azalır. Modellerin çoğu "60-80% of their debugging capability within
  just 2-3 attempts" kaybeder. llama3.1:8b için λ=1.1142.
- Olausson 2024: sabit bütçede n_fr=1 "the best overall choice". Belirleyici olan başlangıç örneklerinin çeşitliliğidir.

### M3b. Eşit bütçeli yeniden örnekleme (zorunlu kıyas kolu)
- Arimbur 2026, HumanEval, Llama 3.1 8B: öz-onarım (O, T=0) **76.8** (195K token), yeniden örnekleme pass@5 (T=0.8, tarafsız
  kestirici) **79.9** (219K token). **8B'de yeniden örnekleme daha iyi.** 70B, Scout ve Qwen3'te öz-onarım eşit ya da daha iyi.
  Yazar kıyasın sıcaklıkla karıştığını belirtiyor. Yeniden örneklemenin kurtarma oranı 0.39, öz-onarımınki 0.30.
- Tülu 3: Llama 3.1 8B Instruct HumanEval pass@10 = 86.3 (oracle seçimli üst sınır).
- Hassid vd. 2024 (COLM): birim testle seçim yapıldığında küçük modelin tekrarlı kullanımı "consistent improvements" sağlar (≤%15).
- Stroebl vd. 2024: kusurlu doğrulayıcıyla yeniden örneklemenin bir tavanı var.

### M4. Eleştirmen ajanı vs saf hata mesajı
- Self-Debugging Tablo 2c (MBPP, V):
  - UT+Expl − UT: Codex +0.4, GPT-3.5 +2.0, GPT-4 −0.2, StarCoder 0.0.
  - UT+Trace − UT: Codex +1.4, GPT-3.5 +0.6, GPT-4 −0.4, StarCoder +1.0.
- Arimbur 2026 (O, HumanEval, R0→R2), Llama 3.1 8B: CoT +11.6, explain-then-fix +10.4, minimal +9.8. CoT ile minimal arasındaki
  fark +1.8 pp. Tek koşum olduğu için gürültü içinde.
- Olausson 2024:
  - Darboğaz, modelin kendi koduna geri bildirim verme yeteneğidir.
  - **Daha güçlü** bir model (GPT-4) geri bildirim verdiğinde kazanç belirgin artar.
  - İnsan geri bildirimi GPT-4'ün onarım başarısını %33.3'ten %52.6'ya çıkarır (1.58×).
  - GPT-4 geri bildirimi 80 örneğin 32'sinde yanlış, insanlarda 7'sinde.
- Huang vd. 2024 ve Kamoi vd. 2024: dış sinyal olmadan, prompt'lanmış LLM geri bildirimiyle başarılı öz-düzeltme gösteren çalışma
  yok (öz-düzeltmeye özellikle uygun görevler hariç).

### M5. Hata sınıflandırması (syntax / runtime / mantık-assertion)
- Arimbur 2026 hataları Python istisna türüne göre sınıflar: AssertionError, SyntaxError, TypeError/ValueError, NameError,
  IndexError/KeyError, Timeout.
  - Onarım oranları: **NameError ≈%77, SyntaxError ≈%66, AssertionError ≈%45 (HumanEval) / ≈%63 (MBPP)**.
  - HumanEval R0'da tüm modellerde assertion hataları baskın.
- Wang vd. 2024 (ICSE 2025): 6 LLM'in HumanEval hatalarından semantik ve sözdizimsel bir taksonomi çıkarır. Hatalar çoğunlukla
  "non-trivial, multi-line", görev karmaşıklığı ve test geçme oranıyla ilişkili.

### 4.M Ministral 3 8B bağlamında yeniden değerlendirme (GÜNCEL hipotez girdileri)
Aynı model için ölçüm olmadığından, **mutlak Δ yerine başlangıç pass@1'e göre ölçeklenmiş kurtarma oranı kullanılır**:
`r = Δ / (1 − p0)`. p0, K3'te **ölçülen** baseline pass@1'dir (oran). Bu biçim, farklı başlangıç doğruluklarını
karşılaştırılabilir kılar. Örnek: Llama 8B'nin MBPP'deki +16.0 pp'si, p0=0.556'da r=0.36'ya karşılık gelir. Ministral'da p0≈0.62
olursa aynı r, Δ≈+13.7 pp demektir. Llama sayıları **doğrudan aktarılmaz**, yalnız r üzerinden kullanılır.

| Manipülasyon | Beklenen etki (hipotez kartı) | "Dikkat" eşiği (denetim tetikler) | "Görülmemiş kadar iyi" tavanı (`beklenti.json`) | Dayanak |
|---|---|---|---|---|
| M2: V-geri besleme, MBPP-san val, k≤3 | r_V ≈ **0.07–0.29**, yani Δ ≈ (0.07–0.29)·(1−p0). p0=0.62 ise **+2.7 ile +11.0 pp** (merkez ~+5) | r_V > **0.25** (k=1) veya > **0.36** (k≤4). Bunlar 8B modelin **oracle** kurtarma oranları; V kolu bunları aşarsa sızıntı denetimi | r_V > **0.83**. Literatürdeki en yüksek oracle R4 kurtarma oranı (Gemini 2.5 Flash, MBPP-san) | Self-Debugging ve LDB V satırları (0.07–0.29); Arimbur O satırları |
| M2: V-geri besleme, HumanEval (yalnız K5) | r_V ≈ 0.05–0.30. p0≈0.79 ise **+1 ile +6 pp** | r_V > 0.19 (k=1) veya > 0.30 (k≤4) | r_V > 0.73 | LDB HumanEval satırları (0.00–0.35); Arimbur HumanEval O satırları |
| M3: k taraması 1→5 | R1, toplam kazancın **≥%60**'ını vermeli. k=2→5 arası ek kurtarma oranı ≤ 0.10 | Turlar arasında kazanç oranı artarsa (R(k+1) − R(k) > R(k) − R(k−1)) | k≥3'te tur başına kurtarma oranı > 0.05 | Arimbur: R1 payı %62–71, 2 tur %76–95; Adnan & Kuhn üstel sönüm |
| M3b: eşit bütçeli resample + görünür-test filtresi | V-döngü ile resample+filtre arasındaki fark **−3 ile +3 pp**. 8B'de resample hafif üstün olabilir | V-döngü, aynı seed'lerden hesaplanan **pass@5 (oracle)** değerini aşarsa, çünkü oracle seçimli örnekleme tavanının üstü sızıntı şüphesidir | V-döngü − resample > +8 pp | Arimbur 8B: resample r=0.39 > onarım r=0.30 (oracle bile); Olausson; Stroebl |
| M4: eleştirmen + hata mesajı vs saf hata mesajı | **0 ile +2 pp**. Yürütmesiz saf eleştirmen baseline'a göre ≈0 veya negatif | Ek kazanç > +3 pp | Ek kazanç > +5 pp. Eleştirmen gizli teste erişiyor mu denetlenir | Self-Debugging Expl/Trace farkları (−0.4…+2.0); Arimbur CoT +1.8; Huang; Kamoi |
| M5: hata sınıfları | Sıralama hipotezi modelden bağımsız: NameError > SyntaxError > AssertionError onarım oranı. Mutlak oranlar (%77/%66/%45–63) yalnız referanstır | AssertionError onarım oranı, Syntax'ınkini aşarsa | AssertionError onarım oranı > %80 (V'de) | Arimbur (7 model ortak ifade); Wang 2024 |

- **Sabit olmayan girdiler:** Tüm tavanlar K3'te ölçülen p0 ile `beklenti.json`'a **formül olarak** yazılır:
  `tavan_delta = r_tavan × (1 − p0_olculen)`. Sabit pp yazılmaz.
- **Ministral'a özgü belirsizlik:** Ministral 3 8B'nin vekil p0'ı Llama 8B'den yüksek (MBPP ~0.61, HumanEval ~0.79). Kalan
  hatalar daha zor olabilir, bu da r'yi düşürür. Arimbur'da yüksek p0'lı güçlü modellerin (Qwen3 32B, HumanEval) r'si 0.40 ile
  düşük kalıyor. Öte yandan model daha güçlü olduğu için onarım yeteneği r'yi artırabilir (70B ve Gemini'de r 0.6–0.8). Yönü
  bilinmiyor. Hipotez kartı iki yönü de açık yazmalı.
- **Oracle üst sınır kolu:** Raporlanırsa, beklentisi Arimbur 8B satırının r'si (k=1 için 0.25, k=4 için 0.36) etrafında, aralık
  0.25–0.83 (8B ile frontier arası).

---

## 5. Türkçe terim önerileri
kapalı döngü öz-düzeltme (closed-loop self-refinement) · öz-onarım (self-repair) · öz-hata ayıklama (self-debugging) ·
görünür/gizli test (visible/hidden test) · kâhin geri beslemesi (oracle feedback) · eşit örnekleme bütçesi (equal sampling
budget) · yeniden örnekleme (resampling) · tarafsız pass@k kestiricisi (unbiased pass@k estimator) · yanlış pozitif doğrulama
(false-positive verification) · test kirliliği (benchmark contamination) · hata ayıklama etkinliğinin sönümü (debugging decay) ·
kurtarma oranı (recovery rate, r = Δ/(1−p0)) · vekil çıpa (proxy anchor).

---

## 6. Kaynak listesi (URL ve erişim tarihi)
Tüm erişimler **2026-10-16** tarihlidir.

**Mistral / Ministral (rev. 2):**
- Mistral model listesi (sürümler, kullanımdan kaldırma): https://docs.mistral.ai/getting-started/models/models_overview/
- Ministral 3 8B model sayfası: https://docs.mistral.ai/models/ministral-3-8b-25-12
- Ministral 3 8B Instruct HF kartı: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Ministral 3 teknik raporu: https://arxiv.org/abs/2601.08584 · https://arxiv.org/html/2601.08584
- Ministral 8B Instruct 2410 HF kartı: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410
- "Un Ministral, des Ministraux" duyurusu (2024-10-16): https://mistral.ai/news/ministraux
- Rate limit yardım makalesi: https://help.mistral.ai/en/articles/698531-why-am-i-hitting-api-rate-limits-and-how-do-i-increase-them
- Veri eğitimi yardım makalesi: https://help.mistral.ai/en/articles/347617-do-you-use-my-user-data-to-train-your-artificial-intelligence-models
- Usage and limits: https://docs.mistral.ai/admin/billing-usage/usage-limits
- Studio quickstart (Free mode): https://docs.mistral.ai/getting-started/quickstarts/studio/activate-and-generate-api-key
- Fiyatlandırma: https://mistral.ai/pricing
- Eski Experiment plan sayfası (404): https://help.mistral.ai/en/articles/455206-how-can-i-try-the-api-for-free-with-the-experiment-plan
- Üçüncü taraf, doğrulanmamış: https://mintlify.com/cheahjs/free-llm-api-resources/providers/free/mistral-plateforme ·
  https://unified.to/blog/how_to_get_a_mistral_ai_api_key_and_connect_it_to_your_product ·
  https://www.aifreeapi.com/en/posts/mistral-api-free-tier · https://cloudprice.net/models/mistral/ministral-8b

**Protokol ve öz-düzeltme literatürü (rev. 1):**
- Chen vd. 2021, HumanEval: https://arxiv.org/abs/2107.03374 · tam metin https://ar5iv.labs.arxiv.org/html/2107.03374
- openai/human-eval commit geçmişi: https://github.com/openai/human-eval/commits/master
- Austin vd. 2021, MBPP: https://arxiv.org/abs/2108.07732
- MBPP README: https://github.com/google-research/google-research/blob/master/mbpp/README.md
- HF MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp · boyutlar: https://datasets-server.huggingface.co/size?dataset=google-research-datasets/mbpp
- Llama-3.1-8B-Instruct model kartı: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Grattafiori vd. 2024, Llama 3 Herd: https://arxiv.org/abs/2407.21783 · Tablo 2/18: https://arxiv.org/html/2407.21783v3
- EvalPlus leaderboard: https://evalplus.github.io/leaderboard.html · https://evalplus.github.io/results.json
- EvalPlus deposu (v0.2.0 notu): https://github.com/evalplus/evalplus
- Liu vd. 2023 EvalPlus: https://arxiv.org/abs/2305.01210 · https://neurips.cc/virtual/2023/poster/72990
- ControlLLM kartı: https://huggingface.co/ControlLLM/Control-LLM-Llama3.1-8B-OpenCoder8-Instruct · makale https://arxiv.org/abs/2501.10979
- Qwen2.5 raporu: https://arxiv.org/abs/2412.15115 · https://arxiv.org/html/2412.15115
- Tülu 3: https://arxiv.org/html/2411.15124
- Arimbur 2026: https://arxiv.org/abs/2604.10508 · https://arxiv.org/html/2604.10508v1
- Groq model dokümanı: https://console.groq.com/docs/model/llama-3.1-8b-instant
- Olausson vd. 2024: https://arxiv.org/abs/2306.09896 · https://arxiv.org/html/2306.09896v5 · https://proceedings.iclr.cc/paper_files/paper/2024/hash/9ddc141bdbf9d1db510cefff56c586ad-Abstract-Conference.html
- Chen vd. 2024 Self-Debugging: https://arxiv.org/abs/2304.05128 · https://ar5iv.labs.arxiv.org/html/2304.05128 · https://proceedings.iclr.cc/paper_files/paper/2024/file/2460396f2d0d421885997dd1612ac56b-Paper-Conference.pdf
- Shinn vd. 2023 Reflexion: https://arxiv.org/abs/2303.11366 · https://arxiv.org/html/2303.11366v4 · https://proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html
- Madaan vd. 2023 Self-Refine: https://arxiv.org/abs/2303.17651 · https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html
- Zhong vd. 2024 LDB: https://arxiv.org/html/2402.16906v6 · https://aclanthology.org/2024.findings-acl.49/
- Chen vd. 2023 CodeT: https://arxiv.org/abs/2207.10397 · https://iclr.cc/virtual/2023/poster/12011
- Ridnik vd. 2024 AlphaCodium: https://arxiv.org/abs/2401.08500
- Ding vd. 2024 CYCLE: https://web3.arxiv.org/abs/2403.18746 · https://2024.splashcon.org/details/splash-2024-oopsla/15/CYCLE-Learning-to-Self-Refine-the-Code-Generation
- Huang vd. 2024: https://arxiv.org/abs/2310.01798
- Kamoi vd. 2024: https://arxiv.org/abs/2406.01297
- Adnan & Kuhn 2025: https://arxiv.org/abs/2506.18403v2 · https://arxiv.org/html/2506.18403v2 · https://api.crossref.org/works/10.1038/s41598-025-27846-5
- Wang vd. 2024 (ICSE 2025): https://arxiv.org/abs/2406.08731
- Hassid vd. 2024: https://arxiv.org/abs/2404.00725
- Stroebl vd. 2024: https://arxiv.org/abs/2411.17501
- Riddell vd. 2024: https://aclanthology.org/2024.acl-long.761/

## 7. Doğrulama durumu ve belirsizlikler
**Ministral (rev. 2):**
- **Ministral 3 8B Instruct için doğrudan HumanEval/MBPP pass@1 değeri yok.** Çıpa vekildir. Vekil iki varsayıma dayanır:
  (a) Mistral iç harness farkı modelden bağımsızdır, (b) 2410'dan Ministral 3'e geçişte bu benchmark'larda kayma yoktur.
  İkisi de doğrulanamaz.
- Ministral 8B 2410 HF kartında iki çelişkili değer seti var: 76.8/70.0 ve 77.4/67.7. İkisi de aralığa dahil edildi.
- `ministral-8b-latest` takma adının 2512'ye eşlendiği yalnız üçüncü taraf kaynakta görüldü.
- Free mode'un sayısal limitleri resmî olarak yayımlanmıyor. Eski Experiment plan değerleri (1 RPS / 500K TPM / 1B ay)
  doğrulanamadı ve güncel olmayabilir.
- Opt-out adımı ("Anonymous improvement data") resmî kaynakta doğrulanamadı.
- Ministral 3 alternatiflerinin (14B/3B) API kimlikleri doğrulanmadı.

**Önceki literatür (rev. 1):**
- **Arimbur 2026** tek yazarlı, hakemsiz bir arXiv ön-baskısı (Nisan 2026) ve tekrarsız (tek koşum). Geri beslemenin gizli
  testlerden gelip gelmediği **açıkça yazılmıyor**. Aynı test hattı kullanıldığı için O olarak sınıflandırıldı.
- EvalPlus leaderboard'daki MBPP 68.3 değerinin hangi MBPP+ sürümüyle (399 veya 378) ölçüldüğü belirtilmiyor.
- ControlLLM'in "MS" değerinin (67.7) sanitized'ın hangi split'i olduğu (257 ya da 427) kartta yazmıyor.
- Herd Tablo 18'deki "MBPP 60.8" değerinin n=500 olduğu, ±4.3'lük güven aralığından çıkarıldı. Metin bunu açıkça söylemiyor.
- Self-Debugging'in tabloları arasında tutarsızlık var (Tablo 1b ve 5c'de farklı Codex/GPT-3.5 sayıları). Bu notta Tablo 2c
  kullanıldı.
- BibTeX'te doğrulanamayan alanlar boş bırakıldı ve `%` notuyla işaretlendi: NeurIPS/ICLR sayfa numaraları, bazı `primaryClass`
  değerleri, CYCLE'ın yayıncı sayfası, ICSE 2025 DOI'si.

---
---

## Önceki model (terk, 2026-10-16): Llama-3.1-8B-Instruct (Groq `llama-3.1-8b-instant`)

*Terk gerekçesi: Groq ve OpenRouter kullanılamıyor, kullanıcı kararı 2026-10-16. Bu bölüm silinmez. Ölçümler M2.2'deki harness
kalibrasyonunun girdisidir. Aşağıdaki kapı argümanları artık KOŞULMAZ.*

### A.1 Llama-3.1-8B-Instruct: tüm bulunan ölçümler (eski §2.1)

| # | Kaynak | Küme | Değer (pass@1, %) | Protokol | Bağımsız mı |
|---|---|---|---|---|---|
| H1 | Meta model kartı (`meta_2024_llama31card`) | HumanEval 164 | **72.6** | 0-shot, "internal evaluations library", T belirtilmemiş | Hayır (orijinal) |
| H2 | Grattafiori vd. 2024, Tablo 2 ve 18 (`grattafiori_2024_llama3`) | HumanEval | **72.6 ± 6.8** | 0-shot pass@1. ± değeri n=164 için %95 binom güven aralığıyla uyumlu | Hayır (H1 ile aynı) |
| H3 | EvalPlus leaderboard results.json (`evalplus_2024_leaderboard`) | HumanEval / HE+ | **69.5** / 62.8 | Greedy, chat ayarı ("prompted": true) | **Evet** |
| H4 | Wei vd. 2025 ControlLLM, HF kartı (`wei_2025_controlllm`) | HumanEval / HE+ | **70.7** / 66.5 | 0-shot instruct, greedy (`humaneval_greedy_instruct`) | **Evet** |
| H5 | Arimbur 2026 (`arimbur_2026_howmanytries`), R0 | HumanEval | **67.1**, ayrı bir koşumda 65.9 | **Groq ücretsiz katman**, T=0, minimal sistem promptu, 0-shot, tek koşum | **Evet** |
| H6 | Adnan & Kuhn 2025 (`adnan_2025_debuggingdecay`), Tablo 2 | HumanEval | **72.56** | `llama3.1:8b` (Ollama etiketi, niceleme belirtilmemiş), T belirtilmemiş | **Evet** |
| H7 | Lambert vd. 2024 Tülu 3, Tablo 6 (`lambert_2024_tulu3`) | HumanEval / HE+ | **pass@10 86.3** / 82.9 | pass@10. Örnekleme ayarı okunan kısımda yok | Evet (pass@10) |
| H8 | Ministral-8B-2410 HF kartı (Mistral iç çerçevesi) (`mistral_2024_ministral8bcard`) | HumanEval / MBPP | **67.1 / 69.7** | Mistral iç harness'ı | Evet |
| M1 | Meta model kartı ve Herd Tablo 2/18 | MBPP EvalPlus base (378) | **72.8 ± 4.5** | 0-shot | Hayır |
| M2 | Herd Tablo 18 | MBPP (n=500 olduğu ±4.3'lük güven aralığından çıkarılıyor) | **60.8 ± 4.3** | pass@1 | Hayır |
| M3 | EvalPlus leaderboard | MBPP (EvalPlus base; 399 veya 378, sürüm belirsiz) / MBPP+ | **68.3** / 55.6 | Greedy, chat | **Evet** |
| M4 | ControlLLM HF kartı | **MBPP-sanitized** ("MS") / MBPP+ | **67.7** / 70.4 | 0-shot instruct, greedy | **Evet** |
| M5 | Arimbur 2026 | **MBPP-sanitized 257** | **55.6** | Groq, T=0, minimal prompt ("function signature and docstring"; MBPP'de assert'in promptta olup olmadığı belirtilmemiş) | **Evet** |
| M6 | Yang vd. 2024 Qwen2.5, Tablo 8 (`yang_2024_qwen25`) | MBPP (sürüm belirtilmemiş) | 69.6 | Ayar belirtilmemiş. HumanEval değeri (72.6) Meta ile aynı, büyük olasılıkla kopya | Kısmen |

**Prompt formatı etkisi (gözlenen):** Aynı model ve aynı MBPP ailesinde ölçümler 55.6 ile 72.8 arasında (17 pp) dağılıyor.
Belgelenebilen nedenler:
1. **Küme farkı:** 257'lik sanitized ile 378'lik EvalPlus aynı küme değil. Bozuk görevlerin çıkarılması tek başına yaklaşık +4 pp
   ekler.
2. **Prompt farkı:** Arimbur'un minimal promptu (55.6) ile chat/instruct şablonları (67.7–68.3) arasında fark var. MBPP'de
   görünür assert promptta yoksa model fonksiyon adını tahmin etmek zorunda kalır. Bu bir çıkarımdır, makalede doğrulanmıyor.
3. **Groq determinizmsizliği:** T=0'da iki R0 ölçümü 67.1 ve 65.9 (Δ=1.2 pp).
4. **Groq'un TruePoint Numerics'i:** Dokümana göre "reduces precision only in areas that don't affect accuracy". Bağımsız
   doğrulama yok.

HumanEval'de dağılım daha dar: 65.9–72.6.

### A.2 Llama için hazırlanmış replikasyon argümanları (eski §2.2, artık KOŞULMAZ)
```
# K3 (MBPP-sanitized val) — terk
python SK/replikasyon_kapisi.py --kok WS --metrik val_pass1 --yon max \
  --lit 0.556 --lit-ust 0.683 --tolerans 0.030 \
  --kaynak "Arimbur 2026 arXiv:2604.10508 (Groq, MBPP-san 257, T=0: 55.6); Grattafiori 2024 arXiv:2407.21783 Tab.18 (MBPP 60.8); Wei 2025 arXiv:2501.10979 (MBPP-san 67.7, greedy 0-shot); EvalPlus leaderboard (MBPP 68.3, greedy) — erisim 2026-10-16"
# K5 (HumanEval) — terk
python SK/replikasyon_kapisi.py --kok WS --metrik test_pass1 --yon max \
  --lit 0.659 --lit-ust 0.726 --tolerans 0.036 \
  --kaynak "Meta Llama-3.1-8B-Instruct model karti / Grattafiori 2024 Tab.2 (72.6, 0-shot); EvalPlus leaderboard (69.5, greedy); Wei 2025 (70.7, greedy); Arimbur 2026 (Groq T=0: 67.1 / 65.9) — erisim 2026-10-16"
```
- **Aralık seçimi:** Alt sınır M5 (aynı sağlayıcı, aynı 257 görev). Üst sınır, sanitized ailesinin bağımsız greedy ölçümlerinin en
  yükseği (M3). Meta'nın 72.8'i alınmadı, çünkü farklı bir küme ve şirket içi harness ile ölçülmüş.
- **Tolerans:** 257 görevde binom SE 0.030. Groq oynamasının (1.2 pp) ~2 katı. YEŞİL [0.526, 0.713], SARI [0.496, 0.743].
  HumanEval: n=164'te binom SE 0.036. YEŞİL [0.623, 0.762].

### A.3 Llama'ya özgü hipotez önerileri (eski §4 M2 "Hipotez kartı için öneri", geçersiz; yerine §4.M)
- Beklenen etki (V, MBPP-san val, k=1–3): **+3 ile +8 pp**.
- "Görülmemiş kadar iyi" eşiği: V kolunda val Δ > +11.3 pp (k=1) veya Δ > +16.0 pp (k≤4), yani aynı model ve aynı küme için
  bildirilen oracle kazancının üstü. HumanEval'de K5 tavanı Δ > +9.8 pp. Mutlak tavan: val pass@1 > 0.80.
- Bu sabit pp eşikleri Ministral için **kullanılmaz**. §4.M'deki r tabanlı formüller bunların yerini alır. Llama'nın r değerleri
  (MBPP 0.25/0.36, HumanEval 0.19/0.30) §4.M'deki "dikkat" eşiklerine taşındı.

---
## DÜZELTME (şef, 2026-10-19; kaynak: makale Faz 4.5 atıf denetimi, notes/citation-audit.md)
**X3' satırı yanlış atanmış.** HF `Ministral-8B-Instruct-2410` kartının tablosunda 77.4 / 67.7 değerleri **Ministral 3B Instruct** satırına aittir; 8B Instruct satırı yalnız **76.8 / 70.0** verir. Kartta "8B için çelişkili ikinci set" yoktur. Vekil aralıklar yalnız X3 ile yeniden hesaplandı. Harness farkları aynı kaldı.
- MBPP-san vekil: 70.0 − {14.1, 2.0, 1.4} = {55.9, 68.0, 68.6} → **0.559 – 0.686** (eski 0.536 – 0.686).
- HumanEval vekil: 76.8 + [−1.2, +5.5] → **0.756 – 0.823** (eski 0.756 – 0.829).
- **Sınıflar değişmez** (kapı kuralı: YEŞİL = [alt−tol, üst+tol], SARI = 2×tol içinde):
  - **Val:** 0.7292; tolerans 0.030 → YEŞİL bandı [0.529, 0.716], SARI bandı ≤ 0.746 → **SARI**.
  - **Test:** 0.8244; tolerans 0.032 → YEŞİL bandı [0.724, 0.855] → **YEŞİL**.
- K3 beklenti dosyalarındaki ön-kayıtlı aralıklar (eski çıpadan türetildi) değiştirilmez: ön-kayıt, koşum öncesi bilinenle yazıldı. Düzeltme yalnız raporlanan vekil bantları etkiler.

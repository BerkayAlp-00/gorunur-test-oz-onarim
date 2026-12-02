# K5 Planı: HumanEval TEST (bir kez), test kolları, ön-kayıt beklentileri ve istatistik planı

*deney-tahlilci · 2026-10-18 · **TEST GÖRÜLMEDEN yazıldı.** Ön-kayıt kanıtı bu dosyanın ve `scripts/analiz/k5_istatistik.py`'nin
mtime'ıdır; ikisi de K5 kuyruğu başlamadan önce yazıldı. K5 koşulduktan sonra bu dosya değiştirilmez; düzeltme gerekirse
`k5-plani-v2.md` açılır ve fark gerekçesiyle yazılır. Girdi: `tahlil-tur1..3.md`, `SIRALAMA.md` §T3.7, `data/data_manifest.md`,
`notlar/literatur-cipa.md` §M2.3(b), §4.M, `rakip/KURULUM.md`, `varyantlar/dongu_cekirdek.py`, `scripts/ortak/gorevler.py`.*

## 0. Karar ve gerekçe

- **SIRALAMA §T3.7 K5-c tutuyor.**
  - H06 ÖLDÜR aldı (Δ −0.39 pp, p = 0.52).
  - Açık İNCELE yok. Tek İHLAL, yani MBPP/445 `repr` adresi, kök nedenle kapandı.
- Durma sayacı 1/2.
- **Şampiyon: `H04_repl_k5_deger`** (val 0.8389 ± 0.0090).
- **Öneri: K5'e geç.** Önce §2'deki HumanEval taşıma düzeltmeleri yapılmalı ve val regresyonuyla kanıtlanmalı.

## 1. Test kolları (HumanEval 164 × seed 0–4; her kol bir kez)

| # | K5 varyant adı | val karşılığı | komut özü | önekten çıkan noktalar | rolü |
|---|---|---|---|---|---|
| 1 | `K5-baseline` | `baseline` | `scripts/rakip_kos.py --n-ornek 1` | — | p0. Ana referans. İlk pası diğer kollara önbellekten verir |
| 2 | `K5-H03_repl_k5` | `H03_repl_k5` | `dongu_kos.py --k-max 5 --geri-besleme iz` | k1 = **H01**, k2–k4, k5 = **H03** | Ablasyon zinciri, iz kolu |
| 3 | `K5-H04_repl_k5_deger` | `H04_repl_k5_deger` (şampiyon) | `dongu_kos.py --k-max 5 --geri-besleme deger` | k1 = **H02**, k2–k4, k5 = **H04** | Ana iddia |
| 4 | `K5-baseline_resample6` | `baseline_resample6` (T=0.2) | `resample_kos.py --n-max 6` | n2 = `baseline_resample`, n6 | Zorunlu eşit-bütçe kolu (şef kısıtı 2) |
| 5 | `K5-baseline_resample6_T08` | `baseline_resample6_T08` (K01) | `resample_kos.py --n-max 6 --sicaklik 0.8` | n1, n2 (H01 karşısı), n6 (H03/H04 karşısı) | Güçlü eşit-çağrı kontrolü |

- **Seed sayısı: 5** (s0–s4). `random_seed` eşlemesi val ile aynı: `seed + 100000·j`.
- **Toplam 25 tam koşum.** H01, H02 ve resample@2 ayrı koşulmaz. Bu, val'de bit-bit kanıtlanmış önek kimliğine dayanır
  (tahlil-tur1/2: H03 k1 = H01, H04 k1 = H02, resample6 n2 = resample).
- **2×2 faktöriyelin** ({iz, değer} × {k1, k5}) dört hücresi ve iki k eğrisi kol 2–3'ten; T08 n1..n6 eğrisi kol 5'ten çıkar.
- **K5'e girmeyenler:**

  | kol | neden |
  |---|---|
  | `O01_ORACLE_k5_deger` | O01 kuralı 2: `--kume test` yasak |
  | `H05_repl_k5_taze` | ÖLDÜR |
  | `H06_repl_k5_deger_elestiri` | ÖLDÜR; K5-b tutmadı |
  | K01b, H06a, K02 | açılmadı |

## 2. Ön koşul: HumanEval taşıma düzeltmeleri (test kilidi açılmadan önce)

Çekirdek bugün HumanEval'de koşamaz ya da sessizce yanlış ölçer. Bunlar val'de ayarlanmış yeni bir yöntem değil, protokolün
HumanEval biçimine taşınmasıdır. Her biri MBPP'de bayt bayt aynı davranır; kanıtı regresyon kollarıdır. Kararlar test görülmeden
burada sabitlenir. **ŞEF ONAYI** gerekir: K5'in kendisi ve aşağıdaki T-4 seçimi `orkestrasyon_durumu.md` karar tablosuna
yazılır.

| # | sorun (ölçülmüş) | düzeltme (ön-kayıt) | MBPP'de etkisi |
|---|---|---|---|
| T-1 | `dongu_cekirdek.py:244` `--kume` yalnız `val, gelistirme` kabul ediyor; `rakip_kos.py` `test` + `--test-kilidi-ac` destekliyor | `--kume test` + `--test-kilidi-ac` (`G.yukle(..., test_kilidi_ac=True)`). Önek `on = "test"`. Skor taşıyan bütün anahtarlar `test_kilitli.json`'a, `metrics.json`'a yalnız işlem sayaçları ve `mek_*` mekanik sayaçlar (§4). `progress.json`'da anlık pass yok (`rakip_kos.py` satır 212–216 deseni). `alt_grup` = {`gorunur_testi_var`, `gorunur_testi_yok`} + n | yok (val yolu değişmez) |
| T-2 | `baseline_kaydi(seed)` (satır 182) yalnız varyant `baseline`'ı arıyor | `baseline_kaydi(seed, kume)`: test → `K5-baseline` tam koşumu. Yoksa koşum hata ile durur, sessiz eşleşmesizlik olmaz | yok |
| T-3 | `sizinti_say` (satır 150–159) `gizli_testler[1:]`'e bakıyor. HumanEval'de `gizli_testler = ["check(ep)"]`, yani **sayaç yapı gereği hep 0** | HumanEval'de gizli assert satırları `gizli_kurulum`'dan (`check()` gövdesi) `ast` ile çıkarılır. Görünür testlerde geçenler düşülür, kalanların mesajda geçişi sayılır. **Birim testi (model yok):** gizli bir assert metni gömülmüş sentetik mesajda sayaç ≥ 1, görünür assert içeren mesajda 0 | yok (MBPP dalı aynı) |
| T-4 | `deger_probu.py:88` değer satırını `gorunur_testler[0]`'dan hesaplıyor. HumanEval'de ortalama 2.8 görünür assert var; başarısız olan assert 0. sırada olmayabilir | `deger_probu.py` **değiştirilmez.** Çekirdek probe'a başarısız görünür assert'i taşıyan bir görev kopyası verir: `{**gorev, "gorunur_testler": [gorunur_testler[gr["test_idx"]]]}`. O01'in `gorev_i` deseniyle aynı. Gerekçe: H04'ün tanımı "üretilen/beklenen değer, kalan görünür assert'ten". MBPP'de tek assert olduğu için iki yorum aynıdır | yok (`test_idx` hep 0) |
| T-5 | `sabit_kod_mu` (satır 217) yalnız `[0]`'ın literallerine bakıyor | Bütün görünür assert'lerin literalleri. Yalnız ikincil metrik | yok |
| T-6 | MBPP değişmezi "gizli-geçti ∧ görünür-kaldı = 0". HumanEval'de docstring örneği `check()`'te bulunmayabilir; sayı > 0 meşrudur | Kural mekanik kapıdan kaldırılır. Sayım `test_kilitli.json`'da, analizde (§5) | yok |
| T-7 | MBPP/445 `repr` adresi (tahlil-tur3 D3) | **Değiştirilmez** (val ölçümleriyle protokol aynı kalsın). HumanEval'de yalnız H03 ↔ H04 ortak r=1 isteklerinde ek canlı çağrıya yol açabilir | — |

**Regresyon kanıtı** (port sonrası, kuyruk `k5-port`; 0 canlı çağrı beklenir):

| kol | komut | aşama | beklenen | kaynak |
|---|---|---|---|---|
| `H04-t5` | H04 komutu | duman 10 + ön-uçuş 60 (s0–s2) | 1.0; 0.9 / 0.8667 / 0.8833 | `beklenti-tur2-asama1/2.md` satır 8 |
| `H03-t5` | H03 komutu | duman 10 + ön-uçuş 60 | 1.0; ort 0.8667 | tur1-k |
| `T08-t5` | T08 komutu | ön-uçuş 60 | ort 0.8333 | `leaderboard-vs-H04` satır 35 |
| `baseline-t5` | rakip | ön-uçuş 60 | ort 0.7778 | K3 |

- Her kolda `api_cagri_sayisi = 0`, `geri_besleme_hash` = `df32b6a287d1ced5` (değer) ya da tur-1 iz hash'i.
- MBPP/445 ilk 60 problemde değil, ön-uçuşta görülmez.
- Ayrıca `scripts/ortak/test_sandbox.py --he-kanonik` (model yok) ve T-3 birim testi GEÇMELİ.

## 3. Kuyruk ve komut şablonları

**Kuyruklar ardışık koşulur** (≤ 150 RPM; uzun kuyruktan önce yerel Ollama kapalı, tahlil-tur1 §8):
1. `k5-port`: §2 regresyonu (val, önbellekten).
2. `k5-a`: `K5-baseline` duman (10, s0) ve tam (164 × s0–s4). Döngü ve resample kollarının ilk pası buradan gelir.
3. `k5-b`: kollar 2–5, her biri duman (10, s0) → ön-uçuş (40, s0–s2) → tam (164 × s0–s4).
   - Sıra H03 → H04 → resample6 → T08. H04, H03'ün r=1 isteklerini (assertion dışı hata sınıfları, kısmi plasebo) önbellekten
     kullanır.

Varyant adları aşamaya göre ayrılır: `-duman` / `-onucus` / tam ad (KURULUM §7).

**PowerShell değişkenleri:**
```powershell
$WS = "C:\Users\pc\Desktop\ödev\yzmakaleuretimskill\deney_workspace\11-2-closed-loop-self-refinement-repl-feedback-code-g"
$PY = "$WS\env\.venv\Scripts\python.exe"
```

**Kuyruk satırı şablonları** (`kuyruk/k5-a.jsonl`, `kuyruk/k5-b.jsonl`). `{S}` = 0..4. Duman satırlarına `"--limit","10"`,
ön-uçuşa `"--limit","40"` eklenir. Aşamaya göre `asama` 1/2/3, `zaman_siniri_dk` 10/20/45; `kural` `k3-a1.json` / `k3-a23.json`.
`k3-a23` içindeki `val_pass1_anlik` kuralı testte uygulanamaz, anlık skor yazılmaz. Yerine `k5-a23.json` önerilir: yalnız NaN,
progress ve takılma.
```json
{"varyant": "K5-baseline", "seed": "{S}", "etiket": "K5 TEST: tek-pas baseline | tam 164", "hipotez": null, "ebeveyn": "baseline", "gpu_zorunlu": false, "asama": 3, "zaman_siniri_dk": 45.0, "kural": "<WS>\\kuyruk\\kurallar\\k5-a23.json", "komut": ["<PY>", "-I", "-X", "utf8", "<WS>\\scripts\\rakip_kos.py", "--kume", "test", "--test-kilidi-ac", "--seed", "{S}", "--n-ornek", "1", "--cikti", "{RUN_DIR}"]}
{"varyant": "K5-H03_repl_k5", "seed": "{S}", "etiket": "K5 TEST: H03 iz k5 (k1=H01) | tam 164", "hipotez": "H03", "ebeveyn": "K5-baseline", "gpu_zorunlu": false, "asama": 3, "zaman_siniri_dk": 45.0, "kural": "<WS>\\kuyruk\\kurallar\\k5-a23.json", "komut": ["<PY>", "-I", "-X", "utf8", "<WS>\\varyantlar\\H01_repl_k1\\dongu_kos.py", "--kume", "test", "--test-kilidi-ac", "--seed", "{S}", "--k-max", "5", "--geri-besleme", "iz", "--cikti", "{RUN_DIR}"]}
{"varyant": "K5-H04_repl_k5_deger", "seed": "{S}", "etiket": "K5 TEST: H04 deger k5 (k1=H02) SAMPIYON | tam 164", "hipotez": "H04", "ebeveyn": "K5-H03_repl_k5", "gpu_zorunlu": false, "asama": 3, "zaman_siniri_dk": 45.0, "kural": "<WS>\\kuyruk\\kurallar\\k5-a23.json", "komut": ["<PY>", "-I", "-X", "utf8", "<WS>\\varyantlar\\H01_repl_k1\\dongu_kos.py", "--kume", "test", "--test-kilidi-ac", "--seed", "{S}", "--k-max", "5", "--geri-besleme", "deger", "--cikti", "{RUN_DIR}"]}
{"varyant": "K5-baseline_resample6", "seed": "{S}", "etiket": "K5 TEST: gorunur-filtreli resample n6 T0.2 | tam 164", "hipotez": null, "ebeveyn": "K5-baseline", "gpu_zorunlu": false, "asama": 3, "zaman_siniri_dk": 45.0, "kural": "<WS>\\kuyruk\\kurallar\\k5-a23.json", "komut": ["<PY>", "-I", "-X", "utf8", "<WS>\\varyantlar\\baseline_resample\\resample_kos.py", "--kume", "test", "--test-kilidi-ac", "--seed", "{S}", "--n-max", "6", "--cikti", "{RUN_DIR}"]}
{"varyant": "K5-baseline_resample6_T08", "seed": "{S}", "etiket": "K5 TEST: K01 kontrol, resample n6 T0.8 | tam 164", "hipotez": "K01", "ebeveyn": "K5-baseline_resample6", "gpu_zorunlu": false, "asama": 3, "zaman_siniri_dk": 45.0, "kural": "<WS>\\kuyruk\\kurallar\\k5-a23.json", "komut": ["<PY>", "-I", "-X", "utf8", "<WS>\\varyantlar\\baseline_resample\\resample_kos.py", "--kume", "test", "--test-kilidi-ac", "--seed", "{S}", "--n-max", "6", "--sicaklik", "0.8", "--cikti", "{RUN_DIR}"]}
```
`resample_kos.py`'nin `--kume test` ve `--test-kilidi-ac` argümanlarını çekirdeğe ilettiği, port sırasında yürütücü tarafından
doğrulanır (T-1).

**Koşum sonrası (yalnız 25/25 tam koşum rc=0 ve aşama-3 mekanik kapısı GEÇTİ ise; bir kez):**
```powershell
& $PY -I -X utf8 "$WS\scripts\analiz\k5_istatistik.py"          # -> sonuclar\k5-istatistik.json
# replikasyon (zayıf çıpa; testi geçersiz kılmaz; literatur-cipa §M2.3(b)):
python SK/replikasyon_kapisi.py --kok WS --metrik test_pass1 --yon max --lit 0.756 --lit-ust 0.829 --tolerans 0.032 --kaynak "<literatur-cipa §M2.3(b) künyesi>"
```

## 4. Mekanik kapı ve test kilidi disiplini

- **Kapı skor görmez.**
  - `metrics.json`'da `test_*` yok.
  - Kapı kuralları yalnız işlem sayaçlarına ve `mek_*` sayaçlarına bakar. `mek_*` = skor bilgisi taşımayan sayaçlar:
    `mek_ilk_pas_istek_eslesme_orani`, `mek_geri_besleme_gizli_sizinti_sayisi` (T-3 sonrası), `mek_butce_asimi_sayisi`,
    `mek_h02_deger_kapsami`, `mek_ek_cagri_sayisi`.
  - Gizli sonuç içeren hiçbir sayı (gizli-geçti ∧ görünür-kaldı, onarım oranı) kapıya girmez.
- **Önerilen `kuyruk/k5-b.beklenti.json` kuralları** (her aşamada):

  | kural | koşul |
  |---|---|
  | `sonlu` (işlem sayaçları) | — |
  | `min_kosum` | 4 / 12 / 20 (aşama 1 / 2 / 3) |
  | `cagri_per_problem` | döngü [1.0, 2.6]; resample [1.0, 2.8] |
  | `mek_geri_besleme_gizli_sizinti_sayisi` | [0, 0] |
  | `mek_butce_asimi_sayisi` | [0, 0] |
  | `mek_ilk_pas_istek_eslesme_orani` | döngü/R6 [0.99, 1.0]; T08 [0, 0] |
  | `mek_ek_cagri_sayisi` | ≥ 1 |
  | `model_uyusmazlik` | [0, 0] |
  | `kesik_yanit_orani` | ≤ 0.05 |
  | `mek_h02_deger_kapsami` (yalnız H04) | aşama 2–3'te [0.50, 1.0] |
  | `api_cagri_sayisi` (yalnız `K5-baseline` tam) | ≥ 1 |

  Bu kolda MBPP/445 deseni yok, ama H04'te ortak r=1 isteklerinin önbellek dışı kalması İHLAL sayılmaz (T-7).
- **Kilit kuralları (ön-kayıt):**
  1. `test_kilitli.json` dosyaları 25/25 tam koşum bitip aşama-3 kapısı GEÇTİ diyene kadar **açılmaz.** Kimse okumaz, betik
     koşulmaz.
  2. Mekanik İHLAL olursa düzeltme skora bakılmadan yapılır. Aynı istekler önbellekten geldiği için yeniden koşum aynı yanıtları
     verir. Düzeltme kodu değiştirdiyse kuyruk `k5-b-v2` adıyla baştan (duman) koşulur ve günlüğe yazılır.
  3. Test sonucuna bakıldıktan sonra: kol eklenmez, seed eklenmez, eşik değiştirilmez, görünür test yeniden çıkarılmaz, hiçbir kol
     yeniden koşulmaz (rc≠0 çöküşünün önbellekten sürdürülmesi hariç).
  4. `k5_istatistik.py` bir kez koşulur. Çıktısı olduğu gibi `karar.md`'ye (Mod 3) girer.

## 5. İstatistik planı (ön-kayıt; `scripts/analiz/k5_istatistik.py` birebir uygular)

- **Birimler:**
  - seed (n=5): eşleştirilmiş, aynı seed'li kollar;
  - problem (n=164): seed ortalaması alınmış fark.
- **Testler:**
  - (i) Seed düzeyi eşleştirilmiş t (df=4, iki kuyruklu) ve %95 GA. Val'deki karar istatistiğiyle aynı.
  - (ii) Problem düzeyi eşleştirilmiş bootstrap (B = 10 000, 164 problem yerine koyarak, tohum 20261018) ve %95 yüzdelik GA.
    Seed-t problem örneklemesini içermez (tahlil-tur1 §7-ii). Bootstrap genellemeyi problem evreni üzerinden ölçer.
- **Birincil aile** (Holm–Bonferroni, α = 0.05, seed-t p'leri üzerinde):

  | # | kıyas | soru | val (pp) |
  |---|---|---|---|
  | P1 | H04 − baseline | ana iddia | +10.97 |
  | P2 | H04 − T08@6 | çağrı-eşit tavan, T=0.8 | +5.14 |
  | P3 | H03 − T08@6 | K01 iddia kapsamı (i) | +2.80 |
  | P4 | H01 (H03@k1) − T08@2 | K01 iddia kapsamı (ii) | +2.18 |

  - **"Sağlam"** etiketi = Holm-düzeltilmiş p < 0.05 **ve** bootstrap GA alt ucu > 0. İkisi ayrışırsa "kırılgan" yazılır.
- **İkincil aile** (ayrı Holm; karar değil, ablasyon raporu):

  | # | kıyas | val (pp) |
  |---|---|---|
  | S1 | H02 − H01 (değer etkisi, k1) | +1.48 |
  | S2 | **H04 − H03** (değer etkisi, k5; son val seçimi) | +2.34 |
  | S3 | H03 − H01 (tur etkisi, iz) | +3.35 |
  | S4 | H04 − H02 (tur etkisi, değer) | +4.20 |
  | S5 | 2×2 etkileşim | +0.86 |
  | S6 | H04 − R6@6 | +7.63 |
  | S7 | R6@6 − baseline | +3.34 |
  | S8 | T08@6 − baseline | +5.83 |
  | S9 | T=0.8 fark-içinde-fark (H03 − H01) − (T08@6 − T08@2) | +0.62 |
- **Raporlanacak her kıyas için:**
  - Δ (pp) ve seed farkları (problem);
  - seed-t p, Holm p, %95 GA;
  - bootstrap GA;
  - alt grup Δ'leri (görünür var 129 / yok 35);
  - **test/val oranı.**
- Ayrıca kollar için mutlak pass@1, r = Δ/(1 − p0_test), k ve n eğrileri, çağrı/token (M7) ve kesik yanıt.
- **Val → test düşüşü ve aşırı-ayar işareti** (önceden tanımlı):
  - (a) r_test(H04) / r_val(H04) (= 0.405). Beklenti 0.25–0.85.
  - (b) **S2 ≤ 0:** "son val seçimi (değer satırı × k5) genellemedi." Ana iddia (P1/P2) bundan bağımsız raporlanır.
  - (c) Bir kıyasın test/val oranı < 0 (işaret dönmesi) ayrıca yazılır.
- **Güç beyanı:**
  - Val'de fark sd'si 1.6–3.2 problem/257 arasındaydı. 164 problemde ≈ 1.5–2.5 problem beklenir.
  - Holm'un ilk adımında (α/4) df=4 için t_kritik ≈ 4.0. Saptanabilir en küçük Δ ≈ 4.0 × 2.5/√5 ≈ 4.5 problem ≈ **2.7 pp**; son
    adımda (α) ≈ 1.9 pp.
  - Sonuç: P3 ve P4 için ön-kayıtlı merkez beklentiler (+0.5 pp) bu eşiğin altında. "Sağlam değil" sonucu yüksek olasılıktır ve
    "fark yok" diye değil, "n=5 seed / 164 problemde ayırt edilemedi" diye yazılır.

## 6. Bütçe tahmini

Val oranları × 164/257. HumanEval promptları daha uzun (450 vs 87 karakter): token × ≈ 1.3.

| kol | çağrı/problem (val) | canlı çağrı (5 seed × 164 = 820 problem-seed) | token (≈) | not |
|---|---|---|---|---|
| K5-baseline | 1.000 | **820** | 0.3M | önbellek yok (yeni küme) |
| K5-H03 | 1.725 | **≈ 595** | 1.0M | ilk pas K5-baseline'dan |
| K5-H04 | 1.634 | **≈ 495** | 0.95M | ilk pas önbellekten; r=1 isteklerinin assertion dışı kısmı H03'ten |
| K5-R6 (T0.2) | 1.879 | **≈ 720** | 0.45M | j=0 önbellekten |
| K5-T08 | 1.870 | **≈ 1535** | 0.45M | hiç önbellek yok (T hash'te) |
| duman + ön-uçuş | — | ≈ 0 ek | — | tam koşumda yeniden kullanılır (aşama 1 ≈ 90, aşama 2 ≈ 600 canlı, sonra önbellek) |
| k5-port regresyonu | — | 0 | 0 | val önbelleği |
| **toplam** | | **≈ 4150** (aralık 3000–4500) | **≈ 3.1M** (canlı ≈ 2.5M; liste fiyatı ≈ 0.4 USD; Free mode 0) | |

- Aralığın alt ucu: HumanEval p0'ı val'den yüksekse (vekil 0.79) görünür-fail azalır. 35 görünür testsiz problemde döngü ve
  resample ilk pasta durur (§7).
- **Süre:** API ≈ 4150/150 ≈ 28 dk. Sandbox (`check()` ort. 7.2 assert; resample her örnekte görünür koşum) ve kademeli kapılarla
  duvar saati ≈ **1.5–2 saat**.
- Birikimli ≈ 5–5.5 saat (12 saatlik bütçenin < %50'si). Maliyet tavanı (10 USD) aşılmaz.

## 7. Görünür testsiz 35 problem: döngünün davranışı ve raporlama

- **Ölçülmüş durum** (`data_manifest.md` satır 66–70):
  - 164 problemin 129'unda docstring'den görünür assert çıkarıldı (361 assert, ort. 2.8).
  - 35 problemde çıkarılamadı: `HumanEval/32, 38, 41, 50, 51, 67, 68, 76, 78, 79, 80, 81, 83, 84, 94, 105, 107, 108, 112, 115, 116,
    120, 122, 128, 129, 133, 141, 142, 143, 145, 147, 149, 156, 160, 162`.
  - Bunların 31'inde docstring'de örnek ipucu var ama sezgisel çıkarıcı ayrıştıramadı (ör. HE/76 `true/false`, HE/80 tırnaksız
    string). 4'ünde örnek yok.
- **Davranış tanımlı mı? Evet, kod gereği.**
  - `G.gorunur_degerlendir` "Gorunur testi yoksa yalniz derleme/tanim hatalari sinanir" (`gorevler.py` satır 247).
  - Bu problemlerde görünür "kaldı" yalnız sözdizimi, tanım ya da import hatasıyla oluşur. Aksi hâlde ilk deneme "geçti" sayılır.
  - **Döngüler (H01–H04):** ilk pasta durur, yani **baseline'la aynı kod** (yalnız derleme/tanım hatasında düzeltme turu var).
  - **R6 (T0.2):** j=0 = baseline, filtre boş geçer → **baseline ile aynı.**
  - **T08:** j=0 T=0.8'de, filtre boş geçer → **T08@1 tek örnek**, yani baseline'dan bağımsız bir T=0.8 örneği. Val'de T08@1
    baseline'ın 0.94 pp altındaydı.
  - Sonuç: bu 35 problemde döngünün "sinyali" yok. T08 kolu burada yapısal olarak biraz dezavantajlı.
- **Raporlama (ön-kayıt):**
  1. **Ana metrik 164 problemin tamamında** (`test_pass1`), çünkü dağıtılan protokol budur. Örneği çıkarılamayan problemde de
     yöntem uygulanır, yalnız etkisizdir. Ana iddialar P1–P4 bu değerle verilir.
  2. **Alt grup tablosu zorunlu:** her kol ve her kıyas için `gorunur_testi_var` (129) ve `gorunur_testi_yok` (35) ayrı. Mekanizma
     cümleleri (r, onarım oranları, k eğrisi yorumu) **129 alt grubunda** verilir; "seyreltme" açıkça yazılır.
  3. **Yapısal değişmez:** yok alt grubunda H03/H04 − baseline ∈ [−1, +1] problem/seed. Kod yalnız derleme hatasında değişir;
     HumanEval'de görünür test ile `check()` uyuşmazlığı olmadığından burada yalnız bu yol kalır. Bu aralığın dışı → İNCELE
     (ilk pas eşleşmesi ya da görünür değerlendirme kusuru). T08 için yok alt grubunda beklenti [−4, +2] problem/seed.
  4. Görünür testler **test görüldükten sonra yeniden çıkarılmaz** (çıkarıcı K2'de dondu). 31 kaçan örnek makalede "görünür test
     çıkarımının sınırlılığı" diye beyan edilir. LDB de görünür testleri görev metninden çıkarıyor (literatur-cipa §1.1).

## 8. ÖN-KAYIT beklentileri (test görülmeden; çıpa ilkesi: aralıklar sonuçtan sonra değiştirilmez)

Notasyon:
- Δ'ler pp, 164 problem, 5 seed ortalaması. r = Δ/(1 − p0_test).
- "Dikkat" = sızıntı denetimi ve gerekçe zorunlu, sonucu engellemez.
- "İNCELE" = arıza alarmı; teşhis gelmeden bulgu yazılmaz.

| büyüklük | beklenti (aralık; merkez) | dikkat | İNCELE | dayanak |
|---|---|---|---|---|
| p0_test (`K5-baseline`) | 0.70–0.84; 0.77 | YEŞİL bandı [0.724, 0.861] dışı → "vekil çıpadan sapma" raporu | < 0.60 (prompt / çıkarım / harness kusuru) | literatur-cipa §M2.3(b) (vekil 0.756–0.829, SE 0.032); val p0 vekil bandının alt ucundaydı (SARI) |
| **P1** r(H04) | **0.10–0.35; 0.22**. p0 = 0.79 ise Δ ≈ +2.1…+7.4 pp, merkez +4.6 | r > **0.30** (Arimbur 2026 8B HumanEval O R4; çıpa §4.M M2-HE) | r > **0.73** (çıpa tavanı) ya da H04 > R6@6 + 8 pp (M3b) | val r 0.405 × düşürücüler: 35/164 problemde sinyal yok; val kazancının ≈ %16'sı veri kusuru 11'den (HumanEval'de yok); yüksek p0'da kalan hata daha zor; çıpa HumanEval V r 0.05–0.30 |
| r(H01 = H03@k1) | 0.05–0.25; 0.13 | r > 0.19 (Arimbur HumanEval O R1) | r > 0.40 | çıpa §4.M; val 0.195 |
| **P2** H04 − T08@6 | −1.0…+5.0; **+2.0** | > +6 | > +8 (M3b) | val +5.14. HumanEval'de görünür filtre daha güçlü (2.8 assert), resample göreli güçlenir; Arimbur 8B HumanEval: resample r 0.39 ≥ onarım 0.30 |
| **P3** H03 − T08@6 | −2.0…+3.0; **+0.5** | > +4 | > +8 | val +2.80; P(sağlam) ≈ 0.25 |
| **P4** H01 − T08@2 | −1.5…+2.5; **+0.5** | > +3.5 | > +8 | val +2.18 |
| S1 H02 − H01 | 0…+2.0; +0.7 | > +2.5 | > +4 (Self-Debugging UT−Simple × 2.2) | val +1.48; HumanEval `abs(..)<1e-6` biçimli float assert'lerde değer probu plan çıkaramayabilir |
| **S2 H04 − H03** | **+0.5…+2.0; +1.0** (tahlil-tur2 §10 ve SIRALAMA §T3.7'de zaten ön-kayıtlı) | > +3 | > +4 | val +2.34'ün yarısı veri kusuru uyumuydu (D1); HumanEval canonical-doğrulanmış görünür testlerde bu pay yok |
| S3 H03 − H01 | +0.5…+3.0; +1.5 | — | — | val +3.35; Arimbur HumanEval tur artışları +6.1/+2.4/+0.6/+0.6 |
| S6 H04 − R6@6 | +1…+7; +3.5 | — | > +8 (M3b) | val +7.63 |
| S8 T08@6 − baseline | +1…+6; +3.0 | — | r > 0.45 (K01 tavanı) | val +5.83; T08@1 dezavantajı 35 problemde |
| k eğrisi (H04, H03) | R1 payı ≥ %60; k ≥ 3'te tur başına r < 0.05 | R(k+1)−R(k) > R(k)−R(k−1) | k≥3'te tur başına r > 0.05 (M3) | çıpa §4.M M3 |
| yok alt grubu (35) | H03/H04 − baseline ∈ [−1, +1] problem/seed; T08 − baseline ∈ [−4, +2] | — | döngüler için aralık dışı | §7 |
| var alt grubu (129) | Δ'ler ≈ 164/129 = 1.27 × tüm-164 Δ'si | — | — | seyreltme |
| döngünün bozduğu doğru (baseline gizli-pass → H04 gizli-fail) | 0–2 /seed | 3–4 /seed | > 4 /seed (görünür test ile `check()` çelişkisi ya da çıkarım kusuru) | HumanEval'de görünür ⊄ gizli olabilir (`data_manifest.md` satır 163); val'de yapı gereği 0 |
| gizli-geçti ∧ görünür-kaldı (baseline) | 0–3 /seed | > 3 | > 8 | aynı |
| `mek_h02_deger_kapsami` (H04) | 0.50–0.95 | < 0.50 → mekanizma HumanEval'de zayıf, S1/S2 yorumunda yazılır | < 0.20 (T-4 portu kusurlu) | val 1.0 (yalnız `==` assert) |
| sızıntı (T-3 sonrası) | 0 | — | > 0 | şef kısıtı 1 |
| çağrı/problem | H04 1.3–1.7; T08 1.5–1.9 | — | bütçe aşımı > 0 | val 1.634 / 1.870 |
| val→test (a) r_test/r_val (H04) | 0.25–0.85 | < 0.25 | işaret dönmesi (r_test < 0) | §5 |

## 9. Çıkış eşlemesi (Mod 3 için ön-kayıt önerisi; karar kullanıcının)

| çıkış | kanıt koşulu (test) | tez cümlesi iskeleti |
|---|---|---|
| **A GEÇTİ** | P1 **ve** P2 sağlam; İNCELE yok; ablasyon yönleri tutarlı (S1 > 0 ve S3 > 0, ya da GA'ları 0'ı içerse de nokta kestirimi pozitif) | "Görünür-test REPL geri beslemeli döngü (iz + değer satırları, k=5) HumanEval'de tek-pası +X pp ve aynı çağrı tavanındaki T=0.8 yeniden örneklemeyi +Y pp geçer." |
| **B ANLAŞILDI-GEÇEMEDİ** | P1 sağlam ama P2 sağlam değil; ya da P1 kırılgan | "Döngü tek-pası geçer, ama eşit çağrı tavanında çeşitli örneklemeden ayırt edilemez." Mekanizma adayları: HumanEval'de görünür test çokluğu filtreyi güçlendiriyor; 35 problemde sinyal yok; varyans > etki (güç §5) |
| **C TEKRARLANAMADI** | p0_test KIRMIZI ve harness teşhisi kusur buluyor; ya da yapısal değişmez ihlali (yok alt grubu, bozulan doğru > 4/seed, sızıntı > 0) çözülemiyor | "Val bulgusu HumanEval protokolüne taşınamadı; ölçülmüş protokol farkı …" |

## 10. Deney kanıt paketi (D5) kontrolü: K5 öncesi ve sonrası

| bileşen | durum | eksik / kim |
|---|---|---|
| deney günlüğü | tur 0–2 var | **tur 3 satırları + arıza satırı** (tahlil-tur3 §10) → orkestratör, K5 öncesi |
| replikasyon tablosu | val SARI kabul (`replikasyon.md`) | test referansı (b) K5 sonrası → orkestratör |
| ablasyon | val zinciri tahlil-tur2 §10 + tur 3 (H06) | **`sonuclar/ablasyon.csv` yok** → orkestratör K5 öncesi (val); K5 sonrası test sütunu `k5-istatistik.json`'dan |
| ≥ 3 seed istatistik | val 5 seed, seed-t + bootstrap (tur2/tur3 betikleri) | `tur3_ek_analiz.py` **koşulmalı** → şef (PowerShell) |
| başarısız denemeler tablosu | dağınık (tahliller) | H05 (sonuçsuz), H06 (etkisiz), K01 kapsam düzeltmesi (T=0.8'de fark-içinde-fark), K01b açılmadı, O01 ayrı "bilgi sınırı" tablosu → orkestratör / makale yazıcı |
| leaderboard | `leaderboard.md` tur 3'ü içermiyor | yeniden üretilmeli, O01 hariç ya da "ORACLE, sıralama dışı" → orkestratör |
| test kirliliği beyanı | `data_manifest.md` satır 137 | makaleye aynen |

## 11. Sınırlılıklar taslağı (Mod 3 / makale için madde listesi)

- **Test bir kez**, 5 seed (df=4). P3 ve P4 için güç düşük (§5).
- **Tek model** (`ministral-8b-2512`, API; ağırlık hassasiyeti bilinmiyor, `random_seed` determinizmi garanti değil).
  Önbellek yanıtı donduruyor.
- **Görünür test çıkarımı sezgisel:** 35/164 problemde görünür test yok, döngü bu problemlerde etkisiz (§7).
- **Val'de 4 ardışık seçim** (H01 → H03 → H04; kontrol kolları): aşırı-ayar riski, val→test düşüşüyle ölçülüyor.
- **Sıcaklık yalnız 0.2 / 0.8.** Eşit-bütçe iddiası ≤ 6 çağrı tavanıyla sınırlı (T08 eğrisi n=6'da doymadı).
- **Token-eşit iddia yok** (döngü T08@6'nın ≈ 2.2 katı token).
- **Veri kusurları:** MBPP-sanitized'da 11 kusurlu problem; val kazancının bir kısmı bunlara uyumdan geliyor (D1).
- **Determinizm:** `repr` bellek adresi (MBPP/445; D3).
- **Sandbox** Windows'ta süreç düzeyinde; ağ ve dosya sistemi yalıtımı yok.
- **Test kirliliği** dışlanamıyor; iddialar göreli Δ.
- **Kapsam dışı kartlar:** H06 (tek eleştirmen şablonu, tek tur), oracle yalnız ayrı tabloda, H05 (güç yetersiz), K01b, yürütmesiz
  saf eleştirmen, öz-üretimli testler.

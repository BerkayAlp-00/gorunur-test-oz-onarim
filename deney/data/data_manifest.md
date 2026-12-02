# Veri Manifesti — MBPP-sanitized (VAL) + HumanEval (kilitli TEST) (11.2)

*Bu dosya `scripts/veri_hazirla.py` tarafindan uretildi; tum sayilar `data_manifest.json` ile ayni koşumdan.*

İndirme komutu (PowerShell, `WS` = workspace kökü; ayrıntı `env/KURULUM.md`):

```powershell
$env:HF_HOME = "$env:LOCALAPPDATA\hfc"; $env:PYTHONIOENCODING = "utf-8"   # şef düzeltmesi: WS içi önbellek Windows MAX_PATH (260) sınırını aştı
& "$WS\env\.venv\Scripts\python.exe" -I -X utf8 "$WS\scripts\veri_hazirla.py" --ws "$WS"
```

İçeride: `huggingface_hub.hf_hub_download(repo_type='dataset', revision=<commit>)` — `google-research-datasets/mbpp@4bb6404fdc6cacfda99d4ac4205087b89d32030c` (`sanitized/*.parquet`), `openai/openai_humaneval@7dce6050a7d6d172f3cc5c32aa97f52fa1a2e544` (`openai_humaneval/test-*.parquet`).

Tarih: 2026-10-16T20:07:15 · Hedef makine: DESKTOP-766A118 (Windows-11-10.0.26200-SP0) · Ortam: `env/.venv` Python 3.12.10, huggingface_hub 2.2.0, pyarrow 26.0.0 · Süre: 26.1 s

## Bütünlük

| dosya (ham parquet) | bayt (ölçülen / resmî) | sha256 ölçülen | resmî (HF LFS oid) eşleşme |
|---|---|---|---|
| `data/raw/mbpp_sanitized/prompt-00000-of-00001.parquet` | 6717 / 6717 | `73c623309b7b5d65fd5661204b35f779f8e66301aa9832d1ad4b8fc3b21151fd` | EVET |
| `data/raw/mbpp_sanitized/train-00000-of-00001.parquet` | 33854 / 33854 | `d95f8ad6d2fff08fe4826122d6e3e31f75716825d0c5c340d297aca5e9e0de0e` | EVET |
| `data/raw/mbpp_sanitized/validation-00000-of-00001.parquet` | 13987 / 13987 | `27e065fcab3c863959933328a7fdbf404e1bcb5464b1be6fe0dcd9530e420204` | EVET |
| `data/raw/mbpp_sanitized/test-00000-of-00001.parquet` | 60864 / 60864 | `e9e9efa2c0d59ef5e55537a9d126b8f875d5ac010a8d75628d76824884e15850` | EVET |
| `data/raw/humaneval/test-00000-of-00001.parquet` | 83920 / 83920 | `2f2871a15fbc95b6c683043359f4ed8e144c5a1c4f24f25f66bc51f598dfcfb6` | EVET |

Tüm resmî hash'ler eşleşti: **EVET**. `data/` (hf_cache hariç): **14 dosya, 1123620 bayt**; hf_cache: 0 dosya, 0 bayt.

| üretilen dosya | bayt | sha256 |
|---|---|---|
| `data/denetim/cakisma.json` | 6745 | `c1e3191455387a04de884993817c0aeb9a0b837ac2929c9fd4ea3c3bf22f012f` |
| `data/denetim/canonical_dogrulama.json` | 372 | `57e7abbc9a35ffc4b5c7f0e6b8cd7b181b6dfe9a4af8a85c5d243843eb13e9cd` |
| `data/denetim/gorunur_test_cikarim.json` | 57294 | `60463d47cee5aa08341103b8bed5a27ba2a2c25225df20008bbbe18ebb55806d` |
| `data/humaneval/test.jsonl` | 275947 | `5737955764a22d5019f0a9364c5902238638590ba13d2eb8fbfa714f38c3f546` |
| `data/mbpp_sanitized/prompt.jsonl` | 9004 | `477ff897bda45fdcec412f9b6d2704baaa63a7efbbf1cf44e65831cc79244d7b` |
| `data/mbpp_sanitized/test.jsonl` | 345450 | `1ba5d01c8f6d0d5614186f3af198749094d06f27e94b0be215b03c62624aba7d` |
| `data/mbpp_sanitized/train.jsonl` | 164466 | `6ba48e404ccf2d2f7821b0e2ca2960c2ba5f60f235b54798060ca6a552b07591` |
| `data/mbpp_sanitized/validation.jsonl` | 53782 | `45b82100f910c93728a42e4f394b6a4a696c076339981a569a356363a6408414` |
| `data/splits/kumeler.json` | 11218 | `3cc847be6a84fcb80c83afbec13ba5f90d049f5bbcb5621fd8873c2586c9314a` |

## Split

| küme | bölüm | örnek | kaynak | rol |
|---|---|---|---|---|
| **VAL (seçim/arama)** | MBPP-sanitized `test` | 257 | resmî | K3/K4 tüm metrikler |
| **TEST (KİLİTLİ)** | HumanEval `test` | 164 | resmî | yalnız K5'te bir kez |
| geliştirme/few-shot | MBPP-sanitized `prompt` | 7 | resmî | prompt örnekleri, duman testi |
| geliştirme/few-shot | MBPP-sanitized `train` | 120 | resmî | prompt örnekleri, duman testi |
| geliştirme/few-shot | MBPP-sanitized `validation` | 43 | resmî | prompt örnekleri, duman testi |

Rastgele bölme yok (seed gerekmedi); id listeleri `data/splits/kumeler.json`. Karar: alan-protokolleri §11 + kullanıcı kararı — HumanEval'de resmî val yok; val rolünü ayrı veri seti (MBPP-sanitized test) üstlenir, HumanEval'den val ayrılmaz.

## Dağılım

Kod üretimi: sınıf yok. Problem başına test ve görünür-test istatistikleri:

| küme | n | gizli assert/problem (ort / min / max) | prompt karakter (ort) |
|---|---|---|---|
| HumanEval | 164 | 7.201 / 1 / 26 (check() içinde `assert` satır sayımı) | 450.598 |
| MBPP-sanitized test | 257 | 3.019 / 3 / 5 (test_list) | 86.988 |
| MBPP-sanitized train | 120 | 3.283 / 3 / 7 (test_list) | 110.033 |
| MBPP-sanitized validation | 43 | 3 / 3 / 3 (test_list) | 79.163 |
| MBPP-sanitized prompt | 7 | 3.571 / 3 / 6 (test_list) | 84.286 |

### Görünür test ayrımı (şef kısıtı 1)

- **HumanEval:** prompt docstring'indeki `>>>` doctest örnekleri ve `f(...) ==/->/➞/=>/should return ...` kalıpları (gerekirse sonuç bir sonraki satırda) otomatik assert'e çevrildi; float beklentide `abs(.)<1e-6`. Her aday canonical çözümle ayrı subprocess'te doğrulandı; geçmeyen aday = çıkarım hatası → çıkarıldı.
  - aday assert: **379** · canonical ile geçmeyip çıkarılan: **18** · kalan görünür assert: **361** (kaynak: {'doctest': 157, 'pattern': 204})
  - görünür testi olan problem: **129 / 164**; ortalama görünür test: **2.201** (tüm problemler), **2.798** (görünürü olanlarda); dağılım min 0 / medyan 2.0 / max 8
  - görünür testi çıkarılamayan: **35** → `HumanEval/32, HumanEval/38, HumanEval/41, HumanEval/50, HumanEval/51, HumanEval/67, HumanEval/68, HumanEval/76, HumanEval/78, HumanEval/79, HumanEval/80, HumanEval/81, HumanEval/83, HumanEval/84, HumanEval/94, HumanEval/105, HumanEval/107, HumanEval/108, HumanEval/112, HumanEval/115, HumanEval/116, HumanEval/120, HumanEval/122, HumanEval/128, HumanEval/129, HumanEval/133, HumanEval/141, HumanEval/142, HumanEval/143, HumanEval/145, HumanEval/147, HumanEval/149, HumanEval/156, HumanEval/160, HumanEval/162`
    - bunların docstring'inde örnek ipucu olup çıkarılamayan: **31** → `HumanEval/32, HumanEval/51, HumanEval/67, HumanEval/68, HumanEval/76, HumanEval/78, HumanEval/79, HumanEval/80, HumanEval/81, HumanEval/84, HumanEval/94, HumanEval/105, HumanEval/107, HumanEval/108, HumanEval/112, HumanEval/115, HumanEval/116, HumanEval/120, HumanEval/122, HumanEval/128, HumanEval/129, HumanEval/133, HumanEval/141, HumanEval/142, HumanEval/143, HumanEval/145, HumanEval/147, HumanEval/149, HumanEval/156, HumanEval/160, HumanEval/162`; kalanında docstring'de örnek yok.
  - çıkarılan hatalı adaylar (ilk 25; tamamı `data/denetim/gorunur_test_cikarim.json`):

| task_id | aday assert | hata |
|---|---|---|
| HumanEval/32 | `assert abs(round(find_zero([1, 2]), 2) # f(x) = 1 + 2x - -0.5) < 1e-6` | SyntaxError: '(' was never closed (<string>, line 1) |
| HumanEval/32 | `assert abs(round(find_zero([-6, 11, -6, 1]), 2) # (x - 1) * (x - 2) * (x - 3) = -6 + 11x - 6x^2 + x^3 - 1.0) < 1e-6` | SyntaxError: '(' was never closed (<string>, line 1) |
| HumanEval/47 | `assert abs(median([-10, 4, 6, 1000, 10, 20]) - 15.0) < 1e-6` | AssertionError:  |
| HumanEval/76 | `assert is_simple_power(1, 4) == true` | NameError: name 'true' is not defined |
| HumanEval/76 | `assert is_simple_power(2, 2) == true` | NameError: name 'true' is not defined |
| HumanEval/76 | `assert is_simple_power(8, 2) == true` | NameError: name 'true' is not defined |
| HumanEval/76 | `assert is_simple_power(3, 2) == false` | NameError: name 'false' is not defined |
| HumanEval/76 | `assert is_simple_power(3, 1) == false` | NameError: name 'false' is not defined |
| HumanEval/76 | `assert is_simple_power(5, 3) == false` | NameError: name 'false' is not defined |
| HumanEval/80 | `assert is_happy(a) == False` | NameError: name 'a' is not defined |
| HumanEval/80 | `assert is_happy(aa) == False` | NameError: name 'aa' is not defined |
| HumanEval/80 | `assert is_happy(abcd) == True` | NameError: name 'abcd' is not defined |
| HumanEval/80 | `assert is_happy(aabb) == False` | NameError: name 'aabb' is not defined |
| HumanEval/80 | `assert is_happy(adb) == True` | NameError: name 'adb' is not defined |
| HumanEval/80 | `assert is_happy(xyy) == False` | NameError: name 'xyy' is not defined |
| HumanEval/130 | `assert tri(1) == 3` | AssertionError:  |
| HumanEval/130 | `assert tri(4) == 3` | AssertionError:  |
| HumanEval/148 | `assert bf("Earth", "Mercury") == ("Venus")` | AssertionError:  |

- **MBPP-sanitized:** görünür = `test_list[0]`, gizli değerlendirme = tüm `test_list` (+`test_imports`); görünür test gizli kümenin alt kümesidir (gizli-yalnız test/problem ort 2.019).
  - test: görünür testi olan 257 / 257 (ort 1.0); canonical ile geçmeyip çıkarılan 0; görünür assert metni prompt'ta geçen 0; entry_point adı prompt'ta geçen 10
  - train: görünür testi olan 120 / 120 (ort 1.0); canonical ile geçmeyip çıkarılan 0; görünür assert metni prompt'ta geçen 0; entry_point adı prompt'ta geçen 1
  - validation: görünür testi olan 43 / 43 (ort 1.0); canonical ile geçmeyip çıkarılan 0; görünür assert metni prompt'ta geçen 0; entry_point adı prompt'ta geçen 2
  - prompt: görünür testi olan 7 / 7 (ort 1.0); canonical ile geçmeyip çıkarılan 0; görünür assert metni prompt'ta geçen 0; entry_point adı prompt'ta geçen 0
  - entry_point çıkarılamayan MBPP problemi: 0 []

### Canonical çözüm × gizli testler (sandbox: ayrı subprocess, `-I`, geçici dizin, 20 s zaman aşımı)

| küme | geçen / n | geçmeyen |
|---|---|---|
| HumanEval | 164 / 164 | — |
| MBPP-sanitized prompt | 7 / 7 | — |
| MBPP-sanitized train | 120 / 120 | — |
| MBPP-sanitized validation | 43 / 43 | — |
| MBPP-sanitized test | 257 / 257 | — |

Ayrıntı (stderr): `data/denetim/canonical_dogrulama.json`.

## Sızıntı denetimi

Normalizasyon: metin = küçük harf + alfasayısal kelime dizisi (HumanEval'de docstring, `>>>` satırları hariç); kod = `ast.unparse` (docstring/yorum silinmiş) → token dizisi, tanımlayıcılar `ID`, string'ler `STR` (anonim). Yakın-çakışma: `difflib.SequenceMatcher.ratio` (metinde Jaccard≥0.3 ön-filtre, kodda quick_ratio≥0.6 ön-filtre).

| karşılaştırma | çift | metin hash eşit | kod hash eşit | fonksiyon adı eşit | metin ≥0.8 | metin ≥0.6 | kod ≥0.9 | kod ≥0.8 |
|---|---|---|---|---|---|---|---|---|
| MBPP-sanitized test (VAL) x HumanEval (TEST) | 42148 | 0 | 0 | 3 | 0 | 0 | 1 | 8 |
| MBPP-sanitized prompt+train+validation (few-shot) x HumanEval (TEST) | 27880 | 0 | 0 | 2 | 0 | 0 | 0 | 8 |
| MBPP-sanitized prompt+train+validation x MBPP-sanitized test (VAL) | 43690 | 1 | 20 | 1 | 29 | 1005 | 61 | 230 |

VAL×TEST fonksiyon adı eşit çiftler: [('MBPP/119', 'HumanEval/69', 'search'), ('MBPP/99', 'HumanEval/79', 'decimal_to_binary'), ('MBPP/309', 'HumanEval/120', 'maximum')]

VAL×TEST metin benzerliği ilk 10 (oran, MBPP, HumanEval): [(0.4348, 'MBPP/439', 'HumanEval/28'), (0.4286, 'MBPP/89', 'HumanEval/24'), (0.4, 'MBPP/16', 'HumanEval/75'), (0.3934, 'MBPP/12', 'HumanEval/145'), (0.375, 'MBPP/123', 'HumanEval/60'), (0.3607, 'MBPP/16', 'HumanEval/82'), (0.3492, 'MBPP/256', 'HumanEval/82'), (0.3448, 'MBPP/295', 'HumanEval/14'), (0.3404, 'MBPP/230', 'HumanEval/50'), (0.3279, 'MBPP/230', 'HumanEval/82')]

VAL×TEST anonim-kod benzerliği ilk 10: [(0.9429, 'MBPP/389', 'HumanEval/55'), (0.8696, 'MBPP/260', 'HumanEval/55'), (0.8611, 'MBPP/425', 'HumanEval/98'), (0.8571, 'MBPP/477', 'HumanEval/27'), (0.8219, 'MBPP/109', 'HumanEval/98'), (0.8125, 'MBPP/14', 'HumanEval/45'), (0.807, 'MBPP/250', 'HumanEval/35'), (0.8, 'MBPP/460', 'HumanEval/42'), (0.7895, 'MBPP/300', 'HumanEval/139'), (0.7857, 'MBPP/77', 'HumanEval/138')]

**Şef incelemesi (2026-10-16):** tek kod ≥0.9 çifti MBPP/389 (Lucas sayısı) ↔ HumanEval/55 (Fibonacci): aynı özyineleme kalıbı, farklı problem ve farklı beklenen çıktı → problem sızıntısı DEĞİL. Fonksiyon adı eşit üç çift (search, decimal_to_binary, maximum) farklı görev tanımları taşıyor (metin benzerliği < 0.44). VAL'de seçim, TEST etiketine erişim sağlamaz. Sızıntı denetimi: GEÇTİ.

*Not:* anonim token dizisinde kısa fonksiyonlar (ör. tek satır `return ID + ID`) yapısal olarak benzer çıkabilir; kod ≥0.8 çiftleri problem anlamı açısından elle incelenmeli (top-10 yukarıda, tamamı `data/denetim/cakisma.json`).

MBPP split'leri arası task_id kesişimi: {'prompt&train': 0, 'prompt&validation': 0, 'prompt&test': 0, 'train&validation': 0, 'train&test': 0, 'validation&test': 0} · HumanEval task_id tekil: True

Zaman sırası: uygulanamaz (statik problem kümeleri). Bölme türü: problem bazlı, resmî; VAL ve TEST farklı veri setleri.

**Test kirliliği (ön-eğitim) beyanı:** HumanEval (Chen ve ark., 2021, Temmuz 2021) ve MBPP (Austin ve ark., 2021, Ağustos 2021) halka açık GitHub/HF kaynaklarında yıllardır bulunuyor; taban model Ministral 3 8B (`ministral-8b-2512`, Mistral AI; tarihli kimlik 2512 = 2025-12 sürümü) bu tarihlerden yıllar sonra eğitildi; ön-eğitim verisi bu kaynakları büyük olasılıkla kapsar. *(Şef düzeltmesi 2026-10-18: ilk sürüm terk edilen Llama-3.1-8B-Instruct'ı anıyordu; model değişimi orkestrasyon_durumu.md 2026-10-16.)* İkisinin de ön-eğitimde görülmüş olabileceği dışlanamaz; mutlak pass@1 değerleri bu nedenle iyimser olabilir. İddialar mutlak skor yerine aynı model içi göreli kıyaslara (tek-pas vs. döngü vs. eşit bütçeli yeniden örnekleme) dayandırılmalıdır. Bu çalışmada kirlilik ölçümü (ör. n-gram/üyelik testi) yapılmadı.

## Lisans ve etik

| veri | lisans | ticari kullanım | atıf | kaynak |
|---|---|---|---|---|
| HumanEval (`openai/openai_humaneval`) | MIT | serbest (telif bildirimi korunur) | Chen ve ark. 2021, *Evaluating Large Language Models Trained on Code*, arXiv:2107.03374 | HF kart `license: mit`; github.com/openai/human-eval LICENSE |
| MBPP (`google-research-datasets/mbpp`) | CC-BY-4.0 | serbest, atıf zorunlu | Austin ve ark. 2021, *Program Synthesis with Large Language Models*, arXiv:2108.07732 | HF kart `license: cc-by-4.0` |

Kişisel/tıbbi veri yok. Güvenlik: veri setindeki ve modelin ürettiği kod güvenilmeyen koddur; yalnız ayrı süreçte, zaman aşımıyla, geçici dizinde çalıştırılır (şef kısıtı 4). Windows'ta ağ/dosya sistemi yalıtımı süreç düzeyinde yoktur (docker/nsjail kullanılmıyor) — makalede sınırlılık olarak beyan edilir.

## Literatürle uyum

| küme | ölçülen | referans | uyum |
|---|---|---|---|
| HumanEval test | 164 | 164 (konu.md; Chen ve ark. 2021; HF kart) | EVET |
| MBPP-sanitized test | 257 | 257 (HF dataset_info) | EVET |
| MBPP-sanitized train | 120 | 120 (HF dataset_info) | EVET |
| MBPP-sanitized validation | 43 | 43 (HF dataset_info) | EVET |
| MBPP-sanitized prompt | 7 | 7 (HF dataset_info) | EVET |

MBPP-sanitized toplam ölçülen: 427 (HF kart toplamı 427). HumanEval canonical başarı oranı literatürde %100 beklenir (resmî harness); ölçülen yukarıda.

## Belirsizlikler

- MBPP-sanitized `prompt` alanı test assert'ini içermez (ölçüm: görünür assert metni prompt'ta geçen sayısı yukarıda). Görünür test (`test_list[0]`) ajan prompt'una **açıkça eklenmelidir**; bu aynı zamanda fonksiyon adını/imzasını verir. Rakip ve tüm varyantlar aynı prompt şablonunu kullanmalı (K3).
- HumanEval görünür testleri docstring örneklerinden türetildi; bunlar gizli `check()` testlerinin çoğunlukla alt kümesidir (görünür testi geçmek gizliyi geçmeyi garanti etmez). Örneği olmayan / çıkarılamayan problemlerde geri besleme yalnız sözdizimi/çalışma zamanı hatalarından (ör. import/tanım) gelebilir — K3.5 hata analizinde bu alt küme ayrı raporlanmalı.
- Çıkarım kuralları sezgiseldir; canonical doğrulaması yanlış-pozitif assert'i eler, ama örneği kaçırmayı (yanlış-negatif) eleyemez. Kaçan örnekler `data/denetim/gorunur_test_cikarim.json` → `atlanan_satirlar`.
- Float karşılaştırmada 1e-6 tolerans görünür testlere özeldir; gizli değerlendirme resmî `check()` / `test_list` ile yapılır.
- Sandbox süreç yalıtımı sağlar, işletim sistemi yalıtımı sağlamaz (Windows, docker yok).

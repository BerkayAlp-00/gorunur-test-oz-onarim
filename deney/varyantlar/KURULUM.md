# K4 tur 1 varyant kurulumu: H01 / H02 / H03 ve eşit-bütçe kolları

*deney-yurutucu · 2026-10-17 · Kartlar: `hipotezler/H01.md`, `H02.md`, `H03.md`, `SIRALAMA.md` (şef onayı 2026-10-17). Rakip
koduna (`rakip/`, `scripts/rakip_kos.py`) ve `scripts/ortak/` paketine dokunulmadı; ikisi yalnız import edilir.*

## 1. Dosyalar

| dosya | görev |
|---|---|
| `dongu_cekirdek.py` | Tek çekirdek, `--kol {repl,resample}`. Metrik sözleşmesi ve çıktı dosyaları `rakip_kos.py` ile aynı |
| `H01_repl_k1/dongu_kos.py` | Kartlardaki REPL giriş noktası (`--kol repl` sabit): H01, H02, H03 |
| `baseline_resample/resample_kos.py` | Kartlardaki resample giriş noktası (`--kol resample` sabit): `baseline_resample`, `baseline_resample6` |
| `H02_repl_k1_deger/deger_probu.py` | H02 değer probu. Yalnız `gorunur_testler[0]` + `gorunur_kurulum` görür |
| `ortak/altkumeler.json` | Koşumdan önce donduruldu (`altkume_dondur.py`). `hep_gorunur_fail39` (n=39; K3 s0..s4'te 5 örneğin hiçbiri görünürü geçmiyor) ve `veri_kusuru11` (hata-analizi §3). Kesişim 9, hata-analizi ile aynı |
| `birim_kontrol.py` | Model çağrısı yapmayan sızıntı ve prob birim kontrolü. Sonuç `birim_kontrol.json`. `--run-dizini` ile bir koşumun `geri_besleme.jsonl` dosyasını yeniden denetler |
| `kuyruk_yaz.py` | `kuyruk/tur1.jsonl` ve `kuyruk/tur1-k.jsonl` dosyalarını `SK/kuyruk.py ekle` ile yazar. Başlatmaz; dosya varsa dokunmaz |
| `_duman/` | Foreground duman ve mekanik kontrol çıktıları. `runs/` dışında tutulur, leaderboard'a girmez |

Kod sha256 (ilk 16): `dongu_cekirdek.py` ce2c34adbf6a3ba9 · `H01_repl_k1/dongu_kos.py` ba941d1b2f11ef3e ·
`baseline_resample/resample_kos.py` 01bb7a6e89b8d5cd · `H02_repl_k1_deger/deger_probu.py` 9c5d9b54637c9c31. Her koşum,
`varyant_config.json` → `kod_sha256` alanına tam hash'leri (ortak/*.py dahil) yazar.

## 2. Kol tanımları

| kol (kart adı) | komut bayrakları | çağrı tavanı / problem | ebeveyn | karar kıyası |
|---|---|---|---|---|
| `baseline_resample` | `resample_kos.py --n-max 2` | 2 | `baseline` | (H01 ve H02'nin kontrolü) |
| `H01_repl_k1` | `dongu_kos.py --k-max 1 --geri-besleme iz` | 2 | `baseline` | `baseline_resample` |
| `H02_repl_k1_deger` | `dongu_kos.py --k-max 1 --geri-besleme deger` (`iz+deger` eş anlamlı) | 2 | `H01_repl_k1` | `H01_repl_k1` |
| `baseline_resample6` | `resample_kos.py --n-max 6` | 6 | `baseline_resample` | (H03'ün kontrolü) |
| `H03_repl_k5` | `dongu_kos.py --k-max 5 --geri-besleme iz` | 6 | `H01_repl_k1` | `baseline_resample6` + Δ vs H01 |
| `baseline-t1`, `baseline-t1k` (yalnız aşama 1–2) | `scripts/rakip_kos.py --n-ornek 1` | 1 | K3 run_id | referans. Önbellekten gelir, 0 canlı sohbet çağrısı |

Bütün kollarda ortak argümanlar `--kume val --seed S [--limit N] --cikti {RUN_DIR}`. Model, T=0.2, top_p=1.0, max_tokens=1024,
sistem mesajı, ilk prompt (`G.mesajlar`, SABLON_HASH `87170cd18e15e95c`), kod çıkarıcı, sandbox (10 s) ve 8 işçi baseline ile
aynıdır.

**Akış (problem başına):**
- **repl:** Tur 0'da istek `G.mesajlar(gorev)`, `random_seed = ornek_seed(s,0)`. Bu, baseline ile birebir aynı istektir. Sonra
  `kod_cikar` → `program_onek` → `gorunur_degerlendir` çalışır. Görünür test geçerse durulur. Geçmezse sohbete
  `{"role":"assistant","content": <ham yanıt>}` ve `{"role":"user","content": <geri besleme>}` eklenir. Tur r'nin seed'i
  `ornek_seed(s,r)` olur. Döngü görünür test geçene ya da `k_max` düzeltme yapılana dek sürer. Nihai kod son üretilen koddur.
- **resample:** Örnek j için istek `G.mesajlar(gorev)`, seed `ornek_seed(s,j)`, j = 0..n_max−1. Görünür testi geçen ilk örnekte
  durulur. Hiçbiri geçmezse son örnek kullanılır. Çağrı profili, eşleşen döngü koluyla problem problem aynıdır.
- **Gizli değerlendirme:** Problemin döngüsü tamamen bittikten sonra yapılır. Her denemenin kodu için bir kez koşar (aynı kod
  tekrar koşulmaz) ve yalnız skor ile önek eğrisi (`val_pass1_k*`, `val_pass1_n*`, `val_ilk_pas_pass1`) içindir. Döngünün durma
  kararı ve geri besleme içeriği gizli sonuçtan **yapısal olarak** bağımsızdır, çünkü bu sonuç döngü sırasında henüz yoktur.
  Ana metrik `val_pass1` = nihai kodun gizli sonucu.

## 3. Geri besleme şablonları ve hash'ler

`GERI_BESLEME_HASH` (her koşumda `varyant_config.json` ve `metrics.json → geri_besleme_hash` alanlarına yazılır):

| mod | hash | içerik |
|---|---|---|
| `iz` (H01, H03) | **`beb364944b654d86`** | aşağıdaki şablon |
| `deger` (H02) | **`df32b6a287d1ced5`** | iz şablonu + `{iz}` bloğunun altında değer satırları |

H01 kartındaki sabit şablon, aynen:
````
The code above failed the visible test. Execution feedback:

```
{iz}
```

Fix the code. Reply with a single ```python code block containing the complete corrected solution (imports, helper functions and the function `{entry_point}` with exactly the given name and signature). Do not include test cases or explanations.
````
- `{iz}` = `gorunur_degerlendir(...)["iz"]` (≤2000 karakter, kesme yok).
- Zaman aşımında `{iz}` = `Timeout: the visible test did not finish within 10 seconds.`
- `iz` boşsa `{iz}` = `hata_turu: hata_mesaji`.

H02'de görünür sonuç `assertion_fail` ise `{iz}` kod bloğu ile "Fix the code." arasına şu blok girer (boş satırlarla ayrılır):
```
Values computed from the visible test:
  call:     {cagri_kaynak}
  returned: {repr(sol)[:300]} (type: {type(sol).__name__})
  expected: {repr(sag)[:300]} (type: {type(sag).__name__})
```
- `==` dışı işleçte `  comparison: <op>` satırı da eklenir. VAL'de 244 görünür testin hepsi `==`.
- Compare olmayan assert'lerde (VAL'de 13 tane, hepsi `math.isclose(f(x), y, rel_tol=…)`) yalnız `call` ve `returned`
  satırları yazılır. `returned` = entry_point'e yapılan ilk çağrının değeri.
- Prob istisna verir, zaman aşımına uğrar ya da çıktısı ayrıştırılamazsa mesaj H01 mesajına düşer. Bu durum
  `val_h02_deger_kapsami` paydasında sayılır.

Örnek mesajlar (sentetik aday, MBPP/11) `birim_kontrol.json → ornek_mesajlar` alanında.

## 4. Seed ve önbellek

- **Önbellek anahtarı:** sha256(uç nokta, model, mesajlar, T, top_p, max_tokens, random_seed). Bu yüzden:
  - Tur 0 / örnek 0, K3 baseline ile aynı istektir ve önbellekten gelir. Kanıt `val_ilk_pas_istek_eslesme_orani` = 1.0,
    `val_ilk_pas_eslesme_orani` (kod) = 1.0, `val_ilk_pas_gizli_eslesme_orani` = 1.0 ve
    `val_ilk_pas_pass1` = `val_baseline_ayni_alt_kume_pass1`.
  - H03'ün tur 1 istekleri H01 ile, `baseline_resample6`'nın j=0..1 örnekleri `baseline_resample` ile özdeştir.
  - H02'de assertion dışı geri beslemeler H01 ile özdeş olduğundan önbellekten gelir.
- **Eşzamanlılık şartı:** Aynı isteği iki süreç aynı anda canlı yaparsa (`random_seed` determinizmi garanti değil) iki kol farklı
  yanıt görebilir. Kuyruklar `tur1` → `tur1-k` sırasıyla, **paralel değil** koşulmalı. Bu, orkestrasyon kararı ve hız sınırıyla
  da uyumlu.
- Ön-uçuşun (60 problem) istekleri tam koşumun s0..s2 önekidir ve tam koşumda önbellekten yeniden kullanılır.

## 5. Sızıntı kontrolü

- **Koşum içinde:** Her geri besleme mesajında `gizli_testler[1:]` (= `test_list[1:]`) dizgileri aranır. Görünür testin içinde
  zaten geçen dizgiler sayılmaz; VAL'de böyle bir dizgi yok. Sonuç `val_geri_besleme_gizli_sizinti_sayisi` alanına yazılır. Tüm
  mesajlar `{RUN_DIR}/geri_besleme.jsonl` dosyasına kaydedilir.
- **Yapısal güvence:** Görünür sandbox çağrısı yalnız `test_list[0]` + `test_imports` alır. Gizli testler o süreçte yoktur ve
  `iz` metnine giremez. Değer probu da yalnız görünür testi görür.
- **Birim kontrol (`birim_kontrol.py`, model çağrısı yok, 39 s):**
  - Kapsam: 257 problem × 4 sentetik hatalı aday (None, NameError, SyntaxError, "kanonik sonucu listeye saran") × 2 mod, ayrıca
    1 zaman aşımı örneği. Toplam **2055 mesaj**.
  - `test_list[1:]` sızıntısı **0**. AST-normal biçimde gizli-yalnız test sızıntısı **0**.
  - H02 kapsamı 476/476 = **1.0**. Ayrıca isclose yolu MBPP/82 ve MBPP/300'de elle sınandı.
- **Duman ve mekanik koşumların yeniden denetimi** (`birim_kontrol.py --run-dizini _duman/*`): Toplam 54 mesaj (H01 10, H02 10,
  H03 34), sızıntı 0.

## 6. metrics.json (rakip sözleşmesi + ek)

- **Rakip ile aynı anahtarlar:** `val_pass1`, `val_{syntax,runtime,assertion,timeout}_orani`, `val_gorunur_pass`,
  `val_gizli_gecti_gorunur_kaldi_sayisi`, `val_gorunur_gecti_gizli_kaldi_orani`, `cagri_sayisi`, `api_cagri_sayisi`,
  `onbellek_isabet`, `toplam_token_girdi/cikti`, `api_token_*`, `yeniden_deneme`, `kesik_yanit_*`, `model_uyusmazlik`,
  `cagri_per_problem`, `token_per_problem`, `sn_per_problem`, `ort_api_gecikme_sn`, `n_problem`, `egitim_sure_sn`, `cihaz`,
  `model`, `prompt_sablon_hash`, `kume`, `alt_grup`.
  - `val_gizli_gecti_gorunur_kaldi_sayisi` burada tüm denemeler üzerinden sayılır; nihai kodla sınırlı sayımdan daha sıkıdır.
  - `progress.json` aynı biçimdedir (`adim` = biten problem, `val_pass1_anlik`). Bu yüzden `kurallar/k3-a1.json` ve
    `k3-a23.json` aynen kullanılır.
- **Ek anahtarlar:**
  - İlk pas kanıtı: `val_ilk_pas_pass1`, `val_ilk_pas_eslesme_orani`, `val_ilk_pas_istek_eslesme_orani`,
    `val_ilk_pas_gizli_eslesme_orani`, `val_ilk_pas_onbellek_orani`, `val_baseline_ayni_alt_kume_pass1`.
  - Çağrı ve bütçe: `val_ek_cagri_sayisi`, `cagri_tavani`, `val_butce_asimi_sayisi` (0 olmalı), `maks_girdi_token`.
  - Geri besleme: `val_geri_besleme_sayisi`, `val_geri_besleme_gizli_sizinti_sayisi`, `val_bos_yanit_ikame_sayisi`.
  - Onarım (payda = ilk pası görünür-fail olanlar): `val_onarim_orani` (→ gizli pass), `val_onarim_gorunur_orani`,
    `val_onarim_uydurma_orani` (görünürü geçip gizlide kalan), `val_onarim_sabit_kod_orani`,
    `val_onarim_{n,orani}_{assertion,nameerror,typeerror,diger}`.
    - Sınıf, ilk pasın görünür sonucuna göre atanır.
    - Sabit kod: görünür assert'teki maksimal literal ifadeler (≥4 karakter, keyword argümanları hariç) nihai kodda ham ya da
      `ast.unparse` biçiminde geçiyor mu.
  - Döngü ve alt kümeler: `val_tekrar_kod_orani` (repl; düzeltmenin önceki turla aynı kodu üretme payı),
    `val_h02_deger_kapsami` (yalnız `deger`; payda 0 ise yazılmaz), `val_h02_deger_denenen`,
    `val_hep_gorunur_fail39_{n,cozulen}`, `val_veri_kusuru11_{n,cozulen}`.
  - **Eğriler:**
    - repl için `val_pass1_k{1..k_max}`, `cagri_per_problem_k*`, `token_per_problem_k*`.
    - resample için `val_pass1_n{1..n_max}`, `cagri_per_problem_n*`, `token_per_problem_n*`.
    - Önek kesimi: problem r'den önce durduysa o andaki kodu kullanır.
- `test_*` anahtarı yazılmaz; betikte assert ile korunur.
- `cagri_per_problem` mantıksal çağrı sayısıdır (önbellek dahil, rakiple aynı tanım). Canlı çağrı sayısı `api_cagri_sayisi`
  alanındadır. Ek olarak her koşum başında 1 `GET /v1/models` çağrısı yapılır.

## 7. Duman (aşama 1 ölçeği: 10 problem, s0) ve mekanik kontrol (60 problem, s0), foreground, 2026-10-17

| kol | n | val_pass1 | ilk_pas_pass1 (= baseline) | ilk-pas eşleşme | çağrı/problem (tavan) | canlı API | geri besleme / sızıntı | süre |
|---|---|---|---|---|---|---|---|---|
| baseline_resample | 10 | 1.000 | 1.000 | 1.0 | 1.000 (2) | 0 | 0 / 0 | 1 s |
| H01_repl_k1 | 10 | 1.000 | 1.000 | 1.0 | 1.000 (2) | 0 | 0 / 0 | 1 s |
| H02_repl_k1_deger | 10 | 1.000 | 1.000 | 1.0 | 1.000 (2) | 0 | 0 / 0 | 1 s |
| baseline_resample6 | 10 | 1.000 | 1.000 | 1.0 | 1.000 (6) | 0 | 0 / 0 | 1 s |
| H03_repl_k5 | 10 | 1.000 | 1.000 | 1.0 | 1.000 (6) | 0 | 0 / 0 | 1 s |
| baseline_resample | 60 | 0.8167 | 0.800 | 1.0 | 1.1667 (2) | 10 | 0 / 0 | 7 s |
| H01_repl_k1 | 60 | 0.8667 | 0.800 | 1.0 | 1.1667 (2) | 10 | 10 / 0 | 7 s |
| H02_repl_k1_deger | 60 | 0.8500 | 0.800 | 1.0 | 1.1667 (2) | 7 | 10 / 0, kapsam 7/7 | 8 s |
| baseline_resample6 | 60 | 0.8167 | 0.800 | 1.0 | 1.7667 (6) | 36 | 0 / 0 | 19 s |
| H03_repl_k5 | 60 | 0.8667 | 0.800 | 1.0 | 1.5667 (6) | 24 | 34 / 0 | 14 s |

- İlk 10 problemde s0'ın 10/10'u görünürü ilk pasta geçiyor. Bu yüzden 10 problemlik duman yalnız boru hattını (metrics,
  önbellek, şema) sınar, döngüyü sınamaz. Döngü mekaniği 60 problemlik s0 koşumunda doğrulandı. Bu istekler aşama 2'nin s0'ıyla
  aynıdır, kuyrukta önbellekten gelir.
- 0.800, K3 `baseline-onucus_s0` ile aynı değer.
- Kollar arası değişmezler s0/60'ta sağlandı:
  - H03 `val_pass1_k1` = H01 `val_pass1` = 0.8667. `cagri_per_problem_k1` ve `token_per_problem_k1` de H01 ile aynı.
  - resample6 `val_pass1_n2` = resample `val_pass1` = 0.8167.
  - `cagri_per_problem(H01)` = `cagri_per_problem(resample)` = 1.1667.
- `metrics.json` dosyalarında `test_` anahtarı yok.
- Bunlar kapı sonucu değildir, kararda kullanılmaz; kapı kararını kuyruk verir.

## 8. Kuyruklar (yazıldı, BAŞLATILMADI)

| kuyruk | satır | aşama 1 (10, s0) | aşama 2 (60, s0..2) | aşama 3 (257, s0..4) | beklenti |
|---|---|---|---|---|---|
| `tur1` | **31** | 4: baseline-t1, baseline_resample, H01, H02 (`-duman`) | 12 (`-onucus`) | 15: baseline_resample, H01_repl_k1, H02_repl_k1_deger | `kuyruk/tur1.beklenti.json` |
| `tur1-k` | **22** | 3: baseline-t1k, baseline_resample6, H03 (`-duman`) | 9 (`-onucus`) | 10: baseline_resample6, H03_repl_k5 | `kuyruk/tur1-k.beklenti.json` |

- **Beklenti:** SIRALAMA §3a/§3b'den birebir alındı. Ön-uçuş referans aralığı K3 `baseline-onucus` s0..s2 ortalamasından
  hesaplandı: (0.8 + 0.783333 + 0.75)/3 = 0.7777777 → [0.777278, 0.778278].
- **Canlı kurallar:** aşama 1 `kurallar/k3-a1.json`, aşama 2–3 `kurallar/k3-a23.json`.
- **Zaman sınırı:** aşama 1 = 10 dk, aşama 2 = 20 dk, aşama 3 = 30 dk (`tur1`) ve 45 dk (`tur1-k`).
- **`hipotez` / `ebeveyn` alanları:**
  - `baseline_resample` ve `H01`: H01, ebeveyn = aynı seed'in K3 run_id'si.
  - `H02`: H02, ebeveyn = `H01_repl_k1[-ek]`.
  - `baseline_resample6`: H03, ebeveyn = `baseline_resample[-ek]`.
  - `H03`: H03, ebeveyn = `H01_repl_k1[-ek]`.
  - Referans kollar: hipotez yok, ebeveyn = K3 run_id.
- **Tahmini süre (ölçülen 60 problemlik süre ve K3 ile ölçeklendi; seri koşum, `--paralel 1`):**

  | kuyruk | aşama 2 | aşama 3 (koşum başına) | toplam |
  |---|---|---|---|
  | `tur1` | ~2–4 dk | 40–90 s | **~15–25 dk** |
  | `tur1-k` | ~3–5 dk | 1.5–3 dk | **~20–35 dk** |

  İkisi ardışık koşarsa ≈ 35–60 dk. Canlı çağrı ≈ 2300.

Şef komutları (her kuyruk için Kanal 1 ve Kanal 2 **aynı yanıtta** verilir; önce `tur1`, o bitince `tur1-k`):
```
Bash(run_in_background=true):  python SK/kuyruk.py --kok WS kos tur1 --kademeli
Monitor(timeout_ms≈2.4e6):     python SK/kuyruk.py --kok WS izle tur1 --aralik 5 --asili-sn 600
# tur1 bitince (KUYRUK-BİTTİ): aynı iki komut tur1-k ile (Monitor timeout_ms≈3.2e6)
```

## 9. Kart uygulama notlarından sapmalar (yalnız uygulama ayrıntısı; kartların üst tablosu değişmedi)

1. **H02 probu:** Değer, istisna mesajı yerine işaretli tek satır JSON olarak stdout'a basılır ve sandbox'ın `stdout_kuyruk`
   alanından okunur. Gerekçe: `_kosucu` istisna mesajını 300 karakterde kesiyor, iki `repr[:300]` ve tipleri buna sığmıyor.
   Ayrı sandbox süreci (`SB.calistir`), onek = aday kod, kurulum = `gorunur_kurulum` kartta yazıldığı gibi.
2. **Gizli değerlendirme:** Yalnız nihai kod değil, döngü bittikten sonra her denemenin kodu değerlendirilir (aynı kod bir kez).
   Bu, H03 kartının istediği `val_pass1_k{r}` önek eğrisi ve kullanıcının istediği `val_ilk_pas_pass1` için gerekli. Mesajlara ve
   durma kararına etkisi yapısal olarak yoktur (§2).
3. **Boş model yanıtı:** Sohbete eklenecek ham yanıt boşsa (API boş assistant mesajını reddedebilir) yerine
   `(empty response)` konur ve `val_bos_yanit_ikame_sayisi` ile sayılır. Şablon hash'ine dahildir.
4. **Giriş noktası:** `H01_repl_k1/dongu_kos.py` ve `baseline_resample/resample_kos.py` kartlardaki yollardır. İkisi de ortak
   `dongu_cekirdek.py`'yi çağırır (`--kol` sabit). H03 ve resample6 ayrı kod değil, ayrı bayraktır.

# Görünür Test Sinyali Öz-Onarımı Ne Kadar Sınırlar?

Bu depo, aşağıdaki makalenin deney kodunu, ön-kayıt belgelerini, kilitli test koşumlarının problem düzeyindeki sonuçlarını ve revizyon analizlerini içerir:

> ALP, B., YONCACI, İ. *Görünür Test Sinyali Öz-Onarımı Ne Kadar Sınırlar? Ministral 3 8B ile MBPP ve HumanEval Üzerinde Ön-Kayıtlı Kıyaslar ve Keşifsel Bir Ayrıştırma.* (Gönderime hazırlanıyor, 2026.)

**Özet.** Yalnız görünür testlerin hata izini ve beklenen değer satırlarını geri veren, en çok beş turlu bir öz-onarım döngüsü, problem başına ≤ 6 çağrı tavanında üç görünür-filtreli yeniden örnekleme kontrolüyle kıyaslandı. Deney `ministral-8b-2512` modeliyle yapıldı. Tasarım MBPP-sanitized doğrulama kümesinde (257 problem) seçildi; HumanEval (164 problem) kilitli tutuldu ve ön-kayıtlı kıyaslarla bir kez, beş seed ile koşuldu. Sonuçlar:

- Döngü HumanEval'de tek-pası **+4.8** yüzde puan geçer (sağlam); $T{=}0.8$ yeniden örnekleme kontrolüne karşı fark (+2.3 pp) kırılgandır.
- Kazanç, docstring'inden iki ya da daha çok görünür test çıkarılabilen problemlerde toplanır (**+7.2** pp); görünür testi olmayan problemlerde sıfırdır.
- HumanEval+ ile yeniden puanlamada tek-pasa karşı fark korunur (+3.9 pp), eşit çağrılı kontrole karşı fark +0.7 pp'ye iner.

---

## İçindekiler

1. [Depo yapısı](#1-depo-yapısı)
2. [Kurulum](#2-kurulum)
3. [Sandbox testleri](#3-sandbox-testleri)
4. [Deneyleri yeniden koşma](#4-deneyleri-yeniden-koşma)
5. [Analizleri yeniden üretme](#5-analizleri-yeniden-üretme)
6. [Kollar](#6-kollar)
7. [Ham koşum kayıtları](#7-ham-koşum-kayıtları)
8. [Önemli notlar](#8-önemli-notlar)
9. [Lisans ve üçüncü taraf kodu](#9-lisans-ve-üçüncü-taraf-kodu)
10. [Atıf](#10-atıf)

---

## 1. Depo yapısı

```text
.
├── deney/                        # deney çalışma alanı; dosyalar deneydeki hâliyle, bayt düzeyinde değişmedi
│   ├── scripts/
│   │   ├── ortak/                # LLM istemcisi, görev/istem tanımları, sandbox (+ birim testleri)
│   │   ├── analiz/               # ön-kayıtlı test istatistiği (k5_istatistik.py), hata ve tur analizleri
│   │   ├── makale/               # makaledeki şekil ve tabloların verisini üreten betikler
│   │   ├── veri_hazirla.py       # veri indirme, normalize etme, görünür test çıkarımı, sızıntı denetimi
│   │   ├── rakip_kos.py          # tek-pas (referans) koşucusu
│   │   └── harness_indir.py      # resmî human-eval değerlendiricisini pinli sürümüyle indirir
│   ├── varyantlar/               # kollar: H01–H06, O01 (ORACLE), yeniden örnekleme (+ kart başına README)
│   ├── hipotezler/               # ön-kayıtlı hipotez kartları (beklenti, karar kuralı, sonuç)
│   ├── notlar/                   # ön-kayıt ve literatür notları
│   ├── kuyruk/                   # koşum kuyrukları ve beklenti dosyaları (duman → ön-uçuş → tam koşum)
│   ├── gunluk/                   # deney günlüğü
│   ├── data/                     # MBPP-sanitized ve HumanEval bölmeleri, görünür test çıkarımı, veri manifestosu
│   ├── rakip/human-eval/         # openai/human-eval @ 6d43fb98 (yalnız referans; değiştirilmedi)
│   ├── sonuclar/                 # özet sonuçlar ve analiz çıktıları (CSV/JSON/MD)
│   ├── runs/                     # kilitli testin 25 tam koşumu: problem düzeyi sonuçlar (problemler.jsonl) ve yapılandırma
│   ├── env/                      # kurulum notu, sürüm kilidi, sağlayıcı notu (API anahtarı YOK)
│   ├── konu.md, konu.json        # araştırma sorusu ve kapsam
│   └── orkestrasyon_durumu.md    # deney akışının zaman damgalı durum kaydı (ön-kayıt sırasının dolaylı kanıtı)
├── analiz_revizyon/              # revizyonda eklenen keşifsel analizler (yeni model çağrısı yok)
│   ├── ayristirma_mcnemar.py     # seed başına kesin McNemar + görev türüne göre ayrıştırma + permütasyon testi
│   ├── humanevalplus_puanla.py   # dondurulmuş nihai kodların HumanEval+ ile yeniden puanlanması
│   ├── humanevalplus_kanonik_denetim.py   # EvalPlus kanonik çözümleriyle ortam denetimi
│   ├── _kosucu_numpy.py          # sandbox koşucusunun numpy'yi koruma öncesi yükleyen kopyası
│   └── sonuc/                    # analiz çıktıları (JSON)
├── requirements.txt
├── LICENSE
├── CITATION.cff
└── SHA256SUMS                    # depodaki her dosyanın sha256 özeti
```

---

## 2. Kurulum

Gerekenler: Python 3.12, [`uv`](https://github.com/astral-sh/uv) (ya da `pip`), bir Mistral La Plateforme API anahtarı. GPU gerekmez; çıkarım uzakta yapılır, üretilen kod yerel işlemcide yürütülür.

```powershell
cd deney
uv venv --python 3.12 env\.venv
uv pip install --python env\.venv\Scripts\python.exe -r ..\requirements.txt

# API anahtarı: deney/env/.env dosyasına  MISTRAL_API_KEY=...  satırı (bu dosya .gitignore'dadır)
# ya da aynı adlı ortam değişkeni. Anahtar hiçbir dosyaya ya da loga yazılmaz.

# Veri (HF Hub'dan sabitlenmiş sürümler) ve değerlendirici
env\.venv\Scripts\python.exe -I -X utf8 scripts\veri_hazirla.py --ws .
env\.venv\Scripts\python.exe -I -X utf8 scripts\harness_indir.py
```

Sabitlenen veri sürümleri: `google-research-datasets/mbpp@4bb6404f` (config `sanitized`), `openai/openai_humaneval@7dce6050`. Ayrıntı: `deney/env/KURULUM.md`, `deney/data/data_manifest.md`.

---

## 3. Sandbox testleri

Sandbox'ın resmî `human-eval` değerlendiricisiyle mantık eşdeğerliği 55 birim testle sınanır:

```powershell
cd deney
env\.venv\Scripts\python.exe -I -X utf8 scripts\ortak\test_sandbox.py
```

---

## 4. Deneyleri yeniden koşma

Komutlar `deney/` klasöründen çalıştırılır. Aşağıdakiler kilitli test koşumlarında kullanılan komutların aynısıdır (`runs/*/config.json`); val koşumları için `--kume val` kullanılır ve `--test-kilidi-ac` verilmez.

```powershell
$PY = "env\.venv\Scripts\python.exe"
# Tek-pas (referans)
& $PY -I -X utf8 scripts\rakip_kos.py --kume test --test-kilidi-ac --seed 0 --n-ornek 1 --cikti runs\<ad>
# Görünür-test döngüsü: H03 (iz) ve H04 (iz + değer satırları), en çok 5 düzeltme turu
& $PY -I -X utf8 varyantlar\H01_repl_k1\dongu_kos.py --kume test --test-kilidi-ac --seed 0 --k-max 5 --geri-besleme iz    --cikti runs\<ad>
& $PY -I -X utf8 varyantlar\H01_repl_k1\dongu_kos.py --kume test --test-kilidi-ac --seed 0 --k-max 5 --geri-besleme deger --cikti runs\<ad>
# Görünür-filtreli yeniden örnekleme kontrolleri
& $PY -I -X utf8 varyantlar\baseline_resample\resample_kos.py --kume test --test-kilidi-ac --seed 0 --n-max 6 --cikti runs\<ad>
& $PY -I -X utf8 varyantlar\baseline_resample\resample_kos.py --kume test --test-kilidi-ac --seed 0 --n-max 6 --sicaklik 0.8 --cikti runs\<ad>
```

Seed'ler 0–4'tür. HumanEval test kümesi yükleyicide kilitlidir ve yalnız `--test-kilidi-ac` ile açılır. API `random_seed` ile bit düzeyinde belirlenimcilik garanti etmediğinden, deneyde yanıtlar istek anahtarlı bir disk önbelleğinde donduruldu; önbellek olmadan yeniden koşum aynı sayıları birebir vermeyebilir (bkz. §7).

---

## 5. Analizleri yeniden üretme

**Ön-kayıtlı test istatistiği** (P1–P4, S1–S9; seed düzeyi $t$ + Holm, problem bootstrap): `deney/scripts/analiz/k5_istatistik.py`.

**Revizyon analizleri** (`deney/runs/` içindeki 25 koşumdan; yeni model çağrısı yok):

```powershell
# 1) McNemar + görev türüne göre ayrıştırma (+ HumanEval+ özetleri)
python -I analiz_revizyon\ayristirma_mcnemar.py deney analiz_revizyon\sonuc\humanevalplus_sonuc.json analiz_revizyon\sonuc\ayristirma.json

# 2) HumanEval+ ile yeniden puanlama (deneyin sanal ortamı ve sandbox'ı; EvalPlus test kümesi önce indirilir)
#    https://huggingface.co/datasets/evalplus/humanevalplus  ->  test parquet -> JSON (task_id, prompt, canonical_solution, entry_point, test)
deney\env\.venv\Scripts\python.exe -I -X utf8 analiz_revizyon\humanevalplus_puanla.py deney <humanevalplus_test.json> analiz_revizyon\sonuc\humanevalplus_sonuc.json
deney\env\.venv\Scripts\python.exe -I -X utf8 analiz_revizyon\humanevalplus_kanonik_denetim.py deney <humanevalplus_test.json> analiz_revizyon
```

`ayristirma_mcnemar.py`, makaledeki P1–P4 ve S6–S8 farklarını kayıtlardan yeniden hesaplar ve sonucu `ayristirma.json` → `dogrulama` alanına yazar (hepsi birebir). Bu depodaki dosyalarla çalıştırıldığında `ayristirma.json` bayt düzeyinde aynı çıkar.

---

## 6. Kollar

| Kol | Tanım | Tur / örnek tavanı | $T$ | Çağrı tavanı | Klasör |
|---|---|---:|---:|---:|---|
| Tek-pas | sıfır-atış tek üretim (referans) | – | 0.2 | 1 | `scripts/rakip_kos.py` |
| H01 / H03 | döngü, iz geri beslemesi | 1 / 5 | 0.2 | 2 / 6 | `varyantlar/H01_repl_k1`, `H03_repl_k5` |
| H02 / H04 | döngü, iz + değer satırları (H04 şampiyon) | 1 / 5 | 0.2 | 2 / 6 | `varyantlar/H02_repl_k1_deger`, `H04_repl_k5_deger` |
| R6@2 / R6@6 | görünür-filtreli yeniden örnekleme | 2 / 6 | 0.2 | 2 / 6 | `varyantlar/baseline_resample` |
| T08@6 | görünür-filtreli yeniden örnekleme | 6 | 0.8 | 6 | `varyantlar/baseline_resample` |
| H05 | geçmişsiz döngü (terk edildi) | 5 | 0.2 | 6 | `varyantlar/H05_repl_k5_taze` |
| H06 | 8B eleştirmen + tek revizyon (terk edildi) | – | 0.2 | – | `varyantlar/H06_elestiri` |
| O01 | ORACLE: gizli testten geri besleme (yalnız val, sıralama dışı) | 5 | 0.2 | 6 | `varyantlar/O01_oracle` |

Testte H01, H02, R6@2 ve T08@2 ayrı koşum değil, H03, H04, R6@6 ve T08@6 koşumlarının önekleridir (deneme kayıtlarından kurulur).

---

## 7. Ham koşum kayıtları

Bu depo, kilitli testin 25 tam koşumunun problem düzeyindeki sonuçlarını (`deney/runs/*/problemler.jsonl`: nihai kod, görünür ve gizli test sonucu, deneme kayıtları) içerir. Doğrulama koşumlarının tamamı (213 koşum, ~115 MB) ve model yanıtlarının disk önbelleği (~13 MB) boyutları nedeniyle depoya alınmadı; makale yayımlandığında kalıcı bir arşivde paylaşılacaktır.

---

## 8. Önemli notlar

- **API anahtarı depoda yoktur.** `deney/env/.env` ve sanal ortam `.gitignore` ile dışlanmıştır.
- Kayıtlardaki mutlak yollar (`C:\Users\...`) deneyin koşulduğu makineye aittir; çalıştırmayı etkilemez.
- HumanEval görünür testleri, model koşumlarından önce dondurulmuş sezgisel bir çıkarıcıdan gelir ve kanonik çözümle süzülmüştür (`deney/data/denetim/gorunur_test_cikarim.json`).
- Sandbox yalnız süreç düzeyinde yalıtılmıştır (ayrı süreç, temiz ortam, zaman aşımı, `reliability_guard` eşdeğeri); ağ ve dosya sistemi işletim sistemi düzeyinde kısıtlı değildir. Model kodunu güvenmediğiniz bir ortamda çalıştırmayın.

---

## 9. Lisans ve üçüncü taraf kodu

- Bu deponun kodu MIT lisanslıdır (`LICENSE`).
- `deney/rakip/human-eval/`: OpenAI `human-eval` (MIT), kendi `LICENSE` dosyasıyla, değiştirilmeden.
- Veri: MBPP-sanitized (CC-BY-4.0), HumanEval (MIT). HumanEval+ (EvalPlus, Apache-2.0) depoya alınmadı; §5'teki bağlantıdan indirilir.

---

## 10. Atıf

```bibtex
@article{alp_yoncaci_2026_gorunurtest,
  author  = {ALP, Berkay and YONCACI, {\.I}lker},
  title   = {Görünür Test Sinyali Öz-Onarımı Ne Kadar Sınırlar? Ministral 3 8B ile MBPP ve HumanEval
             Üzerinde Ön-Kayıtlı Kıyaslar ve Keşifsel Bir Ayrıştırma},
  year    = {2026},
  note    = {Gönderime hazırlanıyor}
}
```

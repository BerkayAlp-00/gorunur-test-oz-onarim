# K3 Rakip Kurulumu: Tek-pas zero-shot kod üretimi (11.2)

*Hazırlayan: rakip-kurucu · 2026-10-16 · Durum: betikler yazıldı, şef koşturacak. Alt ajanın kabuk aracı yok, bu yüzden
aşağıdaki hiçbir komut henüz çalıştırılmadı. Ölçülen değerler (hash, süre) koşumdan sonra işlenecek.*

## 1. Rakip tanımı ve kaynak (R1)

| Alan | Değer |
|---|---|
| Rakip | Tek-pas zero-shot üretim. Aynı taban model, problem başına tek deneme, gizli testlerle değerlendirme (`konu.md`) |
| Resmî rakip deposu | Yok. Rakip bir yöntem değil, protokol |
| Değerlendirme referansı (pinli) | `openai/human-eval` @ **`6d43fb980f9fee3c892a914eda09951f772ad10d`** (master, 2025-01-17, "Merge PR #54 fix-running") |
| İndirme | `https://github.com/openai/human-eval/archive/6d43fb980f9fee3c892a914eda09951f772ad10d.zip`, git yok (`scripts/harness_indir.py`) |
| Yer | `rakip/human-eval/` (değiştirilmez). Pin dosyası: `rakip/human-eval.pin.json` (zip sha256 ve dosya başına sha256) |
| Kullanım | Yalnız referans: `check_program` biçimi, `reliability_guard`, `estimate_pass_at_k`. Paket kurulmaz, import edilmez. Yürütme bizim sandbox'ımızda (`YAMALAR.md`) |
| Taban model | Mistral `ministral-8b-2512` (sabit kimlik). `-latest` kullanılmaz. Her koşum başında `GET /v1/models` → `{RUN_DIR}/model_bilgisi.json` |
| Veri | VAL = MBPP-sanitized `test` 257 (`data/splits/kumeler.json` → `VAL`). TEST = HumanEval 164, kilitli (yalnız K5) |

Pin sonrası doldurulacak alanlar (`human-eval.pin.json` içinden):

| dosya | sha256 |
|---|---|
| zip arşivi | *(indirmeden sonra)* |
| `human_eval/execution.py` | *(indirmeden sonra)* |
| `human_eval/evaluation.py` | *(indirmeden sonra)* |

## 2. Ortam ve paketler

- `env/.venv` (Python 3.12.10, uv). K3 betikleri **yalnız stdlib** kullanır: HTTP için `urllib`, önbellek için `sqlite3`,
  yürütme için `subprocess`. Yeni paket kurulmaz. `requirements.lock` değişmez (huggingface_hub/pyarrow yalnız K2 veri
  hazırlığında). Yeniden dondurma komutu aşağıda; çıktı mevcut kilitle aynı olmalı.
- `human-eval` paketi kurulmaz. `pip install -e` numpy, tqdm ve fire paketlerini getirirdi; gerek yok.
- Anahtar `env/.env` → `MISTRAL_API_KEY`. Koda, loga ve config'e yazılmaz. `cagrilar.jsonl` dosyasında da yok.
- Önbellek `onbellek/llm.sqlite` (WS kökü). İçinde yalnız kamuya açık benchmark metni ve model yanıtları var.

## 3. Kurulum komutları (PowerShell, kopyala-çalıştır)

```powershell
$WS = "C:\Users\pc\Desktop\ödev\yzmakaleuretimskill\deney_workspace\11-2-closed-loop-self-refinement-repl-feedback-code-g"
$SK = "C:\Users\pc\Desktop\ödev\yzmakaleuretimskill\.claude\skills\konudan-makale\scripts"
$PY = "$WS\env\.venv\Scripts\python.exe"

# 1) Değerlendirme referansını commit'e pinle (zip -> %TEMP%\hev_* -> rakip\human-eval\, pin json)
& $PY -I -X utf8 "$WS\scripts\harness_indir.py"
& $PY -I -X utf8 "$WS\scripts\harness_indir.py" --dogrula

# 2) Sandbox / çıkarıcı / pass@k / resmî eşdeğerlik birim testi (model çağrısı YOK; ~1-3 dk, foreground)
& $PY -I -X utf8 "$WS\scripts\ortak\test_sandbox.py" --he-kanonik
#    -> sonuclar\sandbox-dogrulama.json; ilk satır sablon_hash'i basar (bu dosyanın §5'ine işlenir)

# 3) Sürüm kilidi (yeni paket yok; fark çıkmamalı)
uv pip freeze --python $PY | Out-File -Encoding utf8 "$WS\env\requirements.lock"
```

Kuyruk komutları (duman → ön-uçuş → tam) bu dosyanın §7 bölümünde.

## 4. Değerlendirme: resmî human-eval ile mantık eşdeğerliği

| Konu | Resmî `human_eval/execution.py` @6d43fb9 | Bizim (`ortak/sandbox.py` + `_kosucu.py`) | Sınama |
|---|---|---|---|
| Program | `prompt + completion + "\n" + test + "\n" + f"check({entry_point})"`, tek `exec` | `g={}`; `exec(onek)`; `exec(kurulum)`; `exec(test_i)` aynı sözlükte sırayla. HE: onek = `prompt + completion`, kurulum = `test`, test_0 = `check(ep)`. Tek programla aynı anlam; ilk istisna kararı verir | D: `check_program` ifadesi resmî AST'den güvenli biçimde değerlendirilip `gorevler.resmi_program` ile karşılaştırılır. E/F: canonical ve bozuk varyantta kademeli = tek-program |
| Globals | `exec_globals = {}` → `__name__` builtins'ten `"builtins"` gelir, `if __name__=="__main__"` bloğu çalışmaz | Aynı (`g = {}`) | A: `main_blogu_calismaz` |
| Karar | `"passed"` / `"timed out"` / `"failed: {e}"` (BaseException) | pass / timeout / {syntax_error, assertion_fail, runtime_error(tür)} (BaseException) | A |
| Süreç | `multiprocessing.Process`, `p.join(timeout+1)`, sonra `kill` | Ayrı süreç `python -I -B -X utf8`, `wait(timeout)`, sonra `taskkill /T /F` | A: timeout vakaları |
| Zaman aşımı | `signal.setitimer`, varsayılan 3.0 s (yalnız exec) | 10 s (süreç başlatma dahil, program başına) | Protokol farkı #5 |
| reliability_guard | `os.*`, `shutil.*`, `subprocess.Popen`, `builtins.exit/quit/help`, `sys.modules[...]` → None; `OMP_NUM_THREADS=1`; `faulthandler.disable()` | Aynı atama kümesi (`koruma_uygula`). `resource` bellek sınırı Windows'ta yok (resmîde de varsayılan çağrıda `None`) | D: atama kümeleri AST'den birebir karşılaştırılır |
| G/Ç | `swallow_io` (stdout atılır, stdin okuması IOError) | stdout/stderr dosyaya (kuyruk saklanır), stdin = DEVNULL (EOFError) | A: `input_takilmaz`, `cikti_seli` |
| Geçici dizin | `create_tempdir` + `chdir` | `%TEMP%\ksb_*`, cwd. Koşucu her seferinde oraya kopyalanır | — |
| pass@k | `estimate_pass_at_k`: `1 - np.prod(1 - k/np.arange(n-c+1, n+1))` | `metrik.pass_at_k` (aynı biçim, numpy'siz) | C: tam C(n,k) ile fark < 1e-12; D: resmî biçim metni |
| MBPP | (resmî harness yok) | onek = aday kod, kurulum = `test_imports`, testler = tüm `test_list`. Veri hazırlığında canonical doğrulamayla aynı birleşim | E: 257/257 canonical |

Kararı **gizli** testler verir. Görünür test ayrı bir süreçte koşulur (yalnız ikincil ölçüm ve K4 geri beslemesi için). Skor
koşumunda görünür testler çalıştırılmaz, bu yüzden aday fonksiyonun durumu skor testlerine taşınmaz.

## 5. Rakip protokolü (R3). Rakip ve tüm varyantlar için aynı

| Parametre | Değer | Kaynak / gerekçe |
|---|---|---|
| Model | `ministral-8b-2512`, chat completions, `https://api.mistral.ai/v1` | `env/saglayici.md` |
| temperature / top_p | **0.2** / 1.0 | literatur-cipa M0.1, §1.2 (Chen 2021) |
| max_tokens | 1024 | MBPP/HE çözümleri kısa; kesilme `kesik_yanit_orani` ile ölçülür |
| random_seed | `seed + 100000*j` (j = örnek no; baseline j=0 → `seed`) | Seed bağlama (R5). Varyantların ilk örneği baseline ile eşleşir |
| Örnek / seed | n_ornek = 1. Seed'ler 0..4 (5 tekrar, küçük veri kuralı) | `konu.md` |
| Shot | zero-shot | Rakip tanımı |
| Hız sınırı | ≤150 istek/dk, ≤500k token/dk, istekler arası ≥0.4 s, 8 eşzamanlı işçi | saglayici.md (ölçülen 188/dk, 625k/dk) |
| Hata | 429/5xx/ağ: üstel geri çekilme, ≤8 yeniden deneme, Retry-After'a uyulur | — |
| Önbellek | sqlite. Anahtar = sha256(uç nokta + model + mesajlar + T + top_p + max_tokens + random_seed) | Aynı istek iki kez ödenmez. Yarıda kalan koşum kaldığı yerden sürer |
| Sandbox zaman aşımı | 10 s / program | §6 #5 |
| Şablon sürümü | `k3-sablon-v1`, çıkarıcı `k3-cikarici-v1`, **SABLON_HASH = `________________`** *(test_sandbox ilk satırından)* | alan-protokolleri §09 (prompt hash) |

**Sistem mesajı (aynen):**
```
You are an expert Python programmer. Write a correct, self-contained Python 3 solution. Reply with a single ```python code block containing the complete solution: the required imports, any helper functions, and the requested function with exactly the given name and signature. Do not include test cases, example usage, input() calls or explanations.
```
**MBPP kullanıcı şablonu** (`{metin}` = `prompt`, `{gorunur_test}` = `test_list[0]`. Görünür test prompt'a **açıkça** eklenir,
fonksiyon adı ve imzası buradan gelir):
````
Here is your task: {metin}
Your code should pass this test:

```python
{gorunur_test}
```

Return the complete function in a single ```python code block.
````
**HumanEval kullanıcı şablonu** (yalnız K5. `{prompt}` = resmî prompt, imza + docstring, değiştirilmez):
````
Complete the following Python function. Return the complete function definition, including its signature, in a single ```python code block.

```python
{prompt}
```
````

**Kod çıkarma kuralı** (`ortak/gorevler.kod_cikar`, rakip ve varyantlarda aynı):
1. Üç ters tırnaklı bloklar alınır. Dil etiketi boş, python, py, python3 ya da py3 olabilir. Kapanmamış son blok sonuna kadar
   alınır.
2. Hiç blok yoksa yanıtın tamamı kullanılır; ilk `def`/`class`/`import`/`from`/`@` satırından önceki düz yazı atılır.
3. Seçim sırası: entry_point'i üst düzeyde tanımlayan ve ayrıştırılabilen ilk blok; yoksa metinde `def <ep>(` geçen ilk
   blok; yoksa en uzun blok.
4. Üst düzeyde "çözümü çalıştıran" deyimler atılır: `assert`, `if __name__ == "__main__"`, yerel bir fonksiyonu ya da
   `print`/`input`'u çağıran deyimler. import, def, class, çağrı içermeyen atamalar ve kurulum deyimleri
   (`sys.setrecursionlimit` gibi) korunur. Bu, EvalPlus sanitize'a benzer. **Eksik import eklenmez.**
5. Program: MBPP için yalnız kod. HumanEval'de kod entry_point'i tanımlıyorsa `prompt + "\n" + kod`, tanımlamıyorsa
   (gövde tamamlama) resmî `prompt + kod`.

## 6. Protokol farkları (R3, rakibi zayıflatabilecek her ayar burada)

| # | Fark | Bizde | Literatür / resmî | Gerekçe | Beklenen etki |
|---|---|---|---|---|---|
| 1 | Örnekleme sıcaklığı | T=0.2, 5 seed | Mistral kartı T<0.1. Bağımsız ölçümler (EvalPlus, ControlLLM) greedy | Protokol 5 farklı seed ve T>0 istiyor. Chen 2021'e göre pass@1 için en iyi T=0.2 | Greedy'ye göre pass@1 **biraz düşük olabilir** (birkaç pp'ye kadar). Seed ortalaması varyansı azaltır. Makalede beyan edilir |
| 2 | Prompt biçimi | Zero-shot chat, sabit sistem mesajı, MBPP'de **1** görünür assert | Mistral iç çerçevesi bilinmiyor. MBPP orijinali 3-shot ve prompt'ta 3 test | Şef kısıtı 1: geri besleme yalnız görünür testten; 2 test gizli kalmalı. Self-Debugging ve LDB de 1 test kullanır | Belirsiz. 3 testli prompt'a göre biraz ↓ olabilir |
| 3 | Kod çıkarma | Entry_point'i tanımlayan blok + üst düzey temizlik | Ham yürütme (resmî) / EvalPlus sanitize | Chat modelleri örnek kullanım ve assert ekliyor; bunlarla kendi kodunu düşürmesi model hatası değil, biçim hatası | Ham yürütmeye göre ↑. EvalPlus ile aynı yön. Atılan deyim sayısı `hata_ozeti.json` dosyasında |
| 4 | HE program birleşimi | `prompt + "\n" + tam fonksiyon` | `prompt + completion` (gövde) | Chat modeli tam fonksiyon döndürüyor. Prompt'taki import ve yardımcılar korunuyor | Nötr. Gövde dönerse resmî biçim kullanılır |
| 5 | Zaman aşımı | 10 s, süreç başlatma dahil | Resmî varsayılan 3.0 s (yalnız exec). Arimbur 2026: 15 s | Windows'ta süreç başlatma ve antivirüs gecikmesi 0.1–0.5 s | Çok hafif ↑ olabilir (yavaş ama doğru çözümler). `timeout` oranı raporlanır |
| 6 | Yalıtım | Süreç düzeyi + reliability_guard eşdeğeri. Bellek ve ağ sınırı yok | Chen 2021: gVisor + eBPF ağ engeli | docker/nsjail yok (Windows 11) | Doğruluğa etkisi nötr. Güvenlik sınırlılığı makalede beyan edilir |
| 7 | MBPP kümesi / testler | Sanitized-test 257, `test_imports` + 3 assert | EvalPlus MBPP 378/399. Mistral'ın MBPP sürümü bilinmiyor | Kullanıcı kararı (VAL) | EvalPlus'a göre ~4 pp ↓ beklenir (bozuk görevler kalıyor). Vekil çıpaya zaten yansıtıldı |
| 8 | max_tokens | 1024 | Belirtilmemiş | — | İhmal edilebilir. `kesik_yanit_orani` ölçülür |
| 9 | Servis | API, ağırlık hassasiyeti bilinmiyor. `random_seed` determinizmi garanti değil | Yerel ağırlık | Ücretsiz katman | Bilinmiyor. Önbellek yanıtı dondurur (aynı istek = aynı yanıt) |
| 10 | top_p | 1.0 | Chen 2021: nucleus 0.95 | Mistral varsayılanı | Küçük |
| 11 | Kısaltma | **Yok.** Tam koşum 257 problem × 5 seed. `--limit` yalnız aşama 1–2'de (10/60 problem) | — | M8 kademeli koşum | Aşama 1–2 sonuçları kapıda kullanılmaz (varyant adı ayrı, §7) |

## 7. Ölçekleme planı ve kuyruk (M8, kosum-izleme K1/K6)

- Aşama 1, duman: `--limit 10`, 1 seed. Varyant **`baseline-duman`**.
- Aşama 2, ön-uçuş: `--limit 60`, seed 0, 1, 2. Varyant **`baseline-onucus`**.
- Aşama 3, tam: 257 problem, seed 0..4. Varyant **`baseline`**.
- Varyant adlarının ayrı olmasının nedeni: `replikasyon_kapisi.py` ve `leaderboard.py` koşumları varyant adına göre topluyor,
  aşamaya bakmıyor. Aynı adla 10 ve 60 problemlik koşumlar kapı ortalamasına karışırdı. Aynı seed'li satırlar da birbirinin
  üzerine yazılırdı.
- Canlı kurallar dosyada (PowerShell JSON tırnaklamasından kaçınmak için; `kosum.py --kural` dosya yolunu kabul ediyor):
  - `kuyruk/kurallar/k3-a1.json`: NaN, ilk 300 s içinde progress zorunlu, 600 s takılma.
  - `kuyruk/kurallar/k3-a23.json`: 40. problemden sonra `val_pass1_anlik < 0.2` ise durdur (vekil alt SARI sınırı 0.476'nın
    n=40'ta ~3.5 SE altı; yalnız felaket düzeyi bozulmayı yakalar), 900 s takılma.
- Önbellek etkisi: aşama 3'te seed 0–2'nin ilk 60 problemi aşama 2'den gelir (aynı istek). Mantıksal çağrı 1415, beklenen
  gerçek API çağrısı ≈1285, artı her koşumda 1 `GET /v1/models`.

## 8. Süre ve donanım (R6)

*(Kuyruk bittikten sonra damgalardan doldurulacak: `kosum.py durum`, `runs/*_baseline_s*/metrics.json` → `egitim_sure_sn`,
`api_cagri_sayisi`, `toplam_token_*`.)*

| aşama | koşum | toplam süre | API çağrısı | token (girdi+çıktı) | cihaz |
|---|---|---|---|---|---|
| 1 | 1 | — | — | — | api:mistral/ministral-8b-2512 + cpu sandbox (DESKTOP-766A118, Windows 11) |
| 2 | 3 | — | — | — | aynı |
| 3 | 5 | — | — | — | aynı |

Tahmin: hız sınırı 150/dk ve 8 işçiyle seed başına ~2–4 dk, kuyruğun tamamı ~15–25 dk. Bu bir GPU işi değil: çıkarım uzak
API'de, sandbox CPU'da (hesaplama-kaynagi §2: CPU doğru seçim).

## 9. Çıktılar

`runs/<zaman>_<varyant>_s<seed>/`: `metrics.json` (düz; test_* yok), `problemler.jsonl`, `preds.jsonl`, `cagrilar.jsonl`,
`progress.json`, `hata_ozeti.json`, `rakip_config.json`, `model_bilgisi.json`. `metrics.json` anahtarları: `val_pass1`,
`val_gorunur_pass`, `val_{syntax,runtime,assertion,timeout}_orani`, `val_gorunur_gecti_gizli_kaldi_orani`,
`val_gizli_gecti_gorunur_kaldi_sayisi` (MBPP'de 0 olmalı), `cagri_sayisi`, `api_cagri_sayisi`, `onbellek_isabet`,
`toplam_token_girdi/cikti`, `kesik_yanit_orani`, `cagri_per_problem`, `sn_per_problem`, `egitim_sure_sn`, `cihaz`,
`alt_grup{gorunur_testi_var, gorunur_testi_yok}`. pass@5 oracle tavanı, 5 seed'in `problemler.jsonl` dosyalarından
`ortak.metrik.runlardan_birlestir` ile hesaplanır.

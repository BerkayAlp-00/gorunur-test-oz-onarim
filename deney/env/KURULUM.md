# Deney Ortamı Kurulumu — 11.2

Hedef: yerel (Windows 11, sistem Python 3.12.10, uv). LLM çıkarımı uzakta (Mistral API, ücretsiz katman, `ministral-8b-2512`; ayrıntı `env/saglayici.md` — ilk plan Groq idi, terk edildi 2026-10-16); bu makinede yalnız
veri hazırlama + kod yürütme sandbox'ı (CPU). torch gerekmez. **Sistem Python'una paket kurulmaz.**

> DURUM (2026-10-16): Komutlar yazıldı, **henüz çalıştırılmadı**. veri-hazirlayici ajanında kabuk aracı
> olmadığı için venv/kurulum/indirme koşulamadı. `requirements.lock` adım 3'te üretilir; o dosya
> oluşmadan sürümler "bilinmiyor" sayılır.

## K2 — veri ortamı (PowerShell)
```powershell
$WS = "C:\Users\pc\Desktop\ödev\yzmakaleuretimskill\deney_workspace\11-2-closed-loop-self-refinement-repl-feedback-code-g"
$env:PYTHONIOENCODING = "utf-8"

# 1) sanal ortam
uv venv --python 3.12 "$WS\env\.venv"

# 2) paketler (datasets gerekmez: parquet doğrudan huggingface_hub + pyarrow ile)
uv pip install --python "$WS\env\.venv\Scripts\python.exe" huggingface_hub pyarrow

# 3) sürüm kilidi
uv pip freeze --python "$WS\env\.venv\Scripts\python.exe" | Out-File -Encoding utf8 "$WS\env\requirements.lock"

# 4) veri indirme + normalize + görünür test + canonical doğrulama + sızıntı + manifest (dakikalar, foreground)
$env:HF_HOME = "$env:LOCALAPPDATA\hfc"   # WS içi önbellek Windows MAX_PATH (260) sınırını aşıyor (2026-10-16, şef)
$env:HF_HUB_DISABLE_TELEMETRY = "1"
& "$WS\env\.venv\Scripts\python.exe" -I -X utf8 "$WS\scripts\veri_hazirla.py" --ws "$WS"
```

Çıktılar: `data/raw/{mbpp_sanitized,humaneval}/*.parquet`, `data/mbpp_sanitized/{prompt,train,validation,test}.jsonl`,
`data/humaneval/test.jsonl`, `data/splits/kumeler.json`, `data/denetim/{gorunur_test_cikarim,canonical_dogrulama,cakisma}.json`,
`data/data_manifest.{md,json}`.

Sabitlenen kaynaklar (HF Hub API, 2026-10-16):
- `google-research-datasets/mbpp` @ `4bb6404fdc6cacfda99d4ac4205087b89d32030c` (config `sanitized`)
- `openai/openai_humaneval` @ `7dce6050a7d6d172f3cc5c32aa97f52fa1a2e544`

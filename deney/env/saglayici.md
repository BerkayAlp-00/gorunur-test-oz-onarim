# Hesaplama hedefi — LLM sağlayıcısı (K1)

*Ölçüm: 2026-10-16, şef. Kaynak: canlı API yanıtı (GET /v1/models + POST /v1/chat/completions başlıkları).*

| Alan | Değer |
|---|---|
| Sağlayıcı | Mistral La Plateforme — ücretsiz katman ("Free mode", eski adı Experiment) |
| Uç nokta | `https://api.mistral.ai/v1/chat/completions` (OpenAI-uyumlu biçim) |
| Model kimliği (sabit) | `ministral-8b-2512` (Ministral 3 8B, v25.12) — `-latest` takma adı KULLANILMAZ |
| Hesapta görünen ilgili modeller | ministral-3b-2512, ministral-8b-2512, ministral-14b-2512 (+ `-latest` takma adları) |
| Ölçülen hız sınırı | **188 istek/dk**, **625 000 token/dk** (`x-ratelimit-limit-req-minute`, `x-ratelimit-limit-tokens-minute`) |
| Aylık token sınırı | yayımlanmıyor; başlıkta yok — istemci 429'da üstel geri çekilir, kullanım `runs/*/metrics.json` token sayaçlarından izlenir |
| Duman testi | `ministral-8b-2512` "add(a,b)" isteğine doğru kod döndü; usage 19+17 token |
| Anahtar | `env/.env` → `MISTRAL_API_KEY` (.gitignore'da; koda, loga, config'e yazılmaz) |
| Veri kullanımı | Ücretsiz katmanda girdi/çıktı model eğitiminde kullanılabilir (help.mistral.ai, 2026-08-31); gönderilen yalnız kamuya açık benchmark metni → makalede beyan |
| Kod yürütme (sandbox) | Bu makine, CPU: Windows 11, Python 3.12.10 (`env/.venv`), ayrı subprocess `-I`, geçici dizin, zaman aşımı |

**İstemci kuralları (rakip ve tüm varyantlar için aynı):** hız sınırlayıcı ≤ 150 istek/dk (ölçülen sınırın ~%80'i) ve ≤ 500k token/dk;
429/5xx'te üstel geri çekilme + yeniden deneme; her yanıtın `model`, `usage`, `id` alanları ve istek parametreleri (sıcaklık, `random_seed`,
max_tokens, prompt şablon hash'i) koşum klasörüne JSONL olarak yazılır.

**Terk edilen hedefler:** OpenRouter ücretsiz (hesap genelinde 50 istek/gün) · Groq ücretsiz (kullanıcı tarafında açılamadı).

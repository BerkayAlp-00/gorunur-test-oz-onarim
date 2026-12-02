# Konu Kartı — 11.2 · Kapalı Döngü Öz-İyileştirme: HumanEval’de REPL Geri Beslemeli Kod Üretim Ajanı

*Kaynak: konu-katalogu.json (yz5), oluşturulma: 2026-10-16*

| Alan | Değer |
|---|---|
| Kategori | 11 — Otonom Ajanlar & Akıl Yürütme |
| Konu kodu / id | 11.2 / agentic-2 |
| İngilizce başlık | Closed-Loop Self-Refinement: REPL-Feedback Code Generation Agent on HumanEval |
| Zorluk | 2 · orkestra uyumu: Çok yüksek |
| Süre tahmini | 1–2 hafta |
| Yayın hedefi | Workshop / B-tier |

## Veri seti
- **Ad:** HumanEval (kod üretimi/düzeltme)
- **Detay:** 164 el yazımı Python problemi · HF: openai/openai_humaneval · <1 MB
- **URL:** https://huggingface.co/datasets/openai/openai_humaneval

## Rakip (otoriter yöntem / baseline)
- **Ad:** Tek-pas kod üretimi (zero-shot)
- **Kod / protokol:** Aynı taban modelle tek denemelik üretim + unittest değerlendirmesi
- **Literatürdeki sonuç (replikasyon çıpası):** Referans: pass@1 skoru kendi ortamınızda sabitlenir (7–8B yerel modellerde ~%30–40 bandı)
  - **Şef notu (K1.5, 2026-10-16):** katalog bandı Llama-3.1-8B-Instruct için geçersiz. Geçerli çıpa `notlar/literatur-cipa.md`:
    MBPP-sanitized pass@1 0.556–0.683 (tol 0.030) · HumanEval 0.659–0.726 (tol 0.036).

## Hedef ve metrik
- **Hedef:** pass@1’de tek-pas baseline üzeri; hata döngüsü sayısı-kazanç eğrisi
- **Ana metrik:** pass@1 / pass@k

## Katalogdaki iyileştirme stratejisi (manipülasyon adayları — ön-kayıt için ham liste)
1. Ajan HumanEval’i indirir, tek-pas baseline pass@1’i ölçer
2. Python REPL sandbox kapalı döngüsü: hata mesajı otomatik ajana geri iletilir
3. Maksimum düzeltme turu (k) taraması: 1 → 5
4. Eleştirmen ajanı eklenmesi vs saf hata-mesajı geri beslemesi ablasyonu
5. Hata sınıflandırması: syntax / runtime / mantık hatası oranları

## Donanım / sistem
- **GPU:** GPU düşük: API veya yerel 7–8B (vLLM/Ollama) · sandbox CPU
- **Sistem:** Ubuntu 22.04 LTS · Python 3.10 · izole REPL sandbox (docker veya nsjail önerilir)

## Kullanıcı notları / kısıtlar (elle doldur)
- **GÜNCEL KARAR (2026-10-16, kullanıcı): sağlayıcı = Mistral La Plateforme ücretsiz Experiment planı, taban model = Ministral-8B**
  (Groq kullanıcı tarafında olmadı). Tam model kimliği ve rate limit K1.5 güncellemesiyle `notlar/literatur-cipa.md`'ye yazılır.
  Anahtar: `env/.env` → `MISTRAL_API_KEY`. Aşağıdaki Groq/Llama satırları terk edilmiş karar olarak tarih için korunur.
- (TERK) Hesaplama hedefi (yerel / ssh / colab): **API (Groq ücretsiz katman)** — LLM çıkarımı uzakta; sandbox (kod yürütme) bu makinede CPU'da
  (Windows 11, Python 3.12.10, RTX 5050 8 GB kullanılmıyor). Ortam: `env/ortam-yerel.md` (rc=20: torch yok — bu konu için gereksiz).
- **Taban model (kullanıcı kararı 2026-10-16):** Llama-3.1-8B-Instruct, sağlayıcı **Groq** (`llama-3.1-8b-instant`, OpenAI-uyumlu API).
  Gerekçe zinciri: OpenRouter ücretsiz katmanı hesap genelinde 50 istek/gün (deney ~15k istek ister) → kullanıcı ücretsiz Groq'u seçti
  (~14.4k istek/gün, 30/dk, 6K token/dk — istemci bu sınırlara uyan hız sınırlayıcı + 429 geri çekilmesi taşır). Rakip ve TÜM
  varyantlar aynı model, aynı sağlayıcı, aynı örnekleme ayarları. Model kimliği/sağlayıcı/tarih her koşum config'ine yazılır.
  Anahtar: `env/.env` (`GROQ_API_KEY`; .gitignore'da, koda/loga yazılmaz).
- **Kümeler (kullanıcı kararı 2026-10-16):** seçim/arama = **MBPP-sanitized** (validation); **HumanEval 164 = KİLİTLİ TEST**,
  yalnız K5'te bir kez. Döngü boyunca hiçbir metrics.json'da HumanEval sonucu (`test_*`) bulunmaz.
- **Şef protokol kısıtları (bağlayıcı):**
  1. Geri besleme yalnız **görünür** testlerden gelir (problem metnindeki örnekler / MBPP'de ilk assert). Gizli değerlendirme
     testleriyle geri besleme = **oracle**; ancak açıkça etiketli üst sınır kolu olarak raporlanabilir, ana iddiaya giremez.
  2. Eşit bütçe: düzeltme döngüsü k ek model çağrısı kullanıyorsa, aynı çağrı bütçesiyle **yeniden örnekleme (pass@k / resample)**
     baseline'ı zorunlu kıyas kolu (alan-protokolleri §11: kazanç çoğu zaman daha fazla örneklemedir).
  3. Token ve çağrı sayısı her koşumda ikincil metrik (M7). Test kirliliği (HumanEval ön-eğitimde olabilir) beyan edilir.
  4. Sandbox: her yürütme ayrı süreçte, zaman aşımı ile; ağ/dosya sistemi riski için geçici dizinde koşulur.
- **Seed/tekrar:** 5 tekrar (küçük veri kuralı ≥5); her tekrar farklı örnekleme seed'i (sıcaklık > 0, değer K1.5/K3'te sabitlenir).
- **Bütçe (şef, zorluk 2 → orta):** K4 tur üst sınırı **6**; toplam duvar-saati ~12 saat; API maliyeti tavanı **~10 USD**;
  durma kuralı: ardışık 2 tur validation Δ < 1 puan → K5.
- Kapsam dışı bırakılanlar: model ince ayarı (yalnız çıkarım-zamanı yöntemler); 8B dışı modeller; HumanEval dışı test setleri.

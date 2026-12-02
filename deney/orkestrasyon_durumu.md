# Orkestrasyon Durumu — 11.2 · Kapalı Döngü Öz-İyileştirme (HumanEval, REPL geri besleme)

*Şef günlüğü. Bir workspace'e dönüldüğünde ÖNCE bu dosya okunur.*

## Fazlar
- [x] K0 Konu — 11.2 seçildi (kullanıcı, 2026-10-16); workspace açıldı
- [x] K1 Ortam + bütçe — GEÇTİ (2026-10-16): Mistral anahtarı doğrulandı, `ministral-8b-2512` yanıt verdi; ölçülen sınır 188 istek/dk, 625k token/dk (`env/saglayici.md`); venv `env/.venv`; bütçe konu.md'de
- [x] K3 Rakip — SARI, şef kabulü (yetki devri): val_pass1 0.7292±0.0065 (5 seed); sızıntı 0/257; aynı nesil Base çıpası 70.0 ile tolerans içinde
- [x] K3.5 Hata analizi — GEÇTİ (2026-10-16): 6 ölçülmüş zayıflık (sonuclar/hata-analizi.md). Görünür-fail 0.215 (geri besleme tavanı), görünür-geç/gizli-kal 0.056 (kör nokta); pass@1..5 0.729/0.753/0.767/0.777/0.786; görünür-filtreli resample @2..5 0.750/0.759/0.766/0.770; resample'ın ulaşamadığı 39 problem (%15.2); görünür AssertionError mesajlarının 232/232'si boş → "üretilen vs beklenen değer" geri beslemesi kart adayı; veri seti kusurlu 11 problem ayrı etiketlenecek
- [x] K4 tur 1 — TAMAM (2026-10-18): val_pass1 baseline 0.7292 · resample 0.7518 · resample6 0.7626 · H01 0.7821 · H02 0.7969 · H03 0.8156; H01/H02/H03 TUT (sonuclar/tahlil-tur1.md)
- [x] K4 tur 2 — TAMAM (2026-10-18): K01 iddia korundu (H03−T08@6 +2.80 pp p=0.001) · H04 TUT, yeni şampiyon 0.8389 (+2.34 vs H03) · H05 ÖLDÜR (eşdeğerlik kurulamadı); ek analiz sonuclar/tur2-ek-analiz.json (plasebo 30/30 aynı) — sonuclar/tahlil-tur2.md
- [x] K4 tur 3 — TAMAM (2026-10-18): H06 ÖLDÜR (0.8350, −0.39 pp vs H04) · O01 ORACLE 0.8903 (üst sınır, sıralama dışı) — sonuclar/tahlil-tur3.md, tur3-ek-analiz.json. K4 döngüsü KAPANDI (3/6 tur; SIRALAMA K5-c)
- [x] K5 Karar — TAMAM (2026-10-18): ÇIKIŞ B ANLAŞILDI-GEÇEMEDİ (sonuclar/karar.md, k5-istatistik.json, ablasyon.csv); test replikasyonu YEŞİL
- [x] K6 Devir → /makale-uret — TAMAM (2026-10-22): makale_workspace/repl-gorunur-test-sinyali/paper/main.pdf (36 sayfa, Springer, Türkçe); hakem 2 tur; teslim listesi B+C işaretli. Önceki not: makale_workspace/repl-gorunur-test-sinyali/ (notes/brief.md, taslak.md, orkestrasyon_durumu.md yazıldı, 2026-10-18 19:40); A listesi eksikleri: kart Sonuç bölümleri + H04 hata kırılımı + test leaderboard (deney-yurutucu, devam ediyor)
- [x] K1.5 Literatür çıpası (Ministral yenilemesi) — GEÇTİ, VEKİL ÇIPA (2026-10-16): model `ministral-8b-2512` (Ministral 3 8B, tarihli kimlik);
  doğrudan bağımsız literatür değeri YOK → MBPP-san vekil 0.536–0.686 (tol 0.030), HumanEval vekil 0.756–0.829 (tol 0.032).
  Şef kararı: K3'te YEŞİL = "makul bant içinde", "replikasyon" değil; replikasyon.md'de protokol farkı belgesi zorunlu; makalede bu modelin ilk
  yayımlanan HumanEval/MBPP-san ölçümü olarak sunulur. Tavanlar kurtarma oranı r=Δ/(1−p0) ile p0 ölçüldükten sonra beklenti.json'a yazılır.
  Free mode rate limit sayısal yayımlanmıyor → istemci 429 geri çekilmeli, hız Admin>Limits'ten okunur. Sıcaklık 0.2 (Mistral <0.1 önerir; seed varyansı için beyanlı sapma).
- [x] (TERK) K1.5 ilk çıpa — Llama-3.1-8B MBPP-san lit 0.556–0.683 (tol 0.030), HumanEval 0.659–0.726 (tol 0.036); human-eval commit 6d43fb98; konu.md'deki "%30–40" çıpası bu model için geçersiz. Oracle tavanı (Arimbur 2026): val Δ>+11.3 (k=1) / >+16.0 (k≤4) → İNCELE. Ana iddia = eşit bütçeli resample kıyası (beklenen Δ −3…+3).
- [x] K2 Veri — GEÇTİ (2026-10-16): hash 5/5 resmî eşleşme; VAL 257 / TEST 164; canonical 164/164 + 257/257; HE görünür test 129/164 problemde (361 assert); sızıntı denetimi geçti (şef incelemesi manifestte)
- [ ] K3 Rakip (tek-pas zero-shot) + replikasyon kapısı
- [ ] K3.5 Hata analizi
- [ ] K4 Manipülasyon döngüsü (≤6 tur)
- [ ] K5 Karar
- [ ] K6 Devir → /makale-uret

## Kararlar (tarih · karar · kim)
| Tarih | Karar | Kim |
|---|---|---|
| 2026-10-16 | Konu 11.2 | kullanıcı |
| 2026-10-16 | Taban model Llama-3.1-8B-Instruct | kullanıcı |
| 2026-10-16 | Val = MBPP-sanitized, Test = HumanEval (kilitli, K5'te 1 kez) | kullanıcı |
| 2026-10-16 | tectonic 0.17.0 (.tools/tectonic-win, kullanıcı PATH) + PyMuPDF kuruldu; Antigravity kurulmadı | kullanıcı onayı |
| 2026-10-16 | OpenRouter ücretsiz katmanı 50 istek/gün → sağlayıcı Groq ücretsiz (aynı model) | kullanıcı |
| 2026-10-16 | Groq olmadı → sağlayıcı Mistral ücretsiz Experiment, model Ministral-8B (Llama terk); K1.5 çıpası yeni model için yenileniyor | kullanıcı |
| 2026-10-16 | **YETKİ DEVRİ:** "hepsini orkestraya göre onayla, bana soru sorma" → kullanıcı kapıları (ilk hipotez kartları, replikasyon SARI, bütçe/protokol değişikliği, K5 çıkış seçimi) şef tarafından orkestra önerisine (tahlilci önerisi / sözleşme) göre verilir; her karar bu tabloya "şef (yetki devri)" diye gerekçesiyle yazılır. Sınır: bütçe tavanı (≤6 tur, ≤12 saat, ücretsiz katman dışına çıkılmaz — para harcanmaz) aşılmaz | kullanıcı |
| 2026-10-17 | **K4 tur 1 kartları ONAY (şef, yetki devri):** H01 REPL traceback k=1 (karar kolu baseline_resample, eşit çağrı profili) · H02 +üretilen/beklenen değer (ebeveyn H01) · H03 k_max 1→5 (karar kolu baseline_resample6). Gerekçe: tek değişken, ön-kayıt (kart mtime < koşum), protokol/veri değişmiyor, bütçe ~2350 çağrı (12 saatin ~%8'i). Kuyruklar `tur1` ve `tur1-k` SIRAYLA (hız sınırı 188/dk). SIRALAMA §2'deki T=0.8 resample kolu ve oracle kolu tur 2'ye ertelendi (H01/H03 resample'ı geçerse T=0.8 kolu zorunlu) | şef (yetki devri) |
| 2026-10-17 | Kullanıcı notu "ollama vpn açınca çalışsın": Mistral erişimi doğrulandı (ministral-8b-2512 OK) → deney Mistral'de sürer (model değişimi adil kıyası bozar). Yerel Ollama (`qwen3:8b` kurulu) YALNIZ Mistral erişimi koparsa yedek; geçiş olursa paradigma kaydı + rakip yeniden koşulur | şef |
| 2026-10-18 | **K4 tur 1 kararları (şef, yetki devri; tahlilci önerisi sonuclar/tahlil-tur1.md):** H01 TUT · H02 TUT · H03 TUT (dikkat notlu: token ×2.17, teste uydurma 0.14→0.23). Kırmızı bayrak 0, dikkat 6 | şef (yetki devri) |
| 2026-10-18 | **Tur 2 kapsamı (şef, yetki devri):** `baseline_resample6_T08` kontrol kolu (T=0.8 yalnız kontrol kolunda; ana kolların T=0.2 protokolü değişmez — saman adam itirazını kapatmak için daha güçlü rakip, bütçe ~2500 çağrı, ücretsiz) · H04 repl_k5_deger (H02+H03 birleşimi, ebeveyn H03) · H05 repl_k5_taze (fresh-start, ebeveyn H03). H06 eleştirmen + oracle üst sınır kolu tur 3'e. scipy venv'e eklendi (yalnız istatistik; deney kodu değişmedi) | şef (yetki devri) |
| 2026-10-18 | **K4 tur 2 kararları (şef, yetki devri; tahlil-tur2.md + tur2_ek_analiz.py doğrulaması):** K01 iddia korundu · H04 TUT (şampiyon) · H05 ÖLDÜR. Kırmızı bayrak 0, dikkat 8 | şef (yetki devri) |
| 2026-10-18 | **Tur 3 kapsamı (şef, yetki devri):** H06 eleştirmen + hata iletisi (ebeveyn H04; hedef görünür-geç/gizli-kal kör noktası, kalan hatanın %57'si) · ORACLE üst sınır kolu (gizli test geri beslemesi; YALNIZ etiketli üst sınır, şampiyon/karar adayı olamaz, protokol kısıtı 3 gereği) · k*=5 koşumsuz sabit. Tur 3 sonrası tahlilci önerisiyle gönüllü K5 | şef (yetki devri) |
| 2026-10-18 | **K4 tur 3 kararları (şef, yetki devri; tahlil-tur3.md + tur3_ek_analiz.py):** H06 ÖLDÜR (etkisiz, −0.39 pp p=0.52; eleştirmen kesinliği 0.148, doğru kodun %36'sına DEFECT) · O01 ORACLE geçerli, O-a dalı (+5.14 pp; r_V/r_O 0.681), sıralama dışı. Kırmızı 0, dikkat 9. Durma sayacı 1/2 | şef (yetki devri) |
| 2026-10-18 | **K5'E GEÇİŞ ONAYI (şef, yetki devri; k5-plani.md §0, SIRALAMA K5-c):** şampiyon H04_repl_k5_deger. Test kolları: K5-baseline, K5-H03 (k1=H01), K5-H04 (k1=H02), K5-resample6, K5-T08 — 5 seed × HumanEval 164, her biri BİR KEZ. HumanEval taşıma düzeltmeleri T-1…T-6 onaylandı (MBPP'de bayt bayt aynı; k5-port regresyonuyla kanıtlanır). **T-4 seçimi onaylı:** değer probuna başarısız görünür assert'in görev kopyası verilir (deger_probu.py değişmez; H04 tanımına sadık). T-7 (repr adresi) değiştirilmez. Kilit: test_kilitli.json'lar 25/25 + aşama-3 mekanik kapı GEÇTİ'den önce açılmaz; k5_istatistik.py bir kez | şef (yetki devri) |
| 2026-10-18 | **K5 hazırlık kararları (şef, yetki devri; kuyruklar başlamadan, test görülmeden):** (1) k5-b aşama-1'den `mek_ek_cagri_sayisi ≥ 1` kaldırıldı (beklenti REV1; val dumanlarında ek çağrı 0 idi → sahte İHLAL); aşama 2–3'te duruyor. (2) Kol bazlı uyarlamalar kabul: T08 için `mek_ilk_pas_istek_eslesme_orani_farkli_T` [0,0]; çağrı tavanı seed ortalamasında + genel 2.8. (3) runs\*_K5-*\ içindeki `hata_ozeti.json` ve `problemler.jsonl` da test_kilitli.json gibi KİLİTLİ sayılır (rakip gizli sayım yazıyor; rakip koduna dokunulmaz) — 25/25 + aşama-3 mekanik kapı GEÇTİ'den önce okunmaz | şef (yetki devri) |
| 2026-10-18 | **K5 ÇIKIŞ KARARI: B — ANLAŞILDI-GEÇEMEDİ (şef, yetki devri; ön-kayıtlı k5-plani §9 eşlemesi + tahlilci önerisi karar.md).** P1 sağlam, P2/P3 kırılgan (Holm < 0.05, bootstrap 0'ı kapsıyor), P4 ns. Tez: "Görünür-test REPL döngüsü HumanEval'de tek-pası sağlam biçimde geçer (+4.8 pp); eşit çağrı tavanındaki T=0.8 yeniden örneklemeye karşı üstünlüğü (+2.3 pp) tutarlı ama problem düzeyinde kırılgandır; sınırlayıcı etken yöntemin verimi değil, HumanEval'de görünür test sinyalinin azlığıdır." Makale türü: analiz makalesi (iyileştirme iddiası yalnız tek-pas'a karşı; eşit-bütçe kıyasında "kırılgan üstünlük" dili). Test replikasyonu YEŞİL (vekil bant içinde) | şef (yetki devri) |
| 2026-10-16 | Protokol: geri besleme yalnız görünür testlerden; oracle kolu yalnız etiketli üst sınır; eşit çağrı bütçeli resample baseline zorunlu; 5 tekrar; ≤6 tur; ≤12 saat | şef |

## Açık koşumlar
| kuyruk | başlatma | Kanal 1 task id | Kanal 2 task id | koşum sayısı | beklenen süre | ne bekleniyor |
|---|---|---|---|---|---|---|
| tur1-k | 2026-10-17 01:04 | bt7396xcp | b0xkpwdj0 | 22 (3+9+10) | — | **DURDU ~01:17**: Claude Code iki kanalı da sistem belleği kritik (boş 0.6/15.5 GB; `llama-server` 7.15 GB — yerel Ollama modeli) olduğu için sonlandırdı. Biten: aşama 1 (3/3), aşama 2 (9/9, kapı GEÇTİ), aşama 3 resample6 s0–s4 (5/5: 0.7665/0.7588/0.7626/0.7588/0.7665). Ölen: H03_repl_k5_s0 → rc=96 yetim damgası. Kalan: H03 s0–s4 (5 koşum) → `tur1-k-tekrar` kuyruğu; kullanıcı onayı geldi (2026-10-18, "devam et") |
| k5-b-v2 | 2026-10-18 18:55 → **BİTTİ ~19:13** (36/36 rc=0; a3 mekanik kapı GEÇTİ) | bp09ejbyh | bq22hzjg9 | 36 | — | **k5_istatistik.py BİR KEZ koşuldu (~19:15)** → sonuclar/k5-istatistik.json: p0 test 0.8244; P1 H04−baseline +4.76 pp (Holm 0.0018, sağlam); P2 H04−T08@6 +2.32 (Holm 0.020, bootstrap 0'ı kapsıyor); P3 H03−T08@6 +1.34 (Holm 0.039, bootstrap 0'ı kapsıyor); P4 H01−T08@2 +0.73 ns. Değişmezler temiz |
| k5-b | 2026-10-18 18:49 → **DURDU 18:51 aşama 2** (16/36) | b1hvfvco2 | bznm64bcc | — | — | İHLAL `mek_ek_cagri_sayisi=0` → teşhis: beklenti yanlış (HE ilk-40'ta T=0.2 ilk deneme görünür testi hep geçiyor), kod sağlam — sonuclar/tesis-k5-b-asama2.md; skor görülmedi |
| k5-a | 2026-10-18 18:43 — **TEST KİLİDİ AÇILDI** → **BİTTİ 18:49** (6/6 rc=0, 370 s; a3 mekanik kapı GEÇTİ; skor görülmedi) | bbkl6czmi | bbdh9ahz4 | 6 | — | K5-baseline 5 seed |
| k5-port | 2026-10-18 18:42 → **BİTTİ** (14/14 rc=0, 45 s; a2 GEÇTİ; değerler plan ile birebir; api_cagri 0; hash'ler df32b6a2…/beb36494… aynı) | bwb9nz413 | bvn3jc3gg | 14 | — | HumanEval taşıması val'i bozmadı |
| tur3 | 2026-10-18 17:16 → **BİTTİ ~17:31** (17/17 rc=0, 902 s; H06 0.8350±0.0090, vs H04 −0.39 pp p=0.52; a3 İHLAL = MBPP/445 repr bellek adresi determinizm kusuru → şef kabulü, GEÇTİ koşullu) | brl3qte81 | b4mrpqz1k | 17 (a1 3 · a2 9 · a3 5 H06) | — | H06 eleştirmen; kart 16:19 < beklenti 17:14 < kuyruk 17:15 (ön-kayıt OK); birim_kontrol sızıntı 0 (2055 + 514 mesaj); H04 regresyonu 0 canlı çağrı, bit-bit aynı |
| tur3-oracle | 2026-10-18 17:32 → **BİTTİ** (22/22 rc=0; a1/a2/a3 GEÇTİ; O01 ORACLE 0.8903±0.0089, vs H04 +5.14 pp; H04-t3o önbellekten 0.8389 birebir) | bpudpmtna | bszpj2vrb | 22 (a3: H04-t3o ×5 + O01 ×5) | ~20–30 dk | O01 etiketli oracle üst sınırı; şampiyon/K5 dışı |
| tur2 | 2026-10-18 15:15 → **BİTTİ 15:37** (26/26 rc=0, 1344 s; a1/a2/a3 GEÇTİ; H04 0.8389±0.0090, H05 0.8109±0.0090; H04 vs H03 +2.34 pp p=0.006) | b3wgmsg5m | ba6yj15og | 26 (a1 4 · a2 12 · a3 10) | ~45–60 dk | H04 repl_k5_deger + H05 repl_k5_taze; `--gecmis` bayrağı eklendi, varsayılan regresyon 0 canlı çağrı + istek hash'leri bit-bit aynı (s0–s2 ilk 10); beklenti 15:00 < kuyruk 15:01 |
| tur2-t08 | 2026-10-18 14:57 → **BİTTİ ~15:15** | b5a6xgj9i | bp2ern65t | 13/13 rc=0; a1/a2/a3 kapıları GEÇTİ; T08@6 **0.7875±0.0098** (H03 +2.80 pp p=0.0011; H02 +0.93 p=0.004; H01 −0.54 p=0.052 — H01'in kıyası @2 ile yapılmalı, tahlilde) | — | K01 T=0.8 resample6 kontrol kolu; kart 14:46 < beklenti 14:55 < kuyruk 14:55 < başlatma (ön-kayıt OK); varsayılan T=0.2 davranışı bit-bit doğrulandı (10/10 önbellek, 70 metrik aynı) |
| tur1-k-tekrar | 2026-10-18 14:05 → **BİTTİ 14:14** | byv3cayzg | bszbgewni | 5/5 rc=0, 537 s; H03 0.8156±0.0134; birleşik aşama-3 kapısı GEÇTİ (şef eki, tavan +0.0529 ≤ 0.08) | — | Ollama modeli `ollama stop qwen3:8b` ile boşaltıldı (boş RAM 0.9 → 7.2 GB). Beklenti = tur1-k aşama-3 kuralları birebir kopya (`kuyruk/tur1-k-tekrar.beklenti.json`); kapı şef tarafından iki kuyruk birlikte sınanır |

Ön koşullar (şef denetimi): harness openai/human-eval@6d43fb98 pinlendi + doğrulandı; sandbox birim testi 55/55 (ilk koşuda 52/55: `_kosucu.py` Windows'ta var olmayan os.fork'u None olarak yaratıyordu → random import çöküyordu; düzeltildi, arıza tablosunda); beklenti rev2 koşum öncesi.

## Tamamlanan koşumlar
| kuyruk | bitiş | özet |
|---|---|---|
| tur1 (K1 bb643826l, K2 b9spe8hfs) | 2026-10-17 01:04 | 31/31 rc=0, 708 s; aşama 1-2-3 kapıları GEÇTİ; val_pass1 (5 seed): baseline_resample 0.7518 · H01 0.7821 · H02 0.7969; `test_` Grep = 0 |
| k3-baseline (K1 b4trwyiiy, K2 b6e880fhi) | 2026-10-16 21:37 | 9/9 BİTTİ rc=0, 543.8 s; a1 duman 1.0 (n=10), a2 ön-uçuş 0.80/0.783/0.75 (n=60), a3 tam val_pass1 **0.7292 ± 0.0065** (n=5 seed, 257 problem); aşama 1-2-3 kapıları GEÇTİ; replikasyon **SARI** (vekil 0.536–0.686) → şef kabul (yetki devri), sonuclar/replikasyon.md |

## Sıradaki adım
Kullanıcıdan GROQ_API_KEY → `env/.env`; anahtar doğrulama (tek istek). Paralel: K1.5 (literatur-arastirmacisi) ∥ K2 (veri-hazirlayici).

## Teslim kontrol listesi — A. Deney workspace'i (K0–K5), K6 öncesi (şef, 2026-10-18 ~22:20)
- [x] `konu.md` + `konu.json`: kapsam dışı, bütçe ve hesaplama hedefi yazılı.
- [x] `env/ortam-yerel.md`, `env/KURULUM.md`, `env/requirements.lock` (scipy eklendi).
- [x] `notlar/literatur-cipa.md` (vekil çıpa, human-eval@6d43fb98) + `references-cekirdek.bib`.
- [x] `data/data_manifest.md`: hash 5/5, split sayıları, sızıntı denetimi sayısal, lisans. Kirlilik beyanı Ministral'e düzeltildi.
- [x] `rakip/KURULUM.md` + `YAMALAR.md`: pinli commit, rakip kodu değişmedi.
- [x] `sonuclar/replikasyon.md`: val SARI (şef kabulü, protokol farkı belgeli), test YEŞİL. 5 seed, seed'ler farklı.
- [x] `sonuclar/hata-analizi.md` + `hata-kirilim.csv` + kazanan için `hata-kirilim-H04.csv` (§8 önce/sonra). Test kırılımı betikle üretilemedi; bilgi tablosu md'de.
- [x] Kartlar koşumdan ÖNCE yazıldı, tek değişken, Sonuç bölümleri dolu, SIRALAMA güncel. **İstisna:** kart mtime'ları 22:10'da Sonuç doldurulurken yenilendi. Ön-kayıt sırası günlük ve beklenti/kuyruk zaman damgalarıyla belgeli (arıza tablosu 2026-10-18 22:10).
- [x] Her kuyruk: jsonl + beklenti (koşumdan önce) + KUYRUK.done. tur1-k istisna: bellek nedeniyle öldü, yerine tur1-k-tekrar koşuldu (arıza tablosu). Teşhisler `tesis-k5-b-asama2.md`'de, ihlal ekleri `beklenti-*.md` içinde.
- [x] `kosum.py durum`: BITTI=213, yarım koşum yok. Tek yetim rc=96 damgalı.
- [x] `sonuclar/leaderboard.csv/md` (val; O01 "ORACLE — sıralama dışı" notu) + `leaderboard-test.md/csv`. Eşleştirilmiş p (scipy) var.
- [x] `sonuclar/ablasyon.csv`: val + test; 2×2, k/n eğrileri, kontroller.
- [x] Test kilidi BİR KEZ açıldı (k5-a/k5-b-v2). `k5-istatistik.json` bir kez koşuldu.
- [x] `sonuclar/karar.md`: üç çıkış kanıt tablosu, seçilen çıkış B (şef, yetki devri), tez, katkılar, sınırlılıklar.
- [x] `gunluk/deney-gunlugu.md`: tur 0–3 + K5 satırları, arıza tablosu, bütçe sayacı, başarısız denemeler.
- [x] Deney kanıt paketi 5/5: günlük, replikasyon, ablasyon, ≥3 seed istatistik, başarısız denemeler.
- [x] `orkestrasyon_durumu.md`: K0–K5 işaretli, açık koşum yok. K6 devir satırı aşağıda.
- [x] `dashboard/durum.js` güncel (30 not).

## K6 devir
- 2026-10-18 ~22:20 — makale workspace: `makale_workspace/repl-gorunur-test-sinyali/` (brief.md, taslak.md, notes/orkestrasyon_durumu.md). Kapsam: çıkış B. Şablon Springer Nature, dil Türkçe. → `/makale-uret` Faz 1.

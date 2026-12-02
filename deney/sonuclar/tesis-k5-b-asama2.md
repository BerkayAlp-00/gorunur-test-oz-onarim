# Teşhis — kuyruk `k5-b` aşama 2 (ön-uçuş, HumanEval 40 problem) İHLAL

*Şef, 2026-10-18 ~18:55. **Test skoru görülmeden** yapıldı: gizli test çalıştırılmadı, `test_kilitli.json` açılmadı, `problemler.jsonl`'dan yalnız görünür alanlar (`denemeler[*].gorunur_gecti`) okundu ve gizli anahtarlar yazdırılmadı.*

## Belirti
`beklenti-k5-b-asama2.md`: 12 ön-uçuş koşumunun 10'unda `mek_ek_cagri_sayisi = 0 ∉ [1, 1e6]`.
- H03 / H04 / resample6: 3/3 seed.
- T08: s2.

Bu kollarda çağrı/problem tam 1.0, yani döngü ya da yeniden örnekleme hiç tetiklenmedi.

## Hata hipotezleri ve ölçülebilir testler
| # | hipotez | test | sonuç |
|---|---|---|---|
| 1 | Test yolunda `gorunur_testler` boş yükleniyor → her problem "görünür testsiz" sayılıp ilk pasta duruluyor | `G.yukle("test", kilidi_ac, limit=40)`; görünür testi olan problem sayısı | **38/40** yüklü, 74 assert (ör. HumanEval/0 `assert has_close_elements([1.0, 2.0, 3.0], 0.5) == False`) → **çürütüldü** |
| 2 | Görünür değerlendirme HumanEval'de her şeyi "pass" veriyor | bilerek yanlış kod (`return '__YANLIS__'`) → `G.gorunur_degerlendir` | **0/38** geçti → **çürütüldü** |
| 3 | Mekanizma (ek çağrı yolu) testte bozuk | T08 ön-uçuşu | s0 ve s1'de 1'er ilk-deneme görünür-kalan, maks deneme 2, `mek_ek_cagri_sayisi ≥ 1` → **çürütüldü** (yol çalışıyor) |
| 4 | Beklenti yanlış kaynaklı: val'deki MBPP ön-uçuş oranı (60 problemde ~%17 görünür-kalan) HumanEval'in ilk 40 problemine taşınamaz | yalnız görünür alanlar: T=0.2 kollarında ilk deneme görünür-kalan sayısı | **0/40, 3 seed, tüm T=0.2 kolları** (aynı istekler önbellekten; T=0.2'de seed'ler çoğunlukla aynı kodu üretir) → **doğrulandı** |

## Kök neden
Bu bir kod arızası değil, beklenti varsayımının yanlış olmasından kaynaklanıyor. HumanEval'in ilk 40 problemi ve docstring örneklerinden çıkan görünür testler, bu model için T=0.2'de ilk denemede hep geçiliyor. Döngü tasarım gereği ilk pasta duruyor.

## Düzeltme
- Kod **değişmedi**.
- `k5-b-v2.beklenti.json` REV2: `mek_ek_cagri_sayisi ≥ 1` aşama 2'den kaldırıldı, aşama 3'te (164 problem, koşum başına) **aynen duruyor**. Mekanizmanın tetiklendiği tam koşumda yine denetleniyor.
- Bu bir skor eşiği değil, mekanik bir tetiklenme kuralı. Gevşetme, ölçülmüş kanıta (hipotez 1–3) dayanıyor.
- Kuyruk `k5-b-v2` (satırlar k5-b ile birebir) **dumandan baştan** koşuluyor. Aşama 1–2 önbellekten gelir.
- k5-b'nin 16 koşumu geçersiz değil ama analize girmiyor: `k5_istatistik.py` yalnız tam (aşama 3) koşumları okur.

## Günlük arıza satırı
`gunluk/deney-gunlugu.md` arıza tablosu, 2026-10-18 k5-b satırı.

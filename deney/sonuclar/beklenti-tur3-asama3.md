# Beklenti Kapısı — kuyruk `tur3` aşama 3 → **İHLAL — BÜYÜK KOŞUMA GEÇİLMEZ**
*2026-10-18 17:32* · metrik `val_pass1` (max) · beklenti: `tur3.beklenti.json` · 5 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H06_repl_k5_deger_elestiri | 5 | 0.835 | 0.8444, 0.8405, 0.8327, 0.8366, 0.821 | 163.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | H06_repl_k5_deger_elestiri: seed'ler farklı |
| 🟢 OK | min_kosum | 5 başarılı koşum (en az 5) |
| 🟢 OK | aralik | H06_repl_k5_deger_elestiri: ort 0.835 ∈ [0.799, 0.878] (H06 kartı: alt = H04 0.8389 - 0.04 (Δ < -4 pp → geri dönüş/seçim denetimi); üst = r_tavan 0.55 x 0.2708 + 0.72916 (M3b 0.8426 bu kolda dikkat, kural değil)) |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 cagri_per_problem=2.875 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 cagri_per_problem=2.864 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 cagri_per_problem=2.918 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 cagri_per_problem=2.914 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 cagri_per_problem=2.848 ∈ [1.0,4.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 token_per_problem=1474 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 token_per_problem=1497 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 token_per_problem=1589 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 token_per_problem=1552 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 token_per_problem=1482 ∈ [100,3000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_ek_cagri_sayisi=482 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_ek_cagri_sayisi=479 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_ek_cagri_sayisi=493 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_ek_cagri_sayisi=492 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_ek_cagri_sayisi=475 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_geri_besleme_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_ilk_pas_eslesme_orani=1 ∈ [0.99,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_h02_deger_kapsami=1 ∈ [0.8,1.0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_elestiri_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_elestiri_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_elestiri_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_elestiri_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_elestiri_gizli_sizinti_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_elestiri_geri_donus_ihlali=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_elestiri_geri_donus_ihlali=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_elestiri_geri_donus_ihlali=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_elestiri_geri_donus_ihlali=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_elestiri_geri_donus_ihlali=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_elestiri_toplam_cagri_maks=6 ∈ [1,6] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_elestiri_toplam_cagri_maks=6 ∈ [1,6] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_elestiri_toplam_cagri_maks=6 ∈ [1,6] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_elestiri_toplam_cagri_maks=6 ∈ [1,6] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_elestiri_toplam_cagri_maks=6 ∈ [1,6] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_elestiri_tetiklenen=232 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_elestiri_tetiklenen=233 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_elestiri_tetiklenen=231 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_elestiri_tetiklenen=230 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_elestiri_tetiklenen=236 ∈ [1,100000] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_elestiri_ayristirilamadi_orani=0 ∈ [0.0,0.2] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_elestiri_ayristirilamadi_orani=0 ∈ [0.0,0.2] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_elestiri_ayristirilamadi_orani=0 ∈ [0.0,0.2] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_elestiri_ayristirilamadi_orani=0 ∈ [0.0,0.2] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_elestiri_ayristirilamadi_orani=0 ∈ [0.0,0.2] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s0 val_dongu_onbellek_disi_sayisi=0 ∈ [0,0] |
| 🔴 İHLAL | ikincil_aralik | H06_repl_k5_deger_elestiri/s1 val_dongu_onbellek_disi_sayisi=1 ∉ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s2 val_dongu_onbellek_disi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s3 val_dongu_onbellek_disi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H06_repl_k5_deger_elestiri/s4 val_dongu_onbellek_disi_sayisi=0 ∈ [0,0] |

## Yapılacak
1. Koşum kuyruğu durdu; sıradaki aşama başlatılmadı.
2. Her İHLAL için hata hipotezi kur (beklenti-ihlali.md): kurulum/veri yolu/seed/metrik hesabı.
3. Düzeltme sonra duman aşamasından yeniden; aynı kuyruk adı tekrar koşulmaz (`<ad>-v2`).
4. Beklenti yanlışsa: kaynağıyla düzelt (eşiği sonucu geçirmek için gevşetme yasak).

## Şef eki (2026-10-18) — İHLAL teşhisi: H06 s1 `val_dongu_onbellek_disi_sayisi=1`
- **Belirti:** H06 s1'de döngünün 1 denemesi önbellek dışı (MBPP/445, deneme 1).
- **Teşhis (ölçülen):** deneme 0 iki kolda birebir aynı (istek ve kod hash'i); deneme 1'in istek hash'i farklı, çünkü önceki geri besleme mesajı farklı (H04 `b0fb35b94b71dfd4` / H06 `4f3da185e2e73f80`). Fark yalnız değer satırındaki `repr` bellek adresi: `<generator object ... at 0x000001D80B867510>` ve `at 0x0000013E4CF27510`. Değer probu `repr`'i olduğu gibi aktarıyor; CPython nesne adresi süreçten sürece değişiyor.
- **Kapsam:** adres içeren mesaj sayısı H02 1/276, H04 1/814, H06 1/1259; hepsi aynı problem (MBPP/445). Bu problemde H04 ve H06 aynı kodu üretti (`e2318bb9…`) ve nihai gizli sonuç ikisinde de True.
- **Sınıf:** altyapı determinizm kusuru (beklenti-ihlali "mekanik"). Sızıntı, seçim ya da metrik hatası DEĞİL; H06 mekanizmasıyla ilgisi yok. H06'nın H04'e karşı Δ'sı (−0.39 pp, p=0.52) bu problemden etkilenmiyor (iki kolda aynı sonuç).
- **Karar (şef):** İHLAL bilinen kök nedenle kabul edildi; tur 3 aşama-3 kapısı **GEÇTİ (koşullu)**. Kod değiştirilmedi: H02/H04 ölçümlerini ve K5 öncesi önbellek eşleşmesini korumak için. Makalede tekrarlanabilirlik sınırlılığı olarak yazılır (adres normalizasyonu `0x[0-9a-f]+ → 0x…` önerisi, gelecek çalışma).

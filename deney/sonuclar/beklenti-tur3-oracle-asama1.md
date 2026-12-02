# Beklenti Kapısı — kuyruk `tur3-oracle` aşama 1 → **GEÇTİ**
*2026-10-18 17:32* · metrik `val_pass1` (max) · beklenti: `tur3-oracle.beklenti.json` · 3 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline-t3o-duman | 1 | 1 | 1 | 0.9 |
| H04-t3o-duman | 1 | 1 | 1 | 0.9 |
| O01_ORACLE_k5_deger-duman | 1 | 1 | 1 | 0.9 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | baseline-t3o-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | H04-t3o-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | O01_ORACLE_k5_deger-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | min_kosum | 3 başarılı koşum (en az 3) |
| 🟢 OK | aralik | H04-t3o-duman: ort 1 ∈ [0.9995, 1.0] (tur2 H04_repl_k5_deger-duman = 1.0 (sonuclar/beklenti-tur2-asama1.md satır 8); önbellek determinizmi; --test-kaynagi eklemesinin geriye uyumluluğu) |
| 🟢 OK | ikincil_aralik | baseline-t3o-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-duman/s0 val_gizli_gecti_gorunur_kaldi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H04-t3o-duman/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-duman/s0 val_butce_asimi_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-duman/s0 val_oracle_kaybedilen_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | O01_ORACLE_k5_deger-duman/s0 oracle_kolu=1 ∈ [1,1] |

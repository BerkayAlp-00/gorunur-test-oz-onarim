# Beklenti Kapısı — kuyruk `k5-port` aşama 1 → **GEÇTİ**
*2026-10-18 18:42* · metrik `val_pass1` (max) · beklenti: `k5-port.beklenti.json` · 2 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| H04-t5-duman | 1 | 1 | 1 | 1.0 |
| H03-t5-duman | 1 | 1 | 1 | 0.9 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | H04-t5-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | aralik | H03-t5-duman: ort 1 ∈ [0.0, 1.0] (metrik tanımı) |
| 🟢 OK | min_kosum | 2 başarılı koşum (en az 2) |
| 🟢 OK | aralik | H04-t5-duman: ort 1 ∈ [0.9995, 1.0] (tur2 H04_repl_k5_deger-duman = 1.0 (runs/20261018-151500…; k5-plani.md §2 regresyon tablosu); önbellek determinizmi) |
| 🟢 OK | aralik | H03-t5-duman: ort 1 ∈ [0.9995, 1.0] (tur1-k H03_repl_k5-duman = 1.0 (runs/20261017-010425…; k5-plani.md §2 regresyon tablosu); önbellek determinizmi) |
| 🟢 OK | ikincil_aralik | H04-t5-duman/s0 api_cagri_sayisi=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | H03-t5-duman/s0 api_cagri_sayisi=0 ∈ [0,0] |

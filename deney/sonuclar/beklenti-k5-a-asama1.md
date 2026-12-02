# Beklenti Kapısı — kuyruk `k5-a` aşama 1 → **GEÇTİ**
*2026-10-18 18:43* · metrik `cagri_per_problem` (max) · beklenti: `k5-a.beklenti.json` · 1 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| K5-baseline-duman | 1 | 1 | 1 | 5.4 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 1 başarılı koşum (en az 1) |
| 🟢 OK | aralik | K5-baseline-duman: ort 1 ∈ [1.0, 1.0] (tanım: rakip_kos.py --n-ornek 1 → problem başına tam 1 çağrı (val K3 baseline 1.0)) |
| 🟢 OK | ikincil_aralik | K5-baseline-duman/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline-duman/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline-duman/s0 test_kilitli_dosyada=1 ∈ [1,1] |

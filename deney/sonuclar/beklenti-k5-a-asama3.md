# Beklenti Kapısı — kuyruk `k5-a` aşama 3 → **GEÇTİ**
*2026-10-18 18:50* · metrik `cagri_per_problem` (max) · beklenti: `k5-a.beklenti.json` · 5 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| K5-baseline | 5 | 1 | 1, 1, 1, 1, 1 | 72.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | min_kosum | 5 başarılı koşum (en az 5) |
| 🟢 OK | aralik | K5-baseline: ort 1 ∈ [1.0, 1.0] (tanım: rakip_kos.py --n-ornek 1 → problem başına tam 1 çağrı) |
| 🟢 OK | ikincil_aralik | K5-baseline/s0 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline/s1 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline/s2 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline/s3 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline/s4 model_uyusmazlik=0 ∈ [0,0] |
| 🟢 OK | ikincil_aralik | K5-baseline/s0 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline/s1 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline/s2 kesik_yanit_orani=0 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline/s3 kesik_yanit_orani=0.01219 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline/s4 kesik_yanit_orani=0.01219 ∈ [0.0,0.05] |
| 🟢 OK | ikincil_aralik | K5-baseline/s0 api_cagri_sayisi=154 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline/s1 api_cagri_sayisi=164 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline/s2 api_cagri_sayisi=164 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline/s3 api_cagri_sayisi=164 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline/s4 api_cagri_sayisi=164 ∈ [1,1000000] |
| 🟢 OK | ikincil_aralik | K5-baseline/s0 test_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline/s1 test_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline/s2 test_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline/s3 test_kilitli_dosyada=1 ∈ [1,1] |
| 🟢 OK | ikincil_aralik | K5-baseline/s4 test_kilitli_dosyada=1 ∈ [1,1] |

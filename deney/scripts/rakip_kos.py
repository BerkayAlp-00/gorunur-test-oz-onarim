#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""K3 rakip: TEK-PAS ZERO-SHOT kod uretimi (ayni taban model, tek deneme) + gizli testlerle degerlendirme.

Kullanim (kosum.py/kuyruk.py altinda; {RUN_DIR} kosum.py tarafindan doldurulur):
  python -I -X utf8 scripts/rakip_kos.py --kume val --seed 0 --n-ornek 1 [--limit N] --cikti {RUN_DIR}

Her problem icin n_ornek uretim (random_seed = ornek_seed(seed, j)), yanittan kod cikarma (ortak.gorevler),
gizli testlerle SKOR (ortak.sandbox, ayri surec) ve gorunur testlerle ikincil olcum. Rakip ile varyantlar ayni
ortak paketi kullanir (sablon / cikarici / sandbox / istemci ayni).

{RUN_DIR} ciktilari:
  metrics.json      DUZ sozluk (deney-sozlesmesi "Standart kosum sozlesmesi"); test_* ASLA yazilmaz
  problemler.jsonl  problem x ornek: task_id, kod, sinif, hata_turu, hata_mesaji (kisa), gorunur sonuc, gizli/gorunur ayrinti
  preds.jsonl       ham model yaniti + cikarilan kod (K3.5 hata analizi)
  cagrilar.jsonl    her LLM cagrisi (id, model, usage, gecikme, parametreler; anahtar yok)
  progress.json     {"adim","toplam","val_pass1_anlik",...} — kosum.py --kural canli izler
  hata_ozeti.json   sinif / istisna turu / cikarim modu sayimlari
  rakip_config.json tum ayarlar, surumler, sablon hash'i, veri sha256, kod dosyasi hash'leri
  model_bilgisi.json GET /v1/models kaydi (takma ad kaymasina karsi)
  test_kilitli.json yalniz --kume test --test-kilidi-ac (K5); metrics.json'a test metrigi alinmaz
Cikis: 0 tamam · 2 anahtar/model/ayar hatasi · 3 API kalici hatasi (metrics.json YAZILMAZ; tekrar kosum onbellekten
surer) · 4 test kilidi · 5 beklenmeyen harness hatasi.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import sys
import time
import traceback
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

BURASI = Path(__file__).resolve().parent
if str(BURASI) not in sys.path:  # -I (izole) kipte betik dizini sys.path'e eklenmez
    sys.path.insert(0, str(BURASI))

from ortak import ORTAK_SURUM  # noqa: E402
from ortak import gorevler as G  # noqa: E402
from ortak import llm_istemci as L  # noqa: E402
from ortak import metrik as M  # noqa: E402
from ortak import sandbox as SB  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
except Exception:
    pass

WS = BURASI.parent
HUMANEVAL_COMMIT = "6d43fb980f9fee3c892a914eda09951f772ad10d"
CIHAZ = "api:mistral/ministral-8b-2512 + cpu sandbox"


def simdi():
    return datetime.now().isoformat(timespec="seconds")


def atomik_yaz(yol: Path, veri, deneme=20):
    tmp = yol.with_name(yol.name + ".tmp")
    tmp.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")
    for i in range(deneme):  # Windows: hedefi baska surec (kosum.py kalp atisi) okurken os.replace PermissionError verebilir
        try:
            os.replace(tmp, yol)
            return True
        except PermissionError:
            time.sleep(0.05 * (i + 1))
    return False


def sha256_dosya(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def arguman():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--kume", default="val", choices=["val", "gelistirme", "test"])
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--n-ornek", type=int, default=1)
    p.add_argument("--limit", type=int, default=None, help="ilk N gorev (kumeler.json sirasi; duman/on-ucus)")
    p.add_argument("--cikti", default=None, help="RUN_DIR (varsayilan: ortam degiskeni RUN_DIR)")
    p.add_argument("--out", default=None, help="alternatif: {RUN_DIR}/metrics.json yolu")
    p.add_argument("--sicaklik", type=float, default=L.VARSAYILAN_SICAKLIK)
    p.add_argument("--max-token", type=int, default=L.VARSAYILAN_MAX_TOKEN)
    p.add_argument("--isci", type=int, default=8, help="es zamanli LLM+sandbox is parcacigi")
    p.add_argument("--zaman-asimi", type=float, default=SB.VARSAYILAN_ZAMAN_ASIMI, help="sandbox, program basina sn")
    p.add_argument("--test-kilidi-ac", action="store_true", help="YALNIZ K5: HumanEval test kumesini ac")
    p.add_argument("--onbellek-okuma-yok", action="store_true", help="onbellekten okuma (yine yazar)")
    p.add_argument("--model-dogrulama-atla", action="store_true")
    a = p.parse_args()
    if a.n_ornek < 1:
        p.error("--n-ornek >= 1")
    return a


def main():
    a = arguman()
    t0 = time.time()
    rd = a.cikti or (str(Path(a.out).parent) if a.out else os.environ.get("RUN_DIR"))
    if not rd:
        print("HATA: --cikti / --out / RUN_DIR yok", flush=True)
        return 2
    run_dir = Path(rd)
    run_dir.mkdir(parents=True, exist_ok=True)
    on = {"val": "val", "gelistirme": "gel", "test": "test"}[a.kume]
    gizli_kume = a.kume == "test"
    atomik_yaz(run_dir / "progress.json", {"adim": 0, "toplam": None, "zaman": simdi(), "durum": "baslatiliyor"})

    try:
        gorevler = G.yukle(a.kume, test_kilidi_ac=a.test_kilidi_ac, limit=a.limit)
    except G.TestKilidi as e:
        print(f"DURDU: {e}", flush=True)
        return 4
    isler = [(g, j) for g in gorevler for j in range(a.n_ornek)]

    ortak_dir = BURASI / "ortak"
    cfg = {"baslangic": simdi(), "argumanlar": vars(a), "model": L.MODEL, "uc_nokta": L.SOHBET_UC,
           "sicaklik": a.sicaklik, "top_p": L.VARSAYILAN_TOP_P, "max_token": a.max_token,
           "hiz_siniri": {"rpm": L.RPM_SINIRI, "tpm": L.TPM_SINIRI}, "isci": a.isci,
           "sablon_hash": G.SABLON_HASH, "sablon_surum": G.SABLON_SURUM, "cikarici_surum": G.CIKARICI_SURUM,
           "sistem_mesaji": G.SISTEM, "he_sablon": G.HE_SABLON, "mbpp_sablon": G.MBPP_SABLON,
           "ornek_seed_kurali": "random_seed = seed + 100000*j", "ortak_surum": ORTAK_SURUM,
           "sandbox": {"zaman_asimi_sn": a.zaman_asimi, "koruma": "reliability_guard esdegeri",
                       "python": sys.executable, "bayraklar": "-I -B -X utf8", "gecici_dizin": "%TEMP%\\ksb_*"},
           "degerlendirme_referansi": {"repo": "openai/human-eval", "commit": HUMANEVAL_COMMIT,
                                       "pin_dosyasi_var": (WS / "rakip" / "human-eval.pin.json").exists()},
           "kume": a.kume, "n_gorev": len(gorevler), "n_ornek": a.n_ornek, "veri_sha256": G.veri_sha256(a.kume),
           "kod_sha256": {p.name: sha256_dosya(p) for p in sorted(ortak_dir.glob("*.py"))} |
                         {"rakip_kos.py": sha256_dosya(Path(__file__).resolve())},
           "python": sys.version.split()[0], "platform": platform.platform(), "makine": platform.node(),
           "cpu_sayisi": os.cpu_count(), "cihaz": CIHAZ}
    atomik_yaz(run_dir / "rakip_config.json", cfg)
    print(f"[rakip] {a.kume}: {len(gorevler)} gorev x {a.n_ornek} ornek, seed={a.seed}, T={a.sicaklik}, "
          f"model={L.MODEL}, sablon={G.SABLON_HASH}, isci={a.isci}", flush=True)

    try:
        ist = L.Istemci(run_dir=run_dir, sicaklik=a.sicaklik, max_token=a.max_token,
                        onbellek_oku=not a.onbellek_okuma_yok, sablon_hash=G.SABLON_HASH)
    except L.AnahtarYok as e:
        print(f"HATA: {e}", flush=True)
        return 2
    if not a.model_dogrulama_atla:
        try:
            mb = ist.model_dogrula(run_dir / "model_bilgisi.json")
            print(f"[rakip] model dogrulandi: {mb['kayit'].get('id')} (takma adlar: {mb['kayit'].get('aliases')})",
                  flush=True)
        except L.ApiHatasi as e:
            print(f"HATA: model dogrulanamadi: {e}", flush=True)
            ist.kapat()
            return 2

    def isle(gorev, j):
        rs = G.ornek_seed(a.seed, j)
        y = ist.sohbet(G.mesajlar(gorev), seed=rs, etiket=f"{gorev['task_id']}#{j}")
        kb = G.kod_cikar(y["metin"], gorev)
        onek = G.program_onek(gorev, kb)
        gz = G.gizli_degerlendir(gorev, onek, a.zaman_asimi)
        gr = G.gorunur_degerlendir(gorev, onek, a.zaman_asimi)
        n_gor = len(gorev["gorunur_testler"])
        kayit = {"task_id": gorev["task_id"], "ornek": j, "seed": a.seed, "random_seed": rs,
                 "sinif": gz["sinif"], "hata_turu": gz.get("hata_turu"),
                 "hata_mesaji": (gz.get("hata_mesaji") or "")[:300],
                 "gizli_gecti": gz["sinif"] == "pass",
                 "gorunur_gecti": (gr["sinif"] == "pass") if n_gor else None,
                 "gorunur_testi_var": n_gor > 0, "kod": kb["kod"],
                 "cikarim": {k: kb[k] for k in ("mod", "n_blok", "n_python_blok", "atilan_ust_duzey", "ayristirildi",
                                                "tanimli")},
                 "finish_reason": y["finish_reason"], "usage": y["usage"], "onbellek": y["onbellek"],
                 "gizli": SB.ozet(gz, iz_n=800),
                 "gorunur": {**SB.ozet(gr), "test_sayisi": n_gor, "stdout_kuyruk": (gr.get("stdout_kuyruk") or "")[:500]}}
        pred = {"task_id": gorev["task_id"], "ornek": j, "random_seed": rs, "istek_hash": y["istek_hash"],
                "id": y["id"], "yanit": y["metin"], "kod": kb["kod"], "program_onek": onek}
        return kayit, pred

    sonuc, api_hata, fatal = {}, [], None
    gecen = 0
    pf = open(run_dir / "preds.jsonl", "w", encoding="utf-8")
    with ThreadPoolExecutor(max_workers=max(1, a.isci)) as ex:
        fut = {ex.submit(isle, g, j): (g["task_id"], j) for g, j in isler}
        for f in as_completed(fut):
            tid, j = fut[f]
            if f.cancelled():  # API/harness hatasi sonrasi iptal edilenler (CancelledError Exception alt sinifi)
                continue
            try:
                kayit, pred = f.result()
            except L.ApiHatasi as e:
                api_hata.append({"task_id": tid, "ornek": j, "hata": str(e)[:300]})
                print(f"[rakip] API HATASI {tid}#{j}: {str(e)[:200]}", flush=True)
                if len(api_hata) >= 3:
                    for x in fut:
                        x.cancel()
                continue
            except Exception:
                fatal = traceback.format_exc()[-2000:]
                print(f"[rakip] BEKLENMEYEN HATA {tid}#{j}:\n{fatal}", flush=True)
                for x in fut:
                    x.cancel()
                continue
            sonuc[(tid, j)] = kayit
            pf.write(json.dumps(pred, ensure_ascii=False) + "\n")
            pf.flush()
            gecen += 1 if kayit["gizli_gecti"] else 0
            n = len(sonuc)
            pr = {"adim": n, "toplam": len(isler), "api_cagri": ist.sayac["api_cagri"],
                  "onbellek_isabet": ist.sayac["onbellek_isabet"], "yeniden_deneme": ist.sayac["yeniden_deneme"],
                  "zaman": simdi()}
            if not gizli_kume:
                pr[f"{on}_pass1_anlik"] = round(gecen / n, 4)
            atomik_yaz(run_dir / "progress.json", pr)
            if n % 10 == 0 or n == len(isler):
                print(f"[rakip] {n}/{len(isler)}" + ("" if gizli_kume else f" pass1_anlik={gecen / n:.3f}") +
                      f" api={ist.sayac['api_cagri']} onbellek={ist.sayac['onbellek_isabet']} "
                      f"token={ist.sayac['token_girdi']}+{ist.sayac['token_cikti']} {time.time() - t0:.0f}s", flush=True)
    pf.close()
    sayac = dict(ist.sayac)
    ist.kapat()
    sure = time.time() - t0

    if api_hata or fatal or len(sonuc) != len(isler):
        atomik_yaz(run_dir / "metrics_eksik.json", {"tamamlanan": len(sonuc), "toplam": len(isler),
                                                     "api_hatalari": api_hata, "beklenmeyen_hata": fatal,
                                                     "sayac": sayac, "sure_sn": round(sure, 1)})
        print(f"[rakip] TAMAMLANMADI: {len(sonuc)}/{len(isler)}; metrics.json YAZILMADI (metrics_eksik.json). "
              f"Ayni komut onbellekten kaldigi yerden surer.", flush=True)
        return 5 if fatal else 3

    sirali = [sonuc[(g["task_id"], j)] for g in gorevler for j in range(a.n_ornek)]
    with open(run_dir / "problemler.jsonl", "w", encoding="utf-8") as f:
        for r in sirali:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # --- metrikler
    sayim = {}
    for r in sirali:
        n_c = sayim.setdefault(r["task_id"], [0, 0])
        n_c[0] += 1
        n_c[1] += 1 if r["gizli_gecti"] else 0
    pass1 = M.ortalama_pass_at_k([tuple(v) for v in sayim.values()], 1)
    oran = M.sinif_oranlari([r["sinif"] for r in sirali])
    gor = [r for r in sirali if r["gorunur_gecti"] is not None]
    gp = [r for r in gor if r["gorunur_gecti"]]
    var_ids = {g["task_id"] for g in gorevler if g["gorunur_testler"]}
    yok_ids = {g["task_id"] for g in gorevler if not g["gorunur_testler"]}

    def alt(ids):
        s = [tuple(sayim[t]) for t in ids]
        return M.ortalama_pass_at_k(s, 1) if s else None

    m = {f"{on}_pass1": round(pass1, 6),
         f"{on}_syntax_orani": round(oran["syntax_error"], 6),
         f"{on}_runtime_orani": round(oran["runtime_error"], 6),
         f"{on}_assertion_orani": round(oran["assertion_fail"], 6),
         f"{on}_timeout_orani": round(oran["timeout"], 6)}
    if gor:
        m[f"{on}_gorunur_pass"] = round(sum(1 for r in gp) / len(gor), 6)
        m[f"{on}_gizli_gecti_gorunur_kaldi_sayisi"] = sum(1 for r in gor if r["gizli_gecti"] and not r["gorunur_gecti"])
    if gp:
        m[f"{on}_gorunur_gecti_gizli_kaldi_orani"] = round(sum(1 for r in gp if not r["gizli_gecti"]) / len(gp), 6)
    if a.n_ornek > 1:
        for k in sorted({1, a.n_ornek}):
            m[f"{on}_pass_at_{k}"] = round(M.ortalama_pass_at_k([tuple(v) for v in sayim.values()], k), 6)
    n_p = len(gorevler)
    islem = {"cagri_sayisi": sayac["cagri"], "api_cagri_sayisi": sayac["api_cagri"],
             "onbellek_isabet": sayac["onbellek_isabet"], "toplam_token_girdi": sayac["token_girdi"],
             "toplam_token_cikti": sayac["token_cikti"], "api_token_girdi": sayac["api_token_girdi"],
             "api_token_cikti": sayac["api_token_cikti"], "yeniden_deneme": sayac["yeniden_deneme"],
             "kesik_yanit_sayisi": sayac["kesik_yanit"], "kesik_yanit_orani": round(sayac["kesik_yanit"] / len(sirali), 6),
             "model_uyusmazlik": sayac["model_uyusmazlik"],
             "cagri_per_problem": round(sayac["cagri"] / n_p, 6),
             "token_per_problem": round((sayac["token_girdi"] + sayac["token_cikti"]) / n_p, 2),
             "sn_per_problem": round(sure / n_p, 4),
             "ort_api_gecikme_sn": round(sayac["gecikme_toplam_sn"] / sayac["api_cagri"], 3) if sayac["api_cagri"] else 0.0,
             "n_problem": n_p, "n_ornek": a.n_ornek, "egitim_sure_sn": round(sure, 1), "cihaz": CIHAZ,
             "model": L.MODEL, "prompt_sablon_hash": G.SABLON_HASH, "kume": a.kume}
    alt_grup = {"gorunur_testi_var": alt(var_ids), "gorunur_testi_yok": alt(yok_ids),
                "gorunur_testi_var_n": len(var_ids), "gorunur_testi_yok_n": len(yok_ids)}

    hata = {"gizli": Counter(f"{r['sinif']}:{r['hata_turu']}" if r["sinif"] != "pass" else "pass" for r in sirali),
            "gorunur": Counter(f"{r['gorunur']['sinif']}:{r['gorunur']['hata_turu']}" if r["gorunur"]["sinif"] != "pass"
                               else "pass" for r in sirali),
            "gizli_asama": Counter(str(r["gizli"]["asama"]) for r in sirali),
            "cikarim_modu": Counter(r["cikarim"]["mod"] for r in sirali),
            "ust_duzey_atilan_ornek": sum(1 for r in sirali if r["cikarim"]["atilan_ust_duzey"] > 0),
            "tanimsiz_entry_point": sum(1 for r in sirali if not r["cikarim"]["tanimli"]),
            "finish_reason": Counter(str(r["finish_reason"]) for r in sirali)}
    atomik_yaz(run_dir / "hata_ozeti.json", {k: (dict(v) if isinstance(v, Counter) else v) for k, v in hata.items()})

    if gizli_kume:
        # K5: test metrigi ayri dosyada; metrics.json yalniz islem sayaclari tasir (M4)
        atomik_yaz(run_dir / "test_kilitli.json", {**m, "alt_grup": alt_grup, "yazilma": simdi()})
        metrics = {**islem, "test_kilitli_dosyada": 1}
    else:
        metrics = {**m, **islem, "alt_grup": alt_grup}
    hedef = Path(a.out) if a.out else run_dir / "metrics.json"
    atomik_yaz(hedef, metrics)
    atomik_yaz(run_dir / "progress.json", {**json.loads((run_dir / "progress.json").read_text(encoding="utf-8")),
                                           "durum": "bitti", "zaman": simdi()})
    ozet = ", ".join(f"{k}={v}" for k, v in list(metrics.items())[:8])
    print(f"[rakip] BITTI {sure:.0f}s: {ozet}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

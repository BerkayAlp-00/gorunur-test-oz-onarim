#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""K4 tur 1 kuyruk dosyalarini SK/kuyruk.py `ekle` ile yazar (BASLATMAZ). tur1 = baseline-t1 + baseline_resample + H01 +
H02; tur1-k = baseline-t1k + baseline_resample6 + H03; tur2-t08 (arguman ile) = baseline-t2k + baseline_resample6_T08
(K01); tur2 (arguman ile) = baseline-t2 + H03-t2 (regresyon) + H04 + H05; tur3 = baseline-t3 + H04-t3 (regresyon) + H06;
tur3-oracle = baseline-t3o + H04-t3o (asama 1-3) + O01 (ORACLE). Asama 1 duman (10, s0), 2 on-ucus (60, s0..2), 3 tam (257, s0..4;
referans kol yok). Var olan kuyruk dosyasina eklemez (cift satir olmasin)."""
import json
import subprocess
import sys
from pathlib import Path

V = Path(__file__).resolve().parent
WS = V.parent
SK = WS.parents[1] / ".claude" / "skills" / "konudan-makale" / "scripts"
PY = str(WS / "env" / ".venv" / "Scripts" / "python.exe")
KURAL1 = str(WS / "kuyruk" / "kurallar" / "k3-a1.json")
KURAL23 = str(WS / "kuyruk" / "kurallar" / "k3-a23.json")
RAKIP = str(WS / "scripts" / "rakip_kos.py")
REPL = str(V / "H01_repl_k1" / "dongu_kos.py")
RES = str(V / "baseline_resample" / "resample_kos.py")

# K3 baseline koşumları (ebeveyn alanı için run_id)
BL = {1: {0: "20261016-212749_baseline-duman_s0"},
      2: {0: "20261016-212756_baseline-onucus_s0", 1: "20261016-212818_baseline-onucus_s1",
          2: "20261016-212844_baseline-onucus_s2"},
      3: {0: "20261016-212910_baseline_s0", 1: "20261016-213034_baseline_s1", 2: "20261016-213159_baseline_s2",
          3: "20261016-213322_baseline_s3", 4: "20261016-213507_baseline_s4"}}
EK = {1: "-duman", 2: "-onucus", 3: ""}
LIMIT = {1: 10, 2: 60, 3: None}
SEEDLER = {1: [0], 2: [0, 1, 2], 3: [0, 1, 2, 3, 4]}
KURAL = {1: KURAL1, 2: KURAL23, 3: KURAL23}


# Tur-1 H03_repl_k5 kosumlari (tur2 ebeveyni; asama 3 = tur1-k-tekrar tam kosumlari)
H03 = {1: {0: "20261017-010425_H03_repl_k5-duman_s0"},
       2: {0: "20261017-010542_H03_repl_k5-onucus_s0", 1: "20261017-010547_H03_repl_k5-onucus_s1",
           2: "20261017-010641_H03_repl_k5-onucus_s2"},
       3: {0: "20261018-140549_H03_repl_k5_s0", 1: "20261018-140758_H03_repl_k5_s1", 2: "20261018-140852_H03_repl_k5_s2",
           3: "20261018-141115_H03_repl_k5_s3", 4: "20261018-141343_H03_repl_k5_s4"}}


# Tur-2 H04_repl_k5_deger kosumlari (tur3 / tur3-oracle ebeveyni)
H04 = {1: {0: "20261018-151500_H04_repl_k5_deger-duman_s0"},
       2: {0: "20261018-151521_H04_repl_k5_deger-onucus_s0", 1: "20261018-151554_H04_repl_k5_deger-onucus_s1",
           2: "20261018-151609_H04_repl_k5_deger-onucus_s2"},
       3: {0: "20261018-151746_H04_repl_k5_deger_s0", 1: "20261018-151956_H04_repl_k5_deger_s1",
           2: "20261018-152058_H04_repl_k5_deger_s2", 3: "20261018-152314_H04_repl_k5_deger_s3",
           4: "20261018-152537_H04_repl_k5_deger_s4"}}
ORC = str(V / "O01_oracle" / "oracle_kos.py")
H04_KOMUT = [REPL, "--k-max", "5", "--geri-besleme", "deger"]


def kollar(kuyruk):
    """(ad, hipotez, ebeveyn(asama, seed) -> str, betik+arguman, etiket, yalniz_asama_1_2, zaman_dk(asama))"""
    if kuyruk == "tur3":  # SIRALAMA.md Tur 3 §T3.4: H06 (+ asama 1-2 onbellekten baseline-t3, H04-t3)
        return [
            ("baseline-t3", None, lambda k, s: BL[k][s], [RAKIP, "--n-ornek", "1"],
             "referans: K3 tek-pas baseline (onbellekten, 0 canli cagri)", True, {1: 10, 2: 20}),
            ("H04-t3", "H06", lambda k, s: H04[k][s], H04_KOMUT,
             "regresyon: H04 komutu (--elestirmen/--test-kaynagi verilmeden) cekirdek degisikligi sonrasi; onbellekten, "
             "0 canli cagri, tur-2 H04 degerleri birebir", True, {1: 10, 2: 20}),
            ("H06_repl_k5_deger_elestiri", "H06", lambda k, s: H04[k][s], H04_KOMUT + ["--elestirmen", "gecti"],
             "H04 + gorunur-gecti sonrasi tek elestiri (VERDICT) + tek revizyon, gorunur kapili geri donus, toplam tavan 6",
             False, {1: 10, 2: 20, 3: 45}),
        ]
    if kuyruk == "tur3-oracle":  # SIRALAMA.md Tur 3 §T3.5: O01 ORACLE (+ asama 1-2 baseline-t3o, asama 1-3 H04-t3o)
        return [
            ("baseline-t3o", None, lambda k, s: BL[k][s], [RAKIP, "--n-ornek", "1"],
             "referans: K3 tek-pas baseline (onbellekten, 0 canli cagri)", True, {1: 10, 2: 20}),
            ("H04-t3o", "O01", lambda k, s: H04[k][s], H04_KOMUT,
             "regresyon + yapisal O01>=H04 referansi: H04 komutu (bayraksiz), onbellekten, 0 canli cagri, tur-2 H04 "
             "degerleri birebir", False, {1: 10, 2: 20, 3: 30}),
            ("O01_ORACLE_k5_deger", "O01", lambda k, s: H04[k][s],
             [ORC, "--k-max", "5", "--geri-besleme", "deger", "--test-kaynagi", "oracle"],
             "ORACLE UST SINIR KOLU (sampiyon/K5 disi): H04 dongusu, durma + geri besleme tum test_list'ten", False,
             {1: 10, 2: 20, 3: 45}),
        ]
    if kuyruk == "tur2":  # SIRALAMA.md Tur 2 §T2.3: H04 + H05 (+ asama 1-2 onbellekten baseline-t2, H03-t2)
        return [
            ("baseline-t2", None, lambda k, s: BL[k][s], [RAKIP, "--n-ornek", "1"],
             "referans: K3 tek-pas baseline (onbellekten, 0 canli cagri)", True, {1: 10, 2: 20}),
            ("H03-t2", "H05", lambda k, s: H03[k][s], [REPL, "--k-max", "5", "--geri-besleme", "iz"],
             "regresyon: H03 komutu (--gecmis verilmeden) cekirdek degisikligi sonrasi; onbellekten, 0 canli cagri, "
             "tur-1 H03 degerleri birebir", True, {1: 10, 2: 20}),
            ("H04_repl_k5_deger", "H04", lambda k, s: H03[k][s], [REPL, "--k-max", "5", "--geri-besleme", "deger"],
             "H03 + gorunur assert'ten uretilen/beklenen deger satirlari her turda, k_max=5 (gecmis birikir)", False,
             {1: 10, 2: 20, 3: 45}),
            ("H05_repl_k5_taze", "H05", lambda k, s: H03[k][s],
             [REPL, "--k-max", "5", "--geri-besleme", "iz", "--gecmis", "taze"],
             "H03, gecmis taze: tur>=2 istegi = ilk prompt + son yanit + son geri besleme, k_max=5", False,
             {1: 10, 2: 20, 3: 45}),
        ]
    if kuyruk == "tur1":
        return [
            ("baseline-t1", None, lambda k, s: BL[k][s], [RAKIP, "--n-ornek", "1"],
             "referans: K3 tek-pas baseline (onbellekten, 0 canli cagri)", True, {1: 10, 2: 20}),
            ("baseline_resample", "H01", lambda k, s: BL[k][s], [RES, "--n-max", "2"],
             "esit-butce kontrol: gorunur-filtreli resample n_max=2 (H01/H02 karar kolu)", False, {1: 10, 2: 20, 3: 30}),
            ("H01_repl_k1", "H01", lambda k, s: BL[k][s], [REPL, "--k-max", "1", "--geri-besleme", "iz"],
             "REPL gorunur-test traceback geri beslemesi, k_max=1", False, {1: 10, 2: 20, 3: 30}),
            ("H02_repl_k1_deger", "H02", lambda k, s: "H01_repl_k1" + EK[k], [REPL, "--k-max", "1", "--geri-besleme", "deger"],
             "H01 + gorunur assert'ten uretilen/beklenen deger satirlari, k_max=1", False, {1: 10, 2: 20, 3: 30}),
        ]
    if kuyruk == "tur2-t08":  # K01 kontrol kolu (SIRALAMA §T2.4); ebeveyn = tur1-k baseline_resample6 (ayni seed kumesi)
        return [
            ("baseline-t2k", None, lambda k, s: BL[k][s], [RAKIP, "--n-ornek", "1"],
             "referans: K3 tek-pas baseline (onbellekten, 0 canli cagri)", True, {1: 10, 2: 20}),
            ("baseline_resample6_T08", "K01", lambda k, s: "baseline_resample6" + EK[k],
             [RES, "--n-max", "6", "--sicaklik", "0.8"],
             "K01 kontrol kolu: gorunur-filtreli resample n_max=6, T=0.8 (yalniz bu kolda; @1/@2/@6 onek)", False,
             {1: 10, 2: 20, 3: 45}),
        ]
    return [
        ("baseline-t1k", None, lambda k, s: BL[k][s], [RAKIP, "--n-ornek", "1"],
         "referans: K3 tek-pas baseline (onbellekten, 0 canli cagri)", True, {1: 10, 2: 20}),
        ("baseline_resample6", "H03", lambda k, s: "baseline_resample" + EK[k], [RES, "--n-max", "6"],
         "esit-butce kontrol: gorunur-filtreli resample n_max=6 (H03 karar kolu)", False, {1: 10, 2: 20, 3: 45}),
        ("H03_repl_k5", "H03", lambda k, s: "H01_repl_k1" + EK[k], [REPL, "--k-max", "5", "--geri-besleme", "iz"],
         "REPL gorunur-test traceback geri beslemesi, k_max=5 (H01 sablonu, gecmis birikir)", False, {1: 10, 2: 20, 3: 45}),
    ]


# ----------------------------------------------------------------------------- K5 (sonuclar/k5-plani.md §2-§3, sef onayli)
KURAL_K5 = str(WS / "kuyruk" / "kurallar" / "k5-a23.json")  # yalniz NaN / progress / takilma (anlik skor yok)
T08 = {2: {0: "20261018-145724_baseline_resample6_T08-onucus_s0", 1: "20261018-145804_baseline_resample6_T08-onucus_s1",
           2: "20261018-145856_baseline_resample6_T08-onucus_s2"}}
H03_KOMUT = [REPL, "--k-max", "5", "--geri-besleme", "iz"]
R6_KOMUT = [RES, "--n-max", "6"]
T08_KOMUT = [RES, "--n-max", "6", "--sicaklik", "0.8"]
K5_LIMIT = {1: 10, 2: 40, 3: None}
K5_ETIKET = {1: "duman 10", 2: "on-ucus 40", 3: "tam 164"}
K5_ZDK = {1: 10.0, 2: 20.0, 3: 45.0}
K5_KURAL = {1: KURAL1, 2: KURAL_K5, 3: KURAL_K5}


def k5_satirlari(kuyruk):
    """(varyant, seed, asama, hipotez, ebeveyn, etiket, zaman_dk, kural, komut). Sablon: k5-plani.md §3 (birebir);
    duman/on-ucus satirlarina --limit eklenir, --cikti {RUN_DIR} her zaman sonda."""
    out = []
    if kuyruk == "k5-port":  # §2 regresyon kaniti: val, onbellekten, 0 canli cagri
        kollar = [("H04-t5", "H04", H04_KOMUT, {1: H04[1], 2: H04[2]}),
                  ("H03-t5", "H03", H03_KOMUT, {1: H03[1], 2: H03[2]}),
                  ("T08-t5", "K01", T08_KOMUT, {2: T08[2]}),
                  ("baseline-t5", None, [RAKIP, "--n-ornek", "1"], {2: BL[2]})]
        lim, ek_ad = {1: 10, 2: 60}, {1: "-duman", 2: "-onucus"}
        for k in (1, 2):
            for ad, hip, betik, ebv in kollar:
                if k not in ebv:
                    continue
                for s in sorted(ebv[k]):
                    komut = [PY, "-I", "-X", "utf8", betik[0], "--kume", "val", "--seed", str(s)] + betik[1:] + \
                            ["--limit", str(lim[k]), "--cikti", "{RUN_DIR}"]
                    out.append((ad + ek_ad[k], s, k, hip, ebv[k][s],
                                f"K5 port regresyonu: {ad[:-3]} komutu, T-1..T-6 sonrasi val yolu bayt bayt ayni; "
                                f"onbellekten, 0 canli cagri | {['', 'duman 10', 'on-ucus 60'][k]}",
                                {1: 10.0, 2: 20.0}[k], {1: KURAL1, 2: KURAL23}[k], komut))
        return out
    if kuyruk == "k5-a":
        kollar = [("K5-baseline", None, [RAKIP, "--n-ornek", "1"], "K5 TEST: tek-pas baseline",
                   lambda k: "baseline" + EK[k], (1, 3))]
    elif kuyruk == "k5-b":  # sira H03 -> H04 -> resample6 -> T08 (H04, H03'un r=1 isteklerini onbellekten kullanir)
        kollar = [("K5-H03_repl_k5", "H03", H03_KOMUT, "K5 TEST: H03 iz k5 (k1=H01)",
                   lambda k: "K5-baseline-duman" if k == 1 else "K5-baseline", (1, 2, 3)),
                  ("K5-H04_repl_k5_deger", "H04", H04_KOMUT, "K5 TEST: H04 deger k5 (k1=H02) SAMPIYON",
                   lambda k: "K5-H03_repl_k5" + EK[k], (1, 2, 3)),
                  ("K5-baseline_resample6", None, R6_KOMUT, "K5 TEST: gorunur-filtreli resample n6 T0.2",
                   lambda k: "K5-baseline-duman" if k == 1 else "K5-baseline", (1, 2, 3)),
                  ("K5-baseline_resample6_T08", "K01", T08_KOMUT, "K5 TEST: K01 kontrol, resample n6 T0.8",
                   lambda k: "K5-baseline_resample6" + EK[k], (1, 2, 3))]
    else:
        raise SystemExit(f"bilinmeyen K5 kuyrugu: {kuyruk}")
    for k in (1, 2, 3):
        for ad, hip, betik, etiket, ebv, asamalar in kollar:
            if k not in asamalar:
                continue
            for s in SEEDLER[k]:
                komut = [PY, "-I", "-X", "utf8", betik[0], "--kume", "test", "--test-kilidi-ac", "--seed", str(s)] + \
                        betik[1:] + (["--limit", str(K5_LIMIT[k])] if K5_LIMIT[k] else []) + ["--cikti", "{RUN_DIR}"]
                out.append((ad + EK[k], s, k, hip, ebv(k), f"{etiket} | {K5_ETIKET[k]}", K5_ZDK[k], K5_KURAL[k], komut))
    return out


def k5_yaz(kuyruk):
    jsonl = WS / "kuyruk" / f"{kuyruk}.jsonl"
    bek = WS / "kuyruk" / f"{kuyruk}.beklenti.json"
    if jsonl.exists():
        print(f"ATLANDI (zaten var): {jsonl}")
        return
    if not bek.exists():  # on-kayit: beklenti dosyasi kuyruk dosyasindan ONCE
        raise SystemExit(f"HATA: on-kayitli beklenti yok: {bek}")
    for ad, s, k, hip, ebv, etiket, zdk, kural, komut in k5_satirlari(kuyruk):
        cmd = [sys.executable, str(SK / "kuyruk.py"), "--kok", str(WS), "ekle", kuyruk, "--varyant", ad, "--seed", str(s),
               "--asama", str(k), "--etiket", etiket, "--ebeveyn", ebv, "--zaman-siniri-dk", str(zdk), "--kural", kural]
        if hip:
            cmd += ["--hipotez", hip]
        r = subprocess.run(cmd + ["--"] + komut, capture_output=True, text=True, encoding="utf-8")
        if r.returncode != 0:
            raise SystemExit(f"ekle basarisiz: {r.stderr}")
    n = sum(1 for x in jsonl.read_text(encoding="utf-8").splitlines() if x.strip())
    print(f"{kuyruk}: {n} satir -> {jsonl}")


def main():
    # arguman yoksa eski davranis (tur1, tur1-k); ornek: kuyruk_yaz.py tur2-t08 | kuyruk_yaz.py k5-port k5-a k5-b
    for kuyruk in (sys.argv[1:] or ("tur1", "tur1-k")):
        if kuyruk.startswith("k5-"):
            k5_yaz(kuyruk)
            continue
        jsonl = WS / "kuyruk" / f"{kuyruk}.jsonl"
        if jsonl.exists():
            print(f"ATLANDI (zaten var): {jsonl}")
            continue
        for k in (1, 2, 3):
            for ad, hip, ebeveyn, betik, etiket, yalniz12, zdk in kollar(kuyruk):
                if yalniz12 and k == 3:
                    continue
                for s in SEEDLER[k]:
                    komut = [PY, "-I", "-X", "utf8", betik[0], "--kume", "val", "--seed", str(s)] + betik[1:]
                    if LIMIT[k]:
                        komut += ["--limit", str(LIMIT[k])]
                    komut += ["--cikti", "{RUN_DIR}"]
                    cmd = [sys.executable, str(SK / "kuyruk.py"), "--kok", str(WS), "ekle", kuyruk,
                           "--varyant", ad + EK[k], "--seed", str(s), "--asama", str(k),
                           "--etiket", f"{etiket} | {['', 'duman 10', 'on-ucus 60', 'tam 257'][k]}",
                           "--ebeveyn", ebeveyn(k, s), "--zaman-siniri-dk", str(zdk[k]), "--kural", KURAL[k]]
                    if hip:
                        cmd += ["--hipotez", hip]
                    r = subprocess.run(cmd + ["--"] + komut, capture_output=True, text=True, encoding="utf-8")
                    if r.returncode != 0:
                        raise SystemExit(f"ekle basarisiz: {r.stderr}")
        n = sum(1 for x in jsonl.read_text(encoding="utf-8").splitlines() if x.strip())
        print(f"{kuyruk}: {n} satir -> {jsonl}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# -*- coding: utf-8 -*-
"""K3.5 hata analizi (deney-tahlilci, mod 1) — baseline (tek-pas zero-shot) koşumlarının kırılımı.

Yalnız mevcut koşum çıktılarını okur (API çağrısı YOK, HumanEval'e dokunmaz).
K5'te kazanan varyant için aynı betik `--desen` ile koşulur ("önce/sonra" kırılımı).

Kullanım (PowerShell):
  $PY = "$WS\\env\\.venv\\Scripts\\python.exe"
  & $PY -I -X utf8 "$WS\\scripts\\analiz\\hata_analizi.py" --ws "$WS" [--desen "*_baseline_s*"] [--dokum <yol.jsonl>]

Çıktı: sonuclar/hata-kirilim.csv (+ stdout özet JSON; --dokum ile hep-kalan problemlerin nitel dökümü).
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path


NITEL = {
    "isim_imza_arguman": ["MBPP/59", "MBPP/115", "MBPP/126", "MBPP/233", "MBPP/279", "MBPP/228", "MBPP/286"],
    "veri_seti_kusuru (test/canonical ifadeyle celisir)": [
        "MBPP/102", "MBPP/411", "MBPP/143", "MBPP/229", "MBPP/248", "MBPP/260", "MBPP/430", "MBPP/438",
        "MBPP/443", "MBPP/461", "MBPP/468"],
    "belirtilmemis_konvansiyon (test gizli kural tasir)": [
        "MBPP/83", "MBPP/87", "MBPP/124", "MBPP/235", "MBPP/237", "MBPP/264", "MBPP/295", "MBPP/304",
        "MBPP/306", "MBPP/310", "MBPP/400", "MBPP/431", "MBPP/434", "MBPP/442", "MBPP/444", "MBPP/462"],
    "spesifikasyonu_yanlis_okuma (ifade acik)": [
        "MBPP/79", "MBPP/108", "MBPP/137", "MBPP/138", "MBPP/247", "MBPP/255", "MBPP/415", "MBPP/417", "MBPP/450"],
    "algoritma_alan_bilgisi": [
        "MBPP/77", "MBPP/84", "MBPP/103", "MBPP/125", "MBPP/245", "MBPP/251", "MBPP/268", "MBPP/300",
        "MBPP/311", "MBPP/448"],
    "gizli_kenar_durum": ["MBPP/398", "MBPP/407"],
}


def oku_jsonl(p: Path):
    return [json.loads(s) for s in p.read_text(encoding="utf-8").splitlines() if s.strip()]


def ort_std(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None, None
    return st.mean(xs), (st.stdev(xs) if len(xs) > 1 else 0.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ws", required=True)
    ap.add_argument("--desen", default="*_baseline_s[0-9]")
    ap.add_argument("--cikti", default=None, help="CSV yolu (varsayılan sonuclar/hata-kirilim.csv)")
    ap.add_argument("--dokum", default=None, help="hep-kalan problemlerin nitel dökümü (jsonl)")
    a = ap.parse_args()
    ws = Path(a.ws)
    sys.path.insert(0, str(ws / "scripts"))
    from ortak.metrik import pass_at_k  # noqa: E402  (Chen 2021 tarafsız kestirici)

    runlar = sorted(d for d in (ws / "runs").glob(a.desen) if (d / "problemler.jsonl").exists())
    if not runlar:
        sys.exit("koşum bulunamadı")
    veri = {r["task_id"]: r for r in oku_jsonl(ws / "data" / "mbpp_sanitized" / "test.jsonl")}

    # seed -> task -> kayıt
    S = {}
    M = {}
    for d in runlar:
        recs = oku_jsonl(d / "problemler.jsonl")
        assert all(r["ornek"] == 0 for r in recs), "n_ornek=1 bekleniyor"
        seed = str(recs[0]["seed"])
        S[seed] = {r["task_id"]: r for r in recs}
        M[seed] = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
    seeds = sorted(S)
    gorevler = sorted(set.intersection(*[set(S[s]) for s in seeds]), key=lambda t: int(t.split("/")[1]))
    N = len(gorevler)
    satirlar = []  # (bolum, kategori, {seed: deger}, birim, not)

    def ekle(bolum, kat, degerler, birim="oran", notu=""):
        satirlar.append((bolum, kat, degerler, birim, notu))

    # ---------- 1. hata sınıfı kırılımı (gizli = skor) ----------
    def sinif_turu(g):
        if g["sinif"] in ("runtime_error",):
            return f"runtime_error:{g['hata_turu']}"
        return g["sinif"]

    kats = set()
    for s in seeds:
        for t in gorevler:
            kats.add(S[s][t]["gizli"]["sinif"])
            kats.add(sinif_turu(S[s][t]["gizli"]))
    ana = ["pass", "assertion_fail", "runtime_error", "syntax_error", "timeout"]
    for k in ana:
        ekle("1_gizli_sinif", k, {s: sum(S[s][t]["gizli"]["sinif"] == k for t in gorevler) / N for s in seeds})
    for k in sorted(x for x in kats if x.startswith("runtime_error:")):
        ekle("1_gizli_runtime_turu", k, {s: sum(sinif_turu(S[s][t]["gizli"]) == k for t in gorevler) / N for s in seeds})
    # NameError'ın entry_point tanımsızlığından gelen kısmı (isim/imza hatası)
    ekle("1_gizli_runtime_turu", "NameError&entry_point_tanimsiz",
         {s: sum(S[s][t]["gizli"]["hata_turu"] == "NameError" and not S[s][t]["cikarim"].get("tanimli", True)
                 for t in gorevler) / N for s in seeds}, notu="model fonksiyonu başka adla tanımladı")

    # ---------- 1b. görünür × gizli 2x2 ----------
    def iki(s, t):
        r = S[s][t]
        return r["gorunur_gecti"], r["gizli_gecti"]
    for (gv, gz), ad in [((True, True), "gorunur_pass&gizli_pass"),
                         ((True, False), "gorunur_pass&gizli_fail (geri beslemenin GOREMEDIGI)"),
                         ((False, False), "gorunur_fail&gizli_fail (geri beslemenin GOREBILECEGI)"),
                         ((False, True), "gorunur_fail&gizli_pass (MBPP'de 0 olmali)")]:
        ekle("1b_gorunur_x_gizli", ad, {s: sum(iki(s, t) == (gv, gz) for t in gorevler) / N for s in seeds})
    # görünür testi geçen ama gizliyi kaçıranlar içinde: kaç gizli test geçti
    ekle("1b_gorunur_x_gizli", "gorunur_fail payi / tum gizli_fail",
         {s: (sum(iki(s, t) == (False, False) for t in gorevler) /
              max(1, sum(not iki(s, t)[1] for t in gorevler))) for s in seeds}, notu="görünür geri beslemenin erişebildiği hata payı")
    for k in ana[1:]:
        ekle("1c_gorunur_fail_sinif", k, {s: sum((not S[s][t]["gorunur_gecti"]) and S[s][t]["gorunur"]["sinif"] == k
                                               for t in gorevler) / N for s in seeds},
             notu="görünür testte (geri beslemeye gidecek mesaj) sınıf")
    for k in ana[1:]:
        ekle("1d_gorunurpass_gizlifail_sinif", k,
             {s: sum(iki(s, t) == (True, False) and S[s][t]["gizli"]["sinif"] == k for t in gorevler) / N for s in seeds})

    # ---------- 2. seed tutarlılığı, pass@k, filtreli resample ----------
    c = {t: sum(S[s][t]["gizli_gecti"] for s in seeds) for t in gorevler}
    cv = {t: sum(S[s][t]["gorunur_gecti"] for s in seeds) for t in gorevler}
    n = len(seeds)
    dag = Counter(c.values())
    for j in range(n + 1):
        ekle("2_seed_tutarlilik", f"gizli_gecen_seed_sayisi={j}", {"tum": dag.get(j, 0)}, birim="problem")
    hep_kalan = [t for t in gorevler if c[t] == 0]
    hep_kalan_gorunur_gecen = [t for t in hep_kalan if cv[t] > 0]
    ekle("2_seed_tutarlilik", "hep_kalan & en az 1 seed gorunur gecti", {"tum": len(hep_kalan_gorunur_gecen)}, birim="problem",
         notu="5 örnekte de gizli kaldı ama görünür testi en az bir kez geçti: görünür geri besleme bu örneklerde sinyal vermez")
    ekle("2_seed_tutarlilik", "hep_kalan & gorunur hic gecmedi", {"tum": len(hep_kalan) - len(hep_kalan_gorunur_gecen)}, birim="problem")
    pk = {}
    for k in range(1, n + 1):
        pk[k] = sum(pass_at_k(n, c[t], k) for t in gorevler) / N
        ekle("2_pass@k_oracle", f"pass@{k}", {"tum": pk[k]}, notu="Chen 2021 tarafsız, n=5 (oracle seçim: üst sınır)")

    # Görünür-test filtreli resample: rastgele sıra, ilk k örnekten görünür testi geçen ilki seçilir;
    # yoksa ilk örnek (gizli ⊇ görünür olduğundan gizli de kalır). 5! permütasyon üzerinden kesin beklenti.
    perms = list(itertools.permutations(seeds))
    filt = {}
    cagri = {}
    for k in range(1, n + 1):
        top_p, top_c = 0.0, 0.0
        for t in gorevler:
            ps, cs = 0, 0
            for p in perms:
                sec = None
                kullan = 0
                for s in p[:k]:
                    kullan += 1
                    if S[s][t]["gorunur_gecti"]:
                        sec = s
                        break
                if sec is None:
                    sec = p[0]
                ps += S[sec][t]["gizli_gecti"]
                cs += kullan
            top_p += ps / len(perms)
            top_c += cs / len(perms)
        filt[k] = top_p / N
        cagri[k] = top_c / N
        ekle("2_resample_gorunur_filtre", f"butce_k={k} gizli_pass1", {"tum": filt[k]},
             notu="dağıtılabilir eşit-bütçe kolu (görünür testi geçen ilk örnek); 5! permütasyon beklentisi")
        ekle("2_resample_gorunur_filtre", f"butce_k={k} ort_cagri/problem", {"tum": cagri[k]}, birim="cagri",
             notu="erken durma: görünür geçince örnekleme biter (döngüyle aynı uyarlamalı bütçe)")
    # tavanlar
    ekle("2_tavan", "gorunur_tavan_tek_pas (1 - gorunurpass&gizlifail)",
         {s: 1 - sum(iki(s, t) == (True, False) for t in gorevler) / N for s in seeds},
         notu="kusursuz görünür-onarımın tek örnekten alabileceği en yüksek gizli pass@1")
    ekle("2_tavan", "filtre secim kaybi (k=5): pass@5 - filtre",
         {"tum": pk[n] - filt[n]}, notu="görünürü geçen ama gizliyi kaçıran örneğin seçilmesi")

    # örnekleme çeşitliliği (T=0.2): 5 seedde birebir aynı kod
    for ad, kosul in [("tum", lambda x: True), ("hep_gecen", lambda x: x == n), ("hep_kalan", lambda x: x == 0),
                      ("bazen", lambda x: 0 < x < n)]:
        ts = [t for t in gorevler if kosul(c[t])]
        if ts:
            ekle("2_cesitlilik", f"{ad}: 5 seedde tek farkli kod payi (n={len(ts)})",
                 {"tum": sum(len({S[s][t]['kod'] for s in seeds}) == 1 for t in ts) / len(ts)},
                 notu="düşük çeşitlilik = resample tavanı düşük")
            ekle("2_cesitlilik", f"{ad}: ort farkli kod sayisi", {"tum": st.mean(len({S[s][t]['kod'] for s in seeds}) for t in ts)},
                 birim="kod")
    # görünür geri beslemenin içeriği: assertion mesajı boş mu (gerçek değer yok)
    ea = [S[s][t] for s in seeds for t in gorevler if S[s][t]["gorunur"]["sinif"] == "assertion_fail"]
    if ea:
        ekle("1c_gorunur_fail_sinif", "assertion: hata_mesaji bos payi", {"tum": sum(not r["gorunur"]["hata_mesaji"] for r in ea) / len(ea)},
             notu="geri besleme yalnız assert satırını (girdi+beklenen) taşır; üretilen değer yok")
    fr = Counter(S[s][t]["finish_reason"] for s in seeds for t in gorevler)
    for k_, v_ in sorted(fr.items()):
        ekle("4_maliyet", f"finish_reason={k_} (5 seed toplam)", {"tum": v_}, birim="ornek")

    # ---------- 2b. bazen-geçen problemlerde görünür testin ayırt ediciliği ----------
    bazen = [t for t in gorevler if 0 < c[t] < n]
    vp_gf = sum(1 for t in bazen for s in seeds if S[s][t]["gorunur_gecti"] and not S[s][t]["gizli_gecti"])
    vf = sum(1 for t in bazen for s in seeds if not S[s][t]["gorunur_gecti"])
    ff = sum(1 for t in bazen for s in seeds if not S[s][t]["gizli_gecti"])
    ekle("2b_bazen_gecen", "problem sayisi", {"tum": len(bazen)}, birim="problem")
    ekle("2b_bazen_gecen", "basarisiz ornek icinde gorunur_fail payi", {"tum": vf / max(1, ff)},
         notu="bazen-geçenlerde başarısız örneklerin görünür testle yakalanan payı")
    ekle("2b_bazen_gecen", "basarisiz ornek icinde gorunur_pass payi", {"tum": vp_gf / max(1, ff)})

    # ---------- 2c. gizli testlerde kısmi geçme (assertion hatalarında yakınlık) ----------
    kism = {s: [] for s in seeds}
    for s in seeds:
        for t in gorevler:
            g = S[s][t]["gizli"]
            if g["sinif"] == "assertion_fail" and g.get("toplam"):
                kism[s].append(g["gecen"] / g["toplam"])
    ekle("2c_assertion_kismi", "assertion_fail ort. gecen gizli test orani",
         {s: (st.mean(kism[s]) if kism[s] else None) for s in seeds})
    ekle("2c_assertion_kismi", "assertion_fail & hic gizli test gecmeyen payi",
         {s: (sum(x == 0 for x in kism[s]) / len(kism[s]) if kism[s] else None) for s in seeds})

    # ---------- 2d. uzunluk kırılımı (prompt karakter ve çıktı token tersilleri) ----------
    uz = sorted(gorevler, key=lambda t: len(veri[t]["prompt"]))
    ters = [uz[: N // 3], uz[N // 3: 2 * N // 3], uz[2 * N // 3:]]
    for i, grp in enumerate(ters):
        lo, hi = len(veri[grp[0]]["prompt"]), len(veri[grp[-1]]["prompt"])
        ekle("2d_prompt_uzunluk", f"tersil{i + 1} [{lo}-{hi} kar] pass1",
             {s: sum(S[s][t]["gizli_gecti"] for t in grp) / len(grp) for s in seeds})
    ntest = Counter(len(veri[t]["test_list"]) for t in gorevler)
    for m in sorted(ntest):
        grp = [t for t in gorevler if len(veri[t]["test_list"]) == m]
        ekle("2d_gizli_test_sayisi", f"test_list={m} (n={len(grp)}) pass1",
             {s: sum(S[s][t]["gizli_gecti"] for t in grp) / len(grp) for s in seeds})
    imp = [t for t in gorevler if veri[t]["test_imports"]]
    if imp:
        ekle("2d_test_imports", f"test_imports dolu (n={len(imp)}) pass1",
             {s: sum(S[s][t]["gizli_gecti"] for t in imp) / len(imp) for s in seeds})

    # ---------- 3. hep-kalan problemlerin nitel kodlaması (elle; deney-tahlilci 2026-10-16, baseline s0-s4) ----------
    # Kodlama kaynağı: prompt + test_list + canonical + 5 örneğin kodu/izi (--dokum çıktısı). Kod yalnız sayar.
    for kat, ids in NITEL.items():
        ids_v = [t for t in ids if t in c]
        ekle("3_hep_kalan_nitel", kat, {"tum": len(ids_v)}, birim="problem",
             notu=f"görünür hiç geçmeyen={sum(cv[t] == 0 for t in ids_v)}; " + " ".join(ids_v))
    kodsuz = [t for t in hep_kalan if not any(t in v for v in NITEL.values())]
    if kodsuz:
        ekle("3_hep_kalan_nitel", "KODLANMAMIS", {"tum": len(kodsuz)}, birim="problem", notu=" ".join(kodsuz))

    # ---------- 4. maliyet ----------
    for anahtar in ["token_per_problem", "sn_per_problem", "ort_api_gecikme_sn", "cagri_per_problem",
                    "toplam_token_girdi", "toplam_token_cikti", "egitim_sure_sn", "kesik_yanit_orani"]:
        ekle("4_maliyet", anahtar, {s: M[s].get(anahtar) for s in seeds}, birim="ham")
    for k in ["pass", "fail"]:
        ekle("4_maliyet", f"cikti_token_ort ({k})",
             {s: st.mean([S[s][t]["usage"]["completion_tokens"] for t in gorevler
                          if S[s][t]["gizli_gecti"] == (k == "pass")]) for s in seeds}, birim="token")

    # ---------- CSV ----------
    out = Path(a.cikti) if a.cikti else ws / "sonuclar" / "hata-kirilim.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["bolum", "kategori", *[f"s{s}" for s in seeds], "ort", "std", "birim", "not"])
        for bolum, kat, deg, birim, notu in satirlar:
            if "tum" in deg:
                w.writerow([bolum, kat, *[""] * len(seeds), f"{deg['tum']:.4f}" if isinstance(deg['tum'], float) else deg['tum'],
                            "", birim, notu])
            else:
                vals = [deg.get(s) for s in seeds]
                m, sd = ort_std(vals)
                fmt = lambda x: "" if x is None else (f"{x:.4f}" if isinstance(x, float) else x)
                w.writerow([bolum, kat, *[fmt(v) for v in vals], fmt(m), fmt(sd), birim, notu])

    # ---------- nitel döküm ----------
    if a.dokum:
        with open(a.dokum, "w", encoding="utf-8") as f:
            for t in hep_kalan:
                v = veri[t]
                f.write(json.dumps({
                    "task_id": t, "prompt": v["prompt"], "tests": v["test_list"], "imports": v["test_imports"],
                    "canonical": v["code"], "gorunur_gecen_seed": cv[t],
                    "ornekler": [{"seed": s, "gorunur": S[s][t]["gorunur"]["sinif"], "gizli": sinif_turu(S[s][t]["gizli"]),
                                  "gizli_gecen": f"{S[s][t]['gizli']['gecen']}/{S[s][t]['gizli']['toplam']}",
                                  "iz_son": S[s][t]["gizli"]["iz"].splitlines()[-2:] if S[s][t]["gizli"]["iz"] else [],
                                  "kod": S[s][t]["kod"]} for s in seeds]}, ensure_ascii=False) + "\n")

    ozet = {"runlar": [d.name for d in runlar], "n_problem": N, "seeds": seeds,
            "pass@k": pk, "filtre": filt, "filtre_cagri": cagri,
            "dagilim_c": dict(sorted(dag.items())), "hep_kalan": hep_kalan,
            "hep_kalan_gorunur_gecen": hep_kalan_gorunur_gecen, "bazen": len(bazen)}
    print(json.dumps(ozet, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()

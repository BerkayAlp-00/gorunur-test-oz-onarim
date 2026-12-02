# -*- coding: utf-8 -*-
"""ortak — rakip (tek-pas zero-shot) ve TUM K4 varyantlarinin paylastigi bilesenler (11.2).

Modüller:
  llm_istemci : Mistral chat completions (model sabit ministral-8b-2512), hiz sinirlayici, 429/5xx geri cekilme,
                disk onbellegi (sqlite), cagri kaydi {RUN_DIR}/cagrilar.jsonl
  sandbox     : kodu ayri surecte (python -I -B), gecici dizinde, zaman asimiyla calistirir; sonuc sinifi
                pass / syntax_error / runtime_error(tur) / assertion_fail / timeout
  gorevler    : kume yukleme (val = MBPP-sanitized test 257; test = HumanEval 164 KILITLI), sabit prompt sablonu
                (+hash), yanittan kod cikarma, program olusturma, gorunur/gizli degerlendirme
  metrik      : pass@k tarafsiz kestirici (Chen 2021), problem bazli ozetler

Kural: rakip ile varyantlar AYNI sablonu, AYNI cikariciyi, AYNI sandbox'i, AYNI istemci ayarlarini kullanir.
Varyantlar bu paketi DEGISTIRMEZ; degisiklik gerekiyorsa surum numarasi artar ve baseline yeniden kosulur.
"""
ORTAK_SURUM = "1.0.0"

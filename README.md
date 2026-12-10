<p align="center">
  <img src="docs/assets/readme-hero.svg" width="100%" alt="Pontaj 13 — Tema 2: 20/20 teste trecute; retestare: 9 PASS, 12 FAIL; 14 issue-uri">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white" alt="C">
  <img src="https://img.shields.io/badge/Visual_Studio-5C2D91?style=flat-square" alt="Visual Studio">
  <img src="https://img.shields.io/badge/Google_Test-4285F4?style=flat-square" alt="Google Test">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/GCC_%2B_UBSan-475569?style=flat-square" alt="GCC și UBSan">
</p>

<p align="center">
  <a href="#rezultate">Rezultate</a> ·
  <a href="#defecte">Defecte</a> ·
  <a href="#rulare">Rulare</a> ·
  <a href="#documentație">Documentație</a>
</p>

## Despre

Proiect de laborator TAS pentru revizuirea codului, testarea automată și raportarea defectelor funcției `pontaj_13_proces`.

## Rezultate

**Tema 2 — implementare refactorizată**

- 20/20 teste trecute în Visual Studio / Google Test, în 7 ms.
- Decision Coverage: 16/16, prin analiza codului.
- Requirement Coverage: 13/13 cerințe identificate cu teste asociate.

**Retestarea codului original**

- 21 de teste: 9 PASS, 12 FAIL, inclusiv testul suplimentar T21 pentru overflow.
- Mediu: GCC, Python și UBSan.

## Defecte

- [#1 — Retur incorect pentru n = 0](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/1)
- [#2 — Lipsa logării pentru n negativ](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/2)
- [#3 — Împărțire la zero pentru n = 1 (critic)](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3)
- [#4 — Logare dublă pentru n = 0](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/4)
- [#5 — Overflow al sumei ponderate](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/5)

Alte 9 issue-uri documentează observațiile de revizuire din Tema 1. Verificările de revizuire sunt locale, nu o certificare MISRA.

[Toate cele 14 issue-uri](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues) · [Catalogul defectelor și dovezile](docs/defects.md)

## Rulare

Retestarea codului original necesită Python 3 și GCC cu UBSan (Linux / WSL).

```bash
git clone https://github.com/rupusu-sudo/TAS-Pontaj-13.git
cd TAS-Pontaj-13
python3 tests/run_tests.py
```

Rapoartele noi se salvează în `reports/latest/`, fără a modifica dovezile arhivate.

## Documentație

- [Tema 2 — scenarii de test și coverage](docs/tema-2.md)
- [Metodologia de verificare](docs/methodology.md)
- [Raportul complet al retestării](reports/summary.txt)
- [Cod sursă](src/) · [Teste](tests/)

---

Autor: [@rupusu-sudo](https://github.com/rupusu-sudo)

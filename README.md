<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/readme-hero-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme-hero.svg">
    <img src="docs/assets/readme-hero.svg" width="100%" alt="Pontaj 13 — Tema 2: 20/20 teste trecute; retestare: 9 PASS, 12 FAIL; 14 issue-uri">
  </picture>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white" alt="C">
  <img src="https://img.shields.io/badge/Visual_Studio-5C2D91?style=flat-square" alt="Visual Studio">
  <img src="https://img.shields.io/badge/Google_Test-4285F4?style=flat-square" alt="Google Test">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/GCC_%2B_UBSan-475569?style=flat-square" alt="GCC și UBSan">
</p>

<p align="center">
  <a href="#rezultate"><img src="docs/assets/icons/results.svg" width="15" height="15" alt=""> <strong>Rezultate</strong></a> ·
  <a href="#defecte"><img src="docs/assets/icons/bug.svg" width="15" height="15" alt=""> <strong>Defecte</strong></a> ·
  <a href="#rulare"><img src="docs/assets/icons/terminal.svg" width="15" height="15" alt=""> <strong>Rulare</strong></a> ·
  <a href="#documentație"><img src="docs/assets/icons/docs.svg" width="15" height="15" alt=""> <strong>Documentație</strong></a>
</p>


<p><img src="docs/assets/section-divider.svg" width="100%" height="4" alt=""></p>

### <img src="docs/assets/icons/info.svg" width="20" height="20" align="absmiddle" alt=""> Despre

Proiect de laborator TAS: **revizuirea codului** *(Tema 1)*, **testarea automată** *(Tema 2)* și raportarea defectelor funcției `pontaj_13_proces`.


<p><img src="docs/assets/section-divider.svg" width="100%" height="4" alt=""></p>

### <img src="docs/assets/icons/results.svg" width="20" height="20" align="absmiddle" alt=""> Rezultate

**Tema 2** — *Visual Studio / Google Test*

**20/20 teste trecute** · *7 ms*

**Decision Coverage:** 16/16 (100%), stabilit prin analiza codului.  
**Requirement Coverage:** 13/13 cerințe identificate cu teste asociate.

**Retestarea codului original** — *GCC / Python / UBSan*

**9 PASS / 12 FAIL** din 21 de teste, inclusiv scenariul suplimentar `T21` pentru overflow.

[Scenariile Tema 2](docs/tema-2.md) · [Raportul retestării](reports/summary.txt)


<p><img src="docs/assets/section-divider.svg" width="100%" height="4" alt=""></p>

### <img src="docs/assets/icons/bug.svg" width="20" height="20" align="absmiddle" alt=""> Defecte

**5 defecte funcționale**

- [**BUG-01**](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/1) — Retur incorect pentru `n = 0` · [*Raport*](reports/functional/BUG-01.txt)
- [**BUG-02**](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/2) — Lipsa logării pentru `n < 0` · [*Raport*](reports/functional/BUG-02.txt)
- [**BUG-03**](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) — Împărțire la zero pentru `n = 1` — **severitate critică** · [*Raport*](reports/functional/BUG-03.txt)
- [**BUG-04**](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/4) — Logare dublă pentru `n = 0` · [*Raport*](reports/functional/BUG-04.txt)
- [**BUG-05**](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/5) — Overflow al sumei ponderate · [*Raport*](reports/functional/BUG-05.txt)

**9 observații de revizuire** — *verificări locale de cod, fără certificare MISRA.*

[**Toate cele 14 issue-uri**](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues) · [Catalogul complet](docs/defects.md)


<p><img src="docs/assets/section-divider.svg" width="100%" height="4" alt=""></p>

### <img src="docs/assets/icons/terminal.svg" width="20" height="20" align="absmiddle" alt=""> Rulare

**Cerințe:** Python 3 și GCC cu UBSan *(Linux / WSL)*.

```bash
git clone https://github.com/rupusu-sudo/TAS-Pontaj-13.git
cd TAS-Pontaj-13
python3 tests/run_tests.py
```

*Rapoartele noi se salvează în* `reports/latest/`.


<p><img src="docs/assets/section-divider.svg" width="100%" height="4" alt=""></p>

### <img src="docs/assets/icons/docs.svg" width="20" height="20" align="absmiddle" alt=""> Documentație

[Metodologie](docs/methodology.md) · [Rapoarte](reports/) · [Cod sursă](src/) · [Teste](tests/)


<p><img src="docs/assets/section-divider.svg" width="100%" height="4" alt=""></p>

**Autor:** [@rupusu-sudo](https://github.com/rupusu-sudo)

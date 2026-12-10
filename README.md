<p align="center">
  <img src="docs/assets/readme-banner.svg" alt="Pontaj 13 — 21 de teste, 9 trecute, 12 eșuate, 14 issue-uri publicate" width="100%">
</p>

<h3 align="center">Testare automată. Defecte documentate. Dovezi reproductibile.</h3>

<p align="center">
  <a href="docs/defects.md"><strong>Catalogul defectelor</strong></a> &nbsp;·&nbsp;
  <a href="reports/README.md"><strong>Rapoarte de testare</strong></a> &nbsp;·&nbsp;
  <a href="https://github.com/rupusu-sudo/TAS-Pontaj-13/issues"><strong>GitHub Issues</strong></a>
</p>

---

## 01 / Despre proiect

Lucrare TAS dedicată analizei funcției `pontaj_13_proces`. Reunește revizuirea de cod din Tema 1 și testarea automată din Tema 2, cu raportarea fiecărui defect prin GitHub Issues.

| Componentă | Obiectiv |
| :--- | :--- |
| **Code review** | Identificarea problemelor de structură și mentenanță |
| **Test automation** | Reproducerea defectelor pe implementarea originală |
| **Defect tracking** | Descriere, reproducere, impact și dovezi pentru fiecare issue |

## 02 / Rezultatele testării

| Suită | Executate | PASS | FAIL |
| :--- | ---: | ---: | ---: |
| Tema 2 · T01–T20 | 20 | 9 | 11 |
| Overflow · T21 | 1 | 0 | 1 |
| **Total teste funcționale** | **21** | **9** | **12** |
| Revizuire · REV-01–REV-09 | 9 | 0 | 9 |

> [!NOTE]
> Rezultatele sunt arhivate din retestarea codului original cu GCC, Python și UBSan. Eșecurile sunt așteptate. Verificările REV sunt probe locale de compilare și analiză statică, nu o certificare MISRA.

[Raport complet de execuție →](reports/summary.txt)

## 03 / Defecte identificate

| Issue | Defect funcțional | Severitate | Dovadă |
| :--- | :--- | :--- | :--- |
| [#1](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/1) | Retur incorect pentru n = 0 | Majoră | [BUG-01](reports/functional/BUG-01.txt) |
| [#2](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/2) | Lipsa jurnalizării pentru n negativ | Majoră | [BUG-02](reports/functional/BUG-02.txt) |
| [#3](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) | Împărțire la zero când n = 1 | **Critică** | [BUG-03](reports/functional/BUG-03.txt) |
| [#4](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/4) | Jurnalizare dublă pentru n = 0 | Medie | [BUG-04](reports/functional/BUG-04.txt) |
| [#5](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/5) | Overflow al sumei ponderate | Majoră | [BUG-05](reports/functional/BUG-05.txt) |

<details>
<summary><strong>Observații de revizuire (9 issue-uri)</strong></summary>

| Issue | Problemă | Dovadă |
| :--- | :--- | :--- |
| [#6](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/6) | Conflict cu log din biblioteca standard | [REV-01](reports/review/REV-01.txt) |
| [#7](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/7) | Tipuri fără dimensiune explicită | [REV-02](reports/review/REV-02.txt) |
| [#8](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/8) | Puncte multiple de ieșire | [REV-03](reports/review/REV-03.txt) |
| [#9](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/9) | Lipsa acoladelor | [REV-04](reports/review/REV-04.txt) |
| [#10](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/10) | Cod comentat | [REV-05](reports/review/REV-05.txt) |
| [#11](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/11) | Buclă while în loc de for | [REV-06](reports/review/REV-06.txt) |
| [#12](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/12) | Pointer comparat cu 0 | [REV-07](reports/review/REV-07.txt) |
| [#13](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/13) | Numere magice | [REV-08](reports/review/REV-08.txt) |
| [#14](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/14) | Lipsa interfeței publice | [REV-09](reports/review/REV-09.txt) |

</details>

[**Vezi toate cele 14 issue-uri →**](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues)

## 04 / Reproducerea testelor

**Mediu recomandat:** Linux sau WSL · Python 3 · GCC cu UndefinedBehaviorSanitizer.

```bash
git clone https://github.com/rupusu-sudo/TAS-Pontaj-13.git
cd TAS-Pontaj-13
python3 tests/run_tests.py
```

O nouă rulare scrie rapoartele în `reports/latest/`, fără a suprascrie dovezile arhivate.

```mermaid
flowchart LR
    A["Cod original"] --> B["Driver C + stub"]
    B --> C["Runner Python / UBSan"]
    C --> D["Rapoarte de testare"]
    D --> E["GitHub Issues"]
```

## 05 / Structura repository-ului

| Director | Conținut |
| :--- | :--- |
| [`src/`](src/) | Implementarea originală C, fără remedieri |
| [`tests/`](tests/) | Driver, stub și runner Python |
| [`reports/`](reports/) | Dovezi arhivate, organizate pe defecte funcționale și revizuire |
| [`docs/`](docs/) | Metodologie, catalog și identitate vizuală |

<details>
<summary>Arborele complet al proiectului</summary>

```text
TAS-Pontaj-13/
├── src/
│   └── pontaj_13.c
├── tests/
│   ├── driver.c
│   └── run_tests.py
├── reports/
│   ├── functional/
│   ├── review/
│   ├── summary.txt
│   └── README.md
├── docs/
│   ├── assets/
│   ├── defects.md
│   └── methodology.md
└── README.md
```
</details>

## 06 / Documentație

- [Metodologia și limitele verificărilor](docs/methodology.md)
- [Catalogul complet al problemelor](docs/defects.md)
- [Rapoartele testelor automate](reports/README.md)

---

<p align="center"><sub>TAS · Pontaj 13 &nbsp; / &nbsp; Software Testing &amp; Quality Assurance</sub></p>

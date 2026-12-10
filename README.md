<div align="center">
  <img src="docs/assets/project-overview.svg" width="100%" alt="Pontaj 13 · Tema 2: 20/20 teste trecute, 7 ms · Retestare original: 9 PASS, 12 FAIL · 14 issue-uri publicate">

  <h3>De la cod la defect. De la defect la dovadă.</h3>

  <a href="src/pontaj_13.c"><img alt="C" src="https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white"></a>
  <a href="docs/tema-2.md"><img alt="Visual Studio" src="https://img.shields.io/badge/Visual_Studio-5C2D91?style=flat-square&logo=visualstudio&logoColor=white"></a>
  <a href="docs/tema-2.md"><img alt="Google Test" src="https://img.shields.io/badge/Google_Test-4285F4?style=flat-square&logo=google&logoColor=white"></a>
  <a href="tests/run_tests.py"><img alt="Python 3" src="https://img.shields.io/badge/Python_3-3776AB?style=flat-square&logo=python&logoColor=white"></a>
  <a href="docs/methodology.md"><img alt="GCC și UBSan" src="https://img.shields.io/badge/GCC_%2B_UBSan-475569?style=flat-square"></a>

  <p>
    <a href="#tema-2--testare-automată"><strong>Tema 2</strong></a> &nbsp;·&nbsp;
    <a href="#retestarea-codului-original"><strong>Retestare</strong></a> &nbsp;·&nbsp;
    <a href="#defecte-raportate"><strong>Defecte</strong></a> &nbsp;·&nbsp;
    <a href="#pornire-rapidă"><strong>Quickstart</strong></a> &nbsp;·&nbsp;
    <a href="https://github.com/rupusu-sudo/TAS-Pontaj-13/issues"><strong>GitHub Issues ↗</strong></a>
  </p>
</div>

---

## Despre proiect

Lucrare de laborator TAS pentru funcția `pontaj_13_proces`. Proiectul documentează revizuirea de cod din Tema 1, testarea automată din Tema 2 și raportarea defectelor pe implementarea originală.

<table>
<tr>
<td width="50%" valign="top">

<strong>01 &nbsp; / &nbsp; CODE REVIEW</strong>

Revizuire MISRA-C:2004, analiză de structură și riscuri de implementare.

[Metodologia →](docs/methodology.md)

</td>
<td width="50%" valign="top">

<strong>02 &nbsp; / &nbsp; TEST AUTOMATION</strong>

20 de scenarii în Visual Studio și Google Test; verificarea rezultatului și a jurnalizării.

[Documentația Tema 2 →](docs/tema-2.md)

</td>
</tr>
<tr>
<td width="50%" valign="top">

<strong>03 &nbsp; / &nbsp; DEFECT REPRODUCTION</strong>

Retestarea codului original cu GCC, Python și UBSan, cu dovezi individuale.

[Rapoarte de testare →](reports/README.md)

</td>
<td width="50%" valign="top">

<strong>04 &nbsp; / &nbsp; ISSUE TRACKING</strong>

14 probleme publicate, cu descriere, reproducere, impact și raport asociat.

[Catalogul defectelor →](docs/defects.md)

</td>
</tr>
</table>

## Tema 2 · Testare automată

Rezultatele consemnate în PDF-ul Tema 2 pentru implementarea refactorizată:

| Mediu | Executate | Trecute | Eșuate | Durată |
| :--- | ---: | ---: | ---: | ---: |
| Visual Studio / Google Test | 20 | **20** | **0** | 7 ms |

| Indicator | Rezultat |
| :--- | :--- |
| Decision Coverage | 16/16 — 100%, prin analiza codului |
| Requirement Coverage | 13/13 cerințe identificate din cod, asociate cu teste |
| Stub / driver | `pontaj_13_log` / `verifica` |
| Verificări | `EXPECT_EQ` pentru retur, număr de apeluri și valoarea logată |

Metode utilizate: clase de echivalență, valori-limită, testare structurală și funcțională.

> [!NOTE]
> Acoperirea deciziilor nu a fost măsurată cu un instrument de coverage. Cerințele R01–R13 din Tema 2 sunt deduse din cod, nu numerotarea oficială R01–R17. T11 și T12 nu separă verificarea plafonării elementului de cea a rezultatului.

[**Matricea completă T01–T20, Decision Coverage și Requirement Coverage →**](docs/tema-2.md)

## Retestarea codului original

Această execuție este separată de Tema 2: scenariile T01–T20 au fost reconstruite pe implementarea originală, folosind GCC, Python și UBSan. T21 este un test suplimentar pentru overflow.

| Suită | Executate | PASS | FAIL |
| :--- | ---: | ---: | ---: |
| T01–T20 · Cod original | 20 | 9 | 11 |
| T21 · Overflow | 1 | 0 | 1 |
| **Total funcțional** | **21** | **9** | **12** |

Separat, cele 9 verificări de compilare și revizuire (REV-01–REV-09) au semnalat probleme. Aceste verificări sunt locale, nu o certificare MISRA.

> [!IMPORTANT]
> Cele 20 de teste trecute în Visual Studio și cele 12 eșecuri din retestare provin din implementări diferite. Codul original este păstrat nemodificat pentru a putea reproduce defectele.

[Raportul complet al retestării →](reports/summary.txt)

## Defecte raportate

### Funcționale · 5 issue-uri

| Issue | Defect | Severitate | Dovadă |
| :--- | :--- | :--- | :--- |
| [#1](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/1) | Retur incorect pentru n = 0 | ![Majoră](https://img.shields.io/badge/Majoră-b45309?style=flat-square) | [BUG-01](reports/functional/BUG-01.txt) |
| [#2](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/2) | Lipsa jurnalizării pentru n negativ | ![Majoră](https://img.shields.io/badge/Majoră-b45309?style=flat-square) | [BUG-02](reports/functional/BUG-02.txt) |
| [#3](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) | Împărțire la zero când n = 1 | ![Critică](https://img.shields.io/badge/Critică-b91c1c?style=flat-square) | [BUG-03](reports/functional/BUG-03.txt) |
| [#4](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/4) | Jurnalizare dublă pentru n = 0 | ![Medie](https://img.shields.io/badge/Medie-64748b?style=flat-square) | [BUG-04](reports/functional/BUG-04.txt) |
| [#5](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/5) | Overflow al sumei ponderate | ![Majoră](https://img.shields.io/badge/Majoră-b45309?style=flat-square) | [BUG-05](reports/functional/BUG-05.txt) |

BUG-01 și BUG-04 au aceeași cauză, dar efecte observabile diferite. T05 (pointer nul și n pozitiv) trece pe codul original.

<details>
<summary><strong>Revizuirea codului · 9 issue-uri</strong></summary>

| Issue | Observație | Dovadă |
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

Fiecare issue conține descrierea, pașii de reproducere, rezultatul așteptat și obținut, impactul și linkul către dovadă.

[**Toate cele 14 issue-uri →**](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues)

## De la test la issue

```mermaid
flowchart LR
    A["Cod original"] --> B["Driver C + stub log"]
    B --> C["GCC + UBSan"]
    C --> D["Raport FAIL"]
    D --> E["GitHub Issue"]
    classDef evidence fill:#146b72,stroke:#39b9b1,color:#fff;
    class D,E evidence;
```

**Exemplu real · T08 / BUG-03**

```text
T08 | FAIL
Intrare: n=1; date=1
Așteptat: retur=1; apeluri=1; ultima=1
Comandă: pontaj_test 1 1
Cod ieșire: 1
stderr:
pontaj_13.c:35:25: runtime error: division by zero
```

Extras din raportul arhivat, nu o execuție nouă.

[Raport BUG-03](reports/functional/BUG-03.txt) &nbsp;·&nbsp; [Issue #3](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3)

## Pornire rapidă

Reproduce **retestarea codului original**, nu execuția Google Test din PDF.

**Cerințe:** Linux sau WSL, Python 3 și GCC cu suport UndefinedBehaviorSanitizer.

```bash
git clone https://github.com/rupusu-sudo/TAS-Pontaj-13.git
cd TAS-Pontaj-13
python3 tests/run_tests.py
```

Pe Ubuntu / WSL, dacă dependențele lipsesc: `sudo apt install build-essential python3`.

O nouă rulare scrie rapoartele în `reports/latest/`, fără a suprascrie dovezile arhivate.

## Structura proiectului

```text
TAS-Pontaj-13/
├── src/
│   └── pontaj_13.c        # Cod original
├── tests/
│   ├── driver.c          # Driver C și stub log
│   └── run_tests.py      # Runner automat
├── reports/
│   ├── functional/       # BUG-01 ... BUG-05
│   ├── review/           # REV-01 ... REV-09
│   ├── summary.txt       # Rezultate arhivate
│   └── README.md
└── docs/
    ├── tema-2.md         # Matricea Google Test și coverage
    ├── defects.md        # Catalogul problemelor
    ├── methodology.md    # Metodologie și limite
    └── assets/           # Identitate vizuală
```

## Documentație

| Resursă | Conținut |
| :--- | :--- |
| [Tema 2](docs/tema-2.md) | Scenarii T01–T20, stub, driver, coverage și rezultate din PDF |
| [Metodologie](docs/methodology.md) | Metodele de verificare și limitele lor |
| [Catalogul defectelor](docs/defects.md) | Trasabilitate și dovezi pentru cele 14 issue-uri |
| [Rapoarte de testare](reports/README.md) | Execuția arhivată și reproducerea rezultatelor |

---

<div align="center">
  <img src="docs/assets/pontaj-mark.svg" width="40" alt="Pontaj 13">
  <p><strong>Pontaj 13 · TAS</strong><br><sub>Software Testing &amp; Quality Assurance · Proiect academic</sub></p>
  <a href="https://github.com/rupusu-sudo">@rupusu-sudo</a> &nbsp;·&nbsp; <a href="https://github.com/rupusu-sudo/TAS-Pontaj-13/issues">GitHub Issues</a>
</div>

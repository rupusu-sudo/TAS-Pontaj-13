<div align="center">
  <img src="docs/assets/pontaj-mark.svg" width="104" alt="Pontaj 13 QA">

  <h1>Pontaj 13</h1>
  <p><strong>Software Testing &amp; Quality Assurance</strong></p>
  <p>Revizuirea codului C, testare automată și raportarea defectelor funcției <code>pontaj_13_proces</code>.<br>Proiect de laborator TAS · Temele 1 și 2</p>

  <a href="src/pontaj_13.c"><img alt="C" src="https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white"></a>
  <a href="docs/tema-2.md"><img alt="Google Test" src="https://img.shields.io/badge/Google%20Test-20%2F20%20PASS-238636?style=flat-square"></a>
  <a href="docs/tema-2.md"><img alt="Visual Studio" src="https://img.shields.io/badge/Visual%20Studio-5C2D91?style=flat-square&logo=visualstudio&logoColor=white"></a>
  <a href="tests/run_tests.py"><img alt="Python 3" src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white"></a>
  <a href="docs/methodology.md"><img alt="GCC și UBSan" src="https://img.shields.io/badge/GCC-UBSan-475569?style=flat-square"></a>
  <a href="https://github.com/rupusu-sudo/TAS-Pontaj-13/issues"><img alt="14 issue-uri publicate" src="https://img.shields.io/badge/Issues-14%20publicate-0e7490?style=flat-square&logo=github&logoColor=white"></a>

  <p>
    <a href="#tema-2--testare-automată">Tema 2</a> ·
    <a href="#pornire-rapidă">Pornire rapidă</a> ·
    <a href="#rezultate">Rezultate</a> ·
    <a href="#defecte-raportate">Defecte</a> ·
    <a href="#structura-proiectului">Structură</a> ·
    <a href="docs/defects.md">Catalogul defectelor</a> ·
    <a href="https://github.com/rupusu-sudo/TAS-Pontaj-13/issues">GitHub Issues</a>
  </p>
</div>

---

## Prezentare

Proiectul reunește revizuirea MISRA-C:2004 din Tema 1, testarea automată în Visual Studio cu Google Test din Tema 2 și retestarea separată a implementării originale pentru raportarea defectelor prin GitHub Issues.

Sunt **14 issue-uri publicate**: 5 defecte funcționale și 9 observații de revizuire. Fiecare conține descriere, pași de reproducere, impact la nivel de aplicație și raportul automat atașat.

<table>
<tr>
<td width="50%" valign="top">

**Tema 1 · Code review**

Revizuire MISRA-C:2004, analiză de structură și riscuri de implementare.

[Metodologia →](docs/methodology.md)

</td>
<td width="50%" valign="top">

**Tema 2 · Test automation**

20 de scenarii în Visual Studio / Google Test, stub `pontaj_13_log`, driver `verifica` și verificări `EXPECT_EQ`.

[Raportul Tema 2 →](docs/tema-2.md)

</td>
</tr>
</table>

## Tema 2 · Testare automată

<p align="center">
  <img alt="20 din 20 teste trecute" src="https://img.shields.io/badge/Google%20Test-20%2F20%20PASS-238636?style=for-the-badge">
  <img alt="7 ms" src="https://img.shields.io/badge/Durat%C4%83-7%20ms-0e7490?style=for-the-badge">
</p>

| Indicator din PDF | Rezultat |
| :--- | :--- |
| Mediu | Visual Studio / Google Test |
| Teste executate | 20 |
| Teste trecute / eșuate | 20 / 0 |
| Durată | 7 ms |
| Decision Coverage | 100% (16/16, analiză de cod) |
| Requirement Coverage | 13/13 cerințe identificate asociate cu teste |

Stub-ul `pontaj_13_log` reține numărul de apeluri și ultima valoare logată. Driverul `verifica` resetează valorile, apelează funcția și verifică prin `EXPECT_EQ`. Au fost folosite clase de echivalență, valori-limită, testare structurală și funcțională.

> [!NOTE]
> Rezultatele de mai sus sunt cele din raportul Tema 2, pe implementarea care tratează cazul n = 1. Acoperirea deciziilor este dedusă din analiza codului, iar cele 13 cerințe sunt identificate din cod, nu verificate față de specificația oficială. T11 și T12 nu separă plafonarea elementului de cea a rezultatului final.

[**Consultă matricea completă T01–T20 și acoperirea →**](docs/tema-2.md)

## Pornire rapidă

Această procedură reproduce retestarea pentru raportarea defectelor pe codul original, nu execuția Google Test din PDF.

**Necesare:** Linux sau WSL, Python 3, GCC cu suport UndefinedBehaviorSanitizer.

Pe Ubuntu / WSL, dependențele se instalează cu `sudo apt install build-essential python3`. Verificarea mediului:

```bash
python3 --version
gcc --version
echo 'int main(void){return 0;}' | gcc -fsanitize=undefined -x c - -o /dev/null && echo "UBSan OK"
```

Rularea suitei:

```bash
git clone https://github.com/rupusu-sudo/TAS-Pontaj-13.git
cd TAS-Pontaj-13
python3 tests/run_tests.py
```

**Rezultat așteptat pe codul original:** 9 PASS și 12 FAIL din 21 de teste funcționale. Eșecurile sunt păstrate intenționat, pentru că demonstrează defectele raportate, nu sunt erori ale suitei.

O nouă rulare scrie rapoartele în `reports/latest/`, fără a modifica dovezile arhivate din `reports/functional/` și `reports/review/`.

## Rezultate

### Retestarea codului original (GCC / Python / UBSan)

<p align="center">
  <a href="reports/summary.txt"><img width="720" src="docs/assets/readme-banner.svg" alt="21 teste funcționale: 9 trecute, 12 eșuate; 14 issue-uri publicate; rata de trecere 42,9%"></a>
</p>

| Suită | Executate | PASS | FAIL |
| :--- | ---: | ---: | ---: |
| Scenarii T01–T20 pe codul original | 20 | 9 | 11 |
| Overflow · T21 | 1 | 0 | 1 |
| **Total funcțional** | **21** | **9** | **12** |
| Revizuire · REV-01–REV-09 | 9 | 0 | 9 |

> [!NOTE]
> Retestarea pe codul original a folosit GCC, Python și UBSan, nu Google Test în Visual Studio. Verificările de revizuire sunt locale și nu constituie o certificare MISRA. Eșecurile sunt așteptate pe implementarea originală.

### Exemplu de defect reprodus

Extras din raportul arhivat T08 (împărțire la zero):

```text
T08 | FAIL
Intrare: n=1; date=1
Așteptat: retur=1; apeluri=1; ultima=1
Comandă: pontaj_test 1 1
Cod ieșire: 1
stderr:
pontaj_13.c:35:25: runtime error: division by zero
```

Cum se citește un raport:

| Câmp | Semnificație |
| :--- | :--- |
| `Intrare` | Parametrii scenariului trimiși driverului |
| `Așteptat` | Valoarea returnată, numărul de apeluri către stub-ul `log` din driverul C și ultima valoare jurnalizată |
| `Comandă` | Comanda exactă, pentru reproducere manuală |
| `stderr` | Mesajul UBSan, cu locul defectului (`fișier:linie:coloană`) |

[Raport BUG-03 →](reports/functional/BUG-03.txt) · [Issue #3 →](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) · [Raport complet →](reports/summary.txt)

## Defecte raportate

| Issue | Defect funcțional | Severitate | Raport |
| :--- | :--- | :--- | :--- |
| [#1](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/1) | Retur incorect pentru n = 0 | Majoră | [BUG-01](reports/functional/BUG-01.txt) |
| [#2](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/2) | Lipsa jurnalizării pentru n negativ | Majoră | [BUG-02](reports/functional/BUG-02.txt) |
| [#3](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) | Împărțire la zero când n = 1 | **Critică** | [BUG-03](reports/functional/BUG-03.txt) |
| [#4](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/4) | Jurnalizare dublă pentru n = 0 | Medie | [BUG-04](reports/functional/BUG-04.txt) |
| [#5](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/5) | Overflow al sumei ponderate | Majoră | [BUG-05](reports/functional/BUG-05.txt) |

<details>
<summary><strong>Vezi și cele 9 observații de revizuire</strong></summary>

<br>

| Issue | Observație | Raport |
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

## Cum funcționează

```mermaid
flowchart LR
    A["<b>Cod C original</b><br/>src/pontaj_13.c<br/>nemodificat"] --> B["<b>Driver + stub</b><br/>driver C<br/>stub log"]
    B --> C["<b>Execuție</b><br/>run_tests.py<br/>GCC + UBSan"]
    C --> D["<b>Rapoarte</b><br/>reports/<br/>summary.txt"]
    D --> E["<b>GitHub Issues</b><br/>#1 – #14"]
```

## Structura proiectului

```text
.
├── src/
│   └── pontaj_13.c        # implementarea originală, fără remedieri
├── tests/
│   ├── run_tests.py       # runner: rulează suita și generează rapoartele
│   └── driver.c           # driver C și stub pentru log
├── reports/
│   ├── README.md          # ghid pentru rapoarte
│   ├── summary.txt        # centralizarea rezultatelor
│   ├── functional/        # BUG-01 … BUG-05
│   ├── review/            # REV-01 … REV-09
│   └── latest/            # generat la fiecare rulare
└── docs/
    ├── methodology.md     # procedura de verificare și limitele ei
    ├── defects.md         # catalogul defectelor
    ├── tema-2.md          # raportul inițial Google Test
    └── assets/            # sigla și bannerul din acest README
```

## Documentație

| Resursă | Conținut |
| :--- | :--- |
| [Source code](src/) | Implementarea originală, fără remedieri |
| [Tema 2](docs/tema-2.md) | Matricea testelor Google Test și acoperirea din PDF |
| [Test suite](tests/) | Driver C și runner Python pentru retestare |
| [Test evidence](reports/) | Rapoarte individuale și centralizare |
| [Defect catalog](docs/defects.md) | Trasabilitate completă a celor 14 probleme |
| [Methodology](docs/methodology.md) | Procedură de verificare și limite |

---

<div align="center">
  <sub>Proiect academic · TAS · Pontaj 13</sub>
</div>

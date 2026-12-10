<p align="center">
  <img src="docs/assets/readme-banner.svg" alt="TAS — Pontaj 13: testare automată, revizuire de cod și raportarea defectelor" width="100%">
</p>

<p align="center">
  <a href="src/pontaj_13.c"><img alt="Limbaj C" src="https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white"></a>
  <a href="tests/run_tests.py"><img alt="Python 3" src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white"></a>
  <a href="docs/methodology.md"><img alt="GCC și UBSan" src="https://img.shields.io/badge/GCC-UBSan-475569?style=flat-square"></a>
  <a href="https://github.com/rupusu-sudo/TAS-Pontaj-13/issues"><img alt="14 issue-uri publicate" src="https://img.shields.io/badge/Issues-14%20publicate-2563EB?style=flat-square&logo=github"></a>
</p>

<p align="center">
  <a href="#rezultatele-testării">Rezultate</a> &nbsp;·&nbsp;
  <a href="#defecte-identificate">Defecte</a> &nbsp;·&nbsp;
  <a href="#structura-proiectului">Structură</a> &nbsp;·&nbsp;
  <a href="#reproducerea-testelor">Rulare</a> &nbsp;·&nbsp;
  <a href="#documentație">Documentație</a>
</p>

---

## Despre proiect

Lucrare de laborator TAS pentru analiza funcției `pontaj_13_proces`. Proiectul reunește revizuirea codului din Tema 1, scenariile de testare din Tema 2 și raportarea problemelor prin GitHub Issues.

**Obiectiv:** identificarea și documentarea defectelor într-un mod reproductibil, cu dovezi automate și trasabilitate între cod, teste și issue-uri.

## Rezultatele testării

<table>
  <tr>
    <td align="center" width="25%"><h2>21</h2>Teste funcționale</td>
    <td align="center" width="25%"><h2>9</h2>Teste trecute</td>
    <td align="center" width="25%"><h2>12</h2>Teste eșuate</td>
    <td align="center" width="25%"><h2>14</h2>Issue-uri publicate</td>
  </tr>
</table>

<p align="center">
  <img alt="9 teste trecute" src="https://img.shields.io/badge/PASS-9%20%2F%2021-238636?style=for-the-badge">
  <img alt="12 teste eșuate" src="https://img.shields.io/badge/FAIL-12%20%2F%2021-CB2431?style=for-the-badge">
</p>

| Grup de verificări | Executate | Trecute | Eșuate |
| :--- | ---: | ---: | ---: |
| Scenarii Tema 2 — T01–T20 | 20 | 9 | 11 |
| Overflow — T21 | 1 | 0 | 1 |
| Compilare și revizuire — REV-01–REV-09 | 9 | 0 | 9 |

> **Context:** rezultatele provin din retestarea codului original cu GCC, Python și UBSan. Eșecurile sunt așteptate pe această implementare. Verificările REV sunt locale și nu constituie o certificare MISRA.

[**Consultă raportul complet al testelor →**](reports/summary.txt)

## Defecte identificate

### Defecte funcționale

| Issue | Descriere | Severitate | Dovadă |
| :--- | :--- | :--- | :--- |
| [#1](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/1) | Retur incorect pentru n = 0 | Majoră | [BUG-01](reports/functional/BUG-01.txt) |
| [#2](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/2) | Lipsa jurnalizării pentru n negativ | Majoră | [BUG-02](reports/functional/BUG-02.txt) |
| [#3](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) | Împărțire la zero când n = 1 | **Critică** | [BUG-03](reports/functional/BUG-03.txt) |
| [#4](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/4) | Jurnalizare dublă pentru n = 0 | Medie | [BUG-04](reports/functional/BUG-04.txt) |
| [#5](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/5) | Overflow al sumei ponderate | Majoră | [BUG-05](reports/functional/BUG-05.txt) |

### Revizuirea codului

Cele 9 observații includ conflictul cu funcția standard `log`, portabilitatea tipurilor, punctele de ieșire, acoladele, codul comentat și convențiile de mentenanță.

[**Catalogul celor 14 probleme și dovezile aferente →**](docs/defects.md) &nbsp;·&nbsp; [Toate issue-urile](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues)

## Structura proiectului

```text
TAS-Pontaj-13/
├── src/
│   └── pontaj_13.c          # Implementarea originală
├── tests/
│   ├── driver.c            # Driver și stub de logare
│   └── run_tests.py        # Execuție automată
├── reports/
│   ├── functional/         # Rapoarte BUG
│   ├── review/             # Rapoarte REV
│   ├── summary.txt         # Rezultate centralizate
│   └── README.md
├── docs/
│   ├── assets/             # Identitate vizuală
│   ├── defects.md          # Catalogul problemelor
│   └── methodology.md      # Metodologie și limite
└── README.md
```

## Reproducerea testelor

**Mediu recomandat:** Linux sau WSL, cu Python 3 și GCC care suportă UndefinedBehaviorSanitizer.

```bash
git clone https://github.com/rupusu-sudo/TAS-Pontaj-13.git
cd TAS-Pontaj-13
python3 tests/run_tests.py
```

Rezultatele noii execuții sunt salvate în `reports/latest/`, fără suprascrierea rapoartelor arhivate. Codul original este păstrat nemodificat pentru reproducerea defectelor.

## Documentație

| Resursă | Conținut |
| :--- | :--- |
| [Metodologia de verificare](docs/methodology.md) | Baza analizei, execuție, interpretare și trasabilitate |
| [Catalogul defectelor](docs/defects.md) | Issue-uri, severități și dovezi individuale |
| [Rapoarte de testare](reports/README.md) | Rezultate arhivate și instrucțiuni |
| [GitHub Issues](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues) | Descriere, reproducere, impact și raport automat pentru fiecare problemă |

---

<p align="center">
  <strong>TAS · Pontaj 13</strong><br>
  Temele 1 &amp; 2 — Revizuire de cod, testare automată și defect tracking
</p>

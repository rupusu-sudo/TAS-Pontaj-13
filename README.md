# Pontaj 13
**TAS · Temele 1 și 2**

![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white)
![Google Test](https://img.shields.io/badge/Google_Test-4285F4?style=flat-square&logo=google&logoColor=white)
![Visual Studio](https://img.shields.io/badge/Visual_Studio-5C2D91?style=flat-square)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
[![Issues](https://img.shields.io/badge/Issues-14-59636e?style=flat-square&logo=github&logoColor=white)](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues)

Revizuirea codului, testarea automată și raportarea defectelor funcției `pontaj_13_proces`.

[Rezultate](#rezultate) · [Defecte](#defecte-raportate) · [Rulare](#rularea-testelor) · [Documentație](#documentație)

## Rezultate

| | Tema 2 | Retestare |
| :--- | :--- | :--- |
| Implementare | Refactorizată | Originală |
| Mediu | Visual Studio / Google Test | GCC / Python / UBSan |
| Teste | 20 | 21 |
| PASS | **20** | **9** |
| FAIL | **0** | **12** |
| Durată | 7 ms | — |

```text
Tema 2       [####################] 20/20 PASS
Retestare    [#########------------]  9/21 PASS
```

Decision Coverage: 16/16 (analiza codului). Requirement Coverage: 13/13 cerințe identificate cu teste asociate. Retestarea include T21, un caz suplimentar de overflow.

## Defecte raportate

| Issue | Defect | Severitate | Raport |
| :--- | :--- | :--- | :--- |
| [#1](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/1) | Retur incorect pentru n = 0 | Majoră | [BUG-01](reports/functional/BUG-01.txt) |
| [#2](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/2) | Lipsa logării pentru n negativ | Majoră | [BUG-02](reports/functional/BUG-02.txt) |
| [#3](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) | Împărțire la zero pentru n = 1 | **Critică** | [BUG-03](reports/functional/BUG-03.txt) |
| [#4](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/4) | Logare dublă pentru n = 0 | Medie | [BUG-04](reports/functional/BUG-04.txt) |
| [#5](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/5) | Overflow al sumei ponderate | Majoră | [BUG-05](reports/functional/BUG-05.txt) |

**14 issue-uri:** 5 defecte funcționale și 9 observații de revizuire. Verificările de revizuire sunt locale, nu o certificare MISRA.

[Toate issue-urile](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues) · [Catalog și rapoarte individuale](docs/defects.md)

## Rularea testelor

Retestarea codului original necesită Python 3 și GCC cu UBSan (Linux / WSL).

```bash
git clone https://github.com/rupusu-sudo/TAS-Pontaj-13.git
cd TAS-Pontaj-13
python3 tests/run_tests.py
```

Rezultatele noi sunt salvate în `reports/latest/`, fără a modifica dovezile arhivate.

## Structura proiectului

```text
src/       Codul original
tests/     Driver C și runner Python
reports/   Dovezi de testare
docs/      Metodologie și catalogul defectelor
```

## Documentație

- [Tema 2 — scenarii și coverage](docs/tema-2.md)
- [Metodologia de verificare](docs/methodology.md)
- [Raportul complet al retestării](reports/summary.txt)

---

Autor: [@rupusu-sudo](https://github.com/rupusu-sudo)

# TAS – Pontaj 13

Proiect de laborator pentru revizuirea codului, testarea automată și raportarea defectelor funcției `pontaj_13_proces`.

## Rezultatele testării

| Implementare | Mediu de testare | Teste | PASS | FAIL |
| --- | --- | ---: | ---: | ---: |
| Refactorizată (Tema 2) | Visual Studio / Google Test | 20 | 20 | 0 |
| Originală | GCC / Python / UBSan | 21 | 9 | 12 |

În Tema 2, testele au durat 7 ms. Decision Coverage: 16/16 (100%, prin analiza codului); 13/13 cerințe identificate au teste asociate.

Retestarea codului original include scenariile T01–T20 și un test suplimentar pentru overflow.

## Defecte raportate

| Issue | Problemă | Severitate |
| --- | --- | --- |
| [#1](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/1) | Retur incorect pentru n = 0 | Majoră |
| [#2](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/2) | Lipsa logării pentru n negativ | Majoră |
| [#3](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) | Împărțire la zero pentru n = 1 | Critică |
| [#4](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/4) | Logare dublă pentru n = 0 | Medie |
| [#5](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/5) | Overflow al sumei ponderate | Majoră |

Alte 9 issue-uri documentează observațiile de revizuire din Tema 1. Fiecare dintre cele 14 issue-uri conține pașii de reproducere, impactul și linkul către raportul automat. Verificările de revizuire sunt locale, nu o certificare MISRA.

[Toate issue-urile](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues) · [Catalogul defectelor și rapoartele individuale](docs/defects.md)

## Rularea testelor

Pentru retestarea codului original sunt necesare Python 3 și GCC cu UBSan (Linux sau WSL).

```bash
git clone https://github.com/rupusu-sudo/TAS-Pontaj-13.git
cd TAS-Pontaj-13
python3 tests/run_tests.py
```

Rezultatele sunt salvate în `reports/latest/`. Codul original și rapoartele arhivate rămân nemodificate.

## Documentație

- [Tema 2 – scenarii de test și coverage](docs/tema-2.md)
- [Metodologia de verificare](docs/methodology.md)
- [Raportul complet al retestării](reports/summary.txt)
- [Cod sursă](src/) și [teste](tests/)

**Autor:** [@rupusu-sudo](https://github.com/rupusu-sudo)

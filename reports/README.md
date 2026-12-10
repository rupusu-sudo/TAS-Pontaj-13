# Rapoarte de testare

## Execuție arhivată

| Grup | Rezultat |
| --- | --- |
| T01–T20 | 9 PASS, 11 FAIL |
| T21 | FAIL |
| REV-01–REV-09 | 9 verificări eșuate |

- [Rezultatul complet al testelor funcționale](summary.txt)
- [Rapoarte individuale BUG](functional/)
- [Rapoarte individuale REV](review/)

Fișierele păstrează rezultatele execuției inițiale pe codul original. Calea sursei din diagnostice reflectă organizarea de la momentul rulării. Pentru o execuție nouă, rulează `python3 tests/run_tests.py` din rădăcina proiectului; rezultatele sunt scrise în `reports/latest/` (neversionat).

Pentru context, consultă [metodologia](../docs/methodology.md) și [catalogul defectelor](../docs/defects.md).

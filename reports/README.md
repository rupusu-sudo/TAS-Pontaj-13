# Rapoarte de testare

## Tema 2 — execuția inițială din Visual Studio

Conform PDF-ului: Google Test, 20/20 teste trecute, 0 eșuate, 7 ms. Vezi [raportul Tema 2 și matricea de acoperire](../docs/tema-2.md). Aceste rezultate nu provin din rularea scriptului Python.

## Retestarea codului original — execuție arhivată

| Grup | Rezultat |
| --- | --- |
| T01–T20 pe codul original | 9 PASS, 11 FAIL |
| T21 | FAIL |
| REV-01–REV-09 | 9 verificări eșuate |

- [Rezultatul complet al testelor funcționale](summary.txt)
- [Rapoarte individuale BUG](functional/)
- [Rapoarte individuale REV](review/)

Fișierele păstrează rezultatele retestării pe codul original pentru raportarea defectelor. Calea sursei din diagnostice reflectă organizarea de la momentul rulării. Pentru o execuție nouă, rulează `python3 tests/run_tests.py` din rădăcina proiectului; rezultatele sunt scrise în `reports/latest/` (neversionat).

Pentru context, consultă [metodologia](../docs/methodology.md) și [catalogul defectelor](../docs/defects.md).

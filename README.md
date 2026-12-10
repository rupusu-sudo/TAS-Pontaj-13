# TAS · Pontaj 13

**Raportarea defectelor | Temele 1 și 2**

Analiza implementării originale a funcției `pontaj_13_proces`, testarea automată și urmărirea problemelor prin GitHub Issues.

[Vezi issue-urile](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues) · [Rezultatele testelor](reports/README.md) · [Catalogul defectelor](docs/defects.md)

## Rezultate

| Teste funcționale | Trecute | Eșuate | Issue-uri publicate |
| ---: | ---: | ---: | ---: |
| 21 | 9 | 12 | 14 |

Cele 21 de teste includ cele 20 de scenarii reconstruite din Tema 2 și un caz suplimentar pentru overflow. Separat, 9 verificări de compilare și de cod au semnalat probleme.

## Organizarea proiectului

```text
src/           Implementarea originală C
tests/         Driver, stub și runner Python
reports/       Rapoarte automate arhivate
docs/          Catalogul problemelor și metodologia
README.md      Prezentarea proiectului
```

## Reproducerea testelor

**Cerințe:** Python 3 și GCC cu UndefinedBehaviorSanitizer (UBSan), pe Linux sau WSL.

```bash
git clone https://github.com/rupusu-sudo/TAS-Pontaj-13.git
cd TAS-Pontaj-13
python3 tests/run_tests.py
```

Rezultatele unei noi rulări sunt salvate în `reports/latest/`, fără a suprascrie dovezile arhivate. Eșecurile sunt așteptate pe codul original.

## Raportarea problemelor

Fiecare issue include descrierea, pașii de reproducere, rezultatul așteptat și obținut, impactul, severitatea propusă și raportul automat aferent.

- [5 defecte funcționale](docs/defects.md#defecte-funcționale)
- [9 observații de revizuire](docs/defects.md#observații-de-revizuire)

Metodologia și limitele verificărilor sunt descrise în [documentație](docs/methodology.md).

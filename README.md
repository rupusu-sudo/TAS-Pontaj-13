# TAS — Pontaj 13

Raportarea defectelor identificate la Tema 1 (revizuire de cod MISRA-C:2004) și Tema 2 (testare automată).

## Rezultate pe implementarea originală

| Verificare | Executate | Trecute | Eșuate |
|---|---:|---:|---:|
| Teste funcționale T01–T20 | 20 | 9 | 11 |
| Test suplimentar T21 (overflow) | 1 | 0 | 1 |
| Verificări de revizuire REV-01–REV-09 | 9 | 0 | 9 |

**Total planificat: 14 issue-uri** — 5 defecte funcționale și 9 observații de revizuire (inclusiv un conflict de compilare).

## Structură

- [Cod original](pontaj_13.c) — implementarea analizată, fără remedieri.
- [Driver C](driver.c) — stub pentru log și apelarea funcției.
- [Runner Python](ruleaza.py) — execută testele separat și generează rapoarte.
- [Rapoarte individuale](rapoarte/) — dovezi pentru fiecare issue.
- [Raport complet](rapoarte/Toate_testele.txt) — T01–T21.
- [Catalogul problemelor](docs/Issue-uri_GitHub.md).
- [GitHub Issues](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues) — urmărirea defectelor.

## Reproducere

Necesare: Python 3 și GCC cu suport UndefinedBehaviorSanitizer (UBSan), preferabil Linux sau WSL.

```bash
git clone https://github.com/rupusu-sudo/TAS-Pontaj-13.git
cd TAS-Pontaj-13
python3 ruleaza.py
```

Testele T01–T20 sunt reconstruite din tabelul Tema 2. Raportul inițial al Temei 2 arată 20/20 teste trecute pe implementarea refactorizată; aici se testează implementarea originală. Execuția arhivată a folosit GCC 14.2, Python și UBSan, nu Google Test/Visual Studio.

Verificările REV sunt probe de compilare și verificări statice locale, nu o certificare MISRA. Tema 1 menționează 15 probleme în rezumat, dar matricea conține 11 poziții documentate; acestea sunt acoperite, cu efectele funcționale separate și testul suplimentar de overflow. BUG-01 și BUG-04 au aceeași cauză. T05 confirmă că pointerul nul cu n pozitiv este deja tratat corect.

## Convenția de raportare

Fiecare issue are identificator local, severitate propusă, descriere, pași de reproducere, rezultat așteptat și obținut, impact și trimitere la raportul automat. Observațiile de stil sunt distincte de defectele funcționale.

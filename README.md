# TAS — Pontaj 13

Raportarea defectelor identificate la Tema 1 (revizuire de cod MISRA-C:2004) și Tema 2 (testare automată).

## Rezultate pe implementarea originală

| Verificare | Executate | Trecute | Eșuate |
|---|---:|---:|---:|
| Teste funcționale T01–T20 | 20 | 9 | 11 |
| Test suplimentar T21 (overflow) | 1 | 0 | 1 |
| Verificări de revizuire REV-01–REV-09 | 9 | 0 | 9 |

**Total publicat: 14 issue-uri** — 5 defecte funcționale și 9 observații de revizuire (inclusiv un conflict de compilare).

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

## Indexul issue-urilor publicate

| Issue | Identificator | Problemă | Raport |
|---|---|---|---|
| [#1](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/1) | BUG-01 | Retur incorect pentru n = 0 | [TXT](rapoarte/BUG-01.txt) |
| [#2](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/2) | BUG-02 | Lipsa jurnalizării pentru n negativ | [TXT](rapoarte/BUG-02.txt) |
| [#3](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) | BUG-03 | Împărțire la zero când n = 1 | [TXT](rapoarte/BUG-03.txt) |
| [#4](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/4) | BUG-04 | Jurnalizare dublă pentru n = 0 | [TXT](rapoarte/BUG-04.txt) |
| [#5](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/5) | BUG-05 | Overflow al sumei ponderate | [TXT](rapoarte/BUG-05.txt) |
| [#6](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/6) | REV-01 | Conflict cu log din biblioteca standard | [TXT](rapoarte/REV-01.txt) |
| [#7](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/7) | REV-02 | Tipuri întregi fără dimensiune explicită | [TXT](rapoarte/REV-02.txt) |
| [#8](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/8) | REV-03 | Puncte multiple de ieșire | [TXT](rapoarte/REV-03.txt) |
| [#9](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/9) | REV-04 | Instrucțiuni condiționale fără acolade | [TXT](rapoarte/REV-04.txt) |
| [#10](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/10) | REV-05 | Cod comentat | [TXT](rapoarte/REV-05.txt) |
| [#11](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/11) | REV-06 | Buclă while în loc de for | [TXT](rapoarte/REV-06.txt) |
| [#12](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/12) | REV-07 | Pointer comparat cu 0 | [TXT](rapoarte/REV-07.txt) |
| [#13](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/13) | REV-08 | Numere magice | [TXT](rapoarte/REV-08.txt) |
| [#14](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/14) | REV-09 | Lipsa interfeței publice | [TXT](rapoarte/REV-09.txt) |

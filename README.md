<div align="center">
  <img src="docs/assets/pontaj-mark.svg" width="104" alt="Pontaj 13 QA">

  <h1>Pontaj 13</h1>
  <p><strong>Un cod C, 21 de scenarii de test, 14 probleme documentate</strong></p>
  <p>Revizuire de cod, testare automată și raportarea defectelor funcției <code>pontaj_13_proces</code>.<br>Proiect de laborator TAS · Temele 1 și 2</p>

  <a href="src/pontaj_13.c"><img alt="C" src="https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white"></a>
  <a href="tests/run_tests.py"><img alt="Python 3" src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white"></a>
  <a href="docs/methodology.md"><img alt="GCC și UBSan" src="https://img.shields.io/badge/GCC-UBSan-475569?style=flat-square"></a>
  <a href="https://github.com/rupusu-sudo/TAS-Pontaj-13/issues"><img alt="14 issue-uri publicate" src="https://img.shields.io/badge/Issues-14%20publicate-0e7490?style=flat-square&logo=github&logoColor=white"></a>

  <p>
    <a href="#pe-scurt">Pe scurt</a> ·
    <a href="#cum-se-citesc-cifrele">Cifrele</a> ·
    <a href="#pornire-rapidă">Pornire rapidă</a> ·
    <a href="#defecte-raportate">Defecte</a> ·
    <a href="#structura-proiectului">Structură</a> ·
    <a href="docs/defects.md">Catalogul defectelor</a>
  </p>
</div>

<p align="center">
  <img width="900" src="docs/assets/readme-banner.svg" alt="21 de scenarii funcționale: 9 conforme și 12 neconforme, grupate în 5 defecte. 9 verificări de revizuire dau 9 observații. Total: 14 issue-uri publicate.">
</p>

---

## Pe scurt

Lucrarea are o singură regulă: **codul din `src/` nu se modifică**. Scopul nu este să-l repare, ci să arate, cu dovezi care se pot reproduce, ce nu respectă. Pornind de la același cod, proiectul folosește două metode independente, care se completează:

|  | Testare funcțională · Tema 2 | Revizuire de cod · Tema 1 |
| :--- | :--- | :--- |
| **Întrebarea** | Face codul ce trebuie? | Este scris sigur și ușor de întreținut? |
| **Metoda** | Driver C și stub pentru `pontaj_13_log`, rulate cu GCC și UBSan | Revizuire MISRA-C:2004 și analiză de structură |
| **Rezultat** | 21 de scenarii: 9 conforme, 12 neconforme | 9 abateri confirmate |
| **Se raportează ca** | 5 defecte · `BUG-01` … `BUG-05` | 9 observații · `REV-01` … `REV-09` |

Împreună dau **14 issue-uri publicate** pe GitHub. Fiecare are descriere, pași de reproducere, impact la nivel de aplicație și raportul automat atașat.

<table>
<tr>
<td width="50%" valign="top">

**Tema 1 · Code review**

Revizuire MISRA-C:2004, analiză de structură și riscuri de implementare.

[Metodologia →](docs/methodology.md)

</td>
<td width="50%" valign="top">

**Tema 2 · Test automation**

Scenarii funcționale, driver C, stub pentru log și retestare cu UBSan.

[Rapoartele →](reports/README.md)

</td>
</tr>
</table>

## Cum se citesc cifrele

| Suită | Scenarii | Conforme | Neconforme |
| :--- | ---: | ---: | ---: |
| Tema 2 · T01–T20 | 20 | 9 | 11 |
| Overflow · T21 | 1 | 0 | 1 |
| **Total funcțional** | **21** | **9** | **12** |

La revizuire (REV-01–REV-09) nu există scenarii conforme sau neconforme, pentru că nu se rulează cod: fiecare dintre cele 9 verificări a găsit câte o abatere.

Patru întrebări apar de obicei când se văd cifrele:

- **De ce 12 scenarii neconforme, dar doar 5 defecte?** Un scenariu eșuat arată un simptom, iar defectul este cauza lui. Mai multe scenarii pot porni din aceeași cauză, așa că eșecurile se grupează. Trasabilitatea test → defect → issue este în [catalogul defectelor](docs/defects.md).
- **De ce rata de trecere este doar 42,9%?** Cifra descrie codul testat, nu calitatea proiectului. Un cod conform cu cerințele ar trece toate cele 21 de scenarii. Rezultatul proiectului este ce a fost detectat și documentat.
- **De ce nu este reparat codul?** Pentru că livrabilul este raportarea. Un cod reparat nu mai poate reproduce defectele, deci ar șterge exact dovezile din `reports/`.
- **De ce revizuirea nu are PASS/FAIL?** Ea compară codul cu reguli de scriere și cu bune practici de structură, nu cu un comportament așteptat. Fiecare abatere devine o observație, una la una.

> [!NOTE]
> Retestarea pe codul original a folosit GCC, Python și UBSan, nu Google Test în Visual Studio. Verificările de revizuire sunt locale și nu constituie o certificare MISRA. UBSan semnalează comportament nedefinit doar pe căile executate, deci lipsa unui avertisment nu este dovadă de corectitudine.

## Pornire rapidă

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

**Rezultat așteptat pe codul original:** 9 conforme și 12 neconforme din 21 de scenarii. O nouă rulare scrie rapoartele în `reports/latest/`, fără a modifica dovezile arhivate din `reports/functional/` și `reports/review/`.

## De la test la issue

Fiecare problemă urmează același drum, de la codul original la issue:

```mermaid
flowchart LR
    A["<b>Cod C original</b><br/>src/pontaj_13.c<br/>nemodificat"] --> B["<b>Driver + stub</b><br/>driver C<br/>stub pontaj_13_log"]
    B --> C["<b>Execuție</b><br/>run_tests.py<br/>GCC + UBSan"]
    C --> D["<b>Rapoarte</b><br/>reports/<br/>summary.txt"]
    D --> E["<b>GitHub Issues</b><br/>#1 – #14"]
```

Exemplu complet, pentru defectul critic **BUG-03**:

| Pas | Ce se întâmplă | Dovada |
| :--- | :--- | :--- |
| **1 · Scenariu** | T08 apelează funcția cu `n = 1` | `pontaj_test 1 1` |
| **2 · Observație** | UBSan semnalează la rulare o împărțire la zero | `pontaj_13.c:35:25: runtime error: division by zero` |
| **3 · Defect** | Se înregistrează ca BUG-03, severitate critică | [reports/functional/BUG-03.txt](reports/functional/BUG-03.txt) |
| **4 · Issue** | Se publică cu pași de reproducere, impact și raport atașat | [Issue #3](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) |

Raportul arhivat al scenariului T08, așa cum apare în repository:

```text
T08 | FAIL
Intrare: n=1; date=1
Așteptat: retur=1; apeluri=1; ultima=1
Comandă: pontaj_test 1 1
Cod ieșire: 1
stderr:
pontaj_13.c:35:25: runtime error: division by zero
```

| Câmp | Semnificație |
| :--- | :--- |
| `Intrare` | Parametrii scenariului trimiși driverului |
| `Așteptat` | Valoarea returnată, numărul de apeluri către stub-ul `pontaj_13_log` și ultima valoare jurnalizată |
| `Comandă` | Comanda exactă, pentru reproducere manuală |
| `stderr` | Mesajul UBSan, cu locul defectului (`fișier:linie:coloană`) |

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

## Structura proiectului

```text
.
├── src/
│   └── pontaj_13.c        # implementarea originală, fără remedieri
├── tests/
│   ├── run_tests.py       # runner: rulează suita și generează rapoartele
│   └── …                  # driver C și stub pentru pontaj_13_log
├── reports/
│   ├── README.md          # ghid pentru rapoarte
│   ├── summary.txt        # centralizarea rezultatelor
│   ├── functional/        # BUG-01 … BUG-05
│   ├── review/            # REV-01 … REV-09
│   └── latest/            # generat la fiecare rulare
└── docs/
    ├── methodology.md     # procedura de verificare și limitele ei
    ├── defects.md         # catalogul defectelor
    └── assets/            # sigla și bannerul din acest README
```

| Resursă | Conținut |
| :--- | :--- |
| [Source code](src/) | Implementarea originală, fără remedieri |
| [Test suite](tests/) | Driver C și runner Python |
| [Test evidence](reports/) | Rapoarte individuale și centralizare |
| [Defect catalog](docs/defects.md) | Trasabilitate completă a celor 14 probleme |
| [Methodology](docs/methodology.md) | Procedură de verificare și limite |

---

<div align="center">
  <sub>Proiect academic · TAS · Pontaj 13</sub>
</div>

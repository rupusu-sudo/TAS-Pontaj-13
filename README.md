<div align="center">

  <img src="docs/assets/logo.svg" width="96" height="96" alt="Pontaj 13">

  <h1>Pontaj 13</h1>

  <p><strong>Un cod C, 21 de scenarii de test, 14 probleme documentate.</strong></p>

  <p>
    Revizuire de cod, testare automată și raportarea defectelor funcției <code>pontaj_13_proces</code>.<br>
    Proiect de laborator TAS · Temele 1 și 2
  </p>

  <p>
    <img alt="C" src="https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white">
    <img alt="Python 3" src="https://img.shields.io/badge/Python_3-3776AB?style=flat-square&logo=python&logoColor=white">
    <img alt="GCC și UBSan" src="https://img.shields.io/badge/GCC_%2B_UBSan-475569?style=flat-square">
    <img alt="9 scenarii conforme" src="https://img.shields.io/badge/conforme-9-2ea043?style=flat-square">
    <img alt="12 scenarii neconforme" src="https://img.shields.io/badge/neconforme-12-cf222e?style=flat-square">
    <a href="https://github.com/rupusu-sudo/TAS-Pontaj-13/issues"><img alt="14 issue-uri publicate" src="https://img.shields.io/badge/issue--uri-14_publicate-0969da?style=flat-square&logo=github&logoColor=white"></a>
  </p>

  <p>
    <a href="#pornire-rapida"><strong>Pornire rapidă</strong></a> ·
    <a href="#rezultate"><strong>Rezultate</strong></a> ·
    <a href="#defecte"><strong>Defecte</strong></a> ·
    <a href="docs/methodology.md"><strong>Metodologie</strong></a> ·
    <a href="https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/new"><strong>Raportează o problemă</strong></a>
  </p>

</div>

---

> [!CAUTION]
> **Verdict: codul original nu trece verificarea.** 12 din 21 de scenarii sunt neconforme, iar unul dintre defecte este critic.
>
> <img src="docs/assets/icons/sev-critical.svg" width="14" height="14" alt=""> 1 critică &nbsp;·&nbsp; <img src="docs/assets/icons/sev-major.svg" width="14" height="14" alt=""> 3 majore &nbsp;·&nbsp; <img src="docs/assets/icons/sev-medium.svg" width="14" height="14" alt=""> 1 medie &nbsp;·&nbsp; <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> 9 observații de revizuire

O singură comandă pune în evidență o împărțire la zero. Extras din raportul arhivat al scenariului T08:

```diff
- T08 | FAIL
- Comandă: pontaj_test 1 1
- pontaj_13.c:35:25: runtime error: division by zero
```

<details>
<summary><strong>Cuprins</strong></summary>

1. [Pe scurt](#pe-scurt)
2. [Caracteristici](#caracteristici)
3. [Pornire rapidă](#pornire-rapida)
4. [Rezultate](#rezultate)
5. [Cum funcționează](#cum-functioneaza)
6. [Defecte raportate](#defecte)
7. [Limite](#limite)
8. [Structura proiectului](#structura)
9. [Autor](#autor)

</details>

<a id="pe-scurt"></a>
## <img src="docs/assets/icons/summary.svg" width="24" height="24" align="absmiddle" alt=""> Pe scurt

> [!IMPORTANT]
> **Codul din `src/` nu se modifică.** Scopul lucrării nu este să-l repare, ci să arate, cu dovezi care se pot reproduce, ce nu respectă.

Pornind de la același cod, proiectul folosește două metode independente, care se completează.

|  | Testare funcțională · Tema 2 | Revizuire de cod · Tema 1 |
| :--- | :--- | :--- |
| **Întrebarea** | Face codul ce trebuie? | Este scris sigur și ușor de întreținut? |
| **Metoda** | Driver C și stub pentru `pontaj_13_log`, rulate cu GCC și UBSan | Revizuire MISRA-C:2004 și analiză de structură |
| **Rezultat** | 21 de scenarii: 9 conforme, 12 neconforme | 9 abateri confirmate |
| **Se raportează ca** | 5 defecte · `BUG-01` … `BUG-05` | 9 observații · `REV-01` … `REV-09` |
| **Mai mult** | [Rapoartele](reports/README.md) | [Metodologia](docs/methodology.md) |

Fiecare issue are descriere, pași de reproducere, impact la nivel de aplicație și raportul automat atașat.

<a id="caracteristici"></a>
## <img src="docs/assets/icons/trace.svg" width="24" height="24" align="absmiddle" alt=""> Caracteristici

<table>
<tr>
<td align="center" width="25%"><img src="docs/assets/icons/repeat.svg" width="32" height="32" alt=""><br><strong>Reproductibil</strong><br>O comandă rulează suita și regenerează rapoartele.</td>
<td align="center" width="25%"><img src="docs/assets/icons/trace.svg" width="32" height="32" alt=""><br><strong>Trasabil</strong><br>De la scenariu la defect și la issue, cu raport atașat.</td>
<td align="center" width="25%"><img src="docs/assets/icons/lock.svg" width="32" height="32" alt=""><br><strong>Cod intact</strong><br><code>src/</code> rămâne neschimbat, deci dovezile se pot reproduce oricând.</td>
<td align="center" width="25%"><img src="docs/assets/icons/terminal.svg" width="32" height="32" alt=""><br><strong>Fără IDE</strong><br>Doar Python 3, GCC și UBSan, pe Linux sau WSL.</td>
</tr>
</table>

<a id="pornire-rapida"></a>
## <img src="docs/assets/icons/bolt.svg" width="24" height="24" align="absmiddle" alt=""> Pornire rapidă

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

> [!TIP]
> **Rezultat așteptat pe codul original:** <img src="docs/assets/icons/pass.svg" width="14" height="14" alt=""> 9 conforme și <img src="docs/assets/icons/fail.svg" width="14" height="14" alt=""> 12 neconforme din 21 de scenarii. O nouă rulare scrie rapoartele în `reports/latest/`, fără a modifica dovezile arhivate din `reports/functional/` și `reports/review/`.

<a id="rezultate"></a>
## <img src="docs/assets/icons/chart.svg" width="24" height="24" align="absmiddle" alt=""> Rezultate

Drumul de la numere la issue-uri:

```diff
@@ FUNCȚIONAL · Tema 2 @@
  21 scenarii executate
+  9 conforme
- 12 neconforme  ──►  grupate în 5 defecte  (BUG-01 … BUG-05)

@@ REVIZUIRE · Tema 1 @@
   9 verificări efectuate
-  9 abateri confirmate  ──►  9 observații  (REV-01 … REV-09)

@@ REZULTAT @@
  5 defecte + 9 observații  =  14 issue-uri publicate (#1 – #14)
```

| Suită | Scenarii | <img src="docs/assets/icons/pass.svg" width="14" height="14" alt=""> Conforme | <img src="docs/assets/icons/fail.svg" width="14" height="14" alt=""> Neconforme |
| :--- | ---: | ---: | ---: |
| Tema 2 · T01–T20 | 20 | 9 | 11 |
| Overflow · T21 | 1 | 0 | 1 |
| **Total funcțional** | **21** | **9** | **12** |

La revizuire (REV-01–REV-09) nu există scenarii conforme sau neconforme, pentru că nu se rulează cod: fiecare dintre cele 9 verificări a găsit câte o abatere.

### Cum se citesc cifrele

- **De ce 12 scenarii neconforme, dar doar 5 defecte?** Un scenariu eșuat arată un simptom, iar defectul este cauza lui. Mai multe scenarii pot porni din aceeași cauză, așa că eșecurile se grupează. Trasabilitatea test → defect → issue este în [catalogul defectelor](docs/defects.md).
- **De ce rata de trecere este doar 42,9%?** Cifra descrie codul testat, nu calitatea proiectului. Un cod conform cu cerințele ar trece toate cele 21 de scenarii. Rezultatul proiectului este ce a fost detectat și documentat.
- **De ce nu este reparat codul?** Pentru că livrabilul este raportarea. Un cod reparat nu mai poate reproduce defectele, deci ar șterge exact dovezile din `reports/`.
- **De ce revizuirea nu are PASS/FAIL?** Ea compară codul cu reguli de scriere și cu bune practici de structură, nu cu un comportament așteptat. Fiecare abatere devine o observație, una la una.
- **De ce GCC și UBSan?** UBSan localizează comportamentul nedefinit la fișier, linie și coloană (vezi BUG-03), iar rularea din linia de comandă se poate reproduce fără IDE.

<a id="cum-functioneaza"></a>
## <img src="docs/assets/icons/flow.svg" width="24" height="24" align="absmiddle" alt=""> Cum funcționează

Fiecare problemă urmează același drum:

```text
src/pontaj_13.c  →  driver C + stub  →  run_tests.py (GCC + UBSan)  →  reports/  →  GitHub Issues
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

<a id="defecte"></a>
## <img src="docs/assets/icons/bug.svg" width="24" height="24" align="absmiddle" alt=""> Defecte raportate

<img src="docs/assets/icons/sev-critical.svg" width="14" height="14" alt=""> critică &nbsp;·&nbsp; <img src="docs/assets/icons/sev-major.svg" width="14" height="14" alt=""> majoră &nbsp;·&nbsp; <img src="docs/assets/icons/sev-medium.svg" width="14" height="14" alt=""> medie &nbsp;·&nbsp; <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> observație de revizuire

| Issue | Defect funcțional | Severitate | Raport |
| :--- | :--- | :--- | :--- |
| [#1](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/1) | Retur incorect pentru n = 0 | <img src="docs/assets/icons/sev-major.svg" width="14" height="14" alt=""> Majoră | [BUG-01](reports/functional/BUG-01.txt) |
| [#2](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/2) | Lipsa jurnalizării pentru n negativ | <img src="docs/assets/icons/sev-major.svg" width="14" height="14" alt=""> Majoră | [BUG-02](reports/functional/BUG-02.txt) |
| [#3](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/3) | Împărțire la zero când n = 1 | <img src="docs/assets/icons/sev-critical.svg" width="14" height="14" alt=""> **Critică** | [BUG-03](reports/functional/BUG-03.txt) |
| [#4](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/4) | Jurnalizare dublă pentru n = 0 | <img src="docs/assets/icons/sev-medium.svg" width="14" height="14" alt=""> Medie | [BUG-04](reports/functional/BUG-04.txt) |
| [#5](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/5) | Overflow al sumei ponderate | <img src="docs/assets/icons/sev-major.svg" width="14" height="14" alt=""> Majoră | [BUG-05](reports/functional/BUG-05.txt) |

### <img src="docs/assets/icons/code.svg" width="22" height="22" align="absmiddle" alt=""> Observații de revizuire

| Issue | Observație | Raport |
| :--- | :--- | :--- |
| <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> [#6](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/6) | Conflict cu log din biblioteca standard | [REV-01](reports/review/REV-01.txt) |
| <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> [#7](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/7) | Tipuri fără dimensiune explicită | [REV-02](reports/review/REV-02.txt) |
| <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> [#8](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/8) | Puncte multiple de ieșire | [REV-03](reports/review/REV-03.txt) |
| <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> [#9](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/9) | Lipsa acoladelor | [REV-04](reports/review/REV-04.txt) |
| <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> [#10](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/10) | Cod comentat | [REV-05](reports/review/REV-05.txt) |
| <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> [#11](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/11) | Buclă while în loc de for | [REV-06](reports/review/REV-06.txt) |
| <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> [#12](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/12) | Pointer comparat cu 0 | [REV-07](reports/review/REV-07.txt) |
| <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> [#13](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/13) | Numere magice | [REV-08](reports/review/REV-08.txt) |
| <img src="docs/assets/icons/sev-review.svg" width="14" height="14" alt=""> [#14](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/14) | Lipsa interfeței publice | [REV-09](reports/review/REV-09.txt) |

<a id="limite"></a>
## <img src="docs/assets/icons/warning.svg" width="24" height="24" align="absmiddle" alt=""> Limite

> [!WARNING]
> - Retestarea pe codul original a folosit GCC, Python și UBSan, nu Google Test în Visual Studio.
> - Verificările de revizuire sunt locale și nu constituie o certificare MISRA.
> - UBSan semnalează comportament nedefinit doar pe căile executate, deci lipsa unui avertisment nu este dovadă de corectitudine.

<a id="structura"></a>
## <img src="docs/assets/icons/tree.svg" width="24" height="24" align="absmiddle" alt=""> Structura proiectului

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
    ├── defects.md         # catalogul defectelor, cu trasabilitate completă
    └── assets/            # logo și iconițe
```

<a id="autor"></a>
## <img src="docs/assets/icons/user.svg" width="24" height="24" align="absmiddle" alt=""> Autor

Realizat de [@rupusu-sudo](https://github.com/rupusu-sudo). Observațiile și întrebările se pot trimite ca [issue](https://github.com/rupusu-sudo/TAS-Pontaj-13/issues/new).

---

<div align="center">
  <sub>Proiect academic · TAS · Pontaj 13</sub>
</div>

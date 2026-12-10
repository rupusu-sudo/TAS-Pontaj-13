# Tema 2 — TAS

Documentație transcrisă și structurată după raportul „Tema2 - Tema2.pdf” (3 pagini). Această secțiune descrie testarea inițială din Visual Studio, nu retestarea ulterioară a codului original.

## 1. Ce am realizat

20 de teste automate în Google Test, folosind Visual Studio. Funcția `pontaj_13_proces` a fost verificată pentru date valide și invalide, rezultatul returnat și valoarea logată.

Implementarea testată validează n și pointerul date, limitează elementele la intervalul [0, 48], calculează suma ponderată și împarte la n - 1 numai dacă n > 1. Rezultatul final este plafonat la 48.

## 2. Stub și driver

Stub-ul `pontaj_13_log` memorează numărul de apeluri și ultima valoare logată. Driverul `verifica` resetează valorile, apelează funcția și verifică rezultatele prin `EXPECT_EQ`.

## 3. Testele realizate

| Test | Date de intrare | Retur | Log: apeluri / valoare | Ce verifică |
| --- | --- | ---: | --- | --- |
| T01 | n = -1; [5] | -1 | 1 / -1 | Limită n |
| T02 | n = -2; NULL | -1 | 1 / -1 | Prioritatea erorilor |
| T03 | n = 0; NULL | -3 | 1 / 0 | Limită n, NULL |
| T04 | n = 0; [5] | -3 | 1 / 0 | Limită n |
| T05 | n = 2; NULL | -2 | 0 / — | Pointer NULL |
| T06 | [-1] | 0 | 1 / 0 | Valoare negativă |
| T07 | [0] | 0 | 1 / 0 | Valoare zero |
| T08 | [1] | 1 | 1 / 1 | Valoare unu |
| T09 | [47] | 47 | 1 / 47 | Sub prag |
| T10 | [48] | 48 | 1 / 48 | Prag exact |
| T11 | [49] | 48 | 1 / 48 | Peste prag |
| T12 | [INT32_MAX] | 48 | 1 / 48 | Valoare maximă |
| T13 | [0, 0] | 0 | 1 / 0 | Două zerouri |
| T14 | [1, 1] | 3 | 1 / 3 | Sumă ponderată |
| T15 | [48, 0] | 48 | 1 / 48 | Prima poziție |
| T16 | [0, 48] | 48 | 1 / 48 | A doua poziție |
| T17 | [0, 1, 1] | 2 | 1 / 2 | Împărțire întreagă |
| T18 | [1, 0, 0] | 0 | 1 / 0 | Trunchiere la zero |
| T19 | [0, 0, 32] | 48 | 1 / 48 | Rezultat exact 48 |
| T20 | [0, 0, 33] | 48 | 1 / 48 | Rezultat peste 48 |

Pentru T06–T20, n este numărul elementelor. Conform raportului, toate testele au trecut.

## 4. Decision Coverage

| Decizie | Condiție | TRUE | FALSE |
| --- | --- | --- | --- |
| D1 | valoare < 0 | T06 | T07 |
| D2 | valoare > prag | T11 | T10 |
| D3 | j < n (bucla for) | T08 (intrare) | T08 (ieșire) |
| D4 | n < 0 | T01 | T03 |
| D5 | n == 0 | T03 | T05 |
| D6 | date == NULL | T05 | T06 |
| D7 | n > 1 | T14 | T08 |
| D8 | calcul > PRAG_MAXIM | T20 | T19 |

**Decision Coverage = 16/16 × 100 = 100%**, conform analizei codului din raport. Nu este o măsurătoare generată de un instrument de coverage.

## 5. Requirement Coverage

Numerotarea de mai jos este cea internă din PDF, nu numerotarea oficială R01–R17 utilizată la raportarea defectelor.

| ID | Cerință identificată din cod | Teste |
| --- | --- | --- |
| R01 | n negativ: retur -1, log -1 | T01–T02 |
| R02 | n zero: retur -3, log 0 | T03–T04 |
| R03 | n pozitiv și NULL: retur -2, fără log | T05 |
| R04 | Elementele negative se normalizează la 0 | T06 |
| R05 | Elementele din [0, 48] rămân neschimbate | T07–T10 |
| R06 | Elementele peste 48 sunt plafonate | T11–T12 |
| R07 | Suma folosește ponderi egale cu poziția (de la 1) | T14–T17 |
| R08 | Pentru n = 1 nu se împarte suma | T06–T12 |
| R09 | Pentru n > 1 se împarte suma la n - 1 | T17–T20 |
| R10 | Împărțirea este întreagă | T17–T18 |
| R11 | Rezultatul final este limitat superior la 48 | T19–T20 |
| R12 | Rezultatul valid este logat exact o dată | T06–T20 |
| R13 | Validările au prioritate: n negativ, zero, apoi NULL | T02–T03 |

13/13 cerințe identificate au teste asociate. PDF-ul precizează că nu s-a făcut comparația cu documentul oficial și că T11–T12 nu verifică separat plafonarea elementului de cea a rezultatului final.

## 6. Metode de testare folosite

- Clase de echivalență: n negativ, zero, pozitiv; pointer valid sau NULL; valori negative, în interval sau peste prag.
- Valori-limită: -1, 0, 1, 47, 48, 49.
- 5 teste cu parametri invalizi (T01–T05) și 15 cu parametri valizi (T06–T20).
- Testare structurală pentru ramuri și funcțională pentru rezultate și logare.

## 7. Rezultatul testelor

| Mediu | Executate | Trecute | Eșuate | Durată |
| --- | ---: | ---: | ---: | ---: |
| Visual Studio / Google Test | 20 | 20 (100%) | 0 | 7 ms |

Sursa rezultatului este captura Visual Studio de la pagina 3 a PDF-ului. Nu este o execuție Google Test nouă în acest repository.

## 8. Concluzie

Conform raportului Tema 2, cele 20 de teste au trecut pe implementarea cu verificare pentru n > 1. Pentru confirmarea oficială a acoperirii este necesar un raport de coverage și verificarea cerințelor originale.

Pentru raportarea defectelor, aceleași scenarii au fost reconstruite separat și executate pe implementarea originală cu GCC, Python și UBSan. Acea retestare are rezultate diferite și include T21 suplimentar.

[Retestarea codului original](../reports/README.md) · [Catalogul defectelor](defects.md)

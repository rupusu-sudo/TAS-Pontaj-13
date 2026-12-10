# Metodologia de verificare

## Baza analizei

- Tema 1: revizuirea codului MISRA-C:2004. Matricea conține 11 poziții concrete; rezumatul menționează 15 probleme fără a le enumera pe toate.
- Tema 2: 20 de scenarii automate în Google Test și Visual Studio, pe implementarea refactorizată (20/20 trecute în 7 ms). Matricea testelor, stub-ul `pontaj_13_log`, driverul `verifica` și acoperirea din PDF sunt documentate în [Tema 2](tema-2.md).
- Retestarea pentru raportarea defectelor: codul original, GCC 14.2, Python și UBSan. Nu reprezintă o nouă rulare Google Test în Visual Studio.

## Execuția din Tema 2 (conform PDF)

Stub-ul `pontaj_13_log` memorează apelurile și ultima valoare logată. Driverul `verifica` resetează aceste valori și verifică prin `EXPECT_EQ`. Raportul consemnează Decision Coverage 16/16 (analiza codului, nu instrument de coverage) și 13/13 cerințe identificate cu teste asociate, nu verificarea specificației oficiale R01–R17.

## Retestarea codului original

Driverul C furnizează un stub pentru log și înregistrează numărul apelurilor și ultima valoare. Fiecare caz rulează separat, pentru ca o eroare de execuție să nu blocheze testele următoare. T21 verifică overflow-ul acumulatorului cu 10.000 de elemente egale cu 48.

## Interpretare

Rapoartele REV includ o probă de compilare și opt verificări statice locale. Acestea nu certifică conformitatea MISRA; utilizarea while și comparația cu 0 sunt convenții locale, nu erori funcționale. BUG-01 și BUG-04 au aceeași cauză, dar efecte diferite. T05 trece: pointerul nul cu n pozitiv este deja tratat corect.

## Trasabilitate

Identificatorii BUG-01–BUG-05 și REV-01–REV-09 corespund issue-urilor GitHub #1–#14. Rapoartele arhivate sunt păstrate distinct de rezultatele unei noi execuții.

# TAS — Issue-uri pentru GitHub

Catalog de raportare. ID-urile sunt locale și corespund rapoartelor din directorul rapoarte.

---

# [BUG-01] Retur incorect pentru n = 0

**Tip propus:** bug  
**Severitate propusă:** Majoră  
**Referință:** R16; Tema 1, poziția 8; Tema 2, T03–T04

## Descriere
După log(0), funcția continuă cu suma și împărțirea la -1, în loc să încheie execuția.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Execută T03 cu date=NULL și n=0, apoi T04 cu date=[5] și n=0. Verifică valoarea returnată.
4. Consultă `rapoarte/BUG-01.txt`.

## Rezultat așteptat
Retur -3; fără calcul aritmetic.

## Rezultat obținut
Retur 0 în ambele cazuri.

## Impact la nivel de aplicație
O intrare fără date poate fi interpretată ca pontaj valid de zero, nu ca eroare.

## Test automat și atașament
T03, T04. Atașează fișierul `BUG-01.txt` din directorul `rapoarte`.

---

# [BUG-02] Lipsa jurnalizării pentru n negativ

**Tip propus:** bug  
**Severitate propusă:** Majoră  
**Referință:** R17; Tema 1, poziția 9; Tema 2, T01–T02

## Descriere
Ramura n < 0 returnează -1 înainte să apeleze log.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Execută T01 cu [5], n=-1 și T02 cu NULL, n=-2. Resetează contorul stubului înainte de fiecare test. Verifică returul și apelurile log.
4. Consultă `rapoarte/BUG-02.txt`.

## Rezultat așteptat
Retur -1 și exact un apel log; log(-1) conform Tema 2.

## Rezultat obținut
Retur -1, zero apeluri log.

## Impact la nivel de aplicație
Intrările invalide nu sunt înregistrate; monitorizarea și depanarea sunt afectate.

## Test automat și atașament
T01, T02. Atașează fișierul `BUG-02.txt` din directorul `rapoarte`.

---

# [BUG-03] Împărțire la zero când n = 1

**Tip propus:** bug  
**Severitate propusă:** Critică  
**Referință:** R10 (siguranța calculului); Tema 1, poziția 8; Tema 2, T06–T12

## Descriere
Expresia suma / (n - 1) are numitorul zero pentru n=1. Comportamentul în C este nedefinit.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Execută T08 cu [1], n=1. Rulează separat T06–T12 pentru valorile -1, 0, 1, 47, 48, 49 și INT32_MAX. Folosește UBSan sau debuggerul.
4. Consultă `rapoarte/BUG-03.txt`.

## Rezultat așteptat
Funcția termină normal, fără împărțire la zero; conform Tema 2, T08 returnează 1 și loghează 1.

## Rezultat obținut
UBSan detectează division by zero în toate cele șapte teste; procesul se oprește.

## Impact la nivel de aplicație
Procesarea pontajului cu un singur element poate întrerupe aplicația și pierde rezultatul.

## Test automat și atașament
T06–T12. Atașează fișierul `BUG-03.txt` din directorul `rapoarte`.

---

# [BUG-04] Jurnalizare dublă pentru n = 0

**Tip propus:** bug  
**Severitate propusă:** Medie  
**Referință:** R03 și R16; Tema 2, T03–T04; legat de BUG-01

## Descriere
Ramura n==0 apelează log(0), apoi traseul final apelează log(0) din nou.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Execută T03 cu NULL și n=0. Resetează contorul stubului. Inspectează lista apelurilor. Repetă T04.
4. Consultă `rapoarte/BUG-04.txt`.

## Rezultat așteptat
Un apel log(0), conform Tema 2, apoi retur -3. R03 singură nu impune cardinalitatea.

## Rezultat obținut
Două apeluri log(0).

## Impact la nivel de aplicație
Înregistrări duplicate, statistici de jurnalizare potențial eronate. Are aceeași cauză ca BUG-01.

## Test automat și atașament
T03, T04. Atașează fișierul `BUG-04.txt` din directorul `rapoarte`.

---

# [BUG-05] Overflow al sumei ponderate

**Tip propus:** bug  
**Severitate propusă:** Majoră  
**Referință:** R10–R11; risc suplimentar confirmat prin T21; Tema 1 folosește un acumulator extins

## Descriere
Acumulatorul total are tip int. Cu 10.000 de elemente 48, suma matematică este 2.400.240.000, peste INT32_MAX.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Execută T21: alocă un vector de 10.000 de elemente, toate egale cu 48. Apelează funcția cu n=10000, cu UBSan activat.
4. Consultă `rapoarte/BUG-05.txt`.

## Rezultat așteptat
Calcul fără overflow; potrivit formulei și plafonării, retur 48 și log(48). Nu este specificată o limită superioară pentru n.

## Rezultat obținut
UBSan oprește execuția cu signed integer overflow.

## Impact la nivel de aplicație
Pentru volume mari de date pot rezulta valori incorecte sau oprirea procesării.

## Test automat și atașament
T21. Atașează fișierul `BUG-05.txt` din directorul `rapoarte`.

---

# [REV-01] Conflict de nume cu log din biblioteca standard

**Tip propus:** bug  
**Severitate propusă:** Majoră  
**Referință:** Tema 1, poziția 1

## Descriere
Declarația extern void log(int) este incompatibilă cu double log(double) din math.h.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Compilează un fișier care include math.h și apoi pontaj_13.c, folosind GCC cu -fsyntax-only.
4. Consultă `rapoarte/REV-01.txt`.

## Rezultat așteptat
Compilare fără declarații incompatibile.

## Rezultat obținut
Compilatorul raportează conflicting types for log.

## Impact la nivel de aplicație
Poate împiedica integrarea cu module care folosesc funcțiile matematice standard.

## Test automat și atașament
Test de compilare REV-01. Atașează fișierul `REV-01.txt` din directorul `rapoarte`.

---

# [REV-02] Tipuri întregi fără dimensiune explicită

**Tip propus:** enhancement / code quality  
**Severitate propusă:** Medie  
**Referință:** Tema 1, poziția 2

## Descriere
Codul folosește int pentru parametri, rezultate și acumulare. Dimensiunea int depinde de implementarea C.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Rulează verificarea statică REV-02 asupra pontaj_13.c. Inspectează aparițiile tipului int.
4. Consultă `rapoarte/REV-02.txt`.

## Rezultat așteptat
Tipuri cu dimensiuni explicite conform convenției proiectului (de exemplu int32_t și int64_t).

## Rezultat obținut
Verificarea semnalează declarațiile cu int.

## Impact la nivel de aplicație
Portabilitate și predictibilitate reduse pe arhitecturi diferite.

## Test automat și atașament
Verificare statică REV-02. Atașează fișierul `REV-02.txt` din directorul `rapoarte`.

---

# [REV-03] Puncte multiple de ieșire

**Tip propus:** enhancement / code quality  
**Severitate propusă:** Medie  
**Referință:** Tema 1, poziția 3

## Descriere
Funcțiile pontaj_13_element și pontaj_13_proces au mai multe return-uri active.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Rulează verificarea REV-03, care exclude comentariile și numără return-urile fiecărei funcții.
4. Consultă `rapoarte/REV-03.txt`.

## Rezultat așteptat
Un singur punct de ieșire per funcție, conform convenției de revizuire.

## Rezultat obținut
pontaj_13_element are 2, pontaj_13_proces are 3.

## Impact la nivel de aplicație
Crește riscul omiterii jurnalizării sau al altor operații comune la ieșire.

## Test automat și atașament
Verificare statică REV-03. Atașează fișierul `REV-03.txt` din directorul `rapoarte`.

---

# [REV-04] Instrucțiuni condiționale fără acolade

**Tip propus:** enhancement / code quality  
**Severitate propusă:** Medie  
**Referință:** Tema 1, poziția 4

## Descriere
Mai multe instrucțiuni if au corp nedelimitat prin acolade. Bucla while originală are deja acolade.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Rulează verificarea statică REV-04; inspectează condițiile if indicate.
4. Consultă `rapoarte/REV-04.txt`.

## Rezultat așteptat
Toate corpurile condiționale sunt delimitate explicit.

## Rezultat obținut
Sunt identificate șase instrucțiuni if fără acolade.

## Impact la nivel de aplicație
Modificările ulterioare pot introduce erori de control; lizibilitatea scade.

## Test automat și atașament
Verificare statică REV-04. Atașează fișierul `REV-04.txt` din directorul `rapoarte`.

---

# [REV-05] Cod comentat rămas în implementare

**Tip propus:** enhancement / code quality  
**Severitate propusă:** Redusă  
**Referință:** Tema 1, poziția 5

## Descriere
Comentariul /* return -1; */ conține o instrucțiune inactivă.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Rulează verificarea REV-05 și inspectează finalul pontaj_13_element.
4. Consultă `rapoarte/REV-05.txt`.

## Rezultat așteptat
Fără instrucțiuni comentate nejustificate.

## Rezultat obținut
Este găsit /* return -1; */.

## Impact la nivel de aplicație
Poate deruta echipa despre comportamentul intenționat; nu modifică execuția curentă.

## Test automat și atașament
Verificare statică REV-05. Atașează fișierul `REV-05.txt` din directorul `rapoarte`.

---

# [REV-06] Buclă de numărare while în loc de for

**Tip propus:** enhancement / code quality  
**Severitate propusă:** Redusă  
**Referință:** Tema 1, poziția 6; convenție locală, nu interdicție generală MISRA

## Descriere
Inițializarea, condiția și incrementarea contorului j sunt separate.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Rulează verificarea REV-06 și inspectează while (j < n).
4. Consultă `rapoarte/REV-06.txt`.

## Rezultat așteptat
Buclă for cu contor explicit, conform convenției din Tema 1.

## Rezultat obținut
Verificarea găsește while (j < n).

## Impact la nivel de aplicație
Risc de mentenanță la modificarea contorului. Bucla actuală funcționează; while este valid în C.

## Test automat și atașament
Verificare statică REV-06. Atașează fișierul `REV-06.txt` din directorul `rapoarte`.

---

# [REV-07] Pointer comparat cu literalul 0

**Tip propus:** enhancement / code quality  
**Severitate propusă:** Redusă  
**Referință:** Tema 1, poziția 7; convenție de lizibilitate

## Descriere
Condiția date == 0 folosește o constantă de pointer nul validă în C, dar mai puțin explicită.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Rulează verificarea REV-07 și inspectează condiția date == 0.
4. Consultă `rapoarte/REV-07.txt`.

## Rezultat așteptat
Comparație date == NULL conform convenției din Tema 1.

## Rezultat obținut
Este găsită expresia date == 0.

## Impact la nivel de aplicație
Lizibilitate redusă; T05 trece, deci nu există un defect funcțional confirmat pentru pointer nul cu n pozitiv.

## Test automat și atașament
Verificare statică REV-07. Atașează fișierul `REV-07.txt` din directorul `rapoarte`.

---

# [REV-08] Numere magice în implementare

**Tip propus:** enhancement / code quality  
**Severitate propusă:** Redusă  
**Referință:** Tema 1, poziția 10

## Descriere
Pragul 48 și codurile -1 și -2 apar ca literali fără nume simbolice; -3 lipsește din codul original.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Rulează verificarea REV-08 și inspectează pragul, retururile și plafonarea.
4. Consultă `rapoarte/REV-08.txt`.

## Rezultat așteptat
Constante denumite pentru prag și codurile de eroare.

## Rezultat obținut
Sunt găsite apariții ale literalilor 48, -1 și -2 în cod.

## Impact la nivel de aplicație
Modificarea inconsistentă a pragului sau interpretarea greșită a codurilor de eroare.

## Test automat și atașament
Verificare statică REV-08. Atașează fișierul `REV-08.txt` din directorul `rapoarte`.

---

# [REV-09] Lipsa interfeței publice dedicate

**Tip propus:** enhancement / code quality  
**Severitate propusă:** Medie  
**Referință:** Tema 1, poziția 11

## Descriere
Fișierul original furnizat nu include un header pontaj_13.h cu prototipul public.

## Pași de reproducere
1. Folosește sursa originală `pontaj_13.c` din pachet, fără corecții.
2. În directorul pachetului, rulează `python ruleaza.py` (Python 3 și GCC cu UBSan).
3. Rulează verificarea REV-09 asupra sursei originale și a fișierelor furnizate în pachet.
4. Consultă `rapoarte/REV-09.txt`.

## Rezultat așteptat
Header dedicat cu prototip și includere în implementare.

## Rezultat obținut
Header-ul lipsește din materialul original furnizat, iar sursa nu îl include.

## Impact la nivel de aplicație
Modulele client pot declara prototipuri inconsistente; verificarea nu dovedește că un header nu există într-un proiect mai mare.

## Test automat și atașament
Verificare statică REV-09. Atașează fișierul `REV-09.txt` din directorul `rapoarte`.
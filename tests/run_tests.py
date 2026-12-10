import subprocess as sp, pathlib as p, re, tempfile
ROOT=p.Path(__file__).resolve().parent.parent
P=ROOT/'src'
R=ROOT/'reports'/'latest'; R.mkdir(parents=True, exist_ok=True)
DRIVER=ROOT/'tests'/'driver.c'
SRC=P/'pontaj_13.c'; source=SRC.read_text(encoding='utf-8')
rows=[(-1,['5'],-1,1,-1),(-2,['NULL'],-1,1,-1),(0,['NULL'],-3,1,0),(0,['5'],-3,1,0),(2,['NULL'],-2,0,None)]
for v,ret in [(-1,0),(0,0),(1,1),(47,47),(48,48),(49,48),(2147483647,48)]: rows.append((1,[str(v)],ret,1,ret))
for a,ret in [([0,0],0),([1,1],3),([48,0],48),([0,48],48),([0,1,1],2),([1,0,0],0),([0,0,32],48),([0,0,33],48)]: rows.append((len(a),list(map(str,a)),ret,1,ret))
rows.append((10000,['F','48'],48,1,48))
compiler=sp.check_output(['gcc','--version'],text=True).splitlines()[0]
with tempfile.TemporaryDirectory() as td:
    exe=p.Path(td)/'pontaj_test'
    flags=['gcc','-std=c11','-O0','-g','-fno-builtin-log','-fsanitize=undefined','-fno-sanitize-recover=all']
    sp.run(flags+['pontaj_13.c',str(DRIVER),'-o',str(exe)],cwd=P,check=True)
    results={}; statuses={}
    for i,(n,arr,ret,count,last) in enumerate(rows,1):
        name=f'T{i:02}'
        run=sp.run([str(exe),str(n),*arr],capture_output=True,text=True,cwd=P)
        m=re.search(r'retur=(-?\d+) apeluri=(\d+) ultima=(-?\d+)',run.stdout)
        got=tuple(map(int,m.groups())) if m else None
        ok=run.returncode==0 and got is not None and got[:2]==(ret,count) and (last is None or got[2]==last)
        statuses[name]=ok
        results[name]=f'{name} | {"PASS" if ok else "FAIL"}\nIntrare: n={n}; date={"48 x 10000" if arr[0]=="F" else ", ".join(arr)}\nAșteptat: retur={ret}; apeluri={count}; ultima={last if last is not None else "N/A"}\nComandă: pontaj_test {n} {" ".join(arr)}\nCod ieșire: {run.returncode}\nstdout:\n{run.stdout or "(gol)"}\nstderr:\n{run.stderr or "(gol)"}\n'
    header=f'Execuție reală: {compiler}\nCompilare: {" ".join(flags)} pontaj_13.c ../tests/driver.c -o pontaj_test\nFiecare caz rulează în proces separat, cu UBSan. Driver C și Python; nu Google Test.\nT01–T20 reconstruite din Tema 2; T21 suplimentar.\n\n'
    def save(id, cases): (R/f'{id}.txt').write_text(header+'\n'.join(results[c] for c in cases),encoding='utf-8')
    save('BUG-01',['T03','T04']);save('BUG-02',['T01','T02']);save('BUG-03',[f'T{i:02}' for i in range(6,13)]);save('BUG-04',['T03','T04']);save('BUG-05',['T21'])
    (R/'Toate_testele.txt').write_text(header+f'T01–T20: {sum(statuses[f"T{i:02}"] for i in range(1,21))}/20 PASS; T21: {"PASS" if statuses["T21"] else "FAIL"}\n\n'+'\n'.join(results.values()),encoding='utf-8')
    # Conflict with standard math.h: actual compiler probe, separate from runtime tests.
    probe=p.Path(td)/'probe.c'; probe.write_text('#include <math.h>\n#include "pontaj_13.c"\n')
    cmd=['gcc','-std=c11','-fsyntax-only','-I.','probe.c']
    q=sp.run(cmd[:-1]+[str(probe)],cwd=P,capture_output=True,text=True)
    (R/'REV-01.txt').write_text(f'{compiler}\nTest compilare: #include <math.h> urmat de #include "pontaj_13.c"\nAșteptat: compilare fără conflict de tip.\nRezultat: {"FAIL" if q.returncode else "PASS"}, cod {q.returncode}\n{q.stderr}',encoding='utf-8')
# Local automated source checks, not a MISRA conformance tool.
checks={
'REV-02':(r'\bint\b','Nu se utilizează tipul int brut; convenție locală de portabilitate.'),
'REV-03':(r'\breturn\s+[^;]+;','Un singur return activ în fiecare funcție.'),
'REV-04':(r'\bif\s*\([^\n]*\)\s*\n\s*(?!\s*\{)\S','Fiecare if are bloc delimitat cu acolade.'),
'REV-05':(r'/\*\s*return\s+[^;]+;\s*\*/','Nu există instrucțiuni return comentate.'),
'REV-06':(r'\bwhile\s*\(j\s*<\s*n\)','Bucla de numărare folosește for, conform convenției din Tema 1.'),
'REV-07':(r'\bdate\s*==\s*0\b','Pointerul este comparat explicit cu NULL, conform convenției locale.'),
'REV-08':(r'\b48\b|\breturn\s+-[12]\s*;','Pragurile și codurile de eroare au nume simbolice.'),
'REV-09':(r'','Funcția publică este declarată într-un header dedicat și inclus în implementare.')}
for id,(pat,expected) in checks.items():
    if id=='REV-03':
        matches=[]
        clean=re.sub(r'/\*.*?\*/','',source,flags=re.S)
        for func in ['pontaj_13_element','pontaj_13_agregat','pontaj_13_proces']:
            body=clean.split(func+'(',1)[1].split('\n}\n',1)[0]; count=len(re.findall(pat,body));
            if count!=1: matches.append(f'{func}: {count} return active')
    elif id=='REV-09': matches=[] if (P/'pontaj_13.h').exists() and re.search(r'#include\s*"pontaj_13.h"',source) else ['Lipsește header-ul dedicat și/sau includerea acestuia în fișierul original.']
    else: matches=[f'L{source.count(chr(10),0,m.start())+1}: {m.group().strip()}' for m in re.finditer(pat,source)]
    (R/f'{id}.txt').write_text(f'Verificare statică automată locală: Python / ruleaza.py\nNu este un raport oficial de conformitate MISRA.\nAșteptat: {expected}\nRezultat: {"FAIL" if matches else "PASS"}\n'+'\n'.join(matches)+'\n',encoding='utf-8')
print('T01–T20:',sum(statuses[f'T{i:02}'] for i in range(1,21)),'PASS;',20-sum(statuses[f'T{i:02}'] for i in range(1,21)),'FAIL; T21:',statuses['T21'])
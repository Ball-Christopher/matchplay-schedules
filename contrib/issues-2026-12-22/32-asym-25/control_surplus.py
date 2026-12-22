"""Control for the surplus couples in routes.cpp: CP-SAT (stage2.py) seats the fixed bowlers and all special
axes with every condition among them exact; routes.cpp must generate and accept those routes.
control_surplus.py f F seeds"""
import sys,subprocess,os,random
from ortools.sat.python import cp_model
from surplus import cases
from surplus import place
from stage2 import build
from mkroutes import jobs
f,F,ns=map(int,sys.argv[1:4]);tot={}
for c in range(len(cases())):
    if place(f,cases()[c])is None:continue
    J,meta,E=jobs(f,F,c,True)
    seen=[]
    for arr,o,_ in meta:
        if arr in seen:continue
        seen.append(arr);n=len(o)
        for sd in range(ns):
            M,wk=build(f,F,E,arr,False,f+2*n);S=cp_model.CpSolver();S.parameters.num_workers=2;S.parameters.max_time_in_seconds=20;S.parameters.random_seed=sd;S.parameters.randomize_search=True
            st=S.Solve(M)
            if st not in(2,4):tot[c,S.StatusName(st)]=tot.get((c,S.StatusName(st)),0)+1;break
            G=[[[p for p in range(25)if S.Value(I[p][g])]for g in range(7)]for I in wk];sg=lambda p:p if p<f else f+((p-f)^1)
            res='no job matches'
            for j,(a2,o2,w)in enumerate(meta):
                if a2!=arr:continue
                b0=0;R=[[]for _ in range(n)];ok=True
                for (t,bl),gs in zip(w,G):
                    free=list(range(len(bl)));done=set()
                    for gi,g in enumerate(gs):
                        if gi in done:continue
                        inv=t=='F'and set(map(sg,g))==set(g);mask=sum(1<<v for v in g if v<f)
                        if t=='F'and not inv:done|={k for k,h in enumerate(gs)if set(h)==set(map(sg,g))}
                        z=[k for k in free if bl[k][3]==len(g)and bl[k][2]==mask and(bl[k][1]==2)==inv]
                        if not z:ok=False;break
                        free.remove(z[0])
                        for p in g:
                            if p>=f and(p-f)//2 in o and(not inv or(p-f)%2==0):R[o.index((p-f)//2)].append(b0+z[0])
                    if not ok or free:ok=False;break
                    b0+=len(bl)
                if ok:
                    open('plant.tmp','w').write('\n'.join(f'{len(r)} '+' '.join(map(str,r))for r in R)+'\n')
                    res=subprocess.run(['./routes',str(j)],input='\n'.join(J),text=True,capture_output=True,env={**os.environ,'PLANT':'plant.tmp'}).stdout.split('\n')[1];break
            tot[c,res]=tot.get((c,res),0)+1
print(f,F,tot);os.path.exists('plant.tmp')and os.remove('plant.tmp')

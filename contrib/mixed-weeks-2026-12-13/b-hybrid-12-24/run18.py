"""Run ex18's enumeration with the fast solver, resumable. usage: run18.py cpu_per_graph part nparts"""
import pickle,sys,os,itertools,subprocess
from ex18 import xc
L=pickle.load(open('logs/g12.pkl','rb'));tl,part,np=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);tot=0
for gi,g in enumerate(L):
    if gi%np!=part: continue
    E=[tuple(sorted(e)) for e in g.edges()];trios=[tuple(i for i,e in enumerate(E) if x in e) for x in range(12)]
    tp={q for T in trios for q in itertools.combinations(T,2)};pr={q:i for i,q in enumerate(q for q in itertools.combinations(range(18),2) if q not in tp)};assert len(pr)==117
    bl=[B for s in (2,4) for B in itertools.combinations(range(18),s) if all(q in pr for q in itertools.combinations(B,2))]
    o=[[pr[q] for q in itertools.combinations(B,2)]+([117+x for x in B] if len(B)==2 else []) for B in bl]
    r=subprocess.run([os.environ['TMPDIR']+'/fx_b',tl],input=f'135 {len(o)}\n'+'\n'.join(f'{len(x)} {" ".join(map(str,x))}' for x in o),capture_output=True,text=True).stdout.strip().split('\n')
    S=[list(map(int,l.split()[1:])) for l in r if l.startswith('SOL')];ok=0
    for s in S:
        D=trios+[bl[k] for k in s];assert len(D)==39
        st2,S2=xc(39+126,[[i]+[39+18*w+x for x in B] for i,B in enumerate(D) for w in range(7)],30,1)
        if S2: ok+=1;print('SOLUTION',gi,D,S2,flush=True)
        elif not st2.startswith('UNSAT'):print('week split open',gi,D,flush=True)
    print(gi,len(bl),r[-1],'designs',len(S),'resolvable',ok,flush=True)
print('PART DONE',flush=True)

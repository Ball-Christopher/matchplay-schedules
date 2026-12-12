"""Controls for fx.cpp: labelled counts with known answers, and a second solver for gdd210.py's seven cases."""
import itertools,subprocess,os
def fx(ni,opts,tl=100):
    r=subprocess.run([os.environ['TMPDIR']+'/fx_b',str(tl)],input=f'{ni} {len(opts)}\n'+'\n'.join(f'{len(o)} {" ".join(map(str,o))}' for o in opts),capture_output=True,text=True).stdout.strip().split('\n');return r[-1]
def design(v,k):
    pr={q:i for i,q in enumerate(itertools.combinations(range(v),2))};return len(pr),[[pr[q] for q in itertools.combinations(B,2)] for B in itertools.combinations(range(v),k)]
print('STS(9), expect 840:',fx(*design(9,3)));print('S(2,4,13), expect 1108800:',fx(*design(13,4)))
E=list(itertools.combinations(range(5),2));seen=set()
for m in itertools.product(range(5),repeat=10):
    if sum(m)!=10: continue
    if all(sum(m[i] for i,e in enumerate(E) if x in e)==4 for x in range(5)):
        seen.add(min(tuple(m[E.index(tuple(sorted((p[a],p[b]))))] for a,b in E) for p in itertools.permutations(range(5))))
print(len(seen),'multigraphs (recount by full product)')
for m in sorted(seen):
    n=[0]*5;M=set()
    for (a,b),k in zip(E,m):
        for _ in range(k):M.add((4*a+n[a],4*b+n[b]));n[a]+=1;n[b]+=1
    pr={q:i for i,q in enumerate(q for q in itertools.combinations(range(20),2) if q[0]//4!=q[1]//4 and q not in M)}
    op=[[pr[q] for q in itertools.combinations(B,2)] for B in itertools.combinations(range(20),4) if all(q in pr for q in itertools.combinations(B,2))]
    print(m,len(pr),len(op),fx(150,op))

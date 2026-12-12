"""14 bowlers 1/0/4 in five weeks: 14 foursomes, at most 3 a week, so four weeks are 4+4+4+2. Fix one of them, enumerate every
design containing it, then try to split each into five weeks."""
import itertools,subprocess,os
def fx(ni,opts):
    r=subprocess.run([os.environ['TMPDIR']+'/fx_b','300'],input=f'{ni} {len(opts)}\n'+'\n'.join(f'{len(o)} {" ".join(map(str,o))}' for o in opts),capture_output=True,text=True).stdout.strip().split('\n')
    return r[-1],[list(map(int,l.split()[1:])) for l in r if l.startswith('SOL')]
W=[(0,1,2,3),(4,5,6,7),(8,9,10,11),(12,13)];used={q for B in W for q in itertools.combinations(B,2)}
pr={q:i for i,q in enumerate(q for q in itertools.combinations(range(14),2) if q not in used)};n=len(pr)
bl=[B for s in (2,4) for B in itertools.combinations(range(14),s) if all(q in pr for q in itertools.combinations(B,2)) and not (s==2 and set(B)&{12,13})]
st,S=fx(n+12,[[pr[q] for q in itertools.combinations(B,2)]+([n+x for x in B] if len(B)==2 else []) for B in bl]);print(st)
ok=0
for s in S:
    D=W+[bl[i] for i in s];assert len(D)==21
    t,R=fx(21+70,[[i]+[21+14*w+x for x in B] for i,B in enumerate(D) for w in range(5)]);assert t.startswith('COMPLETE');ok+=bool(R)
print('designs',len(S),'splittable into five weeks',ok)

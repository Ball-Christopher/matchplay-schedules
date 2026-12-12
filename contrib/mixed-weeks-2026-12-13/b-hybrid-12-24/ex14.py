"""Exhaustive search, 14 bowlers 1/3/2 in six weeks, no symmetry assumed.
Seven foursomes, every bowler in two, any two foursomes share at most one bowler: so foursomes are the vertices and bowlers the
edges of a 4-regular simple graph on 7 vertices. Its complement is 2-regular: C7 or C3+C4. Foursomes in one week are disjoint,
i.e. form a clique of the complement. For each way (up to automorphism) to split the foursomes into weeks, exact cover the rest."""
import itertools, subprocess, os, sys
def parts(l):
    if not l: yield [];return
    a=l[0]
    for p in parts(l[1:]):
        yield [[a]]+p
        for i in range(len(p)): yield p[:i]+[[a]+p[i]]+p[i+1:]
tl=sys.argv[1];tot=0
for name,H in (('C7',[(i,(i+1)%7) for i in range(7)]),('C3+C4',[(0,1),(1,2),(0,2),(3,4),(4,5),(5,6),(3,6)])):
    H={tuple(sorted(e)) for e in H};E=[e for e in itertools.combinations(range(7),2) if e not in H]
    A=[p for p in itertools.permutations(range(7)) if {tuple(sorted((p[a],p[b]))) for a,b in H}==H]
    quads=[tuple(i for i,e in enumerate(E) if x in e) for x in range(7)]
    S=set()
    for P in parts(list(range(7))):
        if len(P)>6 or any(q not in H for b in P for q in itertools.combinations(sorted(b),2)): continue
        S.add(min(tuple(sorted(tuple(sorted(p[x] for x in b)) for b in P)) for p in A))
    print(name,'automorphisms',len(A),'week splits',len(S),flush=True)
    qp={q for B in quads for q in itertools.combinations(B,2)}
    pr={q:i for i,q in enumerate(q for q in itertools.combinations(range(14),2) if q not in qp)}; assert len(pr)==49
    blocks=[B for s in (2,3) for B in itertools.combinations(range(14),s) if all(q in pr for q in itertools.combinations(B,2))]
    for P in sorted(S):
        busy=[set(x for v in b for x in quads[v]) for b in P]+[set()]*(6-len(P))
        it=49;pw={}
        for w in range(6):
            for x in range(14):
                if x not in busy[w]: pw[w,x]=it;it+=1
        db=it;it+=14;opt=[]
        for w in range(6):
            for B in blocks:
                if busy[w]&set(B): continue
                opt.append((w,B,[pr[q] for q in itertools.combinations(B,2)]+[pw[w,x] for x in B]+([db+x for x in B] if len(B)==2 else [])))
        t=[f'{it} 0 {len(opt)}','']+[f'{len(o)} {" ".join(map(str,o))} 0' for _,_,o in opt]+['0']
        r=subprocess.run([os.environ['TMPDIR']+'/xc_b',tl,'0','1'],input='\n'.join(t),capture_output=True,text=True).stdout.split('\n')
        print(name,P,len(opt),r[-2],flush=True)
        for l in r:
            if l.startswith('SOL'):print('SOLUTION',[(opt[int(x)][0],opt[int(x)][1]) for x in l.split()[1:]],P,quads,flush=True)

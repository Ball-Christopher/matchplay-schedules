"""Does any 4-GDD of type 2^10 (20 bowlers: 30 foursomes + 10 doubles, each couple once) contain five disjoint
foursomes (a full 4-way week)?  Fix the five disjoint foursomes P0..P4. The doubles form a perfect matching between
them, i.e. a loopless 4-regular multigraph on P0..P4; up to relabelling bowlers that multigraph determines everything.
For each multigraph, exact cover of the remaining 150 couples by foursomes meeting four different Pi.
If none: at most 4 foursomes a week, 7 weeks hold 28 < 30, so 20 bowlers 1/0/6 in 7 weeks is impossible."""
import itertools, subprocess, os, sys
E=list(itertools.combinations(range(5),2)); seen={}
def rec(i,deg,m):
    if i==10:
        if deg==[4]*5:
            c=min(tuple(m[E.index(tuple(sorted((p[a],p[b]))))] for a,b in E) for p in itertools.permutations(range(5)))
            seen.setdefault(c,0)
        return
    a,b=E[i]
    for k in range(5-max(deg[a],deg[b])):
        d=deg[:];d[a]+=k;d[b]+=k;rec(i+1,d,m+[k])
rec(0,[0]*5,[]); print(len(seen),'multigraphs',flush=True)
tl=sys.argv[1]; only=list(map(int,sys.argv[2].split(','))) if len(sys.argv)>2 else None
for gi,m in enumerate(sorted(seen)):
    if only and gi not in only: continue
    nxt=[0]*5;match=set()
    for (a,b),k in zip(E,m):
        for _ in range(k): match.add((4*a+nxt[a],4*b+nxt[b]));nxt[a]+=1;nxt[b]+=1
    assert len({x for e in match for x in e})==20
    pairs={q:i for i,q in enumerate(q for q in itertools.combinations(range(20),2) if q[0]//4!=q[1]//4 and q not in match)}
    assert len(pairs)==150
    opt=[]
    for S in itertools.combinations(range(5),4):
        for B in itertools.product(*[range(4*s,4*s+4) for s in S]):
            q=list(itertools.combinations(B,2))
            if all(x in pairs for x in q): opt.append((B,[pairs[x] for x in q]))
    t=[f'150 0 {len(opt)}','']+[f'6 {" ".join(map(str,o))} 0' for _,o in opt]+['0']
    r=subprocess.run([os.environ['TMPDIR']+'/xc_b',tl,'0','1'],input='\n'.join(t),capture_output=True,text=True).stdout.split('\n')
    print(gi,m,len(opt),r[-2],flush=True)
    for l in r:
        if l.startswith('SOL'): print([opt[int(x)][0] for x in l.split()[1:]],sorted(match),flush=True)

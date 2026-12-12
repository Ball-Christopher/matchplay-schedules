"""As run18.py, using the automorphisms of the cubic graph: options (foursomes, doubles) fall into classes; a root item is chosen,
branch k fixes one representative of class k covering it and drops classes < k. usage: run18a.py cpu first last(exclusive) [step]"""
import pickle,sys,os,itertools,subprocess,collections,networkx as nx
from ex18 import xc
L=pickle.load(open('logs/g12.pkl','rb'));tl=sys.argv[1]
step=int(sys.argv[4]) if len(sys.argv)>4 else 1
for gi in range(int(sys.argv[2]),int(sys.argv[3]),step):
    g=L[gi];E=[tuple(sorted(e)) for e in g.edges()];ei={e:i for i,e in enumerate(E)}
    trios=[tuple(i for i,e in enumerate(E) if x in e) for x in range(12)]
    tp={q for T in trios for q in itertools.combinations(T,2)};pr={q:i for i,q in enumerate(q for q in itertools.combinations(range(18),2) if q not in tp)};assert len(pr)==117
    bl=[B for s in (2,4) for B in itertools.combinations(range(18),s) if all(q in pr for q in itertools.combinations(B,2))];bi={B:i for i,B in enumerate(bl)}
    o=[[pr[q] for q in itertools.combinations(B,2)]+([117+x for x in B] if len(B)==2 else []) for B in bl]
    A=list(itertools.islice(nx.isomorphism.GraphMatcher(g,g).isomorphisms_iter(),2000))
    par=list(range(len(bl)))
    def find(x):
        while par[x]!=x:par[x]=par[par[x]];x=par[x]
        return x
    for m in A[:200]:
        p=[ei[tuple(sorted((m[a],m[b])))] for a,b in E]
        for i,B in enumerate(bl):
            a,b=find(i),find(bi[tuple(sorted(p[x] for x in B))])
            if a!=b:par[a]=b
    cl=collections.defaultdict(list)
    for i in range(len(bl)):cl[find(i)].append(i)
    by=collections.defaultdict(list)
    for i,x in enumerate(o):
        for y in x:by[y].append(i)
    item=min(by,key=lambda y:(len({find(i) for i in by[y]}),len(by[y])));T=sorted({find(i) for i in by[item]},key=lambda t:-len(cl[t]))
    dead=set();nodes=0;cpu=0;S=[]
    for t in T:
        rep=next(i for i in cl[t] if item in o[i]);cov=set(o[rep]);mp={y:k for k,y in enumerate(y for y in range(135) if y not in cov)}
        keep=[i for i in range(len(bl)) if i not in dead and not cov&set(o[i])]
        r=subprocess.run([os.environ['TMPDIR']+'/fx_b',tl],input=f'{len(mp)} {len(keep)}\n'+'\n'.join(f'{len(o[i])} {" ".join(str(mp[y]) for y in o[i])}' for i in keep),capture_output=True,text=True).stdout.strip().split('\n')
        assert r[-1].startswith('COMPLETE'),(gi,r[-1]);f=r[-1].split();nodes+=int(f[2]);cpu+=float(f[6])
        S+=[[rep]+[keep[int(k)] for k in l.split()[1:]] for l in r if l.startswith('SOL')];dead|=set(cl[t])
    ok=0
    for s in S:
        D=trios+[bl[k] for k in s];assert len(D)==39
        st2,S2=xc(39+126,[[i]+[39+18*w+x for x in B] for i,B in enumerate(D) for w in range(7)],30,1)
        if S2: ok+=1;print('SOLUTION',gi,D,S2,flush=True)
        elif not st2.startswith('UNSAT'):print('week split open',gi,D,flush=True)
    print(gi,'aut',len(A),'root',len(T),'of',len(by[item]),'COMPLETE nodes',nodes,f'cpu {cpu:.1f} designs',len(S),'resolvable',ok,flush=True)
print('PART DONE',flush=True)

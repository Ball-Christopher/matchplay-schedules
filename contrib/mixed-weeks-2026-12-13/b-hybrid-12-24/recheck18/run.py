import pickle,subprocess,sys,itertools,time
from concurrent.futures import ThreadPoolExecutor
import networkx as nx
B='../logs/g12.pkl'
L=pickle.load(open(B,'rb')); assert len(L)==94 and all(set(dict(g.degree()).values())=={3} and len(g)==12 for g in L)
assert not any(nx.is_isomorphic(a,b) for a,b in itertools.combinations(L,2)); print('94 distinct cubic graphs; connected',sum(map(nx.is_connected,L)),flush=True)
def split(D):
    # own week split: 39 groups into 7 partitions of 18 bowlers
    M=[sum(1<<x for x in g) for g in D]; full=(1<<18)-1
    P=[]
    def part(cov,ch):
        if cov==full: P.append(ch); return
        x=next(i for i in range(18) if not cov>>i&1)
        for i,m in enumerate(M):
            if m>>x&1 and not m&cov: part(cov|m,ch|1<<i)
    part(0,0)
    def cover(u):
        if u==(1<<39)-1: return True
        x=next(i for i in range(39) if not u>>i&1)
        return any(p>>x&1 and not p&u and cover(u|p) for p in P)
    return cover(0),len(P)
def job(gi):
    g=L[gi];E=[tuple(sorted(e)) for e in g.edges()];T=[tuple(i for i,e in enumerate(E) if x in e) for x in range(12)]
    t=time.time();o=subprocess.run(['nice','-n','10','./s','p'],input='\n'.join(' '.join(map(str,x)) for x in T),capture_output=True,text=True).stdout.strip().split('\n')
    S=[l.split()[1:] for l in o if l.startswith('SOL')]; ok=0
    for s in S:
        D=T+[tuple(map(int,x.split('-'))) for x in s]; assert len(D)==39; c=[q for b in D for q in itertools.combinations(sorted(b),2)]; assert len(c)==len(set(c))==153
        ok+=split(D)[0]
    print(gi,o[-1],'resolvable',ok,f'{time.time()-t:.0f}s',flush=True); return len(S),ok
with ThreadPoolExecutor(6) as ex: R=list(ex.map(job,map(int,sys.argv[1].split(',')) if len(sys.argv)>1 else range(94)))
print('TOTAL',sum(r[0] for r in R),'resolvable',sum(r[1] for r in R))

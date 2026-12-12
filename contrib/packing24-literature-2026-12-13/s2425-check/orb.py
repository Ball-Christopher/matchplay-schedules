import re,sys,pickle,itertools
s=open(sys.argv[1]).read(); bl,cl,out,p=pickle.load(open(sys.argv[2],'rb'))
g=re.search(r'autGroup := Group\( \[(.*?)\] \),',s,re.S).group(1)
gens=[]
for part in re.split(r'\)\s*,\s*\(',g):
    P=list(range(26))
    for c in re.findall(r'\(([\d,\s]+)\)',('('+part+')').replace('((','(').replace('))',')').replace(') (',')(')):
        c=[int(x) for x in c.split(',')]
        for a,b in zip(c,c[1:]+c[:1]): P[a]=b
    gens.append(tuple(P[i+1]-1 for i in range(25)))
G={tuple(range(25))}; fr=list(G)
while fr:
    nf=[]
    for h in fr:
        for k in gens:
            q=tuple(k[h[i]] for i in range(25))
            if q not in G: G.add(q); nf.append(q)
    fr=nf
bs={frozenset(b) for b in bl}
print('group order',len(G),'fixes p',all(h[p]==p for h in G),'preserves blocks',all({frozenset(h[x] for x in b) for b in bs}==bs for h in G))
R=[frozenset(frozenset(bl[i] for i in cl[k]) for k in o) for o in out]
seen=set()
for r in R:
    if r in seen: continue
    orb={frozenset(frozenset(frozenset(h[x] for x in b) for b in c) for c in r) for h in G}; seen|=orb
    print('orbit',len(orb),'stabiliser',len(G)//len(orb))
orth=lambda a,b: all(len(c&d)<=1 for c in a for d in b)
m=0
for k in range(2,6):
    n=sum(all(orth(R[i],R[j]) for i,j in itertools.combinations(S,2)) for S in itertools.combinations(range(len(R)),k)); print('mutually orthogonal sets of size',k,n)

"""Order three, complete: bowlers 6 three-cycles + a, b; weeks F1, F2 fixed, A and B standing for three weeks each. See README for why this is the only layout.
F1 holds {a,b}; F2 holds {a,C0},{b,C1}; exactly two whole-cycle trios elsewhere in F1, F2. Fixed weeks up to relabelling by nauty, then exact cover for A, B.
usage: z3cases.py part parts cpu out.txt"""
import sys,itertools,subprocess,random,pynauty
part,parts,tl,fn=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
a,b=18,19;sh=lambda p,k:p if p>17 else p//3*3+(p+k)%3
def orb(x,y):return min(tuple(sorted((sh(x,k),sh(y,k)))) for k in range(3))
def setparts(l):
    if not l: yield [];return
    for k in range(0,min(4,len(l))):
        for c in itertools.combinations(l[1:],k):
            for r in setparts([x for x in l[1:] if x not in c]): yield [(l[0],)+c]+r
def weeks(cyc,first):
    for P in setparts(cyc):
        if len(first)+sum(1 if len(q)==1 else 3 for q in P)>7: continue
        for off in itertools.product(*[list(itertools.product(range(3),repeat=len(q)-1)) for q in P]):
            gs=[tuple(g) for g in first];wh=set()
            for q,o in zip(P,off):
                if len(q)==1: gs.append(tuple(3*q[0]+i for i in range(3)));wh.add(q[0]);continue
                g=[3*q[0]]+[3*c+t for c,t in zip(q[1:],o)]
                gs+=[tuple(sh(x,k) for x in g) for k in range(3)]
            yield gs,wh
def used(gs):
    """couple orbits, one entry per use; a group kept by the symmetry uses each of its orbits once"""
    s=[]
    for g in {min(tuple(sorted(sh(x,k) for x in g)) for k in range(3)) for g in gs}:
        o=[orb(*q) for q in itertools.combinations(g,2)]
        s+=list(set(o)) if {sh(x,1) for x in g}==set(g) else o
    return s
def cert(F1,F2):
    """up to relabelling that keeps the symmetry or inverts it; arcs x -> x+d drawn as tail and head vertices (undirected, much faster than nauty's digraphs)"""
    r=[]
    for d in (1,2):
        adj={i:[] for i in range(20)}
        for i in range(18): adj[22+i]=[i,40+i];adj[40+i]=[sh(i,d)]
        adj[20]=[];adj[21]=[];n=58
        for w,F in ((20,F1),(21,F2)):
            for g in F: adj[n]=list(g);adj[w].append(n);n+=1
        col=[set(range(18)),{18,19},{20},{21},set(range(22,40)),set(range(40,58))]+([set(range(58,n))] if n>58 else [])
        r.append((n,pynauty.certificate(pynauty.Graph(n,adjacency_dict=adj,vertex_coloring=col))))
    return min(r)
f2=[];f1=[]
for gs,wh in weeks([2,3,4,5],[(a,0,1,2),(b,3,4,5)]):
    u=used(gs)
    if len(set(u))==len(u): f2.append((gs,wh,set(u)))
for gs,wh in weeks([0,1,2,3,4,5],[(a,b)]):
    if wh&{0,1}: continue
    u=used(gs)
    if len(set(u))==len(u): f1.append((gs,wh,set(u)))
c2={};seen={};raw=0
for x in f2: c2.setdefault(cert([],x[0]),x)
for g2,w2,u2 in c2.values():
    for g1,w1,u1 in f1:
        if len(w1)+len(w2)!=2 or w1&w2 or u1&u2: continue
        if any(len(g)==2 and any(len(h)==2 and set(g)&set(h) for h in g2) for g in g1): continue
        raw+=1;seen.setdefault(cert(g1,g2),(g1,g2,u1|u2))
cases=list(seen.values());print('F2',len(f2),'classes',len(c2),'F1',len(f1),'pairs',raw,'cases',len(cases),flush=True)
BO=[(g,[orb(*q) for q in itertools.combinations(g,2)]) for k in (2,3,4) for g in itertools.combinations(range(20),k)];BO=[(g,o) for g,o in BO if len(set(o))==len(o)]
rnd=random.Random(1);out=open(fn,'a');T=[0,0,0,0]
for ci,(g1,g2,u) in enumerate(cases):
    if ci%parts!=part: continue
    dbl={x//3 if x<18 else x for g in g1+g2 if len(g)==2 for x in g};it={};op=[]
    def I(k): return it.setdefault(k,len(it))
    for q in itertools.combinations(range(20),2):
        if orb(*q) not in u: I(orb(*q))
    for w in 'AB':
        for x in range(20): I((w,x))
    for c in range(6):
        if c not in dbl: I(('d',c))
    for g,o in BO:
        if any(z in u for z in o): continue
        c=[x//3 if x<18 else x for x in g]
        if len(g)==2 and (any(z in dbl or z>17 for z in c) or c[0]==c[1]): continue
        for w in 'AB':
            if a in g and (len(g)!=(3 if w=='A' else 4) or g[0]%3): continue
            op.append((g,w,[I(z) for z in o]+[I((w,x)) for x in g]+([I(('d',z)) for z in c] if len(g)==2 else [])))
    ip=list(range(len(it)));rnd.shuffle(ip);rnd.shuffle(op)
    r=subprocess.run(['./fx',tl],input=f'{len(it)} {len(op)}\n'+'\n'.join(f"{len(o[2])} {' '.join(str(ip[z]) for z in o[2])}" for o in op),capture_output=True,text=True).stdout.split('\n')
    s=r[-2];T[0]+=1;T[1]+=s.startswith('COMPLETE');T[2]+=int(s.split()[2])
    for l in r:
        if l.startswith('SOL'):
            W=[list(g1),list(g2)]+[[] for _ in range(6)];T[3]+=1
            for z in l.split()[1:]:
                g,w,_=op[int(z)]
                for k in range(3): W[2+3*(w=='B')+k].append([sh(x,k) for x in g])
            if max(map(len,W))>7: continue
            row=[]
            for w in W:
                q=['?']*20
                for i,g in enumerate(w):
                    for p in g:q[p]=str(i)
                row.append(''.join(q))
            out.write('|'.join(row)+'\n');out.flush()
    if T[0]%20==0 or not s.startswith('COMPLETE'): print(ci,[len(g) for g in g1],[len(g) for g in g2],'items',len(it),'opts',len(op),s,'| done',T,flush=True)
print('END cases',T[0],'complete',T[1],'nodes',T[2],'sols',T[3],flush=True)

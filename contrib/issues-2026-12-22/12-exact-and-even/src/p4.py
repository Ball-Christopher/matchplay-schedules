"""8-week patterns for 36 = 4 layers x G (G=Z3^2 or Z9) kept by the nine translations, whose set of couple classes is
kept by mu:(i,x)->(pi i, M x) (+C3 in layer 3), pi=(0 1 2): built from transversal weeks and weeks kept by a subgroup H of order 3.
Only those with a PERFECT lane rule are written. usage: p4.py z33|z9 I|U out.txt seed [C3]"""
import sys,random
from itertools import combinations,permutations,product
grp,mt,out,seed=sys.argv[1:5]; C3=int(sys.argv[5]) if len(sys.argv)>5 else 0; random.seed(int(seed)); Z9=grp=='z9'
A=[[((x+y)%9 if Z9 else (x%3+y%3)%3+3*((x//3+y//3)%3)) for y in range(9)] for x in range(9)]
N=[next(y for y in range(9) if A[x][y]==0) for x in range(9)]
S=[[A[x][N[y]] for y in range(9)] for x in range(9)]
if mt=='I': M=list(range(9))
elif Z9: M=[4*x%9 for x in range(9)]
else: M=[(x%3+x//3)%3+3*(x//3) for x in range(9)]
pi=[1,2,0,3]
pu={};k=0
for x in range(1,9):
    if x<N[x]: pu[x]=pu[N[x]]=k;k+=1
mi={};k=0
for i in range(4):
    for j in range(i+1,4): mi[i,j]=k;k+=1
def oid(p,q):
    if p//9>q//9:p,q=q,p
    i,j=p//9,q//9; d=S[q%9][p%9]
    return 4*i+pu[d] if i==j else 16+9*mi[i,j]+d
mu=lambda p:9*pi[p//9]+(A[M[p%9]][C3] if p>=27 else M[p%9])
rep=[None]*70
for p in range(36):
    for q in range(36):
        if p!=q: rep[oid(p,q)]=(p,q)
mo=[oid(mu(p),mu(q)) for p,q in rep]
def gset(B):
    s=0
    for a,b in combinations(B,2):
        o=1<<oid(a,b)
        if s&o:return 0
        s|=o
    return s
def ms(s): return sum(1<<mo[o] for o in range(70) if s>>o&1)
Ts=[((0,9+a,18+b,27+c)) for a,b,c in product(range(9),repeat=3)]
ts=[(T,gset(T)) for T in Ts]
blocks={'a':{}, 'b':{}, 'c':{}}
for T,s in ts:
    s2=ms(s)
    if s2==s: blocks['a'].setdefault(s,[]).append(('T',T))
    else:
        s3=ms(s2)
        if not(s&s2 or s&s3 or s2&s3):
            tr=[T]
            for _ in range(2):
                Q=sorted(mu(p) for p in tr[-1]); sh=N[Q[0]%9]; tr.append(tuple(p//9*9+A[p%9][sh] for p in Q))
            blocks['b'].setdefault(s|s2|s3,[tuple(('T',t) for t in tr)])
# subgroups of order 3
Hs=set()
for x in range(1,9):
    if A[A[x][x]][x]==0: Hs.add(frozenset((0,x,A[x][x])))
def add(p,t): return p//9*9+A[p%9][t]
for H in Hs:
    h=sorted(H); cos={x:min(A[x][t] for t in h) for x in range(9)}; reps=sorted(set(cos.values()))
    cid=[4*0+0]*36
    for p in range(36): cid[p]=1<<(3*(p//9)+reps.index(cos[p%9]))
    full=(1<<12)-1
    inv=[]
    for B in combinations(range(36),4):
        c=0;ok=1
        for p in B:
            if c&cid[p]:ok=0;break
            c|=cid[p]
        if not ok:continue
        s=gset(B)
        if not s: continue
        s2=ms(s)
        if s2==s: inv.append((B,c,s)); continue
        s3=ms(s2)
        if s&s2 or s&s3 or s2&s3: continue
        key=s|s2|s3
        if key in blocks['c']: continue
        B1=tuple(map(mu,B));B2=tuple(map(mu,B1)); done=0
        for t1 in reps:
            b1=tuple(add(p,t1) for p in B1); c1=0
            for p in b1:c1|=cid[p]
            if c1&c: continue
            for t2 in reps:
                b2=tuple(add(p,t2) for p in B2);c2=0
                for p in b2:c2|=cid[p]
                if not c2&(c|c1): blocks['c'][key]=[('W',tuple(h),(B,b1,b2))];done=1;break
            if done:break
    for x,y,z in combinations(inv,3) if len(inv)<200 else []:
        if not(x[1]&y[1] or x[1]&z[1] or y[1]&z[1] or x[2]&y[2] or x[2]&z[2] or y[2]&z[2]): blocks['c'].setdefault(x[2]|y[2]|z[2],[('W',tuple(h),(x[0],y[0],z[0]))])
print(grp,mt,'invariant T',len(blocks['a']),'T triples',len(blocks['b']),'H weeks',len(blocks['c']),flush=True)
a=[(s,v[0:1]) for s,v in blocks['a'].items()]
# lanes: offsets per layer distinct
def lanes(weeks):
    opts=[]
    for w in weeks:
        o=[]
        if w[0]=='T':
            for e in range(9): o.append((e,sum(1<<(9*(p//9)+S[e][p%9]) for p in w[1])))
        else:
            H,B=w[1],w[2]; cos=[min(A[x][t] for t in H) for x in range(9)]
            for l in permutations(range(9),3):
                if len({cos[x] for x in l})<3: continue
                m=0;ok=1
                for q in range(3):
                    for p in B[q]:
                        b=1<<(9*(p//9)+S[l[q]][p%9])
                        if m&b: ok=0
                        m|=b
                if ok:o.append((l,m))
        if not o:return None
        opts.append(o)
    idx=sorted(range(len(weeks)),key=lambda i:len(opts[i])); idx.sort(key=lambda i:weeks[i][0]=='T')
    ch=[None]*len(weeks)
    def rec(k,u):
        if k==len(idx):return True
        for l,m in opts[idx[k]]:
            if not m&u:
                ch[idx[k]]=l
                if rec(k+1,u|m):return True
        return False
    return ch if rec(0,0) else None
f=open(out,'w'); seen=set(); nl=0
def tryp(parts):
    global nl
    s=0; w=[]
    for x,v in parts:
        s|=x; w+= list(v[0]) if isinstance(v[0][0],tuple) else [v[0]]
    if s in seen:return
    seen.add(s); l=lanes(w)
    if l: nl+=1; f.write(repr((s,w,l))+'\n')
import time; t0=time.time()
big=[(s,v,'b') for s,v in blocks['b'].items()]+[(s,v,'c') for s,v in blocks['c'].items()]
cp=[(x,y) for x,y in combinations(a,2) if not x[0]&y[0]]
print('a pairs',len(cp))
c=[(s,v) for s,v in blocks['c'].items()];b=[(s,v) for s,v in blocks['b'].items()]
while time.time()-t0<60 and c:
    x=random.choice(c); y=random.choice(b+c)
    if x[0]&y[0] or not cp:continue
    s=x[0]|y[0]
    k=[p for p in cp if not (p[0][0]|p[1][0])&s]
    if k: tryp([x,y,*random.choice(k)])
n1=len(seen),nl
# five fixed + one H week
t0=time.time()
while time.time()-t0<40 and c and len(a)>4:
    x=random.choice(c);s=x[0];p=[x];q=a[:];random.shuffle(q)
    for z in q:
        if not z[0]&s: p.append(z);s|=z[0]
        if len(p)==6: tryp(p);break
print('2+2 sets, with perfect lanes',n1,' all',len(seen),nl)

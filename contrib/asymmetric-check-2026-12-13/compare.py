"""Compare the order-three sets with Astra's up to isomorphism and test every list for weeks.
Run in a folder holding designs (Astra's quartets output), t/*.txt, d13 and d38. Needs pynauty."""
import sys,glob
from multiprocessing import Pool
import pynauty
def dec(s): 
    p=[ord(c)-65 if c<='Z' else ord(c)-97+26 for c in s]; return [tuple(sorted(p[i:i+4])) for i in range(0,len(p),4)]
def cert(bl):
    n=max(max(b) for b in bl)+1
    g=pynauty.Graph(n+len(bl),adjacency_dict={n+i:list(b) for i,b in enumerate(bl)},vertex_coloring=[set(range(n)),set(range(n,n+len(bl)))])
    return pynauty.certificate(g)
def weeks(bl):
    n=max(max(b) for b in bl)+1; nw=(n-1+2)//3   # 26->9, 38->13
    cov={(a,b) for q in bl for a in q for b in q if a<b}; assert len(cov)==6*len(bl)
    dbl=[(a,b) for a in range(n) for b in range(a+1,n) if (a,b) not in cov]; assert len(dbl)==n//2 and len({x for e in dbl for x in e})==n
    items=[sum(1<<x for x in q) for q in bl]+[sum(1<<x for x in e) for e in dbl]; B=len(bl)
    at=[[i for i,m in enumerate(items) if m>>x&1] for x in range(n)]; full=(1<<n)-1; cw=[]
    cap=n//2-(nw-1)  # each other week needs at least one doubles pair
    def rec(u,sel,d):
        if u==full: cw.append(sum(1<<i for i in sel)); return
        x=(~u&(u+1)).bit_length()-1
        for i in at[x]:
            if not items[i]&u and (i<B or d<cap): rec(u|items[i],sel+[i],d+(i>=B))
    rec(0,[],0)
    tot=(1<<len(items))-1; un=0
    for w in cw: un|=w
    ok=False
    if un==tot:
        def s(u):
            if u==tot: return True
            x=(~u&(u+1)).bit_length()-1
            return any(s(u|w) for w in cw if w>>x&1 and not w&u)
        ok=s(0)
    return len(cw),ok
def job(bl): return cert(bl),weeks(bl)
if __name__=='__main__':
    mine=[dec(l.strip()) for f in glob.glob('t/*.txt') for l in open(f)]
    bits=lambda m:tuple(i for i in range(26) if m>>i&1)
    astra=[]
    for l in open('designs'):
        v=list(map(int,l.split()))[1:]; astra.append([b for b in map(bits,v) if len(b)==4])
    assert all(len(b)==52 for b in astra+mine)
    with Pool(15) as p:
        a=set(p.map(cert,astra,200)); 
        r=p.map(job,mine,200)
        m={c for c,_ in r}
        print('26 order3: astra lists',len(astra),'classes',len(a),'| mine lists',len(mine),'classes',len(m),'equal',a==m)
        byc={c:w for c,w in r}; print('candidate weeks over classes',sum(w[0] for w in byc.values()),'resolvable',sum(w[1] for _,w in r))
        for f in('d13','d38'):
            D=[dec(l.strip()) for l in open(f)]; r=p.map(job,D,20); print(f,len(D),'classes',len({c for c,_ in r}),'cand weeks',sum(w[0] for _,w in r),'resolvable',sum(w[1] for _,w in r))

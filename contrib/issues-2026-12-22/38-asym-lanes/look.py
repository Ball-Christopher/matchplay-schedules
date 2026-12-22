import sys
from collections import Counter
from itertools import combinations
def load(f,n=3):
    L=open(f).read().split('\n'); r=[]
    for l in L:
        if l.startswith('SOLVED'):
            k,rest=l.split(' ',2)[1:]; r.append((int(k),[[ (int(g.split()[0]),tuple(map(int,g.split()[1:]))) for g in w.split(',')] for w in rest.split('|')]))
    return r
if __name__=='__main__':
    for K,W in load(sys.argv[1])[:int(sys.argv[2])]:
        v=sum(len(g) for _,g in W[0]); G=len(W[0]); c=[[0]*G for _ in range(v)]; m=Counter(); wk={}
        for w,k in enumerate(W):
            for l,g in k:
                for p in g: c[p][l]+=1
                for e in combinations(g,2): m[e]+=1; wk.setdefault(e,[]).append(w)
        print('off',K,[(p,c[p]) for p in range(v) if min(c[p])<1 or max(c[p])>2])
        print('  repeats',[(e,wk[e]) for e in m if m[e]>1])
        # columns per block
        full=(1<<v)-1; cols=Counter(); tot=0; R=len(W); B=[[sum(1<<p for p in g) for _,g in k] for k in W]
        def rec(w,o,t,ch):
            global tot
            if bin(full&~o).count('1')>4*(R-w): return
            if w==R:
                tot+=1; cols.update(enumerate(ch)); return
            for i,b in enumerate(B[w]):
                if b&t: continue
                rec(w+1,o|b,t|(o&b),ch+[i])
        rec(0,0,0,[])
        print('  exact columns',tot); 
        for w in range(R): print('   week',w,[(W[w][i][1],cols[w,i]) for i in range(G)])

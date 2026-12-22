"""8-week patterns (lines 'W ... | ... | weeks') : all lanes = one foursome a week, no bowler twice; then exact cover of the 72
foursomes by nine lanes (perfect pattern with no assumption on lanes). Complete. usage: p4lanes.py weeks0.txt"""
import sys
A=lambda x,y:(x%3+y%3)%3+3*((x//3+y//3)%3)
H=[(0,1,2),(0,3,6),(0,4,8),(0,5,7)]
def weeks(v):
    W=[];i=0
    while i<len(v):
        h=v[i]
        if h<0:
            q=v[i+1:i+5]; W.append([[p//9*9+A(p%9,t) for p in q] for t in range(9)]); i+=5
        else:
            qs=[v[i+1+4*a:i+5+4*a] for a in range(3)]; seen=set()
            for s in range(9):
                if s in seen:continue
                seen|={A(s,t) for t in H[h]}
                W.append([[p//9*9+A(p%9,A(s,t)) for p in q] for q in qs for t in H[h]])
            i+=13
    return W
if __name__=='__main__':
    for n,l in enumerate(x for x in open(sys.argv[1]) if x.startswith('W')):
        W=weeks(list(map(int,l.split('|')[2].split()))); assert len(W)==8 and all(sorted(p for g in w for p in g)==list(range(36)) for w in W)
        M=[[sum(1<<p for p in g) for g in w] for w in W]; cols=[]
        def rec(k,u,c):
            if k==8: cols.append(sum(1<<(9*i+g) for i,g in enumerate(c)));return
            for g in range(9):
                if not M[k][g]&u: rec(k+1,u|M[k][g],c+[g])
        rec(0,0,[])
        by=[[c for c in cols if c>>i&1] for i in range(72)]; best=0;nod=0;sol=[]
        def ex(u,ch,cand):
            global best,nod
            nod+=1; best=max(best,len(ch))
            if sol or nod>200000:return
            if len(ch)==9: sol.append(ch);return
            b=None
            cn=[0]*72
            for c in cand:
                x=c
                while x: y=x&-x; cn[y.bit_length()-1]+=1; x^=y
            i=min((i for i in range(72) if not u>>i&1),key=lambda i:cn[i])
            if not cn[i]:return
            for c in cand:
                if c>>i&1: ex(u|c,ch+[c],[d for d in cand if not d&c])
        ex(0,[],cols)
        print(n,'lanes',len(cols),'nodes',nod,'most disjoint',best,'PERFECT' if sol else '',flush=True)
        if sol: print('SOL',n,sol[0],l.strip())

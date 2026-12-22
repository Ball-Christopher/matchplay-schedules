"""Write polish2 input: current round 1 pinned, round 2 = a source's weeks with its clash-free parts in a chosen order,
the first part sharing round 1's last block.   mk.py OUT NAME SOURCE START:LEN,START:LEN,..   (parts of SOURCE, weeks from 0)"""
import sys,json
from blocks import load,cuts
R='/Users/chris/Documents/projects/League/schedules/'
def build(name,src,parts,k):
    W=load(R+name+'.json',k); S=load(R+src+'.json',k); g=cuts(W); R2=[]; B=g[:]
    for j,(a,n) in enumerate(parts):
        R2+=S[a:a+n]
        if j: B.append(n)
        else: B[-1]+=n
    assert len(R2)==len(W); return W+R2,B
if __name__=='__main__':
    out,name,src,ps=sys.argv[1:5]; k=int(name[0]); parts=[tuple(map(int,p.split(':'))) for p in ps.split(',')]
    W,B=build(name,src,parts,k); n=len(W)//2; v=k*len(W[0]); L=len(W[0])
    o=[name.replace('/','_'),v,0,L,len(W)]+[i for i,b in enumerate(B) for _ in range(b)]+[0]*n+[1]*n+[1]*n+[0]*n
    for w in W:
        for g in w: o+=[1,k,*g]
    open(out,'w').write('1\n'+' '.join(map(str,o))+'\n'); json.dump(W,open(out+'.json','w'))

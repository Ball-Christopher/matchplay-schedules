"""Lower bound on the worst sharing of each draw, given the fields ranked above it (ten fields, links; not the takeover gap).
With B = qM + r every bowler has a set E of r pairs visited once more than the others, U = c + |E n E'| - meetings, c = q*q*M + 2qr.
Sharing <= t needs |E n E'| - meetings <= t - c for every couple. A linear program looks for numbers of couples A[j,k]
(|E n E'| = j, k meetings) with the totals every draw must have:
  couples; meetings; repeats; both ends of the meeting range; sum of j; sum of j(j-1) (from the links when B < M, a floor otherwise);
  Delsarte's inequalities for sets of r pairs out of M; the floor on couples meeting in two blocks (overlap argument).
No solution at t => no draw at t.   uv run -q --with ortools --with numpy python bound.py   writes work/lb.json"""
import json,os,sys
from math import comb
from fractions import Fraction as F
from ortools.sat.python import cp_model
H=os.path.dirname(os.path.abspath(__file__));Q=os.path.realpath(H+"/../../../qualifying")
c2=lambda x:x*(x-1)//2
def hahn(M,r,i,x):
    """Johnson scheme J(M,r): eigenvalue ratio Q_i at distance x (|E n E'| = r-x), scaled to an integer"""
    mu=comb(M,i)-(comb(M,i-1) if i else 0)
    s=sum(F((-1)**j*comb(i,j)*comb(M+1-i,j)*comb(x,j),comb(r,j)*comb(M-r,j)) for j in range(i+1))
    return mu*s
def need(M,K,B):
    """floor on the sum over couples of C(meetings,2): model.overlap_repeats' argument"""
    q,r=divmod(B,M);stay=M*K*(r*c2(q+1)+(M-r)*c2(q));cost=[]
    for d in range(K+1):
        a,b=divmod(K-d,M-1);cost.append(c2(d)+b*c2(a+1)+(M-1-b)*c2(a))
    best=[0]+[10**9]*stay
    for _ in range(M*c2(B)):best=[min(best[x-d]+cost[d] for d in range(min(K,x)+1)) for x in range(stay+1)]
    return best[stay]
def feasible(s,t,links=True):
    M,K,B=s["M"],s["K"],s["B"];n=M*K;q,r=divmod(B,M);c=q*q*M+2*q*r;sc=s["score"]
    m=cp_model.CpModel();lo,hi=-sc["neg_min_meet"],sc["max_meet"];C=c2(n);A={}
    for j in range(max(0,2*r-M),r+1):
        for k in range(lo,hi+1):
            if j-k>t-c:continue
            if q==0 and (k>j or (j==B and k==B-1)):continue
            A[j,k]=m.NewIntVar(0,C,"")
    S=lambda f:sum(f(j,k)*v for (j,k),v in A.items())
    m.Add(S(lambda j,k:1)==C);m.Add(S(lambda j,k:k)==B*M*c2(K));m.Add(S(lambda j,k:max(0,k-1))==sc["repeats"])
    m.Add(S(lambda j,k:int(k==lo))>=1);m.Add(S(lambda j,k:int(k==hi))>=1);m.Add(S(lambda j,k:j)==M*c2(K*r))
    m.Add(S(lambda j,k:c2(k))>=need(M,K,B))
    lt,lp=n*c2(r),c2(M);a,b=divmod(lt,lp);low=b*c2(a+1)+(lp-b)*c2(a);pairs=S(lambda j,k:c2(j));m.Add(pairs>=low)
    if q==0 and links:
        l=s["links"];x,y=l["min_link"],l["max_link"]
        cnt=[m.NewIntVar(0,lp,"") for _ in range(x,y+1)];m.Add(sum(cnt)==lp);m.Add(sum(v*(x+i) for i,v in enumerate(cnt))==lt);m.Add(cnt[0]>=1);m.Add(cnt[-1]>=1)
        m.Add(pairs==sum(v*c2(x+i) for i,v in enumerate(cnt)))
    for i in range(1,min(r,M-r)+1):
        w={j:hahn(M,r,i,r-j) for j in range(r+1) if r-j<=M-r};den=1
        for v in w.values():den=den*v.denominator//__import__("math").gcd(den,v.denominator)
        e=n*int(w[r]*den)+2*S(lambda j,k:int(w[j]*den))
        m.Add(e==0) if i==1 else m.Add(e>=0)
    z=cp_model.CpSolver();z.parameters.num_workers=1;z.parameters.max_time_in_seconds=20;st=z.Solve(m)
    return {cp_model.INFEASIBLE:False,cp_model.OPTIMAL:True,cp_model.FEASIBLE:True}.get(st)
def threshold(s,t):
    """nobody meets twice, sharing at most 1, B < M: any two of the bowlers linking pairs p and q meet on p or on q, not both. Meeting on
    p and meeting on q are each transitive, so all of them meet on one pair (or there are only two): at most max(2,B-1) of them."""
    M,K,B=s["M"],s["K"],s["B"]
    return not(t==1 and B<M and s["score"]["max_meet"]==1 and -(-M*K*c2(B)//c2(M))>max(2,B-1))
def main():
    out={};S=json.load(open(Q+"/schemes.json"))["schemes"];from collections import Counter;cnt=Counter()
    new=json.load(open(H+"/best.json")) if os.path.exists(H+"/best.json") else {}
    sys.path.insert(0,Q);import model
    for s in S:
        if s["B"]<2:continue
        if s["id"] in new:
            d=new[s["id"]]["draw"];r=model.evaluate(d);s["score"]=dict(zip(s["score"],r["score"]));s["sharing"]=r["sharing"];s["links"]=model.links(d)
        h=s["sharing"]
        assert feasible(s,h["share_max"]) is True,("control",s["id"])     # the published draw must fit
        t=h["share_target"]
        while t<h["share_max"] and (feasible(s,t) is False or not threshold(s,t)):t+=1
        out[s["id"]]=t;cnt[h["share_max"]-t]+=1
        if t>h["share_target"]:print(s["id"],"even",h["share_target"],"bound",t,"now",h["share_max"],"OPTIMAL" if t==h["share_max"] else "")
    json.dump(out,open(H+"/work/lb.json","w"));print("above the bound:",sorted(cnt.items()))
if __name__=="__main__":main()

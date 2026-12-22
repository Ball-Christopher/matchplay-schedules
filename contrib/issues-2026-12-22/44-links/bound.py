"""Lower bound on the takeover total (succ_sum) for a draw with B < M, nobody back on a pair and nobody meeting twice,
given how many bowlers link each couple of pairs.
For a couple of bowlers let i, j = pairs where one, the other came first. |D| = i+j-2min(i,j), and min(i,j) <= i*j =
number of couples of pairs (p,q) on which they come in opposite orders ("opposed"). i+j added over couples is fixed:
T = M*C(B,2)*K^2. So succ_sum >= T - 2 * sum over (p,q) of the most opposed couples among its co(p,q) linking bowlers.
That maximum is found by listing every set of visit times (tp != tq, all different, at most K bowlers on a pair at once)."""
from itertools import combinations
from math import comb
from functools import lru_cache
@lru_cache(None)
def opp(c,B,K):
    ty=[(s,t) for s in range(B) for t in range(B) if s!=t];best=0
    for x in combinations(ty,c):
        if any(sum(a[z]==t for a in x)>K for z in(0,1) for t in range(B)):continue
        best=max(best,sum((a[0]-b[0])*(a[1]-b[1])<0 for a,b in combinations(x,2)))
    return best
def bound(M,K,B,co):return M*comb(B,2)*K*K-2*sum(opp(c,B,K) for c in co)
def even(M,K,B):
    C=comb(M,2);q,r=divmod(M*K*comb(B,2),C);return [q+1]*r+[q]*(C-r)
if __name__=="__main__":
    for M,K,B in((6,2,3),(8,2,3),(10,2,3),(9,2,4),(10,2,4),(10,3,3),(8,3,4),(6,4,3),(10,4,3),(8,4,4),(10,4,4),(10,5,3)):
        co=even(M,K,B);T=M*comb(B,2)*K*K;print(M,K,B,"links",min(co),max(co),[opp(c,B,K) for c in sorted(set(co))],"T",T,"even share",-(-T//comb(M*K,2)),"succ_sum >=",bound(M,K,B,co))

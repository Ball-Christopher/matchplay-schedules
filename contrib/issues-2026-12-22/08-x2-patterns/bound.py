"""Fewest patterns any round 2 can give, from round 1's own cuts: g-1 + ceil((t+r)/L)."""
from blocks import load,cuts
for n in ('3way/v18','3way/v30','4way/v24'):
    k=int(n[0]); W=load(str(__import__('pathlib').Path(__file__).resolve().parents[3])+'/'+n+'.json',k); c=cuts(W); v=k*len(W[0]); L=(v-1)//(k-1); r=len(W)
    print(n,'round 1 cuts',c,'last block',c[-1],'longest clash-free run at most',L,'-> at least',len(c)-1-(-(c[-1]+r)//L))

"""Separate check of draws/*.json: imports nothing from the library or the searches (score() is 42-sharing/check.py's, which recounts
everything from each bowler's itinerary). Every measure above walking must be no worse in any single place, stays and quick returns
no more, and the walk key better. Also renumbers every draw with up to 8 pairs in every way in Python, to test orders.cpp.
Writes table.md. The published draws are read from the library.
  uv run -q --with numpy python check.py"""
import json,os,sys
from itertools import permutations
from collections import Counter,defaultdict
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));Q=os.path.realpath(H+"/../../../qualifying")
TEN="pair_spread max_meet max_follow repeats follow_repeats max_ufollow ufollow_repeats neg_min_meet side_spread pos_spread".split()
HELD={"M8_K4_B10","M8_K4_B11","M8_K4_B12","M10_K4_B10","M10_K5_B7","M10_K5_B8"}
LOW=["groups","unlinked","link_spread","succ_max","share_max","succ_sum","share_over","stays","quick_returns"];HIGH=["min_link","lambda2"]
def score(d):
    B,M,K=len(d),len(d[0]),len(d[0][0]);n=M*K
    P=np.full((n,B),-1);Z=np.full((n,B),-1)
    for t,blk in enumerate(d):
        assert len(blk)==M
        for p,g in enumerate(blk):
            assert len(g)==K
            for z,x in enumerate(g):
                assert 1<=x<=n and P[x-1,t]<0;P[x-1,t]=p;Z[x-1,t]=z
    assert (P>=0).all()
    same=P[:,None,:,None]==P[None,:,None,:]                 # a in block t, b in block u, on one pair
    iu=np.triu_indices(n,1);meet=np.einsum("abtt->ab",same.astype(int))
    late=np.tril(np.ones((B,B),int),-1)                     # t later than u
    over=np.einsum("abtu,tu->ab",same.astype(int),late);gap=np.abs(over-over.T)[iu];sh=(over+over.T)[iu]
    # frames: on frame f place z bowls on lane (z+f)%2, after those of lower place; the bowler before you on that lane
    fol=np.zeros((n,n),int)
    for blk in d:
        for g in blk:
            lane=defaultdict(list);got=set()
            for f in range(6):
                for z,x in enumerate(g):lane[(z+f)%2].append(x-1)
            for L in lane.values():
                for u,v in zip(L,L[1:]):
                    if u!=v:got.add((v,u))
            for v,u in got:fol[v,u]+=1
    ex=lambda a:int(np.maximum(a-1,0).sum());vis=np.array([[(P[x]==p).sum() for p in range(M)] for x in range(n)]);pl=np.array([[(Z[x]==k).sum() for k in range(K)] for x in range(n)]);left=(Z%2==0).sum(1)
    mt=meet[iu];both=(fol+fol.T)[iu]
    ten=[int(np.ptp(vis,axis=1).max()),int(mt.max()),int(fol.max()),ex(mt),ex(fol),int(both.max()),ex(both),-int(mt.min()),int(np.ptp(left)),int(np.ptp(pl,axis=1).max())]
    on=(vis>0).astype(int);lk=(on.T@on)[np.triu_indices(M,1)]
    A=((meet>0)&~np.eye(n,dtype=bool)).astype(int);seen={0};st=[0];g=0;todo=set(range(n))
    while todo:
        g+=1;st=[todo.pop()]
        while st:
            for y in np.nonzero(A[st.pop()])[0]:
                if y in todo:todo.discard(int(y));st.append(int(y))
    lam=np.sort(np.linalg.eigvals(np.diag(A.sum(1))-A).real)[1]
    mv=np.abs(np.diff(P,axis=1));tg=-(-int(sh.sum())//len(sh))
    return dict(ten=ten,groups=g,unlinked=int((lk==0).sum()),min_link=int(lk.min()),link_spread=int(np.ptp(lk)),succ_max=int(gap.max()),share_max=int(sh.max()),
        succ_sum=int(gap.sum()),share_over=int(np.maximum(sh-tg,0).sum()),share_target=tg,lambda2=round(float(lam),3)+0.0,worst_walk=int(mv.sum(1).max()),longest_move=int(mv.max()),total_walk=int(mv.sum()),
        stays=int((mv==0).sum()),quick_returns=int((P[:,2:]==P[:,:-2]).sum()))
def key(s):return (s["worst_walk"]+s["longest_move"],s["worst_walk"],s["total_walk"])
def best_names(d):
    M=len(d[0]);n=M*len(d[0][0]);P=np.zeros((n,len(d)),int)
    for t,b in enumerate(d):
        for p,g in enumerate(b):
            for x in g:P[x-1,t]=p
    b=(999,)
    for q in permutations(range(M)):
        if q[0]>q[-1]:continue
        mv=np.abs(np.diff(np.array(q)[P],axis=1));w=int(mv.sum(1).max());b=min(b,(w+int(mv.max()),w,int(mv.sum())))
    return b
def main():
    S={s["id"]:s for s in json.load(open(Q+"/schemes.json"))["schemes"]};info=json.load(open(H+"/results.json"))
    n=bad=opt0=opt1=tested=0;tot=Counter();ch=Counter();rows=[];cross=Counter();first=Counter()
    for i,s in S.items():
        if s["B"]<2:continue
        o=score(s["draw"]);st={**s["succession"],**s["sharing"],**s["walk"],**s["links"]};z=info.get(i)
        assert o["ten"]==[s["score"][k] for k in TEN] and all(o[k]==st[k] for k in LOW+HIGH+["worst_walk","longest_move","total_walk"]),i
        w=o;p=f"{H}/draws/{i}.json"
        if z:
            assert tuple(z["before"])==key(o),("published draw has changed since the runs",i)
        if os.path.exists(p):
            j=json.load(open(p));w=score(j["draw"]);n+=1
            ok=j["id"]==i and i not in HELD and s["type"]!="rule" and len(j["draw"])==s["B"] and all(a<=b for a,b in zip(w["ten"],o["ten"])) and all(w[k]<=o[k] for k in LOW) and all(w[k]>=o[k] for k in HIGH) and key(w)<key(o)
            if not ok:bad+=1;print("REJECTED",i,o,w)
            for k in LOW+HIGH:
                if w[k]!=o[k]:ch[k]+=1
            ch["ten"]+=w["ten"]!=o["ten"]
            for k in ("worst_walk","longest_move","total_walk"):
                if w[k]!=o[k]:first[k+(" up" if w[k]>o[k] else " down")]+=1
        if z:
            assert key(w)==tuple(z["after"]),i
            if s["M"]<=(5 if "quick" in sys.argv else 8):assert best_names(s["draw"])==tuple(z["renumbered"]) and best_names(j["draw"] if w is not o else s["draw"])==key(w),i;tested+=1
        lb=s["walk_lower_bound"];lk=(lb["worst_walk"]+lb["longest_move"],lb["worst_walk"],lb["total_walk"]);opt0+=key(o)==lk;opt1+=key(w)==lk
        for k in ("worst_walk","longest_move","total_walk"):tot[k,0]+=o[k];tot[k,1]+=w[k]
        cross[0]+=o["longest_move"]==s["M"]-1;cross[1]+=w["longest_move"]==s["M"]-1
        f=lambda r:f"{r['worst_walk']} / {r['longest_move']} / {r['total_walk']}"
        rows.append(f"| {s['M']} × {s['K']}, {s['B']} | {f(o)} | {f(w) if w is not o else '='} | {lb['worst_walk']} / {lb['longest_move']} / {lb['total_walk']} | {'nested, not touched' if not z else 'yes' if tuple(z['renumbered'])==key(o) else 'no'} | {'' if not z else 'yes' if z['after_renum_proved'] else 'no'} | {'' if not z else 'yes' if z['after_order_proved'] else 'no'} |")
    open(H+"/table.md","w").write("Walks are worst bowler / longest move / total. '=' means no better draw was found. 'Best over renumberings': every order of the pairs tried. 'Block orders too': also every block order that keeps takeovers, stays and quick returns no worse, each with every renumbering.\n\n| Pairs × bowlers, blocks | Published | New | Lower bound | Published best over renumberings | New (or kept) best over renumberings | Block orders too |\n|---|---|---|---|---|---|---|\n"+"\n".join(rows)+"\n")
    print(n,"new draws,",bad,"rejected; all published numbers reproduced;",tested,"sizes renumbered in Python");print("changed above walking (all for the better)",dict(ch));print("walking fields",dict(first));print("totals",dict(tot));print("at the lower bound",opt0,"->",opt1,"; whole centre crossed",cross[0],"->",cross[1])
if __name__=="__main__":main()

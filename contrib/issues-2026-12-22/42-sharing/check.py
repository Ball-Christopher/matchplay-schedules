"""Separate check of links/*.json: imports nothing from the library or the searches. Everything is recounted from each bowler's
itinerary (pair, place) and compared with the published draw. Writes table.md.
  uv run -q --with numpy python check.py"""
import json,os,sys
from collections import Counter,defaultdict
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));Q=os.path.realpath(H+"/../../../qualifying")
F=["ten","groups","unlinked","min_link","link_spread","succ_max","share_max","succ_sum","share_over","lambda2","worst_walk","longest_move","total_walk","stays","quick_returns"]
T=["Ten fields","Groups","Unlinked","Min link","Link spread","Takeover max","Sharing max","Takeover sum","Sharing over","λ₂","Worst walk","Longest move","Total walk","Stays","Quick returns"]
TEN="pair_spread max_meet max_follow repeats follow_repeats max_ufollow ufollow_repeats neg_min_meet side_spread pos_spread".split()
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
def order(s):return (s["ten"],s["groups"],s["unlinked"],-s["min_link"],s["link_spread"],s["succ_max"],s["share_max"],s["succ_sum"],s["share_over"],-s["lambda2"],s["worst_walk"]+s["longest_move"],s["worst_walk"],s["total_walk"])
def main():
    S={s["id"]:s for s in json.load(open(Q+"/schemes.json"))["schemes"]};gate=json.load(open(H+"/gate.json"));bad=0;first=Counter();up=Counter();tot=Counter()
    held={"M8_K4_B10","M8_K4_B11","M8_K4_B12","M10_K4_B10","M10_K4_B11","M10_K5_B7","M10_K5_B8","M8_K4_B6"}
    out=["| Draw | | "+" | ".join(T)+" |","|"+"---|"*(len(T)+2)];before=Counter();after=Counter();n=0
    for i,s in S.items():
        if s["B"]<2:continue
        o=score(s["draw"]);st={**s["succession"],**s["sharing"],**s["walk"],**s["links"]};assert o["ten"]==[s["score"][k] for k in TEN] and all(o[k]==st[k] for k in F[1:]),(i,o,st)
        w=o;p=f"{H}/links/{i}.json"
        if os.path.exists(p):
            j=json.load(open(p));w=score(j["draw"]);n+=1
            ok=j["id"]==i and i not in held and order(w)<order(o) and all(a<=b for a,b in zip(w["ten"],o["ten"])) and w["stays"]<=gate[i][0] and w["quick_returns"]<=gate[i][1] and w["groups"]==1
            if not ok:bad+=1;print("REJECTED",i,o,w)
            for k in F:
                if w[k]!=o[k]:first[k]+=1;break
            for k in F[1:]:
                tot[k,"old"]+=o[k];tot[k,"new"]+=w[k]
                if w[k]!=o[k]:up[k,"up" if w[k]>o[k] else "down"]+=1
            f=lambda v:" ".join(map(str,v)) if isinstance(v,list) else str(v)
            out.append(f"| {s['M']}×{s['K']}, {s['B']} blocks (even share {o['share_target']}) | old | "+" | ".join(f(o[k]) for k in F)+" |")
            out.append("| | new | "+" | ".join(("**%s**" if w[k]!=o[k] else "%s")%f(w[k]) for k in F)+" |")
        before[o["share_max"]-o["share_target"]]+=1;after[w["share_max"]-w["share_target"]]+=1
    open(H+"/table.md","w").write("Bold marks a change. The ranking runs left to right, except that walking compares worst walk + longest move first. Stays and quick returns are limits, not scores. Ten fields: "+", ".join(TEN)+".\n\n"+"\n".join(out)+"\n")
    print(n,"new draws,",bad,"rejected; all published numbers reproduced");print("worst sharing above the even share, before",sorted(before.items()),"after",sorted(after.items()))
    print("first field to change",dict(first));print("moved",{f"{a} {b}":v for (a,b),v in sorted(up.items())});print("totals over the new draws",{a:(tot[a,'old'],tot[a,'new']) for a in F[1:]})
if __name__=="__main__":main()

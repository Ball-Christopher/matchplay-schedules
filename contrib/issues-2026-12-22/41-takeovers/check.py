"""Separate check of links/*.json: shares no code with model.py or the searches. Recounts everything from a frame-by-frame
playing of each block, compares with the published draw, then runs qualifying/verify.py on a copy of the library with the new draws.
  uv run -q --with numpy python check.py            writes table.md"""
import json,os,sys,subprocess
from collections import Counter,defaultdict
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));Q=os.path.realpath(H+"/../../../qualifying")
def play(g):
    """who bowls straight after whom: twelve frames, starting lanes alternate, everyone changes lane each frame"""
    K=len(g);seq={0:[],1:[]}
    for f in range(12):
        for q,x in enumerate(g):seq[(q+f)%2].append(x)
    out=set()
    for l in seq.values():
        for a,b in zip(l,l[1:]):out.add((b,a))
    return out
def score(d):
    B,M,K=len(d),len(d[0]),len(d[0][0]);n=M*K;X=range(1,n+1)
    for blk in d:assert len(blk)==M and all(len(g)==K for g in blk) and sorted(sum(blk,[]))==list(X)
    at=np.zeros((B,n+1),int);vis=np.zeros((n+1,M),int);pos=np.zeros((n+1,K),int);fol=Counter();meet=Counter()
    for t,blk in enumerate(d):
        for p,g in enumerate(blk):
            for e in play(g):
                if e[0]!=e[1]:fol[e]+=1
            for q,x in enumerate(g):
                at[t,x]=p;vis[x,p]+=1;pos[x,q]+=1
                for y in g[q+1:]:meet[frozenset((x,y))]+=1
    C=[(a,b) for a in X for b in range(a+1,n+1)];mt=[meet[frozenset(c)] for c in C];uf=[fol[a,b]+fol[b,a] for a,b in C]
    v=vis[1:];ps=pos[1:];left=ps[:,::2].sum(1);r=lambda z:sum(max(0,int(i)-1) for i in z)
    ten=[int((v.max(1)-v.min(1)).max()),max(mt),max(fol.values()),r(mt),r(fol.values()),max(uf),r(uf),-min(mt),int(left.max()-left.min()),int((ps.max(1)-ps.min(1)).max())]
    over=np.zeros((n+1,n+1),int)                      # over[a,b]: a takes over from b
    for p in range(M):
        seen=Counter()
        for t in range(B):
            here=d[t][p]
            for a in here:
                for b,k in seen.items():
                    if a!=b:over[a,b]+=k
            for b in here:seen[b]+=1
    gap=[abs(int(over[a,b]-over[b,a])) for a,b in C];sh=[int(over[a,b]+over[b,a]) for a,b in C];tg=-(-sum(sh)//len(sh))
    u=(v>0).astype(int);L=u.T@u;lk=[int(L[p,q]) for p in range(M) for q in range(p)]
    A=np.zeros((n,n));
    for (a,b),m in zip(C,mt):
        if m:A[a-1,b-1]=A[b-1,a-1]=1
    w,_=np.linalg.eig(np.diag(A.sum(1))-A);w=sorted(w.real);todo=set(X);groups=0
    while todo:
        groups+=1;st=[todo.pop()]
        while st:
            x=st.pop()
            for y in list(todo):
                if A[x-1,y-1]:todo.discard(y);st.append(y)
    mv=np.abs(np.diff(at[:,1:],axis=0))
    return dict(ten=ten,groups=groups,unlinked=lk.count(0),min_link=min(lk),link_spread=max(lk)-min(lk),succ_max=max(gap),share_max=max(sh),succ_sum=sum(gap),
        share_over=sum(max(0,s-tg) for s in sh),lambda2=round(float(w[1]),3),worst_walk=int(mv.sum(0).max()),longest_move=int(mv.max()),total_walk=int(mv.sum()),
        stays=int((mv==0).sum()),quick_returns=int((at[2:]==at[:-2])[:,1:].sum()),odd=sum(s%2 for s in sh),tgt=tg)
def key(s):return (s["ten"],s["groups"],s["unlinked"],-s["min_link"],s["link_spread"],s["succ_max"],s["share_max"],s["succ_sum"],s["share_over"],-s["lambda2"],
                   s["worst_walk"]+s["longest_move"],s["worst_walk"],s["total_walk"])
if __name__=="__main__":
    data=json.load(open(Q+"/schemes.json"));gate=json.load(open(H+"/gate.json"));bad=0;cnt=Counter();first=Counter()
    F=["ten","min_link","link_spread","succ_max","share_max","succ_sum","share_over","lambda2","worst_walk","longest_move","total_walk","stays","quick_returns"]
    T=["Ten fields","Min link","Link spread","Takeover max","Sharing max","Takeover sum","Sharing over","λ₂","Worst walk","Longest move","Total walk","Stays","Quick returns"]
    out=["Bold marks a change. Ranking order is left to right, except that walking compares worst walk + longest move first; stays and quick returns are limits, not scores.\n","| Draw | | "+" | ".join(T)+" |","|"+"---|"*(len(T)+2)];tot=Counter()
    for s in data["schemes"]:
        p=f"{H}/links/{s['id']}.json"
        if not os.path.exists(p):continue
        j=json.load(open(p));o,w=score(s["draw"]),score(j["draw"])
        st={**s["succession"],**s["sharing"],**s["walk"],**s["links"]}
        assert o["ten"]==list(s["score"].values()) and all(o[k]==st[k] for k in F[1:]),s["id"]
        ok=key(w)<key(o) and all(a<=b for a,b in zip(w["ten"],o["ten"])) and w["groups"]==1 and w["unlinked"]==0 and w["stays"]<=gate[s["id"]][0] and w["quick_returns"]<=gate[s["id"]][1] and j["id"]==s["id"] and s["B"]>=5
        if not ok:bad+=1;print("NOT BETTER",s["id"],o,w)
        cnt["draws"]+=1
        for k in F[:1]+F[1:]:
            if w[k]!=o[k]:first[k]+=1;break
        for k in F:
            if k!="ten":tot["old "+k]+=o[k];tot["new "+k]+=w[k];cnt[k+(" up" if w[k]>o[k] else " down" if w[k]<o[k] else " same")]+=1
        f=lambda v:" ".join(map(str,v)) if isinstance(v,list) else str(v)
        out.append(f"| {s['M']}×{s['K']}, {s['B']} blocks | old | "+" | ".join(f(o[k]) for k in F)+" |")
        out.append("| | new | "+" | ".join(("**%s**" if w[k]!=o[k] else "%s")%f(w[k]) for k in F)+" |")
        if s["type"]=="rule":s["type"],s["rule"]="draw",None;cnt["was a rule"]+=1
        elif s["rule"] and w["ten"]!=o["ten"]:s["rule"]=None;cnt["rule no longer ties"]+=1
        s["draw"]=j["draw"];s["score"]=dict(zip(s["score"],w["ten"]));s["walk"]={k:w[k] for k in s["walk"]}
        s["succession"]=dict(succ_max=w["succ_max"],succ_sum=w["succ_sum"],succ_odd=w["odd"]);s["sharing"]=dict(share_max=w["share_max"],share_over=w["share_over"],share_target=w["tgt"])
    open(H+"/table.md","w").write("\n".join(out)+"\n")
    allp=Counter(s["succession"]["succ_max"] for s in data["schemes"] if s["B"]>1);print("worst gap over all draws of two or more blocks:",sorted(allp.items()))
    print("first field changed:",dict(first));print(dict(cnt));print({k:v for k,v in tot.items()})
    t=H+"/schemes_new.tmp";json.dump(data,open(t,"w"));print(subprocess.run([sys.executable,"-B",Q+"/verify.py",t],capture_output=True,text=True).stdout.strip(),"| not better:",bad);os.remove(t)

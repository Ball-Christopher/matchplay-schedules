"""Separate check of links/*.json, sharing no code with model.py or the searches, then qualifying/verify.py on a copy
of schemes.json with the new draws and THIS file's numbers put in. Prints and saves the old/new table.
  uv run -q --with numpy python check.py"""
import json,os,sys,subprocess,collections
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));Q=os.path.realpath(H+"/../../../qualifying")
def score(d):
    B,M,K=len(d),len(d[0]),len(d[0][0]);n=M*K
    where={}                                   # bowler -> [(pair, place)] by block
    for blk in d:
        assert len(blk)==M and all(len(g)==K for g in blk) and sorted(x for g in blk for x in g)==list(range(1,n+1))
        for p,g in enumerate(blk):
            for i,x in enumerate(g):where.setdefault(x,[]).append((p,i))
    X=range(1,n+1);couples=[(a,b) for a in X for b in X if a<b]
    after={}                                   # lane order: odd places then even places, round and round
    cyc=[i for i in range(K) if i%2==0]+[i for i in range(K) if i%2]
    for i in range(K):after[cyc[i]]=cyc[i-1]
    fol=collections.Counter();meet={}
    for a,b in couples:meet[a,b]=sum(where[a][t][0]==where[b][t][0] for t in range(B))
    for a in X:
        for t in range(B):
            p,i=where[a][t];fol[a,d[t][p][after[i]]]+=1
    both=[fol[a,b]+fol[b,a] for a,b in couples]
    vis=[[sum(w[0]==p for w in where[x]) for p in range(M)] for x in X]
    pos=[[sum(w[1]==i for w in where[x]) for i in range(K)] for x in X]
    left=[sum(w[1]%2==0 for w in where[x]) for x in X]
    ten=[max(max(v)-min(v) for v in vis),max(meet.values()),max(fol.values()),sum(max(0,m-1) for m in meet.values()),
         sum(max(0,f-1) for f in fol.values()),max(both),sum(max(0,f-1) for f in both),-min(meet.values()),
         max(left)-min(left),max(max(v)-min(v) for v in pos)]
    # couples of pairs
    link=[sum(vis[x-1][p]>0 and vis[x-1][q]>0 for x in X) for p in range(M) for q in range(p)]
    # separate groups by union-find
    root=list(range(n+1))
    def f(x):
        while root[x]!=x:x=root[x]
        return x
    for (a,b),m in meet.items():
        if m:root[f(a)]=f(b)
    groups=len({f(x) for x in X})
    # takeovers and sharing from visit times
    diff=[];share=[]
    for a,b in couples:
        s=[(t>u)-(t<u) for t in range(B) for u in range(B) if where[a][t][0]==where[b][u][0] and t!=u]
        diff.append(abs(sum(s)));share.append(len(s))
    tgt=-(-sum(share)//len(share))
    # lambda2 from the singular values of the bowler x meeting incidence matrix
    E=np.zeros((n,sum(m>0 for m in meet.values())));j=0
    for (a,b),m in meet.items():
        if m:E[a-1,j],E[b-1,j]=1,-1;j+=1
    sv=sorted(np.linalg.svd(E,compute_uv=False)**2)
    lam=round(float(sv[1] if len(sv)==n else 0),3)
    mv=[[abs(w[t][0]-w[t-1][0]) for t in range(1,B)] for w in where.values()]
    walk=dict(worst_walk=max(map(sum,mv)),longest_move=max(map(max,mv)),total_walk=sum(map(sum,mv)),stays=sum(m.count(0) for m in mv),
              quick_returns=sum(w[t][0]==w[t-2][0] for w in where.values() for t in range(2,B)))
    return dict(ten=ten,groups=groups,unlinked=link.count(0),min_link=min(link),link_spread=max(link)-min(link),
                succ_max=max(diff),share_max=max(share),succ_sum=sum(diff),share_over=sum(max(0,u-tgt) for u in share),
                lambda2=lam,**walk,odd=sum(u%2 for u in share),tgt=tgt)
def key(s):return (s["ten"],s["groups"],s["unlinked"],-s["min_link"],s["link_spread"],s["succ_max"],s["share_max"],s["succ_sum"],s["share_over"],
                   -s["lambda2"],s["worst_walk"]+s["longest_move"],s["worst_walk"],s["total_walk"])
def main():
    data=json.load(open(Q+"/schemes.json"));by={s["id"]:s for s in data["schemes"]};rows=[];bad=0
    ids=open(H+"/../../qualifying-subgroups-2026-12-20/relink_order.txt").read().split();assert len(ids)==31
    F=["groups","unlinked","min_link","link_spread","succ_max","share_max","succ_sum","share_over","lambda2","worst_walk","longest_move","total_walk"]
    out=["| Draw | | "+" | ".join(["Groups","Unlinked","Min link","Link spread","Takeover max","Sharing max","Takeover sum","Sharing over","λ₂","Worst walk","Longest move","Total walk"])+" |","|"+"---|"*14]
    for i in sorted(ids,key=lambda s:[int(t[1:]) for t in s.split("_")][::-1]):
        s=by[i];o=score(s["draw"]);p=H+"/links/"+i+".json";nm=f"{s['M']}×{s['K']}, {s['B']} blocks"
        st={**s["succession"],**s["sharing"],**s["walk"]}
        assert all(o[k]==st[k] for k in ("succ_max","succ_sum","share_max","share_over","worst_walk","longest_move","total_walk"))
        out.append(f"| {nm} | old | "+" | ".join(str(o[k]) for k in F)+" |")
        if not os.path.exists(p):out.append("| | new | "+"no change |"+" |"*11);continue
        j=json.load(open(p));w=score(j["draw"]);assert j["id"]==i
        if not(w["ten"]==o["ten"] and key(w)<key(o) and w["stays"]<=o["stays"] and w["quick_returns"]<=o["quick_returns"]):bad+=1;print("NOT BETTER",i)
        out.append("| | new | "+" | ".join(("**%s**" if w[k]!=o[k] else "%s")%w[k] for k in F)+" |")
        if s["type"]=="rule":s["type"],s["rule"]="draw",None;print(i,"was a one-rule movement; the new draw is not")
        s["draw"]=j["draw"];s["score"]=dict(zip(s["score"],w["ten"]));s["walk"]={k:w[k] for k in s["walk"]}
        s["succession"]=dict(succ_max=w["succ_max"],succ_sum=w["succ_sum"],succ_odd=w["odd"]);s["sharing"]=dict(share_max=w["share_max"],share_over=w["share_over"],share_target=w["tgt"])
    print("\n".join(out))
    t=H+"/work/schemes_new.json";json.dump(data,open(t,"w"));print(subprocess.run([sys.executable,"-B",Q+"/verify.py",t],capture_output=True,text=True).stdout,"not better:",bad);os.remove(t)
main()

"""Add bowling order to groups-only draws, compare with the published draw, write the winners.
  uv run -q --with ortools --with numpy python finish.py
Inputs: work/two.json {id: rows of A as bit masks}, work/final.json from polish.py.
Output: links/<id>.json for each draw that strictly beats the published one on (ten fields, full_key)."""
import json,os,sys
from ortools.sat.python import cp_model
HERE=os.path.dirname(os.path.abspath(__file__));Q=os.path.join(HERE,"../../../qualifying");sys.path.insert(0,Q)
import model
S={s["id"]:s for s in json.load(open(os.path.join(Q,"schemes.json")))["schemes"]}
def order(M,K,B,P):
    """P[b][x] = pair. Positions so each bowler's positions and sides are as even as B blocks allow."""
    n=M*K;m=cp_model.CpModel();x={(a,b,q):m.NewBoolVar("") for a in range(n) for b in range(B) for q in range(K)}
    for a in range(n):
        for b in range(B):m.AddExactlyOne(x[a,b,q] for q in range(K))
        for q in range(K):m.AddLinearConstraint(sum(x[a,b,q] for b in range(B)),B//K,-(-B//K))
        L=B*((K+1)//2);m.AddLinearConstraint(sum(x[a,b,q] for b in range(B) for q in range(0,K,2)),L//K,-(-L//K))
    for b in range(B):
        for p in range(M):
            g=[a for a in range(n) if P[b][a]==p];assert len(g)==K
            for q in range(K):m.AddExactlyOne(x[a,b,q] for a in g)
    s=cp_model.CpSolver();s.parameters.num_workers=1;s.parameters.max_time_in_seconds=60
    if s.Solve(m) not in (cp_model.OPTIMAL,cp_model.FEASIBLE):return None
    d=[[[None]*K for _ in range(M)] for _ in range(B)]
    for (a,b,q),v in x.items():
        if s.Value(v):d[b][P[b][a]][q]=a
    nm={a:i for i,a in enumerate(a for pr in d[0] for a in pr)}
    return [[[nm[a] for a in pr] for pr in blk] for blk in d]
def key(d):
    r=model.evaluate(d);r["links"]=model.links(d);return (tuple(r["score"]),model.full_key(r)),r
def main():
    os.makedirs(os.path.join(HERE,"links"),exist_ok=True)
    src={}
    two=json.load(open(os.path.join(HERE,"work/two.json")))
    for i,A in two.items():
        arcs=[(p,q) for p,r in enumerate(A) for q in range(len(A)) if r>>q&1];src[i]=[[p for p,_ in arcs],[q for _,q in arcs]]
    for i,v in json.load(open(os.path.join(HERE,"work/final.json"))).items():
        M,K,B=[int(t[1:]) for t in i.split("_")];P=v["P"];src[i]=[P[b*M*K:(b+1)*M*K] for b in range(B)]
    for i,P in src.items():
        M,K,B=[int(t[1:]) for t in i.split("_")];d=order(M,K,B,P)
        if d is None:print(i,"NO ORDER");continue
        old,ro=key([[[x-1 for x in pr] for pr in blk] for blk in S[i]["draw"]]);new,r=key(d)
        bad=any(r["walk"][f]>ro["walk"][f] for f in("stays","quick_returns"))
        f=os.path.join(HERE,"links",i+".json");win=new<old and not bad
        print(i,"BETTER" if win else "same" if new==old else "worse",old[0]==new[0],old[1],"->",new[1])
        if win:json.dump({"id":i,"draw":[[[x+1 for x in pr] for pr in blk] for blk in d],"source":"contrib/issues-2026-12-22/44-links"},open(f,"w"))
        elif os.path.exists(f):os.remove(f)
main()

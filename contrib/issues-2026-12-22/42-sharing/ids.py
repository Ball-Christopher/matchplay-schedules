"""work/open.txt: draws still above their bound (norep: nobody meets twice)"""
from run import *
lb=json.load(open(H+'/work/lb.json'));b=load()
for l in open(H+'/logs/exact.jsonl'):          # complete searches; those with "gap_and_links" hold for the present gap and links only
    e=json.loads(l)
    if e["status"]=="INFEASIBLE":lb[e["id"]]=max(lb[e["id"]],e["t"]+1)
for l in open(H+'/logs/small.jsonl'):
    e=json.loads(l)
    if e["status"]=="none":lb[e["id"]]=max(lb[e["id"]],e["t"]+1)
lb["M7_K5_B4"]=3                               # allsets.py
json.dump(lb,open(H+'/work/lb.json','w'));R=[];N=[]
for i,s in SCH.items():
    if s["B"]<3 or i in SKIP:continue
    h=model.sharing(current(i))
    if h["share_max"]>lb[i]:(R if s["score"]["repeats"] else N).append((h["share_max"]-lb[i],i))
for n,L in(("rep",R),("norep",N)):
    L.sort(reverse=True);open(H+f"/work/{n}.txt","w").write(" ".join(i for _,i in L));print(n,len(L),*(f"{i}:{e}" for e,i in L))

"""small.py SECONDS [free]: dfs2.c on every draw of up to 6 blocks with most meetings below B whose worst sharing is above the bound: is one less
possible with the ten fields' meeting part, the takeover gap and (B < M) the links no worse?  free = leave gap and links out.
A draw found is seated and saved if it ranks higher. Results: logs/small.jsonl"""
from share import *
def run(i,secs,free):
    d=current(i);r=key(d)[1];s=SCH[i];M,K,B=s["M"],s["K"],s["B"];sc=dict(zip(s["score"],r["score"]));t=r["sharing"]["share_max"]-1;l=r["links"]
    a=[M,K,B,t,-sc["neg_min_meet"],sc["max_meet"],sc["repeats"]]
    if not free:a+=[r["succession"]["succ_max"]]+([l["min_link"],l["max_link"]] if B<M else [])
    try:o=subprocess.run(["nice","-n","10",H+"/dfs2",*map(str,a)],capture_output=True,text=True,timeout=secs).stdout.split("\n")
    except subprocess.TimeoutExpired:return a,"stopped",0,None
    if len(o)<2:return a,"not run",0,None
    q=None
    if "FOUND" in o[0]:ws=o[1].split();q=[[[x for x,w in enumerate(ws) if int(w[b])==p] for p in range(M)] for b in range(B)]
    return a,"FOUND" if q else "none",int(o[0].split()[-2]),q
if __name__=="__main__":
    secs=float(sys.argv[1]);free="free" in sys.argv
    for i,s in sorted(SCH.items(),key=lambda z:(z[1]["B"],z[1]["M"],z[1]["K"])):
        if not 3<=s["B"]<=6 or s["B"]%s["M"]==0:continue
        d=current(i);h=model.sharing(d)["share_max"]
        if h<=max(s["sharing"]["share_target"],LB.get(i,0)):continue
        a,st,nodes,q=run(i,secs,free);note=""
        if q and not free and i not in SKIP:
            x,note=seat(i,q,list(key(d)[0][0]),8);note+=" SAVED" if x is not None and save(i,x,"dfs2.c, complete search") else " not better"
        open(H+"/logs/small.jsonl","a").write(json.dumps(dict(id=i,t=h-1,free=free,args=a,status=st,nodes=nodes))+"\n");print(i,"even",s["sharing"]["share_target"],"<=",h-1,a[7:],st,nodes,note,flush=True)

"""proved.md: every draw of two or more blocks whose worst sharing is proved the lowest possible, and on what. Uses the draws now held
(work/best.json, else the library), bound.py and the finished searches in logs/proofs.txt and logs/e4.txt."""
import re
from run import *
import bound
from collections import defaultdict,Counter
done={}
for l in open(H+"/logs/proofs.txt"):
    m=re.match(r"(\d+)x(\d+) (\d+) blocks sharing <= (\d+) meet (\d+)-(\d+) repeats <= (\d+) gap <= (\d+) links (-?\d+)-(\d+): none",l)
    if m:
        v=list(map(int,m.groups()));done.setdefault(f"M{v[0]}_K{v[1]}_B{v[2]}",[]).append(v[3:])
G=defaultdict(list);opn=[];cnt=Counter()
for i,s in SCH.items():
    if s["B"]<2:continue
    d=current(i);r=key(d)[1];s=dict(s,score=dict(zip(s["score"],r["score"])),links=r["links"],sharing=r["sharing"]);h=r["sharing"];t=h["share_max"];sc=s["score"]
    n=f"{s['M']}×{s['K']}";B=s["B"];free=dict(s)
    def lp(links):return bound.feasible(s,t-1,links) is False or not bound.threshold(s,t-1)
    if t==h["share_target"]:k="even"
    elif B%s["M"]==0:k="fixed"
    elif lp(False):k="count"
    else:
        k=None
        for tt,lo,hi,rep,gap,l0,l1 in done.get(i,[]):
            if tt==t-1 and lo<=-sc["neg_min_meet"] and hi>=sc["max_meet"] and rep>=sc["repeats"]:
                if gap==99:k="search"
                elif k!="search" and gap>=r["succession"]["succ_max"] and (l0<0 or (l0<=s["links"]["min_link"] and l1>=s["links"]["max_link"])):k="searchgap"
        if k is None and lp(True):k="countlinks"
        if k is None and i=="M3_K3_B4":k="searchfollow"
    if k is None:
        lb=h["share_target"]
        while lb<t and (bound.feasible(s,lb) is False or not bound.threshold(s,lb)):lb+=1
        opn.append((B,s["M"],s["K"],n,t,lb,h["share_target"]));cnt["open, %d above bound"%(t-lb)]+=1
    else:G[k].append((B,s["M"],n,t));cnt[k]+=1
T=dict(even="At the even share, so nothing can be lower",fixed="Blocks a multiple of pairs: worst sharing = B²/M − fewest meetings, fixed by the ten fields",
 count="Counting bound (bound.py), whatever the links and takeover gap",countlinks="Counting bound, with links as in the draw",
 search="Complete search, whatever the links and takeover gap",searchgap="Complete search, with the takeover gap (and links below M blocks) no worse than the draw's",
 searchfollow="Solver (exact.py three), with the takeover gap, follows, stays and quick returns no worse")
def lines(L):
    by=defaultdict(list)
    for B,M,n,t in sorted(L):by[B].append(f"{n} ({t})")
    return "\n".join(f"- {B} blocks: "+", ".join(v) for B,v in sorted(by.items()))
o=["Worst sharing in brackets. Every proof takes the ten fields' meeting part (lane-pair balance, most, fewest and repeated meetings) as in the draw.\n"]
for k in T:o.append(f"## {T[k]}: {len(G[k])}\n\n"+(lines(G[k]) if k!="even" else "Not listed.")+"\n")
o.append(f"## Not proved: {len(opn)}\n\nWorst sharing now, and the best bound.\n\n"+"\n".join(f"- {B} blocks: "+", ".join(f"{x[3]} ({x[4]}, bound {x[5]})" for x in sorted(opn) if x[0]==B) for B in sorted({x[0] for x in opn}))+"\n")
open(H+"/proved.md","w").write("\n".join(o));print(dict(cnt),sum(cnt.values()))

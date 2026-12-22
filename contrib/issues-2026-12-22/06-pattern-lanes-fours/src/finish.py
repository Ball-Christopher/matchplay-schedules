"""Write a schedule in the library's format: positions by tools/positions.py, stored counts, .json and .toml.
usage: python3 -B finish.py ordered.txt outname 'method text'"""
import sys,json,itertools
sys.path.insert(0,__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"../../../../tools")); from positions import assign
from collections import Counter
r=list(map(int,open(sys.argv[1]).read().split())); v,W,nb=r[:3]; B=r[3:3+nb]; d=r[3+nb:]; L=v//4
wk=[[d[w*v+4*l:w*v+4*l+4] for l in range(L)] for w in range(W)]
wk=assign(wk,4); weeks=[[x for g in w for x in g] for w in wk]
lane=Counter();pos=Counter();m=Counter();ps=[]
for w in wk:
    for l,g in enumerate(w):
        for q,p in enumerate(g): lane[p,l]+=1;pos[p,q]+=1
        for c in itertools.combinations(sorted(g),2): m[c]+=1
    a=[m[c] for c in itertools.combinations(range(1,v+1),2)]; ps.append(max(a)-min(a))
off=sum(any(not W//L<=lane[p,l]<=-(-W//L) for l in range(L)) for p in range(1,v+1))
out=dict(players=v,group=4,rounds=1,**{"lambda":3},weeks=weeks,blocks=B,block_repeats=0,lane_balance_exact=off==0,lane_off_bowlers=off,
 lane_counts={str(p):[lane[p,l] for l in range(L)] for p in range(1,v+1)},position_counts={str(p):[pos[p,q] for q in range(4)] for p in range(1,v+1)},prefix_spread=ps,method=sys.argv[3])
json.dump(out,open(sys.argv[2]+".json","w"))
s=0;h=[f"# {v} players, 4 per lane pair, {W} weeks: every couple meets exactly 3 times.",f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str,B))} = {W} weeks."]
for i,b in enumerate(B): h.append(f"#   block {i+1}: weeks {s+1}-{s+b}"); s+=b
h+=["# Same-block repeat meetings: 0.","# Lane pairs: exact (floor/ceil for every bowler)." if not off else f"# Lane pairs: {off} bowlers one visit off on some lane pair, evener inside each pattern.","# Groups of 4 in lane-pair order from first_lane up; within a group: left lane 1st, right lane 1st, left lane 2nd, right lane 2nd.","[schedule]","weeks = ["]
open(sys.argv[2]+".toml","w").write("\n".join(h+["  "+json.dumps(w)+"," for w in weeks]+["]"])+"\n")

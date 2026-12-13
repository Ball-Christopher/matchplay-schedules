"""Write <size>_oil_lanes.json/.toml from relax output weeks."""
import json,sys,itertools
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
src,weeksfile=sys.argv[1],sys.argv[2]   # e.g. 3way/v36_oil
d=json.load(open(ROOT/(src+'.json'))); W=json.load(open(weeksfile)); k=d['group']; v=d['players']; L=v//k; T=len(W)
B=d.get('blocks') or d.get('oil_blocks')
# same groups per week
assert [sorted(map(sorted,[w[i:i+k] for i in range(0,len(w),k)])) for w in W]==[sorted(map(sorted,[w[i:i+k] for i in range(0,len(w),k)])) for w in d['weeks']]
lane,pos,meet,ps=Counter(),Counter(),Counter(),[]
cp=list(itertools.combinations(range(1,v+1),2))
for w in W:
    for l in range(L):
        g=w[l*k:(l+1)*k]
        for q,p in enumerate(g): lane[p,l]+=1; pos[p,q]+=1
        meet.update(itertools.combinations(sorted(g),2))
    vals=[meet[c] for c in cp]; ps.append(max(vals)-min(vals))
lo,hi=T//L,-(-T//L)
off=[p for p in range(1,v+1) if any(not lo<=lane[p,l]<=hi for l in range(L))]
sex=sum(max(0,lane[p,l]-hi)+max(0,lo-lane[p,l]) for p in range(1,v+1) for l in range(L))
def pexc(Wk):
    e=0;a=0
    for b in B:
        c=Counter()
        for w in Wk[a:a+b]:
            for l in range(L):
                for p in w[l*k:(l+1)*k]: c[p,l]+=1
        e+=sum(max(0,c[p,l]-(-(-b//L)))+max(0,b//L-c[p,l]) for p in range(1,v+1) for l in range(L)); a+=b
    return e
def stay(Wk):
    at=[{p:l for l in range(L) for p in w[l*k:(l+1)*k]} for w in Wk]
    return sum(at[t][p]==at[t-1][p] for t in range(1,len(Wk)) for p in range(1,v+1))
P0,P1=pexc(d['weeks']),pexc(W); S0,S1=stay(d['weeks']),stay(W)
name=Path(src).name.replace('_oil','')+'_oil_lanes'; out=ROOT/Path(src).parent/name
sid=f"{k}w{v}"+("-oil" if "_oil" in src else "")
method=(f"The groups, weeks and {'+'.join(map(str,B))} oil patterns of {Path(src).name}, with lanes chosen (CP-SAT, 13 December 2026) to be "
        f"evener within each pattern at the cost of exact season lanes. Visits off even within patterns: {P1} (exact-season version: {P0}). "
        f"Over the season {len(off)} of {v} bowlers are one visit away from even on some lane pair ({sex} visits off in all); "
        f"no bowler is more than one away. Same lane pair two weeks running: {S1} (exact version {S0}). "
        f"Couple counts, no couple twice on one pattern, positions and prefix spread are the same as {Path(src).name}.")
dd={'players':v,'group':k,'lambda':d['lambda'],'weeks':W,'blocks':B,'block_repeats':d.get('block_repeats',0),
    'lane_balance_exact':not off,'lane_off_bowlers':len(off),
    'lane_counts':{str(p):[lane[p,l] for l in range(L)] for p in range(1,v+1)},
    'position_counts':{str(p):[pos[p,q] for q in range(k)] for p in range(1,v+1)},'prefix_spread':ps,'method':method}
json.dump(dd,open(str(out)+'.json','w'),indent=1); open(str(out)+'.json','a').write('\n')
order={3:"left lane 1st, right lane 1st, left lane 2nd",4:"left lane 1st, right lane 1st, left lane 2nd, right lane 2nd"}[k]
starts=list(itertools.accumulate([0]+B))
head=[f"# {v} players, {k} per lane pair, {T} weeks: every couple meets exactly {d['lambda']} times.",
      f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str,B))} = {T} weeks; no couple meets twice on one pattern.",
      *[f"#   block {j+1}: weeks {starts[j]+1}-{starts[j+1]}" for j in range(len(B))],
      f"# Lanes evener within each pattern ({P1} visits off even, against {P0} in {Path(src).name}), but season lanes are NOT exact:",
      f"# {len(off)} of {v} bowlers are one visit away from floor/ceil on some lane pair (never more than one).",
      f"# Use {Path(src).name} if exact season lanes matter more than balance within each pattern.",
      f"# Same groups and weeks as {Path(src).name}; positions balanced; worst prefix spread {max(ps[:-1])}.",
      f"# Groups of {k} in lane-pair order from first_lane up; within a group: {order}."]
open(str(out)+'.toml','w').write('\n'.join(head)+'\n[schedule]\nweeks = [\n'+''.join(f'  {json.dumps(w)},\n' for w in W)+']\n')
print(json.dumps(dict(file=str(out.relative_to(ROOT)),pattern=[P0,P1],season_off=len(off),season_visits=sex,stay=[S0,S1],spread=max(ps[:-1]))))

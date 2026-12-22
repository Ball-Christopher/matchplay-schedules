import json,sys
sys.path.insert(0,"../../../tools"); sys.dont_write_bytecode=True
from positions import assign
for f in ("v16_6w_0-3-3_4lanes_4off.json","v16_6w_1-1-4_4lanes_4off.json"):
    d=json.load(open(f)); W=assign([[g["group"] for g in w] for w in d["weeks"]],4)
    for w,x in zip(d["weeks"],W):
        for g,y in zip(w,x): assert sorted(g["group"])==sorted(y); g["group"]=list(y)
    d["method"]="Simulated annealing with lane pairs built in (lc_near.c, a copy of lanecover.c) until every couple shares a lane pair, four lane visits out of balance allowed; CP-SAT chose the scored night of each couple (score.py); tools/positions.py ordered the groups."
    json.dump(d,open(f,"w"),indent=1)

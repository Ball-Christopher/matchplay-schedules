import sys,json
from itertools import combinations
from ortools.sat.python import cp_model
S=set()
for d in open("near4.txt").read().strip().split("\n\n"):
    wk=[[sorted(map(int,g.split())) for g in l.split("|")] for l in d.split("\n")]
    if str(wk) in S or len(wk)!=6: continue
    S.add(str(wk)); off=[b for b in range(1,17) if any(not 1<=sum(b in w[p] for w in wk)<=2 for p in range(4))]
    for a in (0,1):
        mix={1:a,2:3-2*a,3:3+a}; m=cp_model.CpModel(); z={}
        for w in range(6):
            for g in wk[w]:
                for c in combinations(g,2): z[c,w]=m.NewBoolVar("")
        for c in combinations(range(1,17),2): m.AddExactlyOne(z[c,w] for w in range(6) if (c,w) in z)
        for b in range(1,17):
            t={(w,k):m.NewBoolVar("") for w in range(6) for k in mix}
            for w in range(6):
                m.AddExactlyOne(t[w,k] for k in mix); m.Add(sum(v for (c,x),v in z.items() if x==w and b in c)==sum(k*t[w,k] for k in mix))
            for k in mix: m.Add(sum(t[w,k] for w in range(6))==mix[k])
        s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=60; r=s.StatusName(s.Solve(m))
        print(len(S),"off",off,mix,r,flush=True)
        if r in("OPTIMAL","FEASIBLE"):
            fn=f"v16_6w_{a}-{3-2*a}-{3+a}_4lanes_{len(off)}off.json"
            json.dump(dict(players=16,weeks_count=6,lane_pairs=4,mix_1_2_3=[mix[1],mix[2],mix[3]],lane_bowlers_off=len(off),method="",
              weeks=[[dict(lane=p+1,group=g,scored=[list(c) for c in combinations(g,2) if s.Value(z[c,w])]) for p,g in enumerate(wk[w])] for w in range(6)]),open(fn,"w"),indent=1)

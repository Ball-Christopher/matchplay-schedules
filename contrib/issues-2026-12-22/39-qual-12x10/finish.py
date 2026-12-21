"""Take the last KEY line of lay's log (lanes and block order fixed) and choose which bowler starts each
cycle so that side_spread = 0 and pos_spread = 1 (CP-SAT). Writes draw.json (bowlers 1..12 by block-1 seat)."""
import sys, json
from ortools.sat.python import cp_model
L=[l for l in open(sys.argv[1]) if l.startswith('KEY')][int(sys.argv[3]) if len(sys.argv)>3 else -1]
a=list(map(int,L.split('|')[-1].split())); bl=[[a[12*t+4*g:12*t+4*g+4] for g in range(3)] for t in range(10)]
m=cp_model.CpModel(); r={}; pos={(x,p):[] for x in range(12) for p in range(4)}
SEAT=(0,2,1,3)                       # lane cycle 1,3,2,4 -> list index
for t in range(10):
    for g in range(3):
        for k in range(4): r[t,g,k]=m.NewBoolVar('')
        m.AddExactlyOne(r[t,g,k] for k in range(4))
        for k in range(4):
            for i in range(4): pos[bl[t][g][(k+i)%4],SEAT[i]].append(r[t,g,k])
for x in range(12):
    for p in range(4): m.AddLinearConstraint(sum(pos[x,p]),2,3)
    m.Add(sum(pos[x,0])+sum(pos[x,2])==5)
s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=60
st=s.StatusName(s.Solve(m)); print('seats',st)
draw=[]
for t in range(10):
    b=[]
    for g in range(3):
        k=[k for k in range(4) if s.Value(r[t,g,k])][0]; p=[0]*4
        for i in range(4): p[SEAT[i]]=bl[t][g][(k+i)%4]
        b.append(p)
    draw.append(b)
ren={x:i+1 for i,x in enumerate(x for p in draw[0] for x in p)}
json.dump([[[ren[x] for x in p] for p in b] for b in draw],open(sys.argv[2],'w'))

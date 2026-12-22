"""Turn a saved state (season miss, gap excess | pattern, six group masks in lane order, 23 times) into a library-format file:
lane pairs renamed for the least walking, positions by the library's method.  usage: write.py states line out"""
import sys,json,itertools
sys.dont_write_bytecode=True; sys.path.insert(0,'/Users/chris/Documents/projects/League/schedules/4way/tools')
from positions import assign_positions
l=open(sys.argv[1]).read().split('\n')[int(sys.argv[2])]; r=list(map(int,l.split('|')[1].split()))
W=[[[x+1 for x in range(24) if m>>x&1] for m in r[7*t+1:7*t+7]] for t in range(23)]
at=[{x:i for i,g in enumerate(w) for x in g} for w in W]
M=[[0]*6 for _ in range(6)]
for a,b in zip(at,at[1:]):
    for x in a: M[a[x]][b[x]]+=1
p=min(itertools.permutations(range(6)),key=lambda p:sum(M[i][j]*abs(p[i]-p[j]) for i in range(6) for j in range(6)))
W=[[w[p.index(i)] for i in range(6)] for w in W]
W=assign_positions(W)
json.dump({"players":24,"group":4,"rounds":1,"lambda":3,"weeks":[[x for g in w for x in g] for w in W]},open(sys.argv[3],'w'))

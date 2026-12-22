"""All track patterns up to column order for z5f, by SAT (columns are 4-of-8 splits, one side containing class 0 -> free side choice)."""
from itertools import combinations
from ortools.sat.python import cp_model
import sys
B=int(sys.argv[1]) if len(sys.argv)>1 else 11
m=cp_model.CpModel()
S=[s for s in combinations(range(8),4)]
x=[m.new_int_var(0,B,f'x{i}') for i in range(len(S))]
m.add(sum(x)==B)
for c in range(8): 
    w=sum(x[i] for i,s in enumerate(S) if c in s); m.add(w>=B//2); m.add(w<=(B+1)//2) if B%2 else m.add(w==B//2)
for c,d in combinations(range(8),2): m.add(sum(x[i] for i,s in enumerate(S) if (c in s)==(d in s))<=5)
s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=60
print(s.status_name(s.solve(m)))

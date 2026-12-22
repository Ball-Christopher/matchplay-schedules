"""Fewest bowlers off lane balance on 7 lane pairs with no wraps, for each grouping in a file (CP-SAT, 2 workers). off=0 is the exact question. usage: closest.py file seconds"""
import sys
from ortools.sat.python import cp_model
for l in open(sys.argv[1]):
    W=[[[p for p in range(20) if r[p]==c] for c in sorted(set(r))] for r in l[:167].split('|')]
    def solve(exact):
        m=cp_model.CpModel();y={(w,g,L):m.NewBoolVar('') for w in range(8) for g in range(len(W[w])) for L in range(7)}
        for w in range(8):
            for g in range(len(W[w])): m.AddExactlyOne(y[w,g,L] for L in range(7))
            for L in range(7): m.AddAtMostOne(y[w,g,L] for g in range(len(W[w])))
        full=next(w for w in range(8) if len(W[w])==7)
        for g in range(7): m.Add(y[full,g,g]==1)
        off=[m.NewBoolVar('') for _ in range(20)]
        for p in range(20):
            for L in range(7):
                s=sum(y[w,g,L] for w in range(8) for g in range(len(W[w])) if p in W[w][g]);m.Add(s>=1).OnlyEnforceIf(off[p].Not());m.Add(s<=2).OnlyEnforceIf(off[p].Not())
        if exact: m.Add(sum(off)==0)
        else: m.Minimize(sum(off))
        s=cp_model.CpSolver();s.parameters.num_workers=2;s.parameters.max_time_in_seconds=float(sys.argv[2]);st=s.Solve(m)
        return s.StatusName(st),(int(s.ObjectiveValue()),s.BestObjectiveBound()) if st in (2,4) and not exact else '',f'{s.WallTime():.1f}s',[[[L for L in range(7) if s.Value(y[w,g,L])][0] for g in range(len(W[w]))] for w in range(8)] if st in (2,4) else None
    print([len(w) for w in W],'exact:',*solve(True)[:3]);r=solve(False);print('   fewest off:',*r[:3]);print('  ',r[3],flush=True)

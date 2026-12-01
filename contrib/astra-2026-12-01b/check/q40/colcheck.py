# Independent (Python) recount of columns per anchor lane, by a different search order:
# repeatedly take the lowest uncovered bowler and branch on which not-yet-used block supplies it.
# Since every block is a partition, each block contributes exactly the group containing x.
import sys
def cases(fn):
    nums = list(map(int, open(fn).read().split()))
    for k in range(len(nums)//440):
        c = nums[440*k:440*(k+1)]
        yield [[frozenset(c[40*b+4*g:40*b+4*g+4]) for g in range(10)] for b in range(11)]
def columns(D, L):
    where = [{x: g for g in range(10) for x in D[b][g]} for b in range(11)]
    out = []
    def rec(cov, free, chosen):
        unc = [x for x in range(40) if x not in cov]
        if not unc:
            # remaining blocks: any group is fine (coverage complete), but each adds 4 slots: total budget is automatic
            from itertools import product
            fr = sorted(free)
            for pr in product(range(10), repeat=len(fr)):
                out.append({**chosen, **dict(zip(fr, pr))})
            return
        if 4*len(free) < len(unc): return
        x = unc[0]
        for b in sorted(free):
            g = where[b][x]
            rec(cov | D[b][g], free - {b}, {**chosen, b: g})
    rec(set(D[0][L]), frozenset(range(1, 11)), {0: L})
    return {tuple(sorted(c.items())) for c in out}
for i, D in enumerate(cases(sys.argv[1])):
    per = [len(columns(D, L)) for L in range(10)]
    print(i, 'columns per lane', per, 'total', sum(per))

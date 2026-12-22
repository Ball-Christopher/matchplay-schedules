"""Inputs for ../32-asym-25/routes.cpp (another agent's program and method) covering every order-two symmetry of a 26-bowler draw
that keeps the weeks. One job per way to share the doubles and fixed groups out over the weeks. usage: routes26.py f F > jobs
A block is (couples that sit there, members per seat, fixed bowlers in it, 2 = doubles or 4 = foursome)."""
import sys, itertools
f, F = int(sys.argv[1]), int(sys.argv[2]); N = (26 - f) // 2; M = (9 - F) // 2
def fixed_week(own):                         # own = blocks holding fixed bowlers, used seats, fixed doubles among them
    blocks, seats, dbl = own
    for d in range(N + 1):
        for e in range((N - d) // 2 + 1):
            for z in range((N - d - 2 * e) // 2 + 1):
                r = N - seats - d - 2 * e - 2 * z
                if r >= 0 and r % 4 == 0 and (dbl + d + 2 * e) % 2:
                    yield dbl + d + 2 * e, dict(d=d, e=e, z=z), blocks + [(1, 2, 0, 2)] * d + [(2, 1, 0, 2)] * e + [(2, 2, 0, 4)] * z + [(4, 1, 0, 4)] * (r // 4)
def moving_week(k): return [(3, 1, 1 << x, 4) for x in range(f)] + [(2, 1, 0, 2)] * k + [(4, 1, 0, 4)] * ((26 - 4 * f - 2 * k) // 4)
if f == 0: own = [([], 0, 0)] * F
elif f == 2: assert F == 1; own = [([], 0, 1)]
elif f == 4: assert F == 3; own = [([], 0, 2), ([(1, 2, 0b0101, 4), (1, 2, 0b1010, 4)], 2, 0), ([(1, 2, 0b1001, 4), (1, 2, 0b0110, 4)], 2, 0)]
jobs = set()
for fw in (itertools.combinations_with_replacement([x for x in fixed_week(([], 0, 0)) if x[0] <= 5], F) if f == 0 else itertools.product(*[list(fixed_week(o)) for o in own])):
    if sum(x[0] for x in fw) > 13: continue
    if f == 4 and repr(fw[1][1]) > repr(fw[2][1]): continue        # the two mixed weeks swap under a renaming
    if sum(x[1]['d'] + 2 * x[1]['z'] for x in fw) + f // 2 * (4 if f == 4 else 0) // 2 != N: continue      # each swapped couple shares a group exactly once
    for ks in itertools.combinations_with_replacement((1, 3, 5), M):
        if sum(x[0] for x in fw) + 2 * sum(ks) != 13: continue
        W = [(1, b) for _, _, b in fw] + [(0, moving_week(k)) for k in ks]
        L = [f'JOB {len(jobs)} {f} {F} {N} 0 {len(W)}'] + [f'{t} {len(b)} ' + '  '.join('%d %d %d %d' % x for x in b) for t, b in W] + ['1', '0']
        jobs.add(tuple(L)); print('\n'.join(L)); print(f, F, [x[1] for x in fw], 'moved', ks, file=sys.stderr)

"""Z3 (one fixed bowler, one fixed lane, two fixed blocks) with one extra involution."""
import sys, json, time, multiprocessing as mp
import symsat
def gens(m, k, sl, sb, sf):
    def ext(norb, swaps, fixed, fswap=0):
        cp = list(range(norb))
        for i in range(swaps): cp[2*i], cp[2*i+1] = 2*i+1, 2*i
        f = list(range(fixed))
        if fswap: f = [1, 0]
        return f + [fixed + 3*cp[x//3] + m*(x%3)%3 for x in range(3*norb)]
    return symsat.cases(11)['z3'] + [(ext(13, k, 1), ext(3, sl, 1), ext(3, sb, 2, sf))]
def job(key, q):
    r, d = symsat.solve(gens(*key), 11, 0)
    if d: symsat.check(d); json.dump(d, open('found_z3plus_%s.json' % '_'.join(map(str, key)), 'w'))
    q.put(r)
if __name__ == '__main__':
    lim = float(sys.argv[1]); part, parts = map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (0, 1)
    ks = [(m, k, a, b, c) for m in (2, 1) for k in range(7) for a in (0, 1) for b in (0, 1) for c in (0, 1)
          if (m, k, a, b, c) != (1, 0, 0, 0, 0)]
    for key in ks[part::parts]:
        t = time.time(); q = mp.Queue(); p = mp.Process(target=job, args=(key, q)); p.start(); p.join(lim)
        if p.is_alive(): p.terminate(); p.join(); r = 'undecided'
        else: r = {True: 'SAT', False: 'UNSAT'}[q.get()]
        print('m,k,lanes,blocks,fixedblocks', key, r, round(time.time()-t, 1), flush=True)

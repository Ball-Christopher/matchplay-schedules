"""Z5 with one block orbit and six fixed blocks, plus one involution (m = 4: reverses Z5, 1: commutes)."""
import sys, json, time, multiprocessing as mp
import symsat
def gens(m, k, swl, sb):
    cp = list(range(8))
    for i in range(k): cp[2*i], cp[2*i+1] = 2*i+1, 2*i
    P = [5*cp[x//5] + m*(x%5)%5 for x in range(40)]
    L = [5*((x//5) ^ swl) + m*(x%5)%5 for x in range(10)]
    f = list(range(5, 11))
    for i in range(sb): f[2*i], f[2*i+1] = f[2*i+1], f[2*i]
    return symsat.cases(11)['z5m'] + [(P, L, [m*x%5 for x in range(5)] + f)]
def job(key, q):
    r, d = symsat.solve(gens(*key), 11, 0)
    if d: symsat.check(d); json.dump(d, open('found_z5mplus_%s.json' % '_'.join(map(str, key)), 'w'))
    q.put(r)
if __name__ == '__main__':
    lim = float(sys.argv[1])
    for key in [(m, k, a, b) for m in (4, 1) for k in range(5) for a in (0, 1) for b in range(4) if (m, k, a, b) != (1, 0, 0, 0)]:
        t = time.time(); q = mp.Queue(); p = mp.Process(target=job, args=(key, q)); p.start(); p.join(lim)
        if p.is_alive(): p.terminate(); p.join(); r = 'undecided'
        else: r = {True: 'SAT', False: 'UNSAT'}[q.get()]
        print('m,k,lanes,fixedswaps', key, r, round(time.time()-t, 1), flush=True)

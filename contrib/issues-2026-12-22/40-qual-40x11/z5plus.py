"""Z5 with one extra involution: all 39 kinds. usage: z5plus.py SECONDS_EACH [part parts]"""
import sys, json, time, multiprocessing as mp
import symsat
def gens(m, k, swl, swb):
    cp = list(range(8))
    for i in range(k): cp[2*i], cp[2*i+1] = 2*i+1, 2*i
    P = [5*cp[x//5] + m*(x%5)%5 for x in range(40)]
    L = [5*((x//5) ^ swl) + m*(x%5)%5 for x in range(10)]
    Bk = [5*((x//5) ^ swb) + m*(x%5)%5 for x in range(10)] + [10]
    return symsat.cases(11)['z5'] + [(P, L, Bk)]
def job(key, q):
    r, d = symsat.solve(gens(*key), 11, 0)
    if d: symsat.check(d); json.dump(d, open('found_z5plus_%s.json' % '_'.join(map(str, key)), 'w'))
    q.put(r)
if __name__ == '__main__':
    lim = float(sys.argv[1]); part, parts = map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (0, 1)
    ks = [(m, k, a, b) for m in (4, 1) for k in range(5) for a in (0, 1) for b in (0, 1)
          if not (m == 1 and k == a == b == 0)]
    for key in ks[part::parts]:
        t = time.time(); q = mp.Queue(); p = mp.Process(target=job, args=(key, q)); p.start(); p.join(lim)
        if p.is_alive(): p.terminate(); p.join(); r = 'undecided'
        else: r = {True: 'SAT', False: 'UNSAT'}[q.get()]
        print('m,k,lanes,blocks', key, r, round(time.time()-t, 1), flush=True)

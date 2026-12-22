"""Problem files for xcover.cpp. prob(v, R, P, W, gens, budget, fixed, mixes) -> text
P, W: the imposed symmetry group as permutations of bowlers and weeks (identity only = no symmetry); gens: relabellings (bowler perm + week perm, one list);
budget: total groups of size 2,3,4 or None; fixed: [(week, group), ...]; mixes: (a2,a3,a4) per bowler, enforced through items for bowlers who have one 2-way week."""
import itertools, collections
def prob(v, R, P, W, gens, budget=None, fixed=(), a2max=None):
    n = len(P); pid = {}; size = []; items = {}
    for e in itertools.combinations(range(v), 2):
        if e not in pid:
            o = {tuple(sorted((p[e[0]], p[e[1]]))) for p in P}
            for x in o: pid[x] = len(size)
            size.append(len(o))
    I = len(size); reps, seen = [], set(); opts = []; where = {}
    for w in range(R):
        if w in seen: continue
        L = {q[w] for q in W}; seen |= L; H = [P[g] for g in range(n) if W[g][w] == w]
        for x in range(v):
            if x == min(h[x] for h in H): items[w, x] = I; I += 1
        done = set()
        for k in (2, 3, 4):
            for B in itertools.combinations(range(v), k):
                if B in done: continue
                im = {tuple(sorted(h[x] for x in B)) for h in H}; done |= im
                if len(set().union(*im)) != k * len(im): continue
                c = collections.Counter(pid[e] for b in im for e in itertools.combinations(b, 2))
                if any(m * len(L) != size[p] for p, m in c.items()): 
                    if any(m * len(L) > size[p] for p, m in c.items()): continue
                    raise ValueError('a couple orbit can be covered in parts')
                cells = sorted({items[w, min(h[x] for h in H)] for x in B})
                imgs = sorted({(W[g][w], tuple(sorted(P[g][x] for x in B))) for g in range(n)}, key=lambda t: (t[0] != w, t)); imgs.sort(key=lambda t: t != (w, B))
                for t in imgs: where[t] = len(opts)
                opts.append((k, len(imgs), sorted(c) + cells, imgs))
    assert I <= 256, I
    L = [f'{v + R} {v} {I} ' + ' '.join(map(str, budget or (-1, -1, -1))) + f' {len(opts)}']
    for k, cp, its, imgs in opts: L.append(f'{k} {cp} {len(its)} ' + ' '.join(map(str, its)) + f' {len(imgs)} ' + ' '.join(f'{w} {sum(1 << x for x in b)}' for w, b in imgs))
    fx = sorted({where[w, tuple(sorted(b))] for w, b in fixed}); L.append(f'{len(fx)} ' + ' '.join(map(str, fx))); L.append(str(len(gens))); L += [' '.join(map(str, g)) for g in gens]
    return '\n'.join(L) + '\n'
def swap(n, *ps):
    p = list(range(n))
    for a, b in ps: p[a], p[b] = b, a
    return p
def star(S, budget, caps=None):
    """17 in 7 weeks, no symmetry imposed: bowler 16 meets the groups S in weeks 0..6. caps: {bowler: (most 2-way, most 3-way)}"""
    v, R, X, n = 17, 7, 16, 24; g = []
    for i, s in enumerate(S):
        for a, c in itertools.combinations(s, 2): g.append(swap(n, (a, c)))
        for j in range(i):
            if len(S[j]) == len(s): g.append(swap(n, (17 + j, 17 + i), *zip(S[j], s)))
    # with caps, single swaps may break the caps while a product keeps them; xcover closes the whole group first and then filters
    c = [(caps or {}).get(x, (caps or {}).get('rest', (99, 99))) for x in range(v)]
    return prob(v, R, [list(range(v))], [list(range(R))], g, budget, [(w, s + (X,)) for w, s in enumerate(S)]) + '\n'.join('%d %d' % x for x in c) + '\n'
T0 = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11, 12), (13, 14, 15)]          # type 0/5/2
T2 = [(0,), (1,), (2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12), (13, 14, 15)]        # type 2/1/4
A, B = (7, 19, 12), (13, 11, 15); O, I, Z = (0, 5), (1, 3), (2, 1)
CASES = {'B': (T2, B, {0: Z, 1: Z}),                            # both of X's 2-way partners have type 2/1/4 as well (README)
         'A1': (T2, A, None)}                                   # 7 doubles, some bowler with two of them
for n_, (y, z) in enumerate([(0, 1), (0, 2), (0, 10), (10, 11), (10, 13)]): CASES[f'A0{n_}'] = (T0, A, {y: O, z: O, 16: O, 'rest': I})   # 7 separate doubles: X, y, z have none
if __name__ == '__main__':
    import sys
    for k, (S, b, c) in CASES.items(): open(f'tmp/y17{k}.txt', 'w').write(star(S, b, c)); print(k)

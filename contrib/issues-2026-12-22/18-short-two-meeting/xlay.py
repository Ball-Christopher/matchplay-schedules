"""Exact cover for every layout of a group (layouts.py): python3 xlay.py NAME groups est|SECONDS maxorbits [start step]
Relabellings used: for each kind of bowler orbit, swaps of equal orbits in the same class and the maps commuting with the group; swaps of equal week orbits are not used."""
import sys, subprocess, itertools, collections, os
from layouts import layouts, build
from xprob import prob
from cases import C
Z3 = {'b26': {(8, 3), (8, 2), (6, 2)}, 'b23': set()}
def relabel(G, lay, v, R):
    g = []; s = 0; blocks = []
    for ci, m in enumerate(lay[0]):
        for k, c in enumerate(m):
            for _ in range(c): blocks.append((ci, k, s, G.size[k])); s += G.size[k]
    idn = list(range(v + R))
    for a, b in zip(blocks, blocks[1:]):
        if a[:2] == b[:2]:
            p = idn[:]
            for i in range(a[3]): p[a[2] + i], p[b[2] + i] = b[2] + i, a[2] + i
            g.append(p)
    for ci, k, s0, n in blocks:                # permutations of one orbit that commute with the group are fixed by the image of its first point
        A = G.acts[k]
        for y in range(1, n):
            q = {}; ok = True
            for h in range(G.n):
                a, b = A[h][0], A[h][y]
                if q.setdefault(a, b) != b: ok = False
            if ok and len(set(q.values())) == n:
                p = idn[:]
                for a, b in q.items(): p[s0 + a] = s0 + b
                g.append(p)
    return g
if __name__ == '__main__':
    name, gs, secs, mo = sys.argv[1], sys.argv[2].split(','), sys.argv[3], int(sys.argv[4]); st, sp = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, 1); R, cl = C[name]; v = sum(n for n, _ in cl); bud = tuple(sum(n * m[k] for n, m in cl) // (k + 2) for k in range(3))
    def ok(m, cb, cw):
        if m % 5 == 0: return False
        if m % 3 or name not in Z3: return True
        s = lambda t: sum(c for c in t if c % 3 == 0) // 3
        return (s(cb), s(cw)) in Z3[name]
    for gn in gs:
        G, L = layouts(name, gn, mo, ok); n = collections.Counter(); print(name, gn, len(L), 'layouts', flush=True)
        for i, l in enumerate(L):
            if i % sp != st: continue
            _, B, W, reps = build(name, G, l); f = f'tmp/xl_{os.getpid()}.txt'; lab = (tuple(tuple(z for k, c in enumerate(m) for z in [G.size[k]] * c) for m in l[0]), tuple(z for k, c in enumerate(l[1]) for z in [G.size[k]] * c))
            try: t = prob(v, R, B, W, relabel(G, l, v, R), bud)
            except AssertionError as e: print(i, lab, 'too many items', e, flush=True); n['skipped'] += 1; continue
            open(f, 'w').write(t); o = subprocess.run(['nice', '-n', '10', 'tmp/xc3', f] + (['est', os.environ.get('DIVES', '200'), '1'] if secs == 'est' else [secs]), capture_output=True, text=True).stdout.strip().split('\n'); os.remove(f)
            if secs == 'est': print(i, lab, o[-2] if len(o) > 1 else o, flush=True); continue
            n[o[-1].split()[0]] += 1
            if not o[-1].startswith('IMPOSSIBLE'): print(i, lab, *o, flush=True)
        print(name, gn, dict(n), flush=True)

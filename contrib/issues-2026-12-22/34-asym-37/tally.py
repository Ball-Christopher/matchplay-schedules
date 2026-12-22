"""Which layouts are completed, over every result file of a group; V4 layouts that differ only by the names of its involutions are pooled."""
import collections, itertools, re, glob
for g in ('z6', 's3', 'a4', 'z8', 'z4', 'v4'):
    L = {}
    for l in open(f'l_{g}.txt'):
        if l.startswith('13_'):
            a = re.findall(r'\(([^)]*)\)', l); L[l.split()[0]] = tuple(tuple(map(int, x.split(','))) for x in a)
    done = collections.defaultdict(set); kinds = collections.defaultdict(set)
    for f in glob.glob(f'r_{g}*.txt'):
        for l in open(f):
            x = l.split()
            if 'items' in x: n = x[0][5:-4]; c = x[2]; kinds[n].add(c); done[n] |= {c} if x[3] == 'INFEASIBLE' else set()
    ok = {n for n in L if kinds[n] and done[n] == kinds[n] and (len(kinds[n]) % 2 == 0 or '-1-' in kinds[n])}
    def cls(n):
        if g != 'v4': return n
        b, w = L[n]; return min((tuple(b[i] for i in (0, *p, 4)), tuple(w[i] for i in (0, *p, 4))) for p in itertools.permutations((1, 2, 3)))
    good = {cls(n) for n in ok}; print(g, 'layouts', len(L), 'completed', len(ok), 'classes', len({cls(n) for n in L}), 'classes completed', len(good), 'open', [n for n in L if cls(n) not in good])

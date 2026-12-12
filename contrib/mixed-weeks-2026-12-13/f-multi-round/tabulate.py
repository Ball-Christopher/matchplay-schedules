"""Table: best season built from one-meeting rounds against the library, 11-40 bowlers, 2 and 3 meetings per couple.
Everything is recomputed from the week lists. python3 tabulate.py > TABLE.md"""
import json, glob, re, os, math
from itertools import combinations
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(HERE + '/../../..')
def greedy(weeks):
    """fewest consecutive blocks with no couple twice (greedy cutting is optimal for a fixed order)"""
    out, cur, n = [], set(), 0
    for w in weeks:
        ps = [frozenset(c) for g in w for c in combinations(g, 2)]
        assert len(set(ps)) == len(ps)
        if cur & set(ps): out.append(n); cur, n = set(), 0
        cur |= set(ps); n += 1
    return out + [n]
one = defaultdict(list)      # v -> (weeks, mix, kind, file)   one-meeting rounds
lib = defaultdict(list)      # v, lambda -> (weeks, patterns, file)
for f in sorted(glob.glob(ROOT + '/[34]way/v*.json')):
    d = json.load(open(f)); k, N = d['group'], d['players']; vac = d.get('vacant'); name = os.path.relpath(f, ROOT)[:-5]
    W = [[w[i:i + k] for i in range(0, N, k)] for w in d['weeks']]
    for drop in ([vac] if vac else [None, N]):
        if vac is None and drop and os.path.exists(f'{ROOT}/{k}way/v{N}_vacant.json') and name.endswith(f'v{N}'): continue
        G = [[[p for p in g if p != drop] for g in w] for w in W]; v = N - (drop is not None)
        c = Counter(frozenset(q) for w in G for g in w for q in combinations(g, 2)); lam = set(c.values())
        assert len(lam) == 1 and len(c) == v * (v - 1) // 2, f
        lam = lam.pop(); b = greedy(G); nm = name + (' less one' if drop and not vac else '')
        if lam == 1:
            m = Counter(len(g) for w in G for g in w if 1 in g)
            one[v].append((len(W), (m[2], m[3], m[4]), 'pure', nm))
        else: lib[v, lam].append((len(W), len(b), nm))
for f in sorted(glob.glob(ROOT + '/hybrid/files/*.json')):
    m = re.match(r'v(\d+)_(\d+)-(\d+)-(\d+)', os.path.basename(f))
    if m: v, *a = map(int, m.groups()); one[v].append((sum(a), tuple(a), 'hybrid', os.path.basename(f)[:-5]))
for f in sorted(glob.glob(ROOT + '/hybrid/asymmetric/draws/*.json')):
    d = json.load(open(f)); reg = all(len(g['scored']) == math.comb(len(g['group']), 2) or
        (len(g['scored']) == 2 and len(set(sum(g['scored'], []))) == 4) for w in d['weeks'] for g in w)  # a four scoring a-b and c-d is two 2-way matches
    one[d['players']].append((len(d['weeks']), tuple(d['mix_1_2_3']), 'hybrid' if reg else 'asym', os.path.basename(f)[:-5]))
def show(x): return f"{x[0]}w {'/'.join(map(str, x[1]))}" if x else '-'
def verdict(W, P, L):
    if not L: return 'no library file'
    w, p = min(x[0] for x in L), min(x[1] for x in L)
    a = 'fewer weeks' if W < w else 'same weeks' if W == w else f'{W - w} more week' + 's' * (W - w > 1)
    b = 'fewer patterns' if P < p else 'same patterns' if P == p else 'more patterns'
    return f"**both** ({a}, {b})" if W < w and P < p else f'{a}, {b}'
print('| v | shortest regular round | shortest asymmetric | pure one-meeting round |' + ''.join(f' λ={L} library (weeks/patterns) | λ={L} built: regular | against library | λ={L} built: asymmetric |' for L in (2, 3)))
print('|--:|---|---|---|' + '---|---|---|---|' * 2)
for v in range(11, 41):
    reg = min((x for x in one[v] if x[2] != 'asym'), default=None); asy = min((x for x in one[v] if x[2] == 'asym'), default=None)
    pure = min((x for x in one[v] if x[2] == 'pure'), default=None)
    row = [str(v), show(reg), show(asy) if asy else '-', show(pure)]
    for lam in (2, 3):
        L = lib[v, lam]; best = sorted({(w, p) for w, p, _ in L if not any((a <= w and b <= p and (a, b) != (w, p)) for a, b, _ in L)})
        row += ['; '.join(f'{w}/{p}' for w, p in best) or '-', f'{lam * reg[0]}/{lam}' if reg else '-', verdict(lam * reg[0], lam, L) if reg else '-',
                f'{lam * asy[0]}/{lam}: ' + verdict(lam * asy[0], lam, L) if asy and (not reg or asy[0] < reg[0]) else '-']
    print('| ' + ' | '.join(row) + ' |')

"""Builds annealer inputs. A layout is a group G given by generators on the bowlers and on the weeks at the same time.
cfg(name, bowler_gens, week_gens, mix) -> cfgs/name.txt ; mix = (d2,d3,d4); expand(name, out) -> full weeks."""
import itertools, json, os
N = 24; SLOTS = (12, 8, 4)  # groups to allow for, by stabiliser size 1, 2, more; spare slots slow the annealer
def close(gens):  # gens: list of (perm on bowlers+weeks as tuple)
    e = tuple(range(len(gens[0]))); G = [e]; seen = {e}
    for x in G:
        for g in gens:
            y = tuple(g[i] for i in x)
            if y not in seen: seen.add(y); G.append(y)
    return G
def cyc(*lens):
    """permutation with the given cycle lengths, consecutive points"""
    p, i = [], 0
    for l in lens: p += [i + (k + 1) % l for k in range(l)]; i += l
    return p
def subgroups(G, S):
    """subgroups of S (index lists) up to conjugacy in S; groups here are tiny so 2 generators suffice"""
    idx = {g: i for i, g in enumerate(G)}; mul = lambda a, b: idx[tuple(G[a][i] for i in G[b])]
    inv = {a: b for a in S for b in S if mul(a, b) == 0}
    subs = set()
    for a, b in itertools.product(S, S):
        H = {0}; fr = [0]
        for x in fr:
            for g in (a, b):
                y = mul(g, x)
                if y not in H: H.add(y); fr.append(y)
        subs.add(frozenset(H))
    if len(S) == 8 and all(mul(x, x) == 0 for x in S): subs.add(frozenset(S))   # Z2^3 needs three generators
    out, seen = [], set()
    for H in sorted(subs, key=lambda h: (len(h), sorted(h))):
        if H in seen: continue
        out.append(sorted(H))
        for s in S: seen.add(frozenset(mul(mul(s, h), inv[s]) for h in H))
    return out
def cfg(name, bg, wg, mix):
    nw = len(wg[0]); gens = [tuple(b) + tuple(N + x for x in w) for b, w in zip(bg, wg)]
    for g in gens: assert sorted(g) == list(range(N + nw))
    G = close(gens); os.makedirs('cfgs', exist_ok=True)
    L = [f'{N} {len(G)}', '0 ' + ' '.join(map(str, mix))] + [' '.join(map(str, g[:N])) for g in G]
    reps, seen = [], set()
    for w in range(N, N + nw):
        if w in seen: continue
        seen |= {g[w] for g in G}; reps.append(w)
    L.append(str(len(reps)))
    for w in reps:
        S = [i for i, g in enumerate(G) if g[w] == w]; subs = subgroups(G, S); L.append(f'{len(S)} ' + ' '.join(map(str, S))); L.append(str(len(subs)))
        for T in subs:
            ix = len(S) // len(T); m = max(2, round(SLOTS[0] / ix)) if len(T) == 1 else SLOTS[1] if len(T) == 2 else SLOTS[2]
            L.append(f'{m} {len(T)} ' + ' '.join(map(str, T)))
    open(f'cfgs/{name}.txt', 'w').write('\n'.join(L) + '\n')
    json.dump({'gens': gens, 'reps': reps, 'nw': nw, 'mix': mix}, open(f'cfgs/{name}.json', 'w'))
def expand(name, sol):
    d = json.load(open(f'cfgs/{name}.json')); G = close([tuple(g) for g in d['gens']]); weeks = {}
    for w, l in zip(d['reps'], open(sol)):
        gs = [list(map(int, b.split())) for b in l.split('|') if b.strip()]
        for g in G: weeks.setdefault(g[w], set()).update(frozenset(g[p] for p in b) for b in gs)
    return [[sorted(p + 1 for p in b) for b in weeks[w]] for w in sorted(weeks)]

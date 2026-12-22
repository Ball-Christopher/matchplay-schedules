"""For rounds with one meeting (27, 33, 39): can the long orbit of weeks take lanes that move with the symmetry and put every bowler once on every lane pair?
(Then the running lane gap would never pass 1.) Complete backtracking over the base week's lanes."""
import sys
for nm in sys.argv[1:]:
    T = open(f'in/{nm}.txt').read().split('\n'); v, k, W = map(int, T[0].split()[:3]); wk = [list(map(int, x.split())) for x in T[2:2 + W]]; S = open(f'in/{nm}.sym').read().split('\n'); m = int(S[0]); ph = list(map(int, S[1].split())); L = v // k
    assert L == m
    cl = {}; ix = {}; n = 0
    for x in range(v):
        if x not in cl:
            y = x; i = 0
            while y not in cl: cl[y] = n; ix[y] = i; y = ph[y]; i += 1
            n += 1
    key = lambda w: frozenset(frozenset(w[i:i + k]) for i in range(0, v, k)); ks = [key(w) for w in wk]; wp = [ks.index(frozenset(frozenset(ph[x] for x in g) for g in q)) for q in ks]
    seen = set()
    for w in range(W):
        if w in seen: continue
        o = [w]; y = wp[w]
        while y != w: o.append(y); y = wp[y]
        seen |= set(o)
        if len(o) == 1: continue
        G = [wk[w][i:i + k] for i in range(0, v, k)]; res = 0; nodes = 0; best = 0
        used = [set() for _ in range(n)]; lanes = set()
        def go(i):
            global res, nodes, best
            nodes += 1; best = max(best, i)
            if i == L: res += 1; return
            for l in ([0] if i == 0 else range(L)):   # rotating all lanes changes nothing: first group on lane 0
                if l in lanes: continue
                r = [(cl[x], (l - ix[x]) % m) for x in G[i]]
                if len(set(r)) < k or any(b in used[a] for a, b in r): continue
                lanes.add(l); [used[a].add(b) for a, b in r]; go(i + 1); lanes.discard(l); [used[a].discard(b) for a, b in r]
        go(0); print(nm, 'orbit of', len(o), 'weeks: perfect lanings (up to turning)', res, 'nodes', nodes, 'deepest', best, 'of', L, flush=True)

"""FILE_groups.json (groups only) -> draws/FILE.json with positions, gap 1.
Round 1 keeps its rows. Round 2's first week is forced; each later run of k weeks is a k-regular bipartite graph
(bowlers x groups), and any proper edge colouring with k colours (Koenig) puts every bowler once in each position."""
import json, sys
from rename import *
def colour(groups, k):
    """groups: list of lists; each bowler in at most k of them. Returns rows ordered by colour. Alternating paths."""
    U, V = {}, [dict() for _ in groups]              # U[p][c] = group, V[g][c] = bowler
    for gi, g in enumerate(groups):
        for p in g:
            u = U.setdefault(p, {}); a = next(c for c in range(k) if c not in u); b = next(c for c in range(k) if c not in V[gi])
            if a != b:                                # free a at the group by swapping the a/b path that starts there
                path, node, side, c = [], gi, 1, a
                while True:
                    nxt = (V[node] if side else U[node]).get(c)
                    if nxt is None: break
                    path.append((nxt, node, c) if side else (node, nxt, c)); node, side, c = nxt, 1-side, a+b-c
                for q, h, c in path: del U[q][c], V[h][c]
                for q, h, c in path: U[q][a+b-c] = h; V[h][a+b-c] = q
            u[a] = gi; V[gi][a] = p
    return [[r[c] for c in range(k)] for r in V]
def finish(f, W=None):
    d, A, B, k, v, miss = load(f); W = W or json.load(open(H/"groups"/(f.replace("/", "_")+"_groups.json")))["weeks"]; n = len(A)
    assert n % k == k-1 and [[tuple(g) for g in w] for w in W[:n]] == A
    out = [list(map(list, w)) for w in W[:n]]
    first = []
    for g in W[n]:
        r = [None]*k
        for p in g: r[miss[p][0]] = p
        assert None not in r; first.append(r)
    out.append(first); L = len(A[0])
    for t in range(n+1, len(W), k):
        rows = colour([g for w in W[t:t+k] for g in w], k); out += [rows[i:i+L] for i in range(0, len(rows), L)]
    return [[p for g in w for p in g] for w in out]
if __name__ == "__main__":
    (H/"draws").mkdir(exist_ok=True)
    for f in sys.argv[1:]:
        d, A, B, k, v, miss = load(f); e = {"players": v, "group": k, "lambda": d["lambda"], "weeks": finish(f)}
        b = json.load(open(H/"groups"/(f.replace("/", "_")+"_groups.json"))).get("blocks") or d.get("blocks")
        if b: e["blocks"] = b
        json.dump(e, open(H/"draws"/(f.replace("/", "_")+".json"), "w")); print("wrote", f)

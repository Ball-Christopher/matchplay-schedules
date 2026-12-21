"""Turn the solver's draws into library-format JSON, and join two rounds for 4w12-x2.
Run: uv run -q --with ortools python build.py   (after the solve1 / solve_oil commands in README.md)"""
import json, os, random, sys, time
from collections import Counter
from itertools import combinations
import importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, "../../..")
sys.path.insert(0, os.path.join(R, "tools")); sys.dont_write_bytecode = True
from positions import assign
from measure import measure
sp = importlib.util.spec_from_file_location("x2w", os.path.join(R, "tools/polish/x2write.py"))
D = [l.split() for l in open(f"{HERE}/designs.txt").read().splitlines()[1:]]
D = [[list(map(int, w)) for w in D[i:i+11]] for i in range(0, len(D), 11)]
lib = lambda f: json.load(open(f"{R}/4way/{f}.json"))

def weeks(di, sol):
    out = []
    for k in range(11):
        w, m = sol[2*k], sol[2*k+1]; lane = [m//9, m//3 % 3, m % 3]
        g = [[], [], []]
        for x in range(12): g[lane[D[di][w][x]]].append(x+1)
        out.append(g)
    return out
def save(name, W, vac=None, blocks=None, note=""):
    d = {"players": 12, "group": 4, "weeks": [[p for g in w for p in g] for w in W]}
    if vac: d["vacant"] = vac
    if blocks: d["blocks"] = blocks
    m = measure(d); d["measures"] = m; d["note"] = note
    os.makedirs(f"{HERE}/draws", exist_ok=True)
    json.dump({k: v for k, v in d.items()}, open(f"{HERE}/draws/{name}.json", "w"), indent=1)
    print(name, list(m.values())); return d
rows = lambda f: [list(map(int, l.split())) for l in open(f"{HERE}/{f}")]
flat = lambda d: [[w[i:i+4] for i in (0, 4, 8)] for w in d["weeks"]]

def single():
    for r in rows("one.txt"):
        if r[0] == 5: save(f"v12_{r[4]}same_{r[3]}meet", assign(weeks(5, r[6:]), 4), note="same groups as 4way/v12")
    done = set()
    for r in rows("vac.txt"):
        if r[0] == 6 and r[1] == 11 and r[4] in (24, 20) and r[4] not in done:
            done.add(r[4]); save(f"v12_vacant_{r[4]}same_{r[3]}meet", assign(weeks(6, r[6:]), 4), vac=12, note="same groups as 4way/v12_vacant; the empty slot is not always on lane pair 3")
    for tf in (1, 0):
        for r in rows(f"oil_early_tf{tf}.txt"):
            if (r[4], r[3], r[5], tf) not in ((33, 30, 114, 1), (27, 33, 124, 1), (24, 39, 126, 1), (23, 39, 128, 0)): continue
            s = r[6:28]; P = r[28:32]; b = []
            for k in range(11):
                i = next(i for i, S in enumerate(P) if S >> s[2*k] & 1)
                if not b or b[-1][0] != i: b.append([i, 0])
                b[-1][1] += 1
            save(f"v12_oil_{r[4]}same_{r[3]}meet", assign(weeks(7, s), 4), blocks=[z for _, z in b], note="same groups and the same four patterns as 4way/v12_oil")

def two(name, W1, r2, js, jo, secs, rng):
    """W1 fixed; bowlers of round 2 renamed: exact season lanes, no repeated group, junction js same-lane moves and jo repeat meetings."""
    base = weeks(r2[0], r2[6:]); L1 = [[sum(p in w[l] for w in W1) for l in range(3)] for p in range(1, 13)]
    G1 = {frozenset(g) for w in W1 for g in w}; t0 = time.time()
    while time.time()-t0 < secs:
        B = base[::-1] if rng.random() < .5 else base; pm = rng.sample(range(3), 3); B = [[w[i] for i in pm] for w in B]
        L2 = [[sum(p in w[l] for w in B) for l in range(3)] for p in range(1, 13)]
        s = rng.sample(range(1, 13), 12)          # s[x-1] = new name of x
        def cost():
            c = 20*sum(max(0, 7-t)+max(0, t-8) for x in range(12) for t in (L2[x][l]+L1[s[x]-1][l] for l in range(3)))
            if c > 120: return c
            c += 8*sum(frozenset(s[x-1] for x in g) in G1 for w in B for g in w)
            F = [{s[x-1] for x in g} for g in B[0]]; o = [[len(set(a) & b) for b in F] for a in W1[-1]]
            return c + 3*max(0, sum(o[i][i] for i in range(3))-js) + 3*max(0, sum(z*(z-1)//2 for r in o for z in r)-jo)
        cur = cost(); T = 8
        for it in range(6000):
            if cur == 0: break
            a, b = rng.sample(range(12), 2); s[a], s[b] = s[b], s[a]; n = cost()
            if n <= cur or rng.random() < 2.718**((cur-n)/T): cur = n
            else: s[a], s[b] = s[b], s[a]
            T = max(.6, T*.999)
        if cur: continue
        W = W1 + [[[s[x-1] for x in g] for g in w] for w in B]
        for smax in (1, 2):
            P = pos2(W, smax)
            if P: break
        d = {"weeks": [[p for g in w for p in g] for w in P]}; m = measure(d)
        if m["worst running lane gap"] > 4: continue
        return save(name, P, note="round 1 as given, round 2 a renamed copy of the 4w12 design")
    print(name, "not found")

def pos2(W, smax):
    from ortools.sat.python import cp_model
    m = cp_model.CpModel(); T = len(W); z = {}
    for w in range(11, T):
        for l, g in enumerate(W[w]):
            for p in g:
                for q in range(4): z[w, p, q] = m.NewBoolVar("")
                m.AddExactlyOne(z[w, p, q] for q in range(4))
            for q in range(4): m.AddExactlyOne(z[w, p, q] for p in g)
    for p in range(1, 13):
        run = [sum(g.index(p) == q for w in W[:11] for g in w if p in g) for q in range(4)]
        for w in range(11, T):
            run = [run[q]+z[w, p, q] for q in range(4)]
            for a in range(4):
                for b in range(4):
                    if a != b: m.Add(run[a]-run[b] <= smax)
        for q in range(4): m.AddLinearConstraint(run[q], 5, 6)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 60; s.parameters.num_workers = 3
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): print("  positions within", smax, s.StatusName(st)); return None
    out = [list(map(list, w)) for w in W]
    for w in range(11, T):
        for l, g in enumerate(W[w]):
            row = [None]*4
            for p in g:
                for q in range(4):
                    if s.Value(z[w, p, q]): row[q] = p
            out[w][l] = row
    return out

if __name__ == "__main__":
    single(); rng = random.Random(1); one = {r[4]: r for r in rows("one.txt") if r[0] == 5}
    cur = flat(lib("v12")); new = flat(json.load(open(f"{HERE}/draws/v12_24same_36meet.json")))
    two("v12_x2_54same_72meet", cur, one[24], 3, 3, 240, rng)
    two("v12_x2_51same_75meet", cur, one[24], 0, 6, 240, rng)
    two("v12_x2_newround1_48same_78meet", new, one[24], 0, 6, 240, rng)

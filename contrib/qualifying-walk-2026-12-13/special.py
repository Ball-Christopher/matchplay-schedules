"""Nested draws whose README states extra properties. Same comparison as search.py.

    uv run --with ortools --with scipy python special.py ROUNDS

8x4: blocks 1-5 and 6-10 each visit five distinct pairs, nobody is back on a pair
     within two blocks, and 11 and 12 blocks extend the ten unchanged.
10x4: the eleven-block draw starts with the ten-block draw.
10x5: the seven-block draw is the first seven of the eight.
The last block of an extension has an independent cost for each group and pair,
so given the earlier blocks its best lanes come from an assignment problem.
"""
import json
import random
import sys

import numpy as np
from scipy.optimize import linear_sum_assignment

from common import HERE, NONE, job, lanes, old_schemes, run, stats
from search import key

OUT = HERE / "results/special.json"


def extend(L, last, M, maxvisit):
    """Append block `last` (list of groups) to lanes L: best worst + longest, worst, total."""
    N = len(L[0])
    walked = [sum(abs(L[b][x] - L[b - 1][x]) for b in range(1, len(L))) for x in range(N)]
    visits = [[sum(r[x] == p for r in L) for p in range(M)] for x in range(N)]
    low = len(L) // M
    cost, far, tot = (np.zeros((M, M), int) for _ in range(3))
    for g, grp in enumerate(last):
        for p in range(M):
            d = [abs(L[-1][x] - p) for x in grp]
            cost[g, p], far[g, p] = sum(d), max(d)
            tot[g, p] = max(walked[x] + v for x, v in zip(grp, d))
            if any(L[-1][x] == p or L[-2][x] == p or visits[x][p] >= maxvisit
                   or (visits[x][p] > low and min(visits[x]) < low) for x in grp):
                far[g, p] = 99
    base = stats(L)
    best = None
    for Lm in range(base["longest"], M):
        for W in sorted(set(tot.ravel()) | {base["worst"]}):
            if W < base["worst"] or (best and (W + Lm, W) > best[0][:2]):
                continue
            c = np.where((far <= Lm) & (tot <= W), cost, 10**6)
            r, s = linear_sum_assignment(c)
            if c[r, s].sum() >= 10**6:
                continue
            row = [0] * N
            for g, p in zip(r, s):
                for x in last[g]:
                    row[x] = int(p)
            new = L + [row]
            k = key(stats(new))
            if best is None or k < best[0]:
                best = (k, new)
    return best


def groups(row, M):
    return [[x for x in range(len(row)) if row[x] == p] for p in range(M)]


def many(id, L, M, K, split, stays, maxstay, aba, rounds, its=4e6, seeds=10):
    """Distinct good draws, best first."""
    pool = {}
    cur = key(stats(L))
    for r in range(rounds):
        jobs = []
        for Lm in range(K, M):
            for W in {cur[0] - Lm - 1, cur[0] - Lm, cur[0] - Lm + 1}:
                if W > len(L):
                    jobs.append(job(f"{id}:{W}:{Lm}", L, M, K, W, Lm, 0, stays, maxstay, aba, split, seeds, its, seed=r + 1))
        for rs in run(jobs).values():
            for *_, lane in rs:
                for v in (lane, lane[::-1]):
                    pool[str(v)] = v
        cur = min(key(stats(v)) for v in pool.values())
        print(id, "round", r + 1, cur, len(pool), "draws", flush=True)
    return sorted(pool.values(), key=lambda v: key(stats(v)))


def main():
    rounds = int(sys.argv[1])
    parts = set(sys.argv[2:]) or {"8x4", "10x4", "10x5"}
    S = {s["id"]: s for s in old_schemes()}
    res = json.loads(OUT.read_text()) if OUT.exists() else {}

    def keep(name, value):
        if name not in res or value[0] < tuple(res[name][0]):
            res[name] = value
            OUT.write_text(json.dumps(res, separators=(",", ":")))

    if "8x4" in parts:
        part8(S, rounds, keep, res)
    if "10x4" in parts:
        part10(S, rounds, keep, res)
    if "10x5" in parts:
        part50(S, rounds, keep, res)


def part8(S, rounds, keep, res):
    # 32 bowlers: all twelve blocks at once; blocks 11 and 12 stay at the end,
    # and the first ten and first eleven blocks must be balanced on their own
    L = lanes(S["M8_K4_B12"]["draw"])
    pool = {str(L): L}
    for r in range(rounds):
        jobs = []
        for Lm in range(4, 8):
            for W in range(30, 48, 2):
                jobs.append(job(f"8x4:{W}:{Lm}", L, 8, 4, W, Lm, 0, 0, 0, 0, 5, 6, 4e6, seed=r + 1,
                                freeze=2, prefixes=(10, 11)))
        for rs in run(jobs).values():
            for *_, lane in rs:
                pool[str(lane)] = lane
        k = lambda v: (key(stats(v[:10])), key(stats(v[:11])), key(stats(v)))
        best = min(pool.values(), key=k)
        print("8x4 round", r + 1, k(best), len(pool), "draws", flush=True)
    for v in pool.values():
        if all(len({row[x] for row in v[h:h + 5]}) == 5 for h in (0, 5) for x in range(32)):
            keep("8x4", (sum(k(v), ()), v))
    print("8x4", [key(stats(res["8x4"][1][:b])) for b in (10, 11, 12)])


def part10(S, rounds, keep, res):
    # 40 bowlers: ten blocks, then block 11
    L10, L11 = lanes(S["M10_K4_B10"]["draw"]), lanes(S["M10_K4_B11"]["draw"])
    # the eleven-block draw numbers bowlers by its own first block, which has the same groups in the same order
    g10 = [{frozenset(g) for g in groups(r, 10)} for r in L10]
    renum = match(L10, L11[:10])
    last = [[renum[x] for x in g] for g in groups(L11[10], 10)]
    pool = many("10x4", L10, 10, 4, 0, 0, 0, NONE, rounds) + [L10]
    found = None
    for v in pool:
        if found and key(stats(v)) > found:
            break
        assert {frozenset(g) for g in groups(v[0], 10)} in g10
        e = extend(v, last, 10, 2)
        if e:
            found = found or key(stats(v))
            keep("10x4", ((*key(stats(v))[:2], *e[0][:2], key(stats(v))[2] + e[0][2]), e[1]))
    print("10x4", [key(stats(res["10x4"][1][:b])) for b in (10, 11)])



def part50(S, rounds, keep, res):
    # 50 bowlers: seven blocks, then the eighth (either end)
    L = lanes(S["M10_K5_B8"]["draw"])
    cand = []
    for o in range(8):
        sub = [r for b, r in enumerate(L) if b != o]
        for v in many(f"10x5-{o}", sub, 10, 5, 0, 0, 0, NONE, max(1, rounds // 2), seeds=5)[:150]:
            cand.append((key(stats(v)), o, v))
    cand.sort(key=lambda c: c[0])
    found = None
    for k7, o, v in cand:
        if found and k7 > found:
            break
        e = extend(v, groups(L[o], 10), 10, 1)
        found = found or (e and k7)
        if e:
            keep("10x5", ((*k7, *e[0]), e[1]))      # seven blocks first, then eight
    print("10x5", "seven alone", cand[0][0], [key(stats(res["10x5"][1][:b])) for b in (7, 8)])


def match(A, B):
    """Bowler numbering that turns lanes B into lanes A (same groups, same pairs)."""
    col = {tuple(r[x] for r in A): x for x in range(len(A[0]))}
    return [col[tuple(r[x] for r in B)] for x in range(len(B[0]))]


if __name__ == "__main__":
    random.seed(1)
    main()

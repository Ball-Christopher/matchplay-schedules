"""Turn the search results into playable draws in qualifying/results/walk/.

    uv run --with ortools python assemble.py

For each draw: rebuild the groups on their new pairs and blocks. When the groups
are unchanged each group keeps its playing order; when they are new, or the old
order missed the side or position bound, seats.py chooses the order. A draw is
written only if no score field is worse than before and the walking is better.
"""
import json

from common import HERE, Q, lanes, old_schemes, stats
from model import SCORE_FIELDS, evaluate
from optimum import bounds
from search import key
from seats import seat

OUT = Q / "results/walk"


def regroup(old, lane):
    """old draw (0-based) and new lanes -> (draw, same). When every new block is an
    old block (same groups, maybe other pairs), each group keeps its playing order
    from that block; otherwise groups are listed in number order for seats.py."""
    M = len(old[0])
    blocks = [[frozenset(x for x in range(len(row)) if row[x] == p) for p in range(M)] for row in lane]
    unused = list(range(len(old)))
    draw, same = [], True
    for blk in blocks:
        match = next((b for b in unused if {frozenset(g) for g in old[b]} == set(blk)), None)
        if match is None:
            same = False
            draw.append([sorted(g) for g in blk])
            continue
        unused.remove(match)
        order = {frozenset(g): g for g in old[match]}
        draw.append([list(order[g]) for g in blk])
    return draw, same


def score(d):
    return list(evaluate(d)["score"])


def no_worse(new, old):
    return all(a <= b for a, b in zip(new, old))


def finish(old_draw, lane, halves=(), sides=(), prefixes=()):
    """Playable draw for lanes, or None. prefixes: shorter draws that must also keep their scores."""
    M, K, B = len(old_draw[0]), len(old_draw[0][0]), len(old_draw)
    lb = [bounds(M, K, B)[0][f] for f in SCORE_FIELDS]
    old = score(old_draw)
    d, same = regroup(old_draw, lane)
    need = [(b, score(old_draw[:b])) for b in prefixes]
    ok = lambda x: x and no_worse(score(x), old) and all(no_worse(score(x[:b]), s) for b, s in need)
    if same and ok(d) and score(d)[8:] == lb[8:]:
        return d
    if old[1] == 1:   # nobody meets twice: re-seat for the side and position bounds
        r = seat([[set(g) for g in blk] for blk in d], halves=[*halves, *[(0, b) for b in prefixes]], sides=sides)
        if ok(r):
            return r
    return d if same and ok(d) else None


def save(id, draw, note):
    OUT.mkdir(parents=True, exist_ok=True)
    L = lanes(draw)
    (OUT / f"{id}.json").write_text(json.dumps(dict(
        id=id, note=note, score=score(draw), walk=stats(L),
        draw=[[[x + 1 for x in g] for g in blk] for blk in draw]), separators=(",", ":")))


def main():
    S = {s["id"]: s for s in old_schemes()}
    zero = lambda s: [[[x - 1 for x in g] for g in blk] for blk in s["draw"]]
    best = json.loads((HERE / "results/best.json").read_text())
    special = json.loads((HERE / "results/special.json").read_text())
    done = set()

    # 32 bowlers, in the labels of check_draw32.py (four rows of eight)
    cyc = json.loads((Q / "results/opt/M8_K4_B12.json").read_text())["draw"]
    lab = [x for g in cyc[0] for x in g]                 # library bowler j+1 is cyclic label lab[j]
    lane = special["8x4"][1]
    cl = [[0] * 32 for _ in lane]
    for b, row in enumerate(lane):
        for j, p in enumerate(row):
            cl[b][lab[j]] = p
    old = [[[lab[x] for x in g] for g in blk] for blk in zero(S["M8_K4_B12"])]
    d, _ = regroup(old, cl)
    d = seat([[set(g) for g in blk] for blk in d], halves=[(0, 5), (5, 10), (0, 10), (0, 11)],
             sides=[(i, i + 1) for i in range(0, 10, 2)])
    for b in (10, 11, 12):
        assert no_worse(score(d[:b]), S[f"M8_K4_B{b}"]["score"].values())
        save(f"M8_K4_B{b}", d[:b], "cyclic labels of check_draw32.py; blocks 1-10 and 11-12 nested")
        done.add(f"M8_K4_B{b}")

    # 40 bowlers: ten blocks, and eleven starting with the same ten
    lane = special["10x4"][1]
    d10 = finish(zero(S["M10_K4_B10"]), lane[:10])
    o11 = zero(S["M10_K4_B11"])
    from special import match
    ren = match(lanes(S["M10_K4_B10"]["draw"]), lanes(S["M10_K4_B11"]["draw"])[:10])
    d11 = finish([[[ren[x] for x in g] for g in blk] for blk in o11], lane)
    assert d10 and d11
    save("M10_K4_B10", d10, "groups of Soicher's SOMA(4,10)")
    save("M10_K4_B11", d11, "first ten blocks have the groups and lanes of M10_K4_B10")
    done |= {"M10_K4_B10", "M10_K4_B11"}

    # 50 bowlers: seven blocks are the first seven of eight
    lane = special["10x5"][1]
    d = finish(zero(S["M10_K5_B8"]), lane, prefixes=(7,))
    assert d and no_worse(score(d[:7]), S["M10_K5_B7"]["score"].values())
    save("M10_K5_B8", d, "constructions.eight_blocks_50, blocks and pairs reordered")
    save("M10_K5_B7", d[:7], "first seven blocks of M10_K5_B8")
    done |= {"M10_K5_B7", "M10_K5_B8"}

    # 36 bowlers, in the labels of constructions.ten_blocks_36 (check_draw36.py)
    from constructions import ten_blocks_36
    first = [x for g in ten_blocks_36()[0] for x in g]     # library bowler j+1 is label first[j]
    d = finish(zero(S["M9_K4_B10"]), best["M9_K4_B10"]["lane"])
    save("M9_K4_B10", [[[first[x] for x in g] for g in blk] for blk in d], "labels of constructions.ten_blocks_36")
    done.add("M9_K4_B10")

    for id, b in best.items():
        if id in done:
            continue
        o = S[id]
        if key(b) >= key(stats(lanes(o["draw"]))):
            continue
        d = finish(zero(o), b["lane"])
        if d is None:
            print("could not seat", id)
            continue
        save(id, d, "groups kept" if regroup(zero(o), b["lane"])[1] else "new groups")
    print(len(list(OUT.glob("*.json"))), "draws in", OUT)


if __name__ == "__main__":
    main()

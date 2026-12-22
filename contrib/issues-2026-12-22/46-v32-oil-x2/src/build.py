"""Second round -> two-round file. Renames the bowlers of an ordered round (order.cpp's output) by CP-SAT, chooses positions, writes JSON and TOML.
usage (from the folder): uv run -q --with ortools python -B src/build.py ORDERED OUT STAY MEET GAP SECONDS NOTE [ROUND1.json]
STAY/MEET = most same-lane moves / couples meeting again across the join (- = free), GAP = largest running lane gap."""
import sys, json, itertools
from pathlib import Path
from collections import Counter
H = Path(__file__).resolve().parents[1]; R = H.parents[2]
sys.path[:0] = [str(H/"../09-x2-positions"), str(R/"tools")]; sys.dont_write_bytecode = True
from rename import solve, junction
from gap import missing
from positions import assign
def second(ordered):
    r = list(map(int, Path(ordered).read_text().split())); v, W, nb = r[:3]; B = r[3:3+nb]; d = r[3+nb:]
    return B, [[tuple(d[w*v+4*l:w*v+4*l+4]) for l in range(v//4)] for w in range(W)]
def main(ordered, out, stay, meet, gap, secs, note):
    one = json.loads(Path(sys.argv[8] if len(sys.argv) > 8 else R/"4way/v32_oil.json").read_text()); v, k, n = 32, 4, 31
    A = [[tuple(w[j:j+k]) for j in range(0, v, k)] for w in one["weeks"]]; B2, C = second(ordered); miss = missing(one["weeks"], k, v)
    f = lambda s: None if s == "-" else int(s)
    st, s, t = solve(A, C, miss, k, v, (f(stay), f(meet), None, f(gap)), float(secs)); print(ordered, "renaming", st, round(t, 1), flush=True)
    if not s: return False
    C = [[[s[p] for p in g] for g in w] for w in C]; print("join: same lane, couples, lane pairs walked", junction(A[-1], C[0]))
    first = []
    for g in C[0]:
        row = [None]*k
        for p in g: row[miss[p][0]] = p
        assert None not in row; first.append(row)
    rest = assign(C[1:], k); W = [list(w) for w in one["weeks"]] + [[p for g in w for p in g] for w in [first]+rest]
    B = one["blocks"]+B2; lane, pos, m, ps = Counter(), Counter(), Counter(), []
    for w in W:
        for i, p in enumerate(w): lane[p, i//k] += 1; pos[p, i % k] += 1
        for j in range(0, v, k): m.update(itertools.combinations(sorted(w[j:j+k]), 2))
        a = [m[c] for c in itertools.combinations(range(1, v+1), 2)]; ps.append(max(a)-min(a))
    a = 0; rep = 0
    for b in B:
        q = Counter(c for w in W[a:a+b] for j in range(0, v, k) for c in itertools.combinations(sorted(w[j:j+k]), 2)); rep += sum(x-1 for x in q.values()); a += b
    off = sum(any(lane[p, l] not in (7, 8) for l in range(8)) for p in range(1, v+1)); fr = {frozenset(g) for w in A for g in w}; again = sum(frozenset(g) in fr for w in C for g in w)
    assert set(m.values()) == {6} and not off and not rep and not again, (set(m.values()), off, rep, again)
    d = {"players": v, "group": k, "rounds": 2, "lambda": 3, "weeks": W, "blocks": B, "block_repeats": rep, "lane_balance_exact": True, "lane_off_bowlers": 0,
         "lane_counts": {str(p): [lane[p, l] for l in range(8)] for p in range(1, v+1)}, "position_counts": {str(p): [pos[p, q] for q in range(k)] for p in range(1, v+1)},
         "prefix_spread": ps, "method": note, "repeated_groups": again}
    o = Path(out); o.with_suffix(".json").write_text(json.dumps(d, indent=1)+"\n"); s = 0
    h = ["# 32 players, 4 per lane pair, 62 weeks (two rounds): every couple meets exactly 6 times (3 per round).", "# Weeks 1-31 are v32_oil unchanged.",
         f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str, B))} = 62 weeks; no couple meets twice on one pattern."]
    for i, b in enumerate(B): h.append(f"#   block {i+1}: weeks {s+1}-{s+b}"); s += b
    h += [f"# Lane pairs: exact (floor/ceil for every bowler); positions balanced. Worst prefix spread {max(ps[:-1])}.", "# Groups from round 1 that bowl together again in round 2: 0.", "# "+note,
          "# Groups of 4 in lane-pair order from first_lane up; within a group: left lane 1st, right lane 1st, left lane 2nd, right lane 2nd.", "[schedule]", "weeks = ["]
    o.with_suffix(".toml").write_text("\n".join(h+[f"  {json.dumps(w)}," for w in W]+["]"])+"\n"); return True
if __name__ == "__main__": sys.exit(0 if main(*sys.argv[1:8]) else 1)

"""Write qualifying/archive/README.md: old against new walking, scheme by scheme.   python3 compare.py"""
import json

from common import Q, lanes, stats

old = {s["id"]: s for s in json.loads((Q / "archive/schemes-2026-12-13.json").read_text())["schemes"]}
new = {s["id"]: s for s in json.loads((Q / "schemes.json").read_text())["schemes"]}
FIELDS = ("pair_spread", "max_meet", "max_follow", "repeats", "follow_repeats", "max_ufollow",
          "ufollow_repeats", "neg_min_meet", "side_spread", "pos_spread")


def wk(s):
    w = stats(lanes(s["draw"]))
    return w["worst"], w["longest"], w["total"]


rows, tot_o, tot_n, n, better, full_o, full_n, opt, score_better = [], [0] * 3, [0] * 3, 0, 0, 0, 0, 0, []
for id, s in new.items():
    if s["B"] < 2:
        continue
    o, w = wk(old[id]), wk(s)
    n += 1
    tot_o = [a + b for a, b in zip(tot_o, o)]
    tot_n = [a + b for a, b in zip(tot_n, w)]
    full_o += o[1] == s["M"] - 1
    full_n += w[1] == s["M"] - 1
    better += (w[0] + w[1], w[0], w[2]) < (o[0] + o[1], o[0], o[2])
    opt += s["walk_optimal"]
    lb = s["walk_lower_bound"]
    up = [f for f in FIELDS if s["score"][f] < old[id]["score"][f]]
    if up:
        score_better.append(f"{id} ({', '.join(f'{f} {old[id]["score"][f]} to {s["score"][f]}' for f in up)})")
    rows.append(f"| {s['M']}×{s['K']} | {s['B']} | {o[0]} / {o[1]} / {o[2]} | {w[0]} / {w[1]} / {w[2]} | "
                f"{lb['worst_walk']} / {lb['longest_move']} / {lb['total_walk']} | {'yes' if s['walk_optimal'] else ''} |")
avg = lambda t: t[2] / sum(s["M"] * s["K"] * (s["B"] - 1) for s in new.values() if s["B"] > 1)

text = f"""# Archived qualifying library, 13 December 2026

`schemes-2026-12-13.json` is the library as it stood before walking was scored.
The current `../schemes.json` replaced it the same day.

## What is better in the replacement

Lane pairs stand in a line, and bowlers walk between blocks. A move from pair 1
to pair 10 is nine pairs. The old draws ignored this: in every one of the
{n} draws with two or more blocks, somebody crossed the full width of the
centre in one move.

The new draws have the same groups of bowlers or new groups, but every one of
the ten score fields is the same or better. In {len(score_better)} draws a
field improved, through a better choice of bowling order (listed below).
{better} of the {n} draws walk less; for the other {n - better} the search found nothing better
(most have three to five pairs and two to four blocks).

* Longest single move: someone crosses the whole centre in {full_n} draws, against {full_o}.
* Worst bowler's total walk, summed over the {n} draws: {tot_n[0]}, against {tot_o[0]} ({100 * (1 - tot_n[0] / tot_o[0]):.0f}% less).
* Longest moves, summed: {tot_n[1]}, against {tot_o[1]} ({100 * (1 - tot_n[1] / tot_o[1]):.0f}% less).
* Total walking: {tot_n[2]} pairs, against {tot_o[2]} ({100 * (1 - tot_n[2] / tot_o[2]):.0f}% less). The average move is {avg(tot_n):.2f} pairs, against {avg(tot_o):.2f}.
* {opt} draws reach the walking lower bound and are proven best on walking (see the scoring section of the main README).

Nobody stays on a pair, or comes straight back to it after one block, more
often than in the old draw. Of the nine draws with two or more blocks that were
movement rules ("move d pairs", wrapping from one end of the centre to the
other), {sum(1 for i, s in new.items() if s["B"] > 1 and old[i]["type"] == "rule" and s["type"] == "draw")} are now tables that walk less; the rule is still listed beside
the table, with its own draw, and scores the same on all ten fields. The other
{sum(1 for i, s in new.items() if s["B"] > 1 and s["type"] == "rule")} ({", ".join(i for i, s in new.items() if s["B"] > 1 and s["type"] == "rule")}) remain rules: on three pairs no table walked less.

**Dropped:** some old draws were the first blocks of a longer draw, although
the README did not say so: 6×3 with 7 blocks was the start of 8 blocks, 9×3
with 10 and 11 blocks the start of 12, and 10×3 with 9 blocks the start of 10.
The new draws are chosen separately and no longer nest. The documented nesting
is kept: 32 bowlers (10, 11 and 12 blocks, with two five-block sessions, two
blocks before any return and the side pattern), 40 bowlers (eleven blocks start
with the ten-block draw) and 50 bowlers (seven blocks are the first seven of
eight). The groups of the documented constructions are unchanged, except the
30-bowler twelve-block draw of 1 December, which has new groups.

Draws whose ten-field score improved: {"; ".join(score_better) if score_better else "none"}.

## Scheme by scheme

Each cell gives worst bowler's total / longest single move / total walking, in
lane pairs. The bound is the lower bound for each field on its own. "Proven"
means the draw reaches the lower bound on (worst + longest, worst, total), the
order in which draws are compared.

| M×K | B | old | new | bound | proven |
|---|---|---|---|---|---|
""" + "\n".join(rows) + "\n"
(Q / "archive/README.md").write_text(text)
print(text[:3000])

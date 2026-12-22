#!/usr/bin/env python3
"""Build the web pages and the README catalogue from the schedule files.

Reads every 3way/v*.json and 4way/v*.json, recomputes the balance figures from
the weeks alone (as verify.py does), and writes:

  docs/schedules.json   every schedule with its figures and notes
  docs/index.html       the schedule picker (site/index.html with the data inlined)
  docs/methods.html     METHODS.md as HTML (needs pandoc)
  docs/qualifying.html  the qualifying-movement picker (qualifying/schemes.json inlined)
  docs/qualifying.json  the recommended qualifying draws
  README.md             the catalogue table between the catalogue markers

Usage: python3 tools/build_pages.py [--site DIR]
  --site DIR   also copy the docs/ files into DIR (for example the
               website's schedules/ folder)
"""
import argparse, html, itertools, json, re, shutil, subprocess, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KINDS = {"": "single", "_even": "even", "_vacant": "vacant", "_x2": "x2", "_oil": "oil", "_oil_x2": "oilx2", "_oil_x2_5pat": "oilx2five", "_oil_x2_7pat": "oilx2seven", "_oil_lanes": "oillanes", "_oil_even": "oileven", "_oil_9wk": "oilnine", "_oil_vacant": "oilvacant",
         "_moves": "moves", "_moves_x2": "movesx2",
         "_even_vacant": "evenvacant", "_even_x2": "evenx2", "_even_lanes": "evenlanes"}
SUFFIX = {"single": "", "even": "-even", "vacant": "-vacant", "x2": "-x2", "oil": "-oil", "oilx2": "-oil-x2", "oilx2five": "-oil-x2-5pat", "oilx2seven": "-oil-x2-7pat", "oillanes": "-oil-lanes", "oileven": "-oil-even", "oilnine": "-oil-9wk", "oilvacant": "-oil-vacant",
          "moves": "-moves", "movesx2": "-moves-x2", "evenvacant": "-even-vacant", "evenx2": "-even-x2", "evenlanes": "-even-lanes"}
LABEL = {
    "single": "One round",
    "even": "One round, opponents kept even all season",
    "vacant": "One round, one slot empty",
    "evenvacant": "One round, one slot empty, opponents kept even all season",
    "evenx2": "Two rounds, opponents kept even all season",
    "evenlanes": "One round, lanes kept even all season",
    "x2": "Two rounds",
    "moves": "One round, fewer weeks on the same lane pair",
    "movesx2": "Two rounds, fewer weeks on the same lane pair",
    "oil": "One round in oil-pattern blocks",
    "oilx2": "Two rounds in oil-pattern blocks",
    "oilx2five": "Two rounds on five oil patterns",
    "oilx2seven": "Two rounds on seven oil patterns",
    "oillanes": "One round in oil-pattern blocks, lanes even per pattern",
    "oilnine": "One round in oil-pattern blocks of 8 or 9 weeks",
    "oilvacant": "One round in oil-pattern blocks, one slot empty",
    "oileven": "One round in oil-pattern blocks, lanes kept close all season",
}

# Hand-written context the figures alone can't give.  Keyed by schedule ID.
NOTES = {
    "3w15": ["Exact lane balance is impossible for 15 bowlers in threes: every one of the 7 "
             "possible Kirkman designs was checked, and a published result agrees. The two-round schedule 3w15-x2 is exact."],
    "4w12": ["Exact lane balance is impossible for 12 bowlers in fours over 11 weeks (a published result: "
             "no GBTD(4,3) exists), so 1 bowler off is the best possible. The two-round schedule 4w12-x2 is exact.",
             "Staying on a lane pair trades one for one with meeting the same person two weeks running: 27 and 33 here, 24 and 36 in 4w12-moves. The total of 60 is the fewest possible."],
    "4w12-moves": ["Bowlers stay on the same lane pair 24 times (27 in 4w12), and couples meet two weeks running 36 times (33 in 4w12). Everything else but walking is the same. The total of 60 is the fewest possible."],
    "4w12-x2": ["Round 1 is 4w12. Bowlers stay on the same lane pair 54 times and couples meet two weeks running 72 times; 48 and 78 in 4w12-moves-x2. The total of 126 is the fewest possible."],
    "4w12-moves-x2": ["Round 1 is 4w12-moves. Bowlers stay on the same lane pair 48 times (54 in 4w12-x2), and couples meet two weeks running 78 times (72 in 4w12-x2). The total of 126 is the fewest possible."],
    "4w16": ["Exact lane balance is impossible for 16 bowlers in fours over 5 weeks (the affine-plane "
             "argument in the methods). The two-round schedule 4w16-x2 is exact."],
    "4w16-vacant": ["Exact lane balance is impossible here too; 3 bowlers off is the best possible."],
    "4w20-oil": ["No couple is ever more than 2 meetings ahead of another (3 in 4w20), which is the fewest possible, and no foursome repeats. "
                 "At most one of the 5-week patterns could ever give every bowler each lane pair once (proof in contrib/pattern-lanes-2026-12-13/fours). "
                 "Replaces both the earlier 4w20-oil and 4w20-even (13 Dec 2026; see archive/2026-12-13)."],
    "4w20": ["Since 13 Dec 2026 the same weeks as 4w20-oil, which beat the earlier main round on every measure (spread 2 instead of 3, fewer same-lane weeks and consecutive-week meetings). The oil patterns can be ignored."],
    "4w36": ["Since 22 Dec 2026 the same weeks as 4w36-oil: nobody stays on a lane pair two weeks running and no couple meets two weeks running. The oil patterns can be ignored."],
    "4w20-x2": ["Since 13 Dec 2026 the same as 4w20-oil-x2: round 1 is 4w20 (the 4w20-oil weeks), and round 2 renames its bowlers so no group repeats. 8 patterns over two rounds, the fewest possible."],
    "4w36-x2": ["Since 22 Dec 2026 the same as 4w36-oil-x2: round 1 is 4w36 (the 4w36-oil weeks), and round 2 renames its bowlers so no group repeats. Seven patterns over two rounds is the fewest possible."],
    "4w20-oil-x2": ["Round 1 is 4w20-oil unchanged; round 2 renames its bowlers so no group repeats. 8 patterns over two rounds, the fewest possible."],
    "4w24-even": ["No couple is ever more than 2 meetings ahead of another (3 in 4w24), which is the fewest possible, and nobody's lane pairs get more than 2 visits apart (Astra)."],
    "4w20-even-lanes": ["Nobody's lane pairs ever get more than 2 visits apart, so lanes stay even if the season stops early (3 in 4w20). It needs 5 oil patterns where 4w20 needs 4, with slightly more weeks on the same lane pair (23 against 21)."],
    "4w24-even-vacant": ["4w24-even with one slot empty. No couple is ever more than 2 meetings ahead of another (3 in 4w24-vacant), and nobody's lane pairs get more than 2 visits apart (4)."],
    "4w24-even-x2": ["Round 1 is 4w24-even. No couple is ever more than 2 meetings ahead of another (3 in 4w24-x2). Round 2 uses the foursomes of the earlier 4w24-oil (before 22 Dec 2026) with the bowlers renamed, so no foursome from round 1 meets again."],
    "4w12-oil": ["With 12 bowlers in fours, any two weeks share a couple, so some couples must meet "
                 "twice on one pattern. 27 extra meetings is the minimum for 4 patterns (40 for 3), "
                 "proven by checking all five possible designs."],
    "4w24-oil": ["4 patterns, the fewest possible; every couple meets on 3 different patterns, no foursome repeats and no couple meets two weeks running. New on 22 Dec 2026.",
                 "4w24-oil-even keeps everyone's lane pairs closer together during the season, but 14 bowlers end it with uneven lanes."],
    "4w24-oil-vacant": ["4w24-oil with one slot empty: no couple is ever more than 2 meetings ahead of another and none meets two weeks running. 4w24-even-vacant has fewer weeks on the same lane pair (8 against 19) but no oil patterns."],
    "4w24-oil-even": ["4 patterns, the fewest possible. Nobody's lane pairs are ever more than 2 visits apart (4 in 4w24-oil), and no foursome bowls together twice. "
                      "In exchange, 14 of 24 bowlers visit one lane pair 5 times instead of 3 or 4 (4w24-oil is exact), and bowlers stay on the same lane pair 48 times (22)."],
    "4w36-oil": ["4 patterns, the fewest possible (a clash-free run has at most 11 weeks). Lanes are as even as they can be inside every pattern and exact over the season, no foursome repeats, nobody stays on a lane pair two weeks running and no couple meets two weeks running. "
                 "The last pattern has only two weeks; 4w36-oil-9wk has patterns of 9, 9, 9 and 8 weeks instead."],
    "4w36-oil-9wk": ["Patterns of 9, 9, 9 and 8 weeks, against 11, 11, 11 and 2 in 4w36-oil. No foursome repeats and no couple is ever more than 2 meetings ahead of another. Lanes are less even inside each pattern than in 4w36-oil. "
                     "Astra's GF(9) design, the main round from 13 to 22 Dec 2026."],
    "4w36-oil-x2": ["Round 1 is 4w36-oil unchanged; round 2 renames its bowlers so no group repeats. Seven oil patterns, the fewest possible for two rounds: the short pattern of round 1 carries on into round 2. Lanes are as even as they can be inside every pattern."],
    "3w30-oil-x2": ["Round 1 is 3w30-oil unchanged, and none of its trios comes back in round 2. Lanes are even within all 6 oil patterns and exact over the season. 6 is the fewest possible with this round 1."],
    "4w24-oil-x2": ["Round 1 is 4w24-oil unchanged, and no foursome bowls together twice in either round or across them. 8 patterns over two rounds is the fewest possible."],
    "4w32": ["Since 22 Dec 2026 the same weeks as 4w32-oil: evener lanes through the season than the earlier main round, and bowlers seldom stay on a lane pair two weeks running. The oil patterns can be ignored."],
    "4w32-x2": ["The same as 4w32-oil-x2: round 1 is 4w32 (the 4w32-oil weeks), and none of its foursomes comes back in round 2."],
    "4w32-oil-x2": ["Round 1 is 4w32-oil unchanged, and none of its foursomes comes back in round 2. 8 patterns over two rounds is the fewest possible."],
    "3w36-oil-x2": ["Round 1 is 3w36-oil unchanged, and none of its trios comes back in round 2. Lanes are even within all 6 oil patterns and exact over the season."],
    "3w24-oil-x2": ["Round 1 is 3w24-oil unchanged, and none of its trios comes back in round 2. Lanes are even within all 6 oil patterns and exact over the season. 6 is the fewest possible with this round 1."],
    "3w24-x2": ["Round 1 is 3w24 unchanged. It needs 12 oil patterns over two rounds, down from 15 before the weeks were reordered on 22 December 2026."],
    "4w40": ["The first known 40-bowler schedule in fours with exact lane balance (built from the geometry PG(3,3))."],
    "3w18-oil-x2": ["Round 1 is 3w18-oil unchanged, and none of its trios comes back in round 2. Lanes are even within all 6 oil patterns and exact over the season. 5 is the fewest possible over two rounds: see 3w18-oil-x2-5pat."],
    "3w18-oil": ["Lanes are even within every oil pattern as well as over the season, and bowlers stay on the same lane pair only once all season. New design on 22 December 2026."],
    "3w24-oil": ["Lanes are even within every oil pattern as well as over the season, and bowlers stay on the same lane pair only once all season. New design on 22 December 2026; one trio bowls together twice."],
    "3w30-oil": ["Lanes are even within every oil pattern as well as over the season, and bowlers stay on the same lane pair only once all season. New design on 22 December 2026; one trio bowls together twice."],
    "3w36-oil": ["Lanes are even within every oil pattern as well as over the season, and bowlers stay on the same lane pair only once all season. New design on 22 December 2026; one trio bowls together twice."],
    "3w18-oil-x2-5pat": ["Round 1 is 3w18-oil unchanged, and none of its trios comes back in round 2. One oil pattern fewer than 3w18-oil-x2, with lanes 12 visits off even within patterns instead of 0 and more weeks on the same lane pair."],
    "3w12": ["The oil-pattern split (3, 4 and 4 weeks) is built in, and 3 patterns is the fewest possible. With exact season lanes, no schedule has lanes evener within the patterns (computer proof, 22 December 2026)."],
}
ANCHOR = {  # which METHODS.md section explains the hard part of each schedule
    "single": "2-pair-balance-constructing-the-designs",
    "even": "8-short-seasons-prefix-spread",
    "vacant": "5-vacancy-n1-files",
    "evenvacant": "5-vacancy-n1-files",
    "evenx2": "6-two-round-files",
    "evenlanes": "8-short-seasons-prefix-spread",
    "x2": "6-two-round-files",
    "moves": "18-lanes-from-week-to-week-and-within-each-pattern-13-december-2026",
    "movesx2": "18-lanes-from-week-to-week-and-within-each-pattern-13-december-2026",
    "oil": "10-oil-pattern-blocks",
    "oilx2": "10-oil-pattern-blocks",
    "oilx2five": "10-oil-pattern-blocks",
    "oilx2seven": "10-oil-pattern-blocks",
    "oilnine": "10-oil-pattern-blocks",
    "oilvacant": "10-oil-pattern-blocks",
    "oileven": "10-oil-pattern-blocks",
    "oillanes": "18-lanes-from-week-to-week-and-within-each-pattern-13-december-2026",
}


def analyse(path):
    d = json.loads(path.read_text())
    k, v, W = d["group"], d["players"], d["weeks"]
    kind = KINDS[re.match(r"v\d+(.*)", path.stem).group(1)]
    sid = f"{k}w{v}{SUFFIX[kind]}"
    vac = d.get("vacant")
    real = [p for p in range(1, v + 1) if p != vac]
    n, r = v // k, len(W)
    blocks = d.get("blocks") or d.get("oil_blocks")
    meet, lane, pos, prefix = Counter(), Counter(), Counter(), []
    couples = list(itertools.combinations(real, 2))
    week_groups = []
    for w in W:
        groups = [w[g * k:(g + 1) * k] for g in range(n)]
        week_groups.append(frozenset(frozenset(g) for g in groups))
        for g, grp in enumerate(groups):
            for q, p in enumerate(grp):
                lane[p, g] += 1
                pos[p, q] += 1
            for a, b in itertools.combinations(sorted(grp), 2):
                meet[a, b] += 1
        vals = [meet[c] for c in couples]
        prefix.append(max(vals) - min(vals))
    lam = sorted({meet[c] for c in couples})
    assert len(lam) == 1, (path, lam)
    lo, hi = r // n, -(-r // n)
    off = {p: [lane[p, g] for g in range(n)] for p in real
           if any(not lo <= lane[p, g] <= hi for g in range(n))}
    plo, phi = r // k, -(-r // k)
    assert all(plo <= pos[p, q] <= phi for p in real for q in range(k)), path

    e = {
        "id": sid, "file": f"{path.parent.name}/{path.stem}", "k": k, "slots": v,
        "bowlers": len(real), "kind": kind, "label": LABEL[kind], "weeks": W,
        "lanes": n, "lambda": lam[0], "rounds": 2 if kind in ("x2", "oilx2", "oilx2five", "oilx2seven", "movesx2", "evenx2") else 1,
        "vacant": vac, "blocks": blocks, "lane_range": [lo, hi], "lane_off": off,
        "position_range": [plo, phi], "prefix_spread": prefix,
        "worst_prefix": max(prefix[:-1]) if r > 1 else 0,
        "method": d.get("method", ""), "notes": [], "methods_anchor": ANCHOR[kind],
    }
    # -- notes worked out from the weeks ------------------------------------
    notes = e["notes"]
    if blocks:
        cuts = list(itertools.accumulate(blocks))
        rep, start = 0, 0
        for end in cuts:
            m = Counter()
            for w in W[start:end]:
                for g in range(n):
                    for c in itertools.combinations(sorted(w[g * k:(g + 1) * k]), 2):
                        m[c] += 1
            rep += sum(x - 1 for c, x in m.items() if x > 1 and vac not in c)
            start = end
        e["block_repeats"] = rep
    distinct = len(set(week_groups))
    e["distinct_weeks"] = distinct
    if distinct < r:
        dup = [i + 1 for i, g in enumerate(week_groups) if g in week_groups[:i]]
        notes.append(f"{r - distinct} week(s) repeat an earlier week's groups exactly "
                     f"(week {', '.join(map(str, dup))}). The lane pairs differ, so balance is unaffected.")
    if kind in ("x2", "oilx2", "oilx2five", "oilx2seven", "movesx2", "evenx2"):
        half = r // 2
        first = {g for wk in W[:half] for g in (frozenset(wk[i * k:(i + 1) * k]) for i in range(n))}
        again = sum(frozenset(wk[i * k:(i + 1) * k]) in first for wk in W[half:] for i in range(n))
        e["repeated_groups"] = again
        if again:
            notes.append(f"{again} group(s) from round 1 bowl together again in round 2. Every couple "
                         f"still meets exactly {lam[0]} times.")
    if vac:
        vl = {g for w in W for g in range(n) if vac in w[g * k:(g + 1) * k]}
        if len(vl) == 1:
            notes.append(f"The short group (the empty slot) is on lane pair {vl.pop() + 1} every week.")
    notes.extend(NOTES.get(sid, []))
    return e


def analyse_hybrid(path):
    """A hybrid single round (hybrid/files/*.json): groups of 2, 3 or 4, possibly
    mixed within a week; a lane entry is a group, null (empty) or {"wrapped": [g, g]}."""
    d = json.loads(path.read_text())
    v, n, raw = d["players"], d["lane_pairs"], d["weeks"]
    W = [[([] if x is None else x["wrapped"] if isinstance(x, dict) else [x]) for x in wk] for wk in raw]
    r = len(W)
    meet, lane, fmt, pos, prefix = Counter(), Counter(), Counter(), Counter(), []
    couples = list(itertools.combinations(range(1, v + 1), 2))
    for wk in W:
        for g, entry in enumerate(wk):
            for grp in entry:
                for q, p in enumerate(grp):
                    lane[p, g] += 1; fmt[p, len(grp)] += 1; pos[p, len(grp), q] += 1
                for a, b in itertools.combinations(sorted(grp), 2):
                    meet[a, b] += 1
        vals = [meet[c] for c in couples]
        prefix.append(max(vals) - min(vals))
    assert {meet[c] for c in couples} == {1}, path
    mixes = {tuple(fmt[p, s] for s in (2, 3, 4)) for p in range(1, v + 1)}
    assert len(mixes) == 1, (path, mixes)
    mix = list(mixes.pop())
    for s in (2, 3, 4):   # positions balanced within each format
        if mix[s - 2]:
            assert all(max(pos[p, s, q] for q in range(s)) - min(pos[p, s, q] for q in range(s)) <= 1
                       for p in range(1, v + 1)), (path, s)
    lo, hi = r // n, -(-r // n)
    off = {p: [lane[p, g] for g in range(n)] for p in range(1, v + 1)
           if any(not lo <= lane[p, g] <= hi for g in range(n))}
    mixed = "_mixed" in path.stem
    variant = re.search(r"_(\d+)lanes", path.stem)   # the same mix on fewer or more lane pairs
    clash = mixed and not variant and (path.parent / f"v{v}_{'-'.join(map(str, mix))}.json").exists()
    sid = f"hy{v}-" + "-".join(map(str, mix)) + (f"-{n}lanes" if variant else "-mixed" if clash else "")
    if path.stem.endswith("_mixed_even"):   # the same mix with lane visits spread more evenly
        sid += "-even"
    if path.stem.endswith("_fewoff"):   # the same mix with fewer bowlers off, each further off
        sid += "-fewoff"
    words = [f"{a} week{'s' if a > 1 else ''} {s}-way" for s, a in ((3, mix[1]), (4, mix[2]), (2, mix[0])) if a]
    wrapped = sum(len(x) == 2 and len(x[0]) == 2 for wk in W for x in wk)
    empty = sum(not x for wk in W for x in wk)
    e = {
        "id": sid, "file": f"hybrid/files/{path.stem}", "k": "h", "slots": v, "bowlers": v,
        "kind": "mixed" if mixed else "uniform",
        "label": ("Hybrid, mixed weeks" if mixed else "Hybrid, one format a week") + f", {n} lane pairs",
        "weeks": W, "lanes": n, "lambda": 1, "rounds": 1, "vacant": None, "blocks": None,
        "lane_range": [lo, hi], "lane_off": off, "position_range": None, "mix": mix,
        "mix_text": ", ".join(words), "wrapped": wrapped, "empty_lanes": empty,
        "prefix_spread": prefix, "worst_prefix": max(prefix[:-1]) if r > 1 else 0,
        "method": d.get("method", ""), "notes": [], "methods_anchor": "15-hybrid-single-rounds",
        "distinct_weeks": r,
    }
    notes = e["notes"]
    notes.append(f"Every bowler has the same season: {e['mix_text']}. Every couple meets exactly once.")
    if mixed:
        notes.append("Some weeks mix group sizes, so on those nights some bowlers play fewer opponents than others. "
                     "It evens out over the season, but a single night's points aren't directly comparable.")
    if wrapped:
        notes.append(f"{wrapped} time(s) two 2-way matches share one lane pair (shown together in one cell).")
    if empty:
        notes.append(f"Some weeks use fewer lane pairs; {empty} lane-pair slot(s) are empty over the season, spread evenly.")
    notes.extend(HYBRID_NOTES.get(sid, []))
    return e


HYBRID_NOTES = {
    "hy24-0-10-1": ["The weeks of the North City Singles 2019 schedule, with the lane pairs reassigned "
                    "(the original had 22 bowlers off on lanes)."],
    "hy12-0-4-1": ["5 weeks is the shortest possible for 12 bowlers: two 4-way weeks always repeat a couple."],
    "hy14-1-6-0": ["7 weeks is the shortest possible for 14 bowlers when everyone in a group plays everyone. "
                   "It is the 15-bowler schedule in threes with one bowler removed."],
    "hy16-3-0-4": ["3 bowlers off is the best possible for this mix with one format a week (proven). hy16-3-0-4-mixed has 2 off."],
    "hy18-1-5-2": ["8 weeks is the shortest possible for 18 bowlers when everyone in a group plays everyone."],
    "hy18-3-1-4": ["8 weeks, the shortest possible, on 5 lane pairs instead of 6."],
    "hy20-1-3-4": ["8 weeks is the shortest possible for 20 bowlers when everyone in a group plays everyone. hy20-1-3-4-7lanes shares a lane pair only once, on seven lane pairs."],
    "hy20-1-3-4-7lanes": ["The same length as hy20-1-3-4, with one shared lane pair instead of two, for one more lane pair."],
    "hy20-4-0-5": ["9 weeks is the shortest possible for 20 bowlers with one format a week. hy20-1-3-4 takes 8 by mixing group sizes."],
    "hy24-0-1-7": ["Exact lanes are impossible for this mix on 8 lane pairs: each lane pair gets 3 + 4x visits, never the 24 needed. "
                   "hy24-0-1-7-mixed is closer, on 7 lane pairs."],
    "hy24-0-1-7-mixed": ["7 is the fewest lane pairs that can hold this mix, and 6 bowlers off is the fewest possible on them. "
                         "One bowler stays on the same lane pair all eight weeks; hy24-0-1-7-mixed-even avoids that, with 8 bowlers off."],
    "hy24-0-1-7-mixed-even": ["Nobody bowls on any lane pair more than 3 times, and bowlers seldom stay on one two weeks running. "
                              "8 bowlers are off lane balance, against 6 in hy24-0-1-7-mixed, where one bowler never leaves their lane pair."],
    "hy24-2-0-7": ["This mix needs weeks that mix group sizes. With one format a week it is impossible (<a href='https://github.com/Ball-Christopher/packing24'>proven</a>)."],
    "hy24-2-0-7-6lanes": ["The same mix as hy24-2-0-7 on one lane pair fewer, with more shared lane pairs."],
    "hy27-0-1-8": ["9 weeks, the shortest possible: the 28-bowler one-meeting round with one bowler removed (Astra)."],
    "hy30-1-2-8": ["11 weeks is the shortest possible for 30 bowlers: the 32-bowler schedule with two bowlers removed (Astra)."],
    "hy34-3-0-10": ["13 weeks is the shortest possible for 34 bowlers when everyone in a group plays everyone."],
    "hy37-0-6-8": ["14 weeks is the shortest possible for 37 bowlers when everyone in a group plays everyone."],
    "hy39-0-1-12": ["13 weeks, the shortest possible: the 40-bowler one-meeting round with one bowler removed (Astra)."],
    "hy36-0-1-11": ["Exact lanes are impossible for this mix on 12 lane pairs: each lane pair gets 3 + 4x visits, never the 36 needed. "
                    "hy36-0-1-11-mixed is closer, on 10 lane pairs.",
                    "hy36-0-1-11-fewoff has 15 bowlers off instead of 18, but slightly more uneven visits in total (98 against 92)."],
    "hy36-0-1-11-fewoff": ["15 bowlers are off lane balance, against 18 in hy36-0-1-11, but those 15 are further off: 98 visits out in total against 92. "
                           "Exact lanes are impossible for this mix on 12 lane pairs."],
    "hy36-0-1-11-mixed": ["10 is the fewest lane pairs that can hold this mix.",
                          "hy36-0-1-11-mixed-fewoff has 3 bowlers off instead of 5, but those 3 are further off."],
    "hy36-0-1-11-mixed-fewoff": ["3 bowlers are off lane balance, against 5 in hy36-0-1-11-mixed, but those 3 are further off: 12 visits out in total against 7. "
                                 "One bowler stays on the same lane pair two weeks running, once.",
                                 "10 is the fewest lane pairs that can hold this mix."],
    "hy36-1-2-10-mixed": ["hy36-1-2-10-10lanes is the same mix on 10 lane pairs."],
    "hy36-1-2-10-10lanes": ["10 is the fewest lane pairs that can hold this mix."],
    "hy32-1-0-10": ["11 weeks, the shortest possible for 32 bowlers."],
}


def analyse_asym(path):
    """An asymmetric season (hybrid/asymmetric/draws/*.json): physical lane groups of 2-4,
    and in each group only the listed couples score. Every couple scores exactly once."""
    d = json.loads(path.read_text())
    v, n, raw = d["players"], d["lane_pairs"], d["weeks"]
    r = len(raw)
    W, S = [], []
    meet, lane, night, pos, prefix = Counter(), Counter(), Counter(), Counter(), []
    couples = list(itertools.combinations(range(1, v + 1), 2))
    for wk in raw:
        row, srow = [[] for _ in range(n)], [None] * n
        for x in wk:
            g, L = x["group"], x["lane"] - 1
            assert not row[L], (path, "two groups on one lane")
            row[L] = [g]
            sc = {tuple(sorted(e)) for e in x["scored"]}
            assert all(a in g and b in g for a, b in sc), path
            allpairs = set(itertools.combinations(sorted(g), 2))
            if sc != allpairs:   # store as position indices within the group
                srow[L] = sorted([g.index(a), g.index(b)] if g.index(a) < g.index(b) else [g.index(b), g.index(a)]
                                 for a, b in sc)
            deg = Counter(p for e in sc for p in e)
            for q, p in enumerate(g):
                lane[p, L] += 1; pos[p, len(g), q] += 1; night[p, deg[p]] += 1
            meet.update(sc)
        assert sorted(p for grp in row for g in grp for p in g) == list(range(1, v + 1)), path
        W.append(row); S.append(srow)
        vals = [meet[c] for c in couples]
        prefix.append(max(vals) - min(vals))
    assert {meet[c] for c in couples} == {1}, path
    mixes = {tuple(night[p, k] for k in (1, 2, 3)) for p in range(1, v + 1)}
    assert len(mixes) == 1 and all(night[p, 0] == 0 for p in range(1, v + 1)), (path, mixes)
    mix = list(mixes.pop())
    sizes = {len(g) for row in W for grp in row for g in grp}
    for k in sizes:
        assert all(max(pos[p, k, q] for q in range(k)) - min(pos[p, k, q] for q in range(k)) <= 1
                   for p in range(1, v + 1) if any(pos[p, k, q] for q in range(k))), (path, k)
    lo, hi = r // n, -(-r // n)
    off = {p: [lane[p, g] for g in range(n)] for p in range(1, v + 1)
           if any(not lo <= lane[p, g] <= hi for g in range(n))}
    variant = re.search(r"_(\d+)lanes$", path.stem)   # the same mix on fewer or more lane pairs
    sid = f"as{v}-" + "-".join(map(str, mix)) + (f"-{variant[1]}lanes" if variant else "")
    words = [f"{a} night{'s' if a > 1 else ''} scoring {k} opponent{'s' if k > 1 else ''}"
             for k, a in ((3, mix[2]), (2, mix[1]), (1, mix[0])) if a]
    allfours = sizes == {4}
    e = {
        "id": sid, "file": f"hybrid/asymmetric/draws/{path.stem}", "k": "a", "slots": v, "bowlers": v,
        "kind": "uniform" if allfours else "mixed",
        "label": "Asymmetric, all foursomes" if allfours else "Asymmetric, mixed groups",
        "weeks": W, "scored": S, "lanes": n, "lambda": 1, "rounds": 1, "vacant": None, "blocks": None,
        "lane_range": [lo, hi], "lane_off": off, "position_range": None, "mix": mix,
        "mix_text": ", ".join(words), "empty_lanes": sum(not x for row in W for x in row),
        "prefix_spread": prefix, "worst_prefix": max(prefix[:-1]) if r > 1 else 0,
        "method": d.get("method", ""), "notes": [], "methods_anchor": "16-asymmetric-seasons",
        "distinct_weeks": r,
    }
    notes = e["notes"]
    notes.append(f"Every bowler has the same season: {e['mix_text']}. Every couple is scored exactly once.")
    notes.append("Bowlers share a lane pair as usual. Where a cell has a note, it says which head-to-heads count that night "
                 "(by position); otherwise every comparison in the group counts.")
    if e["empty_lanes"]:
        notes.append(f"Some weeks use fewer lane pairs; {e['empty_lanes']} lane-pair slot(s) are empty over the season.")
    notes.extend(ASYM_NOTES.get(sid, []))
    return e


ASYM_NOTES = {
    "as11-0-5-0": ["5 weeks, the shortest possible for 11 bowlers."],
    "as11-1-3-1": ["5 weeks, the shortest possible for 11 bowlers."],
    "as12-0-4-1": ["5 weeks, the shortest possible for 12 bowlers."],
    "as13-0-6-0": ["6 weeks, the shortest possible for 13 bowlers."],
    "as13-1-4-1": ["6 weeks, the shortest possible for 13 bowlers."],
    "as14-0-5-1": ["6 weeks, the shortest possible for 14 bowlers."],
    "as14-1-3-2": ["6 weeks, the shortest possible for 14 bowlers."],
    "as17-0-5-2": ["7 weeks, the shortest possible for 17 bowlers."],
    "as17-1-3-3": ["7 weeks, the shortest possible for 17 bowlers."],
    "as18-0-4-3": ["7 weeks, the shortest possible for 18 bowlers."],
    "as18-1-2-4": ["7 weeks, the shortest possible for 18 bowlers."],
    "as19-0-3-4": ["7 weeks, the shortest possible for 19 bowlers."],
    "as19-1-1-5": ["7 weeks, the shortest possible for 19 bowlers."],
    "as20-1-0-6": ["7 weeks, the shortest possible for 20 bowlers (8 for a hybrid)."],
    "as20-0-2-5": ["7 weeks, the shortest possible for 20 bowlers, with no one-opponent nights."],
    "as22-0-3-5": ["8 weeks, the shortest possible for 22 bowlers."],
    "as24-0-1-7": ["8 weeks on 6 lane pairs, every night in foursomes. 3 bowlers off is the best possible for these foursomes, however they are arranged into weeks (proven)."],
    "as25-1-4-5": ["10 weeks; 9 would need the 1/1/7 mix and remains open."],
    "as26-1-3-6": ["10 weeks; 9 would need the 1/0/8 mix and remains open."],
    "as33-0-4-8": ["12 weeks on 9 lane pairs: both are the fewest possible for 33 bowlers."],
    "as34-0-3-9": ["12 weeks, the shortest possible for 34 bowlers. as34-0-3-9-9lanes needs one lane pair fewer and has exact season lanes, but bowlers stay on the same lane pair twice instead of once."],
    "as34-0-3-9-9lanes": ["12 weeks on 9 lane pairs: both are the fewest possible for 34 bowlers. Season lanes are exact (6 bowlers off in as34-0-3-9), but bowlers stay on the same lane pair twice instead of once, and 15 couples share a lane pair on a night when they don't score against each other (3)."],
    "as37-1-4-9": ["14 weeks, the same as the shortest hybrid. 13 weeks remains open."],
    "as23-0-2-6": ["8 weeks, the shortest possible for 23 bowlers."],
    "as15-0-4-2": ["One week longer than the shortest (4w16-vacant), in exchange for exact lanes."],
    "as31-0-3-8": ["11 weeks, the shortest possible for 31 bowlers."],
    "as32-0-2-9": ["The same length as the hybrid hy32-1-0-10, with no one-opponent nights."],
}


def analyse_season(path):
    """Two or three one-meeting rounds played in a row (hybrid/seasons/*.json). Each round is an
    oil-pattern block: no couple is scored twice in it, and every couple is scored `lambda` times in all.
    A lane entry is null, a group, {"wrapped": [g, g]} or {"group": g, "scored": [couples]}."""
    d = json.loads(path.read_text())
    v, n, lam, blocks, raw = d["players"], d["lane_pairs"], d["lambda"], d["blocks"], d["weeks"]
    asym = path.stem.endswith("_asym")
    r = len(raw)
    assert sum(blocks) == r and len(blocks) == lam, path
    couples = list(itertools.combinations(range(1, v + 1), 2))
    meet, lane, night, pos, prefix = Counter(), Counter(), Counter(), Counter(), []
    W, S, inblock, ends = [], [], Counter(), set(itertools.accumulate(blocks))
    uniform = True
    for i, wk in enumerate(raw):
        row, srow = [], []
        assert len(wk) == n, path
        for L, x in enumerate(wk):
            gs = [] if x is None else x["wrapped"] if isinstance(x, dict) and "wrapped" in x else [x["group"]] if isinstance(x, dict) else [x]
            row.append(gs)
            sub = None
            for g in gs:
                allpairs = {tuple(sorted(c)) for c in itertools.combinations(g, 2)}
                sc = {tuple(sorted(c)) for c in x["scored"]} if isinstance(x, dict) and "scored" in x else allpairs
                assert sc <= allpairs, path
                if sc != allpairs:
                    sub = sorted(sorted((g.index(a), g.index(b))) for a, b in sc)
                deg = Counter(p for c in sc for p in c)
                for q, p in enumerate(g):
                    lane[p, L] += 1; pos[p, len(g), q] += 1; night[p, deg[p]] += 1
                meet.update(sc); inblock.update(sc)
            srow.append(sub)
        assert sorted(p for gs in row for g in gs for p in g) == list(range(1, v + 1)), path
        uniform &= len({len(g) for gs in row for g in gs}) == 1
        W.append(row); S.append(srow)
        vals = [meet[c] for c in couples]
        prefix.append(max(vals) - min(vals))
        if i + 1 in ends:
            assert max(inblock.values()) == 1, (path, "couple meets twice on one pattern")
            inblock.clear()
    assert {meet[c] for c in couples} == {lam}, path
    assert asym or not any(s for row in S for s in row), path
    mixes = {tuple(night[p, k] for k in (1, 2, 3)) for p in range(1, v + 1)}
    assert len(mixes) == 1 and not any(night[p, 0] for p in range(1, v + 1)), (path, mixes)
    mix = list(mixes.pop())
    for k in (2, 3, 4):
        assert all(max(pos[p, k, q] for q in range(k)) - min(pos[p, k, q] for q in range(k)) <= 1
                   for p in range(1, v + 1)), (path, k)
    lo, hi = r // n, -(-r // n)
    off = {p: [lane[p, g] for g in range(n)] for p in range(1, v + 1)
           if any(not lo <= lane[p, g] <= hi for g in range(n))}
    if asym:
        words = [f"{a} night{'s' if a > 1 else ''} scoring {k} opponent{'s' if k > 1 else ''}"
                 for k, a in ((3, mix[2]), (2, mix[1]), (1, mix[0])) if a]
    else:
        words = [f"{a} week{'s' if a > 1 else ''} {s}-way" for s, a in ((3, mix[1]), (4, mix[2]), (2, mix[0])) if a]
    many = {2: "Two", 3: "Three"}[lam]
    wrapped, empty = sum(len(x) == 2 for wk in W for x in wk), sum(not x for wk in W for x in wk)
    e = {
        "id": f"{'as' if asym else 'hy'}{v}-" + "-".join(map(str, mix)) + f"-x{lam}" + (f"-{n}lanes" if re.search(r"_\d+lanes$", path.stem) else ""),
        "file": f"hybrid/seasons/{path.stem}", "k": "a" if asym else "h", "slots": v, "bowlers": v,
        "kind": f"season{lam}", "label": f"{many} meetings, {n} lane pairs", "weeks": W, "lanes": n,
        "lambda": lam, "rounds": lam, "vacant": None, "blocks": blocks, "block_repeats": 0,
        "lane_range": [lo, hi], "lane_off": off, "position_range": None, "mix": mix,
        "mix_text": ", ".join(words), "wrapped": wrapped, "empty_lanes": empty,
        "prefix_spread": prefix, "worst_prefix": max(prefix[:-1]),
        "method": d.get("method", ""), "notes": [], "methods_anchor": "17-two--and-three-meeting-seasons",
        "distinct_weeks": r,
    }
    if asym:
        e["scored"] = S
    notes = e["notes"]
    notes.append(f"Every couple {'is scored' if asym else 'meets'} exactly {'twice' if lam == 2 else 'three times'}, once on each oil pattern. "
                 f"Over the season every bowler has {e['mix_text']}.")
    if e["id"] == "hy24-0-3-21-x3":
        notes.append("Exact lanes are impossible for this mix on 8 lane pairs. hy24-0-3-21-x3-7lanes is exact on 7.")
    if e["id"] in ("hy24-0-2-14-x2", "hy36-0-2-22-x2"):
        notes.append(f"Exact lanes are impossible for this mix on {n} lane pairs with every week in one format. {e['id']}-{ {24: 7, 36: 10}[v] }lanes, "
                     f"with mixed weeks, is exact on {({24: 7, 36: 10})[v]}.")
    if e["id"] in ("hy24-0-2-14-x2-7lanes", "hy36-0-2-22-x2-10lanes"):
        notes.append(f"The same season mix as {e['id'].rsplit('-', 1)[0]} on fewer lane pairs, with exact lanes, but some weeks mix trios and foursomes.")
    if e["id"].startswith("hy13-6-9-4-x3"):
        notes.append("19 weeks is the shortest possible for 13 bowlers with three meetings when everyone in a group scores.")
    if e["id"] == "hy24-0-3-21-x3-7lanes":
        notes.append("Exact over the season, where hy24-0-3-21-x3 on 8 lane pairs has 6 bowlers off.")
    starts = list(itertools.accumulate([0] + blocks))
    even = all(len({tuple(sum(1 for i in range(a, b) for gs, ss in zip(W[i], S[i]) for g in gs if p in g
                              and (sum(g.index(p) in c for c in ss) if ss else len(g) - 1) == k) for k in (1, 2, 3))
                    for p in range(1, v + 1)}) == 1 for a, b in zip(starts, starts[1:]))
    if not even:
        notes.append("Bowlers have different numbers of big and small groups within one oil pattern. It evens out only at the end of the season.")
    if asym:
        notes.append("Bowlers share a lane pair as usual. Where a cell has a note, it says which head-to-heads count that night "
                     "(by position); otherwise every comparison in the group counts.")
    elif not uniform:
        notes.append("Some weeks mix group sizes, so on those nights some bowlers play fewer opponents than others.")
    if wrapped:
        notes.append(f"{wrapped} time(s) two 2-way matches share one lane pair (shown together in one cell).")
    if empty:
        notes.append(f"Some weeks use fewer lane pairs; {empty} lane-pair slot(s) are empty over the season.")
    return e


def catalogue(entries):
    rows = ["| ID | Bowlers | Weeks | Couples meet | Lane pairs | Oil patterns / hybrid formats | File |",
            "|---|---|---|---|---|---|---|"]
    for e in entries:
        lanes = "exact" if not e["lane_off"] else f"{len(e['lane_off'])} bowler(s) off"
        oil = "+".join(map(str, e["blocks"])) if e["blocks"] else ""
        if e["blocks"] and e.get("block_repeats"):
            oil += f" ({e['block_repeats']} repeats)"
        bowl = f"{e['bowlers']}" + (f" (slot {e['vacant']} empty)" if e["vacant"] else "")
        ext = "json" if e["k"] == "h" else "toml"
        if e["k"] == "h":
            oil = e["mix_text"]
        if e["k"] == "a":
            ext, oil = "json", "asymmetric: " + e["mix_text"]
        if e["kind"].startswith("season"):
            oil += "; patterns " + "+".join(map(str, e["blocks"]))
        rows.append(f"| `{e['id']}` | {bowl} | {len(e['weeks'])} | {e['lambda']}× | {lanes} | {oil} "
                    f"| [{e['file']}.{ext}]({e['file']}.{ext}) |")
    return "\n".join(rows)


def methods_html():
    body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html", str(ROOT / "METHODS.md")],
                          check=True, capture_output=True, text=True).stdout
    tpl = (ROOT / "site" / "methods.html.in").read_text()
    # METHODS.md links to files in this repository; on the website they are only on GitHub
    body = re.sub(r'(href=\s*")(?!https?:|#|mailto:)([^"]+")',
                  r"\1https://github.com/Ball-Christopher/matchplay-schedules/blob/main/\2", body)
    return tpl.replace("<!--BODY-->", body)



def qualifying_entries():
    """The recommended qualifying draws, trimmed to what the picker shows."""
    src = json.loads((ROOT / "qualifying" / "schemes.json").read_text())
    options = json.loads((ROOT / "qualifying" / "options.json").read_text())["schemes"]
    names = {q["option_of"]: q["main_name"] for q in options} | {q["id"]: q["option_name"] for q in options}
    fields, out = src["score_fields"], []
    for q in src["schemes"] + options:
        e = {"id": q["id"], "M": q["M"], "K": q["K"], "B": q["B"], "type": q["type"],
             "score": [q["score"][f] for f in fields], "lb": q["lower_bound"],
             "proven": q["proven_fields"], "optimal": q["optimal"],
             "walk": [q["walk"][f] for f in ("worst_walk", "longest_move", "total_walk")],
             "walk_lb": [q["walk_lower_bound"][f] for f in ("worst_walk", "longest_move", "total_walk")],
             "walk_optimal": q.get("walk_optimal", False), "draw": q["draw"],
             "succ": [q["succession"][f] for f in ("succ_max", "succ_sum", "succ_odd")],
             "share": [q["sharing"][f] for f in ("share_max", "share_over", "share_target")],
             "links": [q["links"][f] for f in ("groups", "unlinked", "min_link", "max_link")]}
        if q["type"] == "rule":
            e["rule"] = q["rule"]["words"]
        if q["id"] in names:      # two versions of this draw (qualifying/build_options.py), recommended one first
            e["version"] = names[q["id"]]
        out.append(e)
    return sorted(out, key=lambda e: (e["M"], e["K"], e["B"]))


def lane_quality(e):
    """Same lane pair in consecutive weeks (summed over bowlers), and lane excess within oil patterns:
    visits above ceil(b/n) or below floor(b/n) for each bowler, lane pair and pattern of b weeks."""
    W = []
    for w in e["weeks"]:
        if isinstance(w[0], int):
            k = e["k"]; W.append([[w[i:i + k]] for i in range(0, len(w), k)])
        else:
            W.append(w)
    vac = e.get("vacant")
    at = [{x: l for l, c in enumerate(w) for g in c for x in (g["group"] if isinstance(g, dict) else g) if x != vac} for w in W]
    e["same_lane"] = sum(at[t].get(x) == at[t - 1].get(x) and x in at[t] for t in range(1, len(W)) for x in at[t - 1])
    e["moves"] = sum(x in at[t] for t in range(1, len(W)) for x in at[t - 1])
    if e.get("blocks") and len(e["blocks"]) > 1:
        n, a, exc = e["lanes"], 0, 0
        for b in e["blocks"]:
            lo, hi = b // n, -(-b // n)
            for x in set().union(*at[a:a + b]):
                c = Counter(q[x] for q in at[a:a + b] if x in q)
                exc += sum(max(0, c[l] - hi) + max(0, lo - c[l]) for l in range(n))
            a += b
        e["pattern_lane_excess"] = exc
    return e


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", type=Path)
    a = ap.parse_args()
    order = {"single": 0, "even": 1, "evenlanes": 1.2, "moves": 1.5, "vacant": 2, "evenvacant": 2.5, "x2": 3, "evenx2": 3.3, "movesx2": 3.5, "oil": 4, "oillanes": 4.5, "oileven": 4.6, "oilnine": 4.7, "oilvacant": 4.8, "oilx2": 5, "oilx2five": 5.5, "oilx2seven": 5.5}
    entries = sorted((analyse(p) for f in ("3way", "4way") for p in (ROOT / f).glob("v*.json")),
                     key=lambda e: (e["k"], e["slots"], order[e["kind"]]))
    seasons = [analyse_season(p) for p in (ROOT / "hybrid" / "seasons").glob("v*.json")]
    hyb = [analyse_hybrid(p) for p in (ROOT / "hybrid" / "files").glob("v*.json") if "archive" not in p.stem]
    asym = [analyse_asym(p) for p in (ROOT / "hybrid" / "asymmetric" / "draws").glob("v*.json")]
    for k, single in (("h", hyb), ("a", asym)):
        entries += sorted(single + [e for e in seasons if e["k"] == k],
                          key=lambda e: (e["slots"], e["lambda"], len(e["weeks"]), e["kind"] != "uniform", e["id"]))
    entries = [lane_quality(e) for e in entries]
    byid = {e["id"]: e for e in entries}
    for e in entries:   # the two lane trade-offs, side by side
        if e["kind"] != "oillanes":
            continue
        x = byid["4w36-oil-9wk"] if e["id"] == "4w36-oil-lanes" else byid[e["id"].replace("-lanes", "")] if e["id"].replace("-lanes", "") in byid else byid[e["id"].replace("-oil-lanes", "")]
        off = len(e["lane_off"])
        groups = lambda s: sorted(tuple(sorted(w[i:i + s["k"]])) for w in s["weeks"] for i in range(0, len(w), s["k"])) if isinstance(s["weeks"][0][0], int) \
            else sorted(tuple(sorted(g)) for w in s["weeks"] for g in w)
        if groups(e) != groups(x):      # a different design (22 December 2026)
            season = "exact over the season" if not off else f"one visit off even on some lane pair for {off} of {e['bowlers']} bowlers"
            e["notes"].append(f"A different design from {x['id']}: lanes within each oil pattern are {e['pattern_lane_excess']} visits off even "
                              f"(against {x['pattern_lane_excess']}), and {season}. Same lane pair next week: {e['same_lane']} (against {x['same_lane']}).")
            x["notes"].append(f"{e['id']} is a different design with lanes evener within each oil pattern ({e['pattern_lane_excess']} visits off even "
                              f"against {x['pattern_lane_excess']}), and {season}.")
            continue
        e["notes"].append(f"Trade-off against {x['id']}: lanes within each oil pattern are {e['pattern_lane_excess']} visits off even "
                          f"(against {x['pattern_lane_excess']}), but over the season {off} of {e['bowlers']} bowlers are one visit "
                          f"off even on some lane pair ({x['id']} is exact). Same lane pair next week: {e['same_lane']} (against {x['same_lane']}). "
                          "Everything else is the same: groups, weeks, patterns, positions and spread.")
        x["notes"].append(f"{e['id']} has the same groups and weeks with lanes evener within each oil pattern "
                          f"({e['pattern_lane_excess']} visits off even against {x['pattern_lane_excess']}), at the cost of "
                          f"{off} bowlers ending the season one visit off even on a lane pair.")
    ids = Counter(e["id"] for e in entries)
    assert max(ids.values()) == 1, [i for i, c in ids.items() if c > 1]
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    data = json.dumps(entries, separators=(",", ":"))
    (docs / "schedules.json").write_text(data)
    page = (ROOT / "site" / "index.html.in").read_text()
    page = page.replace("/*DATA*/null", data.replace("</", "<\\/"))
    (docs / "index.html").write_text(page)
    (docs / "methods.html").write_text(methods_html())
    qual = json.dumps(qualifying_entries(), separators=(",", ":"))
    (docs / "qualifying.json").write_text(qual)
    page = (ROOT / "site" / "qualifying.html.in").read_text()
    (docs / "qualifying.html").write_text(page.replace("/*DATA*/null", qual.replace("</", "<\\/")))
    readme = (ROOT / "README.md").read_text()
    readme = re.sub(r"(<!-- catalogue:start -->).*?(<!-- catalogue:end -->)",
                    lambda m: m.group(1) + "\n" + catalogue(entries) + "\n" + m.group(2), readme, flags=re.S)
    (ROOT / "README.md").write_text(readme)
    if a.site:
        a.site.mkdir(parents=True, exist_ok=True)
        for f in ("index.html", "methods.html", "schedules.json", "qualifying.html", "qualifying.json"):
            shutil.copy2(docs / f, a.site / f)
    print(f"{len(entries)} schedules -> docs/" + (f" and {a.site}" if a.site else ""))


if __name__ == "__main__":
    main()

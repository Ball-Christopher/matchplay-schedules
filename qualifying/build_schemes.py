"""Combine rule search, annealed designs and baselines into schemes.json.

    python3 build_schemes.py      -> schemes.json, results/summary.json

For each (M, K, B) the recommended scheme is the best (lexicographically,
model.SCORE_FIELDS, then model.walk_key) of the best movement rule, the best
unrestricted draws, and the low-walking draws in results/walk/; a rule wins
exact ties (simplicity). A rule that equals the recommended draw on all ten
score fields but walks further is kept in the scheme's "rule" entry, with its
own explicit draw.
"""
from __future__ import annotations

import json
import os

from model import (MIXING_FIELDS, SCORE_FIELDS, SHARE_FIELDS, SUCC_FIELDS, WALK_FIELDS, describe_rule, evaluate,
                   rule_draw, rule_exclusion, walk_key, turn_key, links, full_key, overlap_repeats)
from optimum import SGP, bounds, rule_best
from baselines import schemes as baseline_rules

HERE = os.path.dirname(os.path.abspath(__file__))
NMIX = 1 + len(MIXING_FIELDS)  # pair balance + mixing fields (pairings, following, min meet)


def relabel(draw):
    """Renumber bowlers 1..MK by their block-1 seat (pair, position)."""
    first = [x for pr in draw[0] for x in pr]
    rel = {a: i + 1 for i, a in enumerate(first)}
    return [[[rel[x] for x in pr] for pr in blk] for blk in draw]


def universal(M, K):
    for line in open(os.path.join(HERE, "results", "rules", f"M{M}_K{K}.jsonl")):
        r = json.loads(line)
        if r["kind"] == "universal":
            return r


EXACT = {}
for _f in ("exact_first.json", "exact.json", "exact_b7.json"):
    _ep = os.path.join(HERE, "results", _f)
    if os.path.exists(_ep):
        EXACT.update(json.load(open(_ep)))


WALK_LB_FILE = os.path.join(HERE, "results", "walk_bounds.json")
WALK_LB = json.load(open(WALK_LB_FILE)) if os.path.exists(WALK_LB_FILE) else {}


def walk_lb(M, K, B, repeats, stays):
    """Walking bounds (walk_bounds.py, cached in results/walk_bounds.json; computing new ones needs OR-Tools)."""
    k = f"M{M}_K{K}_B{B}_r{repeats}_s{stays}"
    if k not in WALK_LB:
        from walk_bounds import walk_bounds
        WALK_LB[k] = walk_bounds(M, K, B, repeats, stays)
    return WALK_LB[k]


ASTRA_LB = {k: v for k, v in json.load(open(os.path.join(HERE, "results", "astra_bounds.json"))).items()
            if not k.startswith("_")}


# Draws whose README text states nesting properties (two five-block sessions,
# extensions that keep the shorter draw): they keep the 13 Dec order of
# preference, walking straight after the ten fields, so they are not replaced.
NESTED = {"M8_K4_B10", "M8_K4_B11", "M8_K4_B12", "M10_K4_B10", "M10_K4_B11", "M10_K5_B7", "M10_K5_B8"}


def main():
    out, summary = [], []
    for K in (2, 3, 4, 5):
        for M in range(3, 11):
            uni = universal(M, K)
            for B in range(1, 13):
                lb, known = bounds(M, K, B)
                # exact (z3) bound on max_meet under lane-pair balance, if run
                ex_log = EXACT.get(f"M{M}_K{K}_B{B}")
                if ex_log:
                    lead = 0
                    for cap, st in ex_log:
                        if st != "unsat":
                            break
                        lead += 1
                    lb["max_meet"] = max(lb["max_meet"], lead + 1)
                for f, (val, _why) in ASTRA_LB.get(f"M{M}_K{K}_B{B}", {}).items():
                    lb[f] = max(lb[f], val)
                lbl = [lb[f] for f in SCORE_FIELDS]
                rb = rule_best(M, K, B)
                rdraw = rule_draw(M, K, B, rb["d"], rb["pi"])
                rs = evaluate(rdraw)
                rex = rule_exclusion(M, K, rb["d"], rb["pi"])
                cand = [("rule", tuple(rs["score"]), rdraw, rs)]
                p = os.path.join(HERE, "results", "opt", f"M{M}_K{K}_B{B}.json")
                if os.path.exists(p):
                    o = json.load(open(p))
                    od = relabel(o["draw"])
                    od0 = [[[x - 1 for x in pr] for pr in blk] for blk in od]
                    os_ = evaluate(od0)
                    cand.append(("draw", tuple(os_["score"]), od0, os_))
                # draws from Astra's second batch (contrib/astra-2026-11-24b), 1-based
                pa = os.path.join(HERE, "results", "astra", f"M{M}_K{K}_B{B}.json")
                if os.path.exists(pa):
                    ad0 = [[[x - 1 for x in pr] for pr in blk] for blk in relabel(json.load(open(pa))["draw"])]
                    as_ = evaluate(ad0)
                    cand.append(("draw", tuple(as_["score"]), ad0, as_))
                # low-walking draws (13 Dec 2026, contrib/qualifying-walk-2026-12-13), 1-based
                pw = os.path.join(HERE, "results", "walk", f"M{M}_K{K}_B{B}.json")
                if os.path.exists(pw):
                    wd0 = [[[x - 1 for x in pr] for pr in blk] for blk in relabel(json.load(open(pw))["draw"])]
                    ws = evaluate(wd0)
                    cand.append(("draw", tuple(ws["score"]), wd0, ws))
                # draws re-laid for takeover balance (14 Dec 2026, contrib/succession-2026-12-14), 1-based
                ps = os.path.join(HERE, "results", "succession", f"M{M}_K{K}_B{B}.json")
                if os.path.exists(ps):
                    sd0 = [[[x - 1 for x in pr] for pr in blk] for blk in relabel(json.load(open(ps))["draw"])]
                    ss_ = evaluate(sd0)
                    cand.append(("draw", tuple(ss_["score"]), sd0, ss_))
                # draws re-laid for sharing a pair (15 Dec 2026, contrib/sharing-2026-12-15), 1-based
                ph = os.path.join(HERE, "results", "sharing", f"M{M}_K{K}_B{B}.json")
                if os.path.exists(ph):
                    hd0 = [[[x - 1 for x in pr] for pr in blk] for blk in relabel(json.load(open(ph))["draw"])]
                    hs_ = evaluate(hd0)
                    cand.append(("draw", tuple(hs_["score"]), hd0, hs_))
                # draws re-laid for links, no separate subgroups (20 Dec 2026,
                # contrib/qualifying-subgroups-2026-12-20), 1-based
                pl = os.path.join(HERE, "results", "links", f"M{M}_K{K}_B{B}.json")
                if os.path.exists(pl):
                    ld0 = [[[x - 1 for x in pr] for pr in blk] for blk in relabel(json.load(open(pl))["draw"])]
                    ls_ = evaluate(ld0)
                    cand.append(("draw", tuple(ls_["score"]), ld0, ls_))
                for c in cand:
                    c[3]["links"] = links(c[2])
                sid = f"M{M}_K{K}_B{B}"
                if sid in NESTED:
                    cand.sort(key=lambda c: (c[1], walk_key(c[3]["walk"])))   # stable: rule first on ties
                else:
                    # takeovers and sharing rank above walking (worst couple on each, then
                    # the totals: model.turn_key), but no draw may stay on a pair or come
                    # straight back more often than the draw walking alone would pick
                    ref = min(cand, key=lambda c: (c[1], walk_key(c[3]["walk"])))[3]["walk"]
                    cand = [c for c in cand if c[3]["walk"]["stays"] <= ref["stays"]
                            and c[3]["walk"]["quick_returns"] <= ref["quick_returns"]]
                    # links (no separate subgroups) rank above takeovers and sharing
                    cand.sort(key=lambda c: (c[1], full_key(c[3])))
                kind, score, draw, r = cand[0]
                # repeats forced by how blocks overlap, for draws with no couple
                # meeting more often than in this one (contrib/open-issues-findings-2026-12-21)
                ov = overlap_repeats(M, K, B, r["max_meet"])
                i = SCORE_FIELDS.index("repeats")
                lbl[i] = max(lbl[i], ov)
                proven = 0
                for v, l in zip(score, lbl):
                    if v != l:
                        break
                    proven += 1
                # unconstrained comparison: best mixing found without the
                # lane-pair balance constraint (results/opt_free)
                free_mix = tuple(score[1:NMIX])
                pf_ = os.path.join(HERE, "results", "opt_free", f"M{M}_K{K}_B{B}.json")
                if os.path.exists(pf_):
                    fo = json.load(open(pf_))
                    fs = evaluate(fo["draw"])["score"]
                    free_mix = min(free_mix, tuple(fs[1:NMIX]))
                nzd, nzpi = baseline_rules(M, K)["nz"]
                nz = evaluate(rule_draw(M, K, B, nzd, nzpi))
                s = dict(id=f"M{M}_K{K}_B{B}", M=M, K=K, B=B,
                         games_g1=B, games_g2=[2 * B - 1, 2 * B],
                         type=kind,
                         score={f: (-r["min_meet"] if f == "neg_min_meet" else r[f]) for f in SCORE_FIELDS},
                         extra=dict(min_meet=r["min_meet"], never_met=r["never_met"],
                                    min_distinct_followed=r["min_distinct_followed"],
                                    min_distinct_followers=r["min_distinct_followers"]),
                         lower_bound=lbl, proven_fields=proven,
                         optimal=proven == len(SCORE_FIELDS),
                         mixing_optimal=proven >= NMIX,
                         sgp_rounds_known=known, sgp_rounds_max=SGP[(M, K)][1],
                         rule=None,
                         best_rule=dict(d=[x % M for x in rb["d"]], pi=rb["pi"],
                                        words=describe_rule(M, K, rb["d"], rb["pi"]),
                                        score=list(rs["score"]),
                                        never_meet_ever=rex["never_meet"],
                                        ties_best=tuple(rs["score"]) == score,
                                        ties_best_mixing=tuple(rs["score"])[:NMIX] == score[:NMIX]),
                         nz_score=list(nz["score"]),
                         unconstrained_mixing=list(free_mix),
                         balance_costs_mixing=free_mix < tuple(score[1:NMIX]),
                         walk={f: r["walk"][f] for f in (*WALK_FIELDS, "stays", "quick_returns")},
                         succession=r["succession"],
                         sharing=r["sharing"],
                         links=r["links"],
                         draw=[[[x + 1 for x in pr] for pr in blk] for blk in draw])
                wlb = walk_lb(M, K, B, r["repeats"], r["walk"]["stays"])
                s["walk_lower_bound"] = {f: wlb[f] for f in WALK_FIELDS}
                s["walk_optimal"] = list(walk_key(r["walk"])) == wlb["key"]
                if tuple(rs["score"]) == score:
                    # the rule is as good on all ten fields; if it is not the recommended
                    # draw (it walks further), keep its own draw so it can still be used
                    s["rule"] = dict(d=[x % M for x in rb["d"]], pi=rb["pi"],
                                     words=describe_rule(M, K, rb["d"], rb["pi"]),
                                     never_meet_ever=rex["never_meet"])
                    if kind != "rule":
                        s["rule"]["draw"] = [[[x + 1 for x in pr] for pr in blk] for blk in rdraw]
                        s["rule"]["walk"] = {f: rs["walk"][f] for f in (*WALK_FIELDS, "stays", "quick_returns")}
                out.append(s)
                summary.append({k: v for k, v in s.items() if k != "draw"})
            summary.append(dict(id=f"M{M}_K{K}_universal", M=M, K=K, universal_rule=dict(
                d=uni["d"], pi=uni["pi"], optimal_for_B_up_to=uni["prefix"],
                words=describe_rule(M, K, uni["d"], uni["pi"]))))
    doc = dict(
        description="Recommended qualifying lane movements. M pairs, K bowlers per pair, "
                    "B blocks (bowlers move between blocks). draw[block][pair] lists bowler "
                    "numbers in bowling order (1st = left lane start, 2nd = right, ...). "
                    "Bowlers are numbered by their block-1 seat: (pair-1)*K + position.",
        score_fields=list(SCORE_FIELDS),
        walk_fields=list(WALK_FIELDS),
        succession_fields=list(SUCC_FIELDS),
        sharing_fields=list(SHARE_FIELDS),
        links_fields=["groups", "unlinked", "min_link", "link_spread", "lambda2"],
        links_convention="after the ten fields and before takeovers and sharing: fewest "
                         "separate groups of bowlers who never meet, then fewest couples of pairs no "
                         "bowler bowls on both, then the most bowlers linking the worst-linked two pairs, "
                         "then the most even links (model.links_key). The algebraic connectivity of the "
                         "meeting graph (lambda2, higher is better) comes after takeovers and sharing "
                         "and before walking (model.full_key)",
        sharing_convention="a couple share a pair once for every earlier block in which one "
                           "bowled on a pair the other bowls on later: a over b plus b over a. "
                           "share_target is the even spread, ceil(total / couples), and no draw "
                           "can have share_max below it; share_over adds max(0, count - "
                           "share_target) over couples. Draws with equal scores compare on "
                           "(succ_max, share_max, succ_sum, share_over) before walking, except "
                           "the nested draws.",
        succession_convention="a takes over from b once for every earlier block in which b "
                              "bowled on a pair that a bowls on later (any number of blocks "
                              "earlier). succ_max is the largest |a over b - b over a| over "
                              "couples and succ_sum their total; succ_odd couples have an odd "
                              "total and cannot split evenly in this layout. Since 15 Dec 2026 "
                              "draws with equal scores compare on takeovers and sharing "
                              "together (see sharing_convention) before walking, except "
                              "the nested draws listed in build_schemes.NESTED.",
        walk_convention="lane pairs stand in a line: a move from pair p to pair q walks |p - q| "
                        "pairs, never wrapping round. Draws with equal scores compare on "
                        "worst_walk + longest_move, then worst_walk, then total_walk "
                        "(model.walk_key). walk_lower_bound holds for draws with no more "
                        "repeated meetings and no more stays (same pair two blocks running).",
        follow_convention="lane cycle 1,3,5,..,2,4,..: each bowler bowls straight after "
                          "the previous bowler in this cycle, on both lanes",
        rule_convention="after each block the bowler in (pair p, position t) moves to "
                        "(pair p + d[t] mod M, position pi[t]+1); t, pi 0-based. 'rule' is "
                        "set when a rule scores the same as the draw on all ten fields; if "
                        "type is 'draw' the rule walks further, and rule.draw is the rule's "
                        "own draw (moves wrap round from pair M to pair 1).",
        schemes=out)
    json.dump(doc, open(os.path.join(HERE, "schemes.json"), "w"), separators=(",", ":"))
    json.dump(summary, open(os.path.join(HERE, "results", "summary.json"), "w"), indent=0)
    json.dump(WALK_LB, open(WALK_LB_FILE, "w"), indent=0, sort_keys=True)
    print(len(out), "schemes")


if __name__ == "__main__":
    main()

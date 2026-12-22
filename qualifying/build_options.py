"""Second versions of draws where the choice is a real trade-off -> options.json

    uv run -q --with numpy --with ortools python build_options.py && python3 verify.py options.json

schemes.json holds one recommended draw for each size. An option gives up something
higher in the order for something lower, or the other way round, so both are offered
on the page. Most options have the same ten scores; LOWER_SCORE lists the exceptions.
Run after build_schemes.py: the bounds on the ten scores are copied from the
recommended draw. Draws are in results/options/.
"""
import json
import pathlib

from build_schemes import NMIX, walk_lb
from model import SCORE_FIELDS, WALK_FIELDS, evaluate, links, walk_key

HERE = pathlib.Path(__file__).resolve().parent
# id of the option: (recommended draw, name of the recommended draw, name of the option)
OPTIONS = {"M8_K4_B6_links": ("M8_K4_B6", "Evener takeovers", "Evener links"),
           "M10_K5_B9_takeovers": ("M10_K5_B9", "No repeat meetings", "Evener takeovers")}
LOWER_SCORE = {"M10_K5_B9_takeovers"}       # gives up some of the ten scores as well

doc = json.loads((HERE / "schemes.json").read_text())
main = {s["id"]: s for s in doc["schemes"]}
out = []
for oid, (mid, mname, oname) in OPTIONS.items():
    s = json.loads(json.dumps(main[mid]))
    draw = json.loads((HERE / "results" / "options" / f"{oid}.json").read_text())["draw"]
    r = evaluate([[[x - 1 for x in pr] for pr in blk] for blk in draw])
    score = {f: (-r["min_meet"] if f == "neg_min_meet" else r[f]) for f in SCORE_FIELDS}
    assert (score == s["score"]) != (oid in LOWER_SCORE), (oid, "the ten scores differ from the recommended draw's")
    proven = next((i for i, f in enumerate(SCORE_FIELDS) if score[f] != s["lower_bound"][i]), len(SCORE_FIELDS))
    s.update(score=score, proven_fields=proven, optimal=proven == len(SCORE_FIELDS), mixing_optimal=proven >= NMIX)
    assert [x for pr in draw[0] for x in pr] == list(range(1, s["M"] * s["K"] + 1)), oid
    s.update(id=oid, option_of=mid, option_name=oname, main_name=mname, type="draw", rule=None, draw=draw,
             walk={f: r["walk"][f] for f in (*WALK_FIELDS, "stays", "quick_returns")}, walk_optimal=False,
             succession=r["succession"], sharing=r["sharing"],
             links=links([[[x - 1 for x in pr] for pr in blk] for blk in draw]),
             extra=dict(min_meet=r["min_meet"], never_met=r["never_met"],
                        min_distinct_followed=r["min_distinct_followed"],
                        min_distinct_followers=r["min_distinct_followers"]))
    wlb = walk_lb(s["M"], s["K"], s["B"], r["repeats"], r["walk"]["stays"])      # depends on the repeats, so not copied
    s["walk_lower_bound"] = {f: wlb[f] for f in WALK_FIELDS}
    s["walk_optimal"] = list(walk_key(r["walk"])) == wlb["key"]
    out.append(s)
(HERE / "options.json").write_text(json.dumps({**{k: v for k, v in doc.items() if k != "schemes"},
                                               "description": "Second versions of some draws in schemes.json (build_options.py).",
                                               "schemes": out}, indent=1) + "\n")
print(len(out), "options")

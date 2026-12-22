"""Second versions of draws where the choice is a real trade-off -> options.json

    uv run -q --with numpy python build_options.py && python3 verify.py options.json

schemes.json holds one recommended draw for each size. An option has the same ten
scores and gives up something lower in the order for something higher, or the other
way round, so both are offered on the page. Run after build_schemes.py: the bounds
and proofs are copied from the recommended draw. Draws are in results/options/.
"""
import json
import pathlib

from model import SCORE_FIELDS, WALK_FIELDS, evaluate, links

HERE = pathlib.Path(__file__).resolve().parent
# id of the option: (recommended draw, name of the recommended draw, name of the option)
OPTIONS = {"M8_K4_B6_links": ("M8_K4_B6", "Evener takeovers", "Evener links")}

doc = json.loads((HERE / "schemes.json").read_text())
main = {s["id"]: s for s in doc["schemes"]}
out = []
for oid, (mid, mname, oname) in OPTIONS.items():
    s = json.loads(json.dumps(main[mid]))
    draw = json.loads((HERE / "results" / "options" / f"{oid}.json").read_text())["draw"]
    r = evaluate([[[x - 1 for x in pr] for pr in blk] for blk in draw])
    score = {f: (-r["min_meet"] if f == "neg_min_meet" else r[f]) for f in SCORE_FIELDS}
    assert score == s["score"], (oid, "the ten scores differ from the recommended draw's")
    assert [x for pr in draw[0] for x in pr] == list(range(1, s["M"] * s["K"] + 1)), oid
    s.update(id=oid, option_of=mid, option_name=oname, main_name=mname, type="draw", rule=None, draw=draw,
             walk={f: r["walk"][f] for f in (*WALK_FIELDS, "stays", "quick_returns")}, walk_optimal=False,
             succession=r["succession"], sharing=r["sharing"],
             links=links([[[x - 1 for x in pr] for pr in blk] for blk in draw]),
             extra=dict(min_meet=r["min_meet"], never_met=r["never_met"],
                        min_distinct_followed=r["min_distinct_followed"],
                        min_distinct_followers=r["min_distinct_followers"]))
    out.append(s)
(HERE / "options.json").write_text(json.dumps({**{k: v for k, v in doc.items() if k != "schemes"},
                                               "description": "Second versions of some draws in schemes.json (build_options.py).",
                                               "schemes": out}, indent=1) + "\n")
print(len(out), "options")

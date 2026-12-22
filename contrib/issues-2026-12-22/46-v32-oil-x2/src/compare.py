"""Tables for the README. usage (from the folder): python3 -B src/compare.py"""
import json, sys; from measure import m, table
L = "../../../4way/"; j = lambda f, B=0: (lambda d: m(d["weeks"], 4, d.get("vacant"), B or d.get("blocks")))(json.load(open(f)))
table({"v32_oil_x2 now": j(L+"v32_oil_x2.json"), "v32_x2 now": j(L+"v32_x2.json"), "new": j("v32_oil_x2.json")}); print()
if len(sys.argv) < 2: table({"v32_vacant now": j(L+"v32_vacant.json"), "new": j("v32_vacant.json")}); print()
if __import__("os").path.exists("extra/v32_oil.json"): table({"v32 now": j(L+"v32.json"), "v32_oil now": j(L+"v32_oil.json"), "extra": j("extra/v32_oil.json")}); print(); table({"new": j("v32_oil_x2.json"), "extra": j("extra/v32_oil_x2.json")}); print(); table({"vacant": j("extra/v32_vacant.json")})

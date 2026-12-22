"""gate.json: the most stays and quick returns build_schemes.py will let a new results/links draw have. build_schemes takes them
from the candidate that walking alone would pick. The links file is the one being replaced, so it is left out unless no other
candidate ties it on the ten fields (then the new draw is its own reference; the present draw's counts are kept as the limit).
  uv run -q --with numpy --with ortools python gate.py"""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__));Q=os.path.realpath(H+"/../../../qualifying");sys.path.insert(0,Q)
from model import *
from optimum import rule_best
def main():
    out={};diff=0
    for s in json.load(open(Q+"/schemes.json"))["schemes"]:
        i,M,K,B=s["id"],s["M"],s["K"],s["B"];rb=rule_best(M,K,B);c=[rule_draw(M,K,B,rb["d"],rb["pi"])]
        for f in("opt","astra","walk","succession","sharing"):
            p=f"{Q}/results/{f}/{i}.json"
            if os.path.exists(p):
                d=json.load(open(p))["draw"];z=min(x for b in d for g in b for x in g);c.append([[[x-z for x in g] for g in b] for b in d])
        ref=min((evaluate(d) for d in c),key=lambda r:(r["score"],walk_key(r["walk"])));w=ref["walk"]
        if ref["score"]!=tuple(s["score"].values()):w=s["walk"]
        out[i]=[w["stays"],w["quick_returns"]]
        if s["walk"]["stays"]>w["stays"] or s["walk"]["quick_returns"]>w["quick_returns"]:print("present draw outside",i,out[i],s["walk"])
    json.dump(out,open(H+"/gate.json","w"))
main()

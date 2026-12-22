"""gate.json: the most stays and quick returns build_schemes.py lets each draw have (those of the candidate that walking alone would pick).
  uv run -q --with numpy --with ortools python gate.py   (reads qualifying/, writes gate.json here)"""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__));Q=os.path.realpath(H+"/../../../qualifying");sys.path.insert(0,Q);os.chdir(Q)
from model import *
from optimum import rule_best
def main():
    out={}
    for s in json.load(open("schemes.json"))["schemes"]:
        i,M,K,B=s["id"],s["M"],s["K"],s["B"];rb=rule_best(M,K,B);c=[rule_draw(M,K,B,rb["d"],rb["pi"])]
        L=[json.load(open(p))["draw"] for p in(f"results/{f}/{i}.json" for f in("opt","astra","walk","succession","sharing","links")) if os.path.exists(p)]+[s["draw"]]
        for d in L:
            z=min(x for b in d for g in b for x in g);c.append([[[x-z for x in g] for g in b] for b in d])
        ref=min((evaluate(d) for d in c),key=lambda r:(r["score"],walk_key(r["walk"])))["walk"];out[i]=[ref["stays"],ref["quick_returns"]]
    old=json.load(open(H+"/gate.json")) if os.path.exists(H+"/gate.json") else None
    print("same as the saved file" if out==old else "differs or new");json.dump(out,open(H+"/gate.json","w"))
main()

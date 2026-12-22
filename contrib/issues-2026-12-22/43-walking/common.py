"""Shared helpers. Reads work/base.json, a snapshot of qualifying/schemes.json; keeps the best draws in work/best.json."""
import json,os,sys,subprocess
H=os.path.dirname(os.path.abspath(__file__));Q=os.path.realpath(H+"/../../../qualifying");sys.path.insert(0,Q)
import model
SCH={s["id"]:s for s in json.load(open(H+"/work/base.json"))["schemes"]}
sys.path.insert(0,Q)
NESTED={"M8_K4_B10","M8_K4_B11","M8_K4_B12","M10_K4_B10","M10_K5_B7","M10_K5_B8"}
import re
_m=re.search(r"^NESTED = (\{.*?\})",open(Q+"/build_schemes.py").read(),re.S|re.M);NESTED|=eval(_m.group(1))
IDS=[i for i,s in SCH.items() if s["B"]>1 and i not in NESTED]
def zero(d):return [[[x-1 for x in p] for p in b] for b in d]
def flat(d):return " ".join(str(x) for b in d for p in b for x in p)
def renum(d,num):
    o=[[None]*len(num) for _ in d]
    for b,blk in enumerate(d):
        for p,g in enumerate(blk):o[b][num[p]]=g
    return o
def full(d):
    r=model.evaluate(d);r["links"]=model.links(d);return r
def high(r):
    "every measure ranked above walking, plus stays and quick returns; smaller is better in each place"
    l=r["links"];return (*r["score"],l["groups"],l["unlinked"],-l["min_link"],l["link_spread"],*model.turn_key(r),-l["lambda2"],r["walk"]["stays"],r["walk"]["quick_returns"])
def wk(r):return model.walk_key(r["walk"])
def dominates(new,old):
    return all(a<=b for a,b in zip(high(new),high(old))) and wk(new)<wk(old)

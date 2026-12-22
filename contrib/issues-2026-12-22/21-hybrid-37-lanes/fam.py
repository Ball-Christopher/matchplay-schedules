import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../mixed-weeks-2026-12-13/d-hybrid-34-38')
from orbit_anneal import Family,lens,mx
import random
for b,ws in (("6x6,1",["6,6,2","6,6,1x2","6,3x2,2","6,3x2,1x2","3x4,2","3x4,1x2"]),("3x12,1",["3x4,1x2"]),("6x5,3x2,1",["6,6,2","6,6,1x2","6,3x2,2","6,3x2,1x2"])):
    for w in ws:
        try: F=Family(37,mx("0-6-8"),lens(b),lens(w),3000);print(b,'|',w,F.ok,{L:sum(map(len,G.values())) for L,G in F.G.items()},flush=True)
        except Exception as e: print(b,w,repr(e))

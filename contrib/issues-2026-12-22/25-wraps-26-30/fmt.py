import json,sys
from res32 import flat
n=sys.argv[1]
for f in sys.argv[2:]:
    W=flat(json.load(open(f))); print(max(p for g in W[0] for p in g),len(W),n); [print(len(w),*[x for g in w for x in [len(g)]+g]) for w in W]

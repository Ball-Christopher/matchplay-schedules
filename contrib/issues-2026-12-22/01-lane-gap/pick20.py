import json,sys
from fromsol import sols;from measure import measure;from patterns20 import fewest
R=[]
for d,o,W in sols(['results20.txt']):
    for wc in (1,2):
        (pt,c),q=fewest(W,1,wc,5);V=[W[t] for t in q];r=measure(V);R.append(((r['same lane next week']+r['couples in consecutive weeks'],r['lane excess in patterns'],r['mean walk']),d,r,V))
R.sort(key=lambda x:x[0])
seen=set()
for k,d,r,V in R:
    if k not in seen and len(seen)<6:seen.add(k);print(k,d,r)
json.dump(R[0][3],open('pick20.json','w'))

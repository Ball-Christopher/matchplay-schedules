"""Raw search output -> JSON in the format of the other index1 files, positions balanced (library tools/positions.py).
usage: python3 export88.py raw.json index1_88.json"""
import json,sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'tools'))
from positions import assign
d=json.load(open(sys.argv[1]))
W=assign([[[p+1 for p in g] for g in w] for w in d['weeks']],4)
out=dict(players=88,group=4,rounds=1)
out['lambda']=1
out['weeks']=[[p for g in w for p in g] for w in W]
out['base']=d['base']
out['construction']=("Z_29 x 3 + infinity; point id 29c+x, infinity 87 (weeks use ids + 1). Week i = week 0 + i. "
 "Week 0 is {inf,0,29,58} and the images of the three base blocks under x -> 7x (order 7 mod 29). "
 "x -> 7x also maps the lanes: lane pair 1 fixed, three cycles 2-8, 9-15, 16-22.")
json.dump(out,open(sys.argv[2],'w'),separators=(',',':'))

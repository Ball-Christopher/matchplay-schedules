"""Turn a polish2 result into a library-format two-round file in draws/.
   finish.py PROBLEM RESULT NAME PARTS_TEXT     (positions of round 2 by CP-SAT, running gap at most 2; round 1 copied unchanged)"""
import sys,json,shutil
from pathlib import Path
from x2write_copy import positions,write,ROOT
from blocks import load
prob,res,name,src=sys.argv[1:5]
k=int(name[0]); cells=json.load(open(prob+'.json')); r=json.loads(open(res).read().strip().splitlines()[-1]); T=len(cells); n=T//2
weeks=[[[r['sig'][0 if t<n else 1][x] for x in cells[ow][q]] for q in oc] for t,(ow,oc) in enumerate(zip(r['ow'],r['oc']))]
one=load(str(ROOT/(name+'.json')),k); assert weeks[:n]==one
weeks,cost=positions(weeks,n,k,k*len(one[0]),2); assert weeks[:n]==one
stem=name.split('/')[1]; p=Path('draws')/f'{name[0]}way-{stem}_x2.json'; shutil.copy(ROOT/f'{name}_x2.toml',p.with_suffix('.toml'))
old=json.loads((ROOT/f'{name}_x2.json').read_text())
note=(f"Round 1 is {stem} as of 13 December 2026. Round 2 has the groups of {src}, with its clash-free parts put in the order that lets the first one "
      "share round 1's last oil pattern, its bowlers renamed and its lanes and week order searched (contrib/issues-2026-12-22/08-x2-patterns); positions in round 2 by CP-SAT.")
print(write(name,p,weeks,k,k*len(one[0]),n,old,note,[f"# Weeks 1-{n} are {stem} unchanged."],None),'position cost',cost)

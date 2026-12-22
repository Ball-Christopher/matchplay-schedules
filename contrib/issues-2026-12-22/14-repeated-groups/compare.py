"""compare.py : every draw against the library file it would replace, all scored measures (09-x2-positions/compare.py counts from the weeks alone)."""
import json,sys,os
from itertools import combinations
from collections import Counter
sys.path.insert(0,'../09-x2-positions')
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('c9','../09-x2-positions/compare.py');c9=module_from_spec(s);s.loader.exec_module(c9)
R='../../../3way/'
if __name__=='__main__':
    for f in sorted(os.listdir('draws')):
        if not f.endswith('.json') or 'vacant' in f: continue
        d=json.load(open('draws/'+f)); b=f[:-5].split('_5pat')[0]; o=json.load(open(R+b+'.json')); v=d['players']; new=json.load(open(f'../05-pattern-lanes-trios/v{v}.json'))
        n=v-1; x,y=c9.measure(o),c9.measure(d); G=[[frozenset(w[i:i+3]) for i in range(0,v,3)] for w in d['weeks']]
        print(f"\n{f} (library {b}): round 1 is the new v{v}, row for row: {d['weeks'][:n]==new['weeks']}; trios repeated inside round 1 / round 2: {n*v//3-len({g for w in G[:n] for g in w})} / {n*v//3-len({g for w in G[n:] for g in w})}")
        for k in x:
            if k!='spread by week': print(f'  {k:34}{x[k]!s:>22}{y[k]!s:>22}')
        print('  weeks at spread 2',x['spread by week'].count(2),y['spread by week'].count(2),' mean lane change',*(round(m['lane pairs walked']/(v*(2*n-1)),2) for m in (x,y)))

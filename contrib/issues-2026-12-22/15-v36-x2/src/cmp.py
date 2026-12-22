import json,sys
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('c9','../../09-x2-positions/compare.py');c9=module_from_spec(s);s.loader.exec_module(c9)
o=json.load(open('../../../../4way/v36_oil_x2.json')); o['blocks']=o.get('blocks') or [9,9,9,8]*2
rows=[c9.measure(o)]
for f in sys.argv[1:]:
    W=json.load(open(f))['weeks'] if f.endswith('json') else [list(map(int,l.split())) for l in open(f)]
    rows.append(c9.measure(dict(players=36,group=4,weeks=W,blocks=[11,11,11,4,11,11,11])))
for k in rows[0]:
    if k!="spread by week": print(f"{k:34}",*(f"{str(r[k]):>22}" for r in rows))
print('weeks at spread 2',*(r['spread by week'].count(2) for r in rows))

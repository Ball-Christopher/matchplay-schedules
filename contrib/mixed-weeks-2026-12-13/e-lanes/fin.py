"""Even out bowling positions of a season that already has lanes, and save it. usage: fin.py in.json out.json METHOD"""
import json, sys
src, out, method = sys.argv[1:4]
sys.argv = ['lanes.py', src, out, '1', '1', '1']
from lanes_util import positions
d = json.load(open(src))
json.dump({'players': d['players'], 'lane_pairs': d['lane_pairs'], 'weeks': positions(d['weeks']), 'method': method}, open(out, 'w'), indent=1)

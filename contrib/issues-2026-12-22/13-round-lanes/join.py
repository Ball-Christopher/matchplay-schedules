"""python3 join.py OUT.json ROUND.json ROUND.json...    plain season of one-meeting rounds in file order, no lanes chosen (input for prep.py)"""
import json, sys
from write import dump
R = [json.load(open(f)) for f in sys.argv[2:]]; n = max(r['lane_pairs'] for r in R); B = [len(r['weeks']) for r in R]
W = [w + [None] * (n - len(w)) for r in R for w in r['weeks']]
dump({'players': R[0]['players'], 'lane_pairs': n, 'lambda': len(R), 'blocks': B, 'rounds': [f.split('schedules/')[-1].replace('../../../', '') for f in sys.argv[2:]], 'method': f'{len(R)} one-meeting rounds (`rounds`) joined, the later ones with their bowlers and lane pairs renamed.', 'weeks': W}, sys.argv[1])

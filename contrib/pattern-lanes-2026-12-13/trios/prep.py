"""Copy the five published rounds into work/pubN.json in the plain layout used here
(players, group, lambda, blocks, weeks as flat lists in lane-pair order, method)."""
import json, os
here = os.path.dirname(os.path.abspath(__file__)); os.makedirs(here + '/work', exist_ok=True)
for v in (12, 18, 24, 30, 36):
    d = json.load(open('%s/../../../3way/v%d%s.json' % (here, v, '' if v == 12 else '_oil')))
    json.dump({"players": v, "group": 3, "lambda": 2, "blocks": d.get('blocks') or d['oil_blocks'], "weeks": d['weeks'],
               "method": "Groups and patterns of 3way/v%d%s.json" % (v, '' if v == 12 else '_oil')}, open('%s/work/pub%d.json' % (here, v), 'w'))

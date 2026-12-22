"""Add headers to the finished seasons."""
import json, sys
sys.path.insert(0, '../../mixed-weeks-2026-12-13/f-multi-round'); sys.dont_write_bytecode = True
from build_season import dump
for a, src, out in (('tmp/keep37.json', 'hybrid/files/v37_0-6-8_mixed.json', 'v37_28w_0-12-16.json'), ('tmp/keep38.json', 'hybrid/files/v38_1-9-6_mixed.json', 'v38_32w_2-18-12.json'),
    ('tmp/keep38b.json', 'contrib/issues-2026-12-22/22-hybrid-38/v38_15w_1-6-8.json', 'v38_30w_2-12-16.json')):
    d = json.load(open(a)); w = d.pop('weeks'); d['rounds'] = [src, src]
    d['method'] = 'The one-meeting round twice. Round 2 has its bowlers and lane pairs renamed by bipartite matching so that lane visits even out over the season and no group repeats (match_two.py); lanes and week order then re-laid within each round (tools/polish), positions by equitable edge-colouring.'
    d['weeks'] = w; dump(d, out)
for a, src, out in (('tmp/s17_1.p', ['raw_p17.json', 'raw_q17.json'], 'v17_18w_8-6-4.json'), ('tmp/s23_5.p', ['hybrid/files/v24_0-1-7.json less bowler 1', 'raw_e23.json'], 'v23_19w_2-9-8.json')):
    d = json.load(open(a)); w = d.pop('weeks'); d['rounds'] = src
    d['method'] = 'Two different one-meeting rounds whose uneven mixes add up to the same season mix for every bowler. Joined and laned with f-multi-round/build_season.py, polished with tools/polish.'
    d['weeks'] = w; dump(d, out)

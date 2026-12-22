"""Season JSON -> text for the lane programs. usage: prep.py season.json G  > season.txt
Format: v G R, then per week: number of groups, then 'size members' (0-based)."""
import json, sys
d = json.load(open(sys.argv[1])); G = int(sys.argv[2]); print(d['players'], G, len(d['weeks']))
for w in d['weeks']:
    g = [x for e in w if e for x in (e['wrapped'] if isinstance(e, dict) else [e])]
    print(len(g), '  '.join(' '.join(map(str, [len(x)] + [p - 1 for p in x])) for x in g))

import json,sys
for f in sys.argv[1:]: print(*('%x'%sum(1<<p-1 for p in g['group']) for w in json.load(open(f))['weeks'] for g in w))

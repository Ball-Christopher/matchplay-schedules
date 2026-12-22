import json,sys
from itertools import permutations
sys.dont_write_bytecode=True;sys.path.insert(0,'../../../tools')
from schedlib import assign,write
from measure import measure
W=json.load(open('pick20.json'))
W=min(([[p for l in q for p in w[4*l:4*l+4]] for w in W] for q in permutations(range(5))),key=lambda V:measure(V)['mean walk'])
G=assign([[sorted(w[i:i+4]) for i in range(0,20,4)] for w in W],4)
write('.','v20',G,20,4,1,"Z_5 x 4 layers: three base weeks developed mod 5 + four slope weeks (first solution class in results20.txt). Every exact-season lane assignment and every week order searched (order20.cpp, patterns20.py).",
"# 20 bowlers in fours, 19 weeks. Every couple meets three times, no foursome repeats.\n# Every bowler on every lane pair 3 or 4 times. After every week: opponent spread at most 2, lane gap at most 2.\n# Weeks 1-4, 5-9, 10, 11-15 and 16-19 are five oil patterns with no couple meeting twice in one.\n")

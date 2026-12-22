"""The three 4w16 layouts worth having, from ord16's output: week choices (index into the 24 orders of four lane pairs), week order, lane names.
Groups are those of 4way/v16.json. Writes the library's fours format."""
import json,sys,subprocess
from itertools import permutations
sys.dont_write_bytecode=True;sys.path.insert(0,'../../../tools');from positions import assign
PM=list(permutations(range(4)));old=json.load(open('../../../4way/v16.json'));W=[[w[i:i+4] for i in range(0,16,4)] for w in old['weeks']]
for l in subprocess.run(['tmp/ord16'],stdin=open('tmp/v16.txt'),capture_output=True,text=True).stdout.splitlines():
    a,b=l.split(' :');x=list(map(int,b.split()));h=a.replace(':','').split();off=int(h[1]);
    if off==8: continue
    S=[]
    for t in x[5:10]:
        w=[None]*4
        for g in range(4): w[PM[x[10]][PM[x[t]][g]]]=W[t][g]
        S.append(w)
    S=assign(S,4);flat=[[p for g in w for p in g] for w in S];n=f'v16_{off}off'
    lc={str(p):[sum(p in w[l] for w in S) for l in range(4)] for p in range(1,17)};pc={str(p):[sum(g[q]==p for w in S for g in w) for q in range(4)] for p in range(1,17)}
    json.dump({'players':16,'group':4,'weeks':flat,'lambda':1,'lane_counts':lc,'position_counts':pc,'prefix_spread':old['prefix_spread']},open(n+'.json','w'))
    open(n+'.toml','w').write(f"# 16 bowlers, 4-way, 5 weeks: every couple meets once. {off} bowlers off lane balance.\n# Groups of 4 in lane-pair order; within a group: left lane 1st, right lane 1st, left lane 2nd, right lane 2nd.\n[schedule]\nweeks = [\n"+''.join('  '+json.dumps(w)+',\n' for w in flat)+']\n')

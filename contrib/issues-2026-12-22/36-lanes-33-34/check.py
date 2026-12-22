"""Independent check and measures of a season (asymmetric or hybrid file). Shares no code with the search. usage: check.py [--control] files"""
import json,sys,itertools,random
def load(f):
    d=json.load(open(f));Y=[]
    for w in d['weeks']:
        if w and any(isinstance(e,dict) and 'lane' in e for e in w):Y.append([(e['lane'],e['group'],{frozenset(c) for c in e['scored']}) for e in w])
        else:Y.append([(l+1,g,{frozenset(c) for c in itertools.combinations(g,2)}) for l,g in enumerate(w) if g])
    return d['players'],d['lane_pairs'],Y
def test(V,L,Y):
    R=len(Y);bad=[];sc={};sh={};lane=[[0]*(L+1) for _ in range(V+1)];mix={p:[0]*4 for p in range(1,V+1)};pos={};where=[]
    for t,w in enumerate(Y):
        if sorted(p for _,g,_ in w for p in g)!=list(range(1,V+1)):bad.append(f'week {t+1} roster')
        if len({l for l,_,_ in w})!=len(w):bad.append(f'week {t+1} lane used twice')
        at={}
        for l,g,s in w:
            if not 2<=len(g)<=4:bad.append('group size')
            if not all(c<=set(g) and len(c)==2 for c in s):bad.append('scored couple not together')
            for c in s:sc[c]=sc.get(c,0)+1
            for i,p in enumerate(g):
                at[p]=l;lane[p][l]+=1;mix[p][sum(p in c for c in s)]+=1;pos.setdefault((p,len(g)),[0]*len(g))[i]+=1
            for c in itertools.combinations(g,2):sh[frozenset(c)]=sh.get(frozenset(c),0)+1
        where.append(at)
    if len(sc)!=V*(V-1)//2 or set(sc.values())!={1}:bad.append('couples')
    if len({tuple(m) for m in mix.values()})!=1:bad.append('mix')
    lo,hi=R//L,-(-R//L);out=[sum(max(0,lo-x,x-hi) for x in lane[p][1:]) for p in range(1,V+1)]
    stay=[sum(where[t][p]==where[t+1][p] for t in range(R-1)) for p in range(1,V+1)];walk=sum(abs(where[t][p]-where[t+1][p]) for t in range(R-1) for p in range(1,V+1))/(V*(R-1))
    return bad,dict(weeks=R,lane_pairs=L,mix=mix[1],bowlers_off=sum(x>0 for x in out),visits_out=sum(out),same_lane_moves=sum(stay),most_one_bowler=max(stay),position_spread=max(max(v)-min(v) for v in pos.values()),most_groups_a_week=max(map(len,Y)),shared_not_scored=sum(sh.values())-len(sc),couples_sharing_twice=sum(v>1 for v in sh.values()),mean_walk=round(walk,2))
a=sys.argv[1:];ctl='--control' in a
for f in a:
    if f=='--control':continue
    V,L,Y=load(f);print(f.split('/')[-1],*test(V,L,Y))
    if ctl:
        n=0
        for z in range(200):
            random.seed(z);t=random.randrange(len(Y));i,j=random.sample(range(len(Y[t])),2);p=random.choice(Y[t][i][1]);q=random.choice(Y[t][j][1]);m={p:q,q:p}
            Z=[list(w) for w in Y];Z[t]=[(l,[m.get(x,x) for x in g],{frozenset(m.get(x,x) for x in c) for c in s}) for l,g,s in Y[t]];n+=bool(test(V,L,Z)[0])
        print('  copies with two bowlers swapped, rejected:',n,'of 200')

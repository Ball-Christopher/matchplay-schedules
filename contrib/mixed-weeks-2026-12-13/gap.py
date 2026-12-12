import json,glob,re,collections,math
lib=collections.defaultdict(dict)
for f in sorted(glob.glob('hybrid/files/*.json')):
    d=json.load(open(f)); m=re.match(r'.*/v(\d+)_(\d+)-(\d+)-(\d+)(_mixed)?\.json',f)
    if not m: continue
    v,a,b,c=map(int,m.groups()[:4]); mix=bool(m.group(5)); lib[v][(a,b,c)]=mix
    if mix:
        pats=collections.Counter()
        for w in d['weeks']:
            s=set()
            for g in w:
                if not g: continue
                if isinstance(g,dict): s.add(2)
                elif isinstance(g[0],list): s.update(len(x) for x in g)
                else: s.add(len(g))
            pats[''.join(map(str,sorted(s)))]+=1
        print(v,(a,b,c),dict(pats))
asy=collections.defaultdict(list)
for f in glob.glob('hybrid/asymmetric/draws/*.json'):
    m=re.match(r'.*/v(\d+)_(\d+)w',f); asy[int(m[1])].append(int(m[2]))
print('v | shortest hybrid | asym | feasible mixes not in library, up to the shortest hybrid length')
def W(v): return [(v-3*t-4*q,3*t,4*q) for q in range(v//4+1) for t in range((v-4*q)//3+1) if (v-3*t-4*q)%2==0]
def ok(v,R,a):
    T=W(v); tgt=(v*a[0],v*a[1],v*a[2]); S={(0,0)}
    for _ in range(R): S={(x+t[0],y+t[1]) for x,y in S for t in T if x+t[0]<=tgt[0] and y+t[1]<=tgt[1]}
    return (tgt[0],tgt[1]) in S
for v in range(11,41):
    best=min((sum(m) for m in lib[v]),default=None); out=[]
    for R in range(math.ceil((v-1)/3),(best or 17)+1):
        for a4 in range(R+1):
            a3=v-1-3*a4-(R-a4); a2=R-a4-a3
            if a3<0 or a2<0 or (a2,a3,a4) in lib[v] or not ok(v,R,(a2,a3,a4)): continue
            out.append(f'{R}w:{a2}/{a3}/{a4}')
    print(v,'|',best,[f"{a}/{b}/{c}{'m' if x else ''}" for (a,b,c),x in lib[v].items() if a+b+c==best],'|',min(asy[v],default=None),'|',' '.join(out))

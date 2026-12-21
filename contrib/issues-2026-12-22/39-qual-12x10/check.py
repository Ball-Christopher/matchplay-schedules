"""Independent check of draw.json: written without the search code or model.py, follows simulated frame by frame.
Then scores it and the published draw with the library's model.py."""
import json, sys
from collections import Counter
from itertools import combinations
R='../../../qualifying/'
def own(D):
    assert len(D)==10 and all(sorted(x for p in b for x in p)==list(range(1,13)) and [len(p) for p in b]==[4]*3 for b in D)
    meet=Counter(); fol=Counter(); vis=Counter(); side=Counter(); seat=Counter()
    for b in D:
        for p,q in enumerate(b):
            for e in combinations(sorted(q),2): meet[e]+=1
            for i,x in enumerate(q): vis[x,p]+=1; seat[x,i]+=1; side[x]+=i%2==0
            # play 12 frames: odd starters left, everyone changes lane each frame, bowling order kept on each lane
            lanes=([],[])
            for f in range(12):
                for i,x in enumerate(q): lanes[(i+f)%2].append(x)
            s=[{(l[i+1],l[i]) for i in range(len(l)-1)} for l in lanes]
            assert s[0]==s[1] and len(s[0])==4
            for e in s[0]: fol[e]+=1
    T=Counter(); U=Counter()
    where=[{x:p for p,q in enumerate(b) for x in q} for b in D]
    for t in range(10):
        for u in range(t+1,10):
            for a in range(1,13):
                for b in range(1,13):
                    if a!=b and where[u][a]==where[t][b]: T[a,b]+=1; U[tuple(sorted((a,b)))]+=1
    C=list(combinations(range(1,13),2)); gap=[abs(T[a,b]-T[b,a]) for a,b in C]
    sp=lambda c,ks: max(c[k] for k in ks)-min(c[k] for k in ks)
    walk=[[abs(where[t][x]-where[t-1][x]) for t in range(1,10)] for x in range(1,13)]
    return dict(pair_spread=max(sp(vis,[(x,p) for p in range(3)]) for x in range(1,13)),max_meet=max(meet.values()),
      max_follow=max(fol.values()),repeats=sum(v-1 for v in meet.values()),follow_repeats=sum(v-1 for v in fol.values()),
      max_ufollow=max(fol[a,b]+fol[b,a] for a,b in C),ufollow_repeats=sum(max(0,fol[a,b]+fol[b,a]-1) for a,b in C),
      neg_min_meet=-min(meet[e] for e in C),side_spread=sp(side,range(1,13)),pos_spread=max(sp(seat,[(x,i) for i in range(4)]) for x in range(1,13)),
      succ_max=max(gap),share_max=max(U.values()),succ_sum=sum(gap),share_over=sum(max(0,U[e]-31) for e in C),succ_odd=sum(g%2 for g in gap),
      walk=(max(map(max,walk))+max(map(sum,walk)),max(map(sum,walk)),sum(map(sum,walk))))
sys.path.insert(0,R); from model import evaluate, links, full_key, SCORE_FIELDS
pub=next(s for s in json.load(open(R+'schemes.json'))['schemes'] if s['id']=='M3_K4_B10')
new=json.load(open(sys.argv[1])); res=[]
for n,D in(('published',pub['draw']),(sys.argv[1],new)):
    o=own(D); r=evaluate([[[x-1 for x in p] for p in b] for b in D]); r['links']=links([[[x-1 for x in p] for p in b] for b in D])
    assert tuple(o[f] for f in SCORE_FIELDS)==r['score'], (o,r['score'])
    k=full_key(r); assert k[1]==(o['succ_max'],o['share_max'],o['succ_sum'],o['share_over']) and k[3]==o['walk']
    print(n,o,'\n  library score',r['score'],'full_key',k,r['links']); res.append((r['score'],k))
print('stated lower bound',pub['lower_bound']); print('new beats published:',res[1]<res[0])
for i,b in enumerate(new,1): print('|',i,'|',' | '.join(' '.join(map(str,p)) for p in b),'|')

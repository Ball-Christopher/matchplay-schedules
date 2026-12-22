"""Own count of a 20-bowler two-meeting season, from the raw weeks. Exits 1 if a couple, bowler or wrap is wrong."""
import json,sys
bad=0
for f in sys.argv[1:]:
    d=json.load(open(f));n=d['lane_pairs'];W=d['weeks'];meet=[{},{}];G=[set(),set()];rep=0;vis=[[[0]*n for _ in range(21)] for _ in range(2)];pos={};wr=same=join=walk=0;last=None;perb={};err=[];mix={}
    if len(W)!=16 or d['blocks']!=[8,8] or any(len(w)!=n for w in W): err.append('shape')
    for t,w in enumerate(W):
        r=t//8;now={}
        for L,e in enumerate(w):
            if e is None: continue
            gs=e['wrapped'] if type(e) is dict else [e]
            if type(e) is dict:
                wr+=1
                if sorted(map(len,gs))!=[2,2]: err.append('wrap')
            for g in gs:
                k=frozenset(g);rep+=k in G[0] or k in G[1];G[r].add(k)
                for i,p in enumerate(g):
                    if p in now: err.append('twice in a week')
                    now[p]=L;vis[r][p][L]+=1;mix.setdefault(p,[0]*5)[len(g)]+=1;pos.setdefault((p,len(g)),[[0]*len(g) for _ in range(2)])[r][i]+=1
                    for q in g[:i]: c=(min(p,q),max(p,q));meet[r][c]=meet[r].get(c,0)+1
        if len(now)!=20: err.append('missing bowler')
        if last:
            for p in now:
                walk+=abs(now[p]-last[p])
                if now[p]==last[p]: same+=1;join+=t==8;perb[p]=perb.get(p,0)+1
        last=now
    for r in (0,1):
        if len(meet[r])!=190 or set(meet[r].values())!={1}: err.append(f'couples round {r+1}')
    out=lambda c,T:sum(max(0,T//n-x)+max(0,x-(-(-T//n))) for x in c)
    print(f.split('/')[-1],'OK' if not err else set(err),'| lane pairs',n,'| wraps',wr,'| visits out: season',sum(out([a+b for a,b in zip(vis[0][p],vis[1][p])],16) for p in range(1,21)),'rounds',[sum(out(vis[r][p],8) for p in range(1,21)) for r in (0,1)],
      '| same lane',same,'(join',join,', most for one bowler',max(perb.values(),default=0),') | repeated groups',rep,'| mixes',{tuple(m[2:]) for m in mix.values()},'| position spread: season',max(max(a)-min(a) for a in ([x+y for x,y in zip(*v)] for v in pos.values())),'rounds',[max(max(v[r])-min(v[r]) for v in pos.values()) for r in (0,1)],'| walk per move %.2f'%(walk/300));bad|=bool(err)
sys.exit(bad)

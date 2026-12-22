"""starts for a subgroup's layout from near-solutions of a bigger group's. usage: sub.py layout order near outstarts [which] ; writes cfgs/<layout>_s<order><which>.txt"""
import os,sys,json
name,od,near,out=sys.argv[1:5];wh=int(sys.argv[5]) if len(sys.argv)>5 else 0;os.environ['V']=name[:2]
import layout
d=json.load(open(f'cfgs/{name}.json'));V=layout.N;G=layout.close([tuple(g) for g in d['gens']])
S=[s for s in layout.subgroups(G,range(len(G))) if len(s)==int(od)][wh];gens=[G[i] for i in S if i] or [G[0]]
new=f'{name}_s{od}{"abcdef"[wh]}';layout.cfg(new,[g[:V] for g in gens],[[x-V for x in g[V:]] for g in gens],d['mix'])
dd=json.load(open(f'cfgs/{new}.json'));H=layout.close([tuple(g) for g in dd['gens']]);o=open(out,'w');n=0
for b in open(near).read().split('#')[1:]:
    open('tmp_s','w').write(b.split('\n',1)[1].rstrip('\n')+'\n');W=layout.expand(name,'tmp_s');n+=1;o.write('# 0\n')
    for r in dd['reps']:
        w=[frozenset(p-1 for p in g) for g in W[r-V]];seen=set();q=[]
        for g in w:
            if g in seen:continue
            q.append(g)
            for h in H:
                if h[r]==r:seen.add(frozenset(h[p] for p in g))
        o.write(' | '.join(' '.join(map(str,g)) for g in q)+' |\n')
print(new,'weeks',len(dd['reps']),n,'starts')

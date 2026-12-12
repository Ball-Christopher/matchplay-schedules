"""Exhaustive search, 18 bowlers 1/2/4 in seven weeks, no symmetry assumed.
12 trios, every bowler in two, two trios share at most one bowler: trios are the vertices and bowlers the edges of a cubic
simple graph on 12 vertices (94 graphs, 85 connected). For each graph: exact cover of the other 117 couples by foursomes and
doubles (one double per bowler) = every possible set of groups. Then split the 39 groups into seven weeks by a second exact cover.
usage: ex18.py cpu_per_graph [first last]"""
import itertools, subprocess, os, sys, networkx as nx
def graphs():
    G=nx.circulant_graph(12,[1,6]);key=lambda g:nx.weisfeiler_lehman_graph_hash(g,iterations=4)+str(sorted(nx.triangles(g).values()))+str(sorted(map(len,nx.connected_components(g))))
    B={key(G):[G]};todo=[G];n=1
    while todo:
        g=todo.pop();es=list(g.edges())
        for (a,b),(c,d) in itertools.combinations(es,2):
            for c1,d1 in ((c,d),(d,c)):
                if len({a,b,c1,d1})<4 or g.has_edge(a,c1) or g.has_edge(b,d1): continue
                h=g.copy();h.remove_edges_from([(a,b),(c,d)]);h.add_edges_from([(a,c1),(b,d1)]);k=key(h)
                if any(nx.is_isomorphic(h,x) for x in B.get(k,[])): continue
                B.setdefault(k,[]).append(h);todo.append(h);n+=1
    L=[g for k in sorted(B) for g in B[k]];return L
def xc(ni,opts,tl,ms):
    t=[f'{ni} 0 {len(opts)}','']+[f'{len(o)} {" ".join(map(str,o))} 0' for o in opts]+['0']
    r=subprocess.run([os.environ['TMPDIR']+'/xc_b',str(tl),'0',str(ms)],input='\n'.join(t),capture_output=True,text=True).stdout.split('\n')
    return r[-2],[list(map(int,l.split()[1:])) for l in r if l.startswith('SOL')]
if __name__=='__main__':
    L=graphs();print(len(L),'cubic graphs,',sum(nx.is_connected(g) for g in L),'connected',flush=True)
    a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,len(L));tot=0
    for gi in range(a,min(b,len(L))):
        g=L[gi];E=[tuple(sorted(e)) for e in g.edges()];trios=[tuple(i for i,e in enumerate(E) if x in e) for x in range(12)]
        tp={q for T in trios for q in itertools.combinations(T,2)};pr={q:i for i,q in enumerate(q for q in itertools.combinations(range(18),2) if q not in tp)}
        assert len(pr)==117
        bl=[B for s in (2,4) for B in itertools.combinations(range(18),s) if all(q in pr for q in itertools.combinations(B,2))]
        st,S=xc(135,[[pr[q] for q in itertools.combinations(B,2)]+([117+x for x in B] if len(B)==2 else []) for B in bl],sys.argv[1],10**7)
        ok=0
        for s in S:
            D=trios+[bl[o] for o in s];assert len(D)==39
            st2,S2=xc(39+126,[[i]+[39+18*w+x for x in B] for i,B in enumerate(D) for w in range(7)],60,1)
            if S2: ok+=1;print('SOLUTION',gi,D,S2,flush=True)
            elif not st2.startswith('UNSAT'):print('week split open',gi,D,flush=True)
        tot+=len(S);print(gi,len(bl),st,'designs',len(S),'resolvable',ok,flush=True)
    print('TOTAL designs',tot,flush=True)

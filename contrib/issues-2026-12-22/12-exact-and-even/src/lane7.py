"""The three clash-free seven-week packings of 24 in fours: can six lane pairs be laid so that every bowler visits each once or
twice? A lane = one foursome per week covering all 24. Lists all of them, then exact cover of the 42 foursomes by six."""
import json,sys
D=json.load(open('../../../hybrid/tools/uniform/check017/packing24/seven.json'))
for n,d in enumerate(D):
    W=[[sum(1<<(x-1) for x in g) for g in w] for w in d['fours']]
    full=(1<<24)-1; col=[]
    # each bowler once or twice, 28 places
    def rec(k,one,two,c):
        if k==7:
            if one==full: col.append(sum(1<<(6*i+g) for i,g in enumerate(c)))
            return
        if bin(full&~one).count('1')>4*(7-k):return
        for g,m in enumerate(W[k]):
            if not m&two: rec(k+1,one|m,two|(one&m),c+[g])
    rec(0,0,0,[])
    F=(1<<42)-1; sol=0; best=0
    def ex(u,k):
        global sol,best
        best=max(best,k)
        if u==F: sol+=1;return
        i=0
        while u>>i&1:i+=1
        for c in col:
            if c>>i&1 and not c&u: ex(u|c,k+1)
    ex(0,0); print('packing',n,'automorphisms',d['automorphisms'],'possible lanes',len(col),'most disjoint',best,'perfect layouts',sol)

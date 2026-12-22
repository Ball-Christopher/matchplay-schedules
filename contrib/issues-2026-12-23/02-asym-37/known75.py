"""Control for the seating of seven fixed bowlers in five fixed weeks: seatings built by hand must be in seat.cpp's list.
Week 1: trio 0,1,2 and four 3,4,5,6. Weeks 2-5: the twelve couples between them, three a week (a 3 x 4 Latin rectangle), the seventh
bowler in a trio with a swapped couple. Three weeks have a doubles match of two fixed bowlers; in the fourth the last fixed bowler
scores one as the end of a paw. usage: known75.py LISTFILE"""
import sys,itertools
from jobs import parse
from collections import Counter
def norm(wk,p):
    r=[]
    for sh,cs in wk:
        q=[]
        for t,v,g in cs:
            w=[p[x]for x in v]
            if t=='R'and 3<=g<=6:w=w if(g-3)%2==0 else w[::-1];g='paw'if g<5 else'star'
            elif t=='Q'and g!=63:return None
            elif t=='T'and g>=0:return None
            else:w=sorted(w)
            q.append((t,tuple(w),str(g)))
        r.append((sh,tuple(sorted(q))))
    return tuple(sorted(r))
def mine():
    for cols in itertools.permutations(range(4)):
        rows=[[(c+s)%4 for c in cols]for s in range(3)]                     # bowler s meets 3+rows[s][w] in week w+2
        for pick in itertools.permutations(range(3)):
            for off in range(4):
                wk=[(0,[('T',[0,1,2],-1),('Q',[3,4,5,6],63)])];ws=[w for w in range(4)if w!=off]
                for w in range(4):
                    met=[3+rows[s][w]for s in range(3)];cs=[('C',[x],0)for x in(3,4,5,6)if x not in met]
                    ones={(pick[i],3+rows[pick[i]][ws[i]])for i in range(3)}
                    for s in range(3):
                        if w!=off and pick[ws.index(w)]==s:cs.append(('P',[s,met[s]],0))
                        elif w==off and met[s]not in{b for _,b in ones}and len({b for _,b in ones})==3:cs.append(('R',[s,met[s]],3))
                        else:cs.append(('R',[s,met[s]],0))
                    wk.append((0,cs))
                lo=Counter(x for _,cs in wk for t,v,g in cs for x in(v if t=='P'else v[1:]if g==3 and t=='R'else[]))
                if all(lo[x]==1 for x in range(7)):yield wk
have=set()
for l in open(sys.argv[1]):
    k=norm(parse(l.strip()),range(7))
    if k:have.add(k)
seen={};n=0
for wk in mine():
    key=norm(wk,range(7))
    if key in seen:continue
    n+=1;seen[key]=any(norm(wk,p)in have for p in itertools.permutations(range(7)))
    if n>=12:break
print(n,'seatings built by hand,',sum(seen.values()),'in the list')

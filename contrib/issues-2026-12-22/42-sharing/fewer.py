"""Three to a pair: fewest repeated meetings with nobody following the same bowler twice (exact.py's model, follows included, inside the stay
and quick-return limits). fewer.py SECONDS ID repeats...  Then the bowling order, then block order; saved if it ranks higher."""
import exact
from share import *
ok=key;secs=float(sys.argv[1]);i=sys.argv[2]
def fake(rep):
    def k(d):
        a,r=ok(d);z=list(a[0]);z[3]=rep;return (tuple(z),a[1]),r
    return k
hi=model.sharing(zero(SCH[i]["draw"]))["share_max"]
for rep in map(int,sys.argv[3:]):
    exact.key=fake(rep)
    for lim in ("in","out"):
        g=GATE[i]
        if lim=="out":exact.GATE[i]=[99,999]
        st,u,br,d=exact.solve(i,hi,secs,False,True);exact.GATE[i]=g
        print(i,"repeats <=",rep,"sharing <=",hi,"moves limit",lim,st,u,"s",br,flush=True)
        if d is None:continue
        c=list(ok(d)[0][0]);old=ok(zero(SCH[i]["draw"]))[0][0];c[2],c[4],c[5],c[6]=1,0,2,c[3];c[8:]=old[8:]
        for w in range(4):
            q=order(d,c,20)
            if q:print("  seated, side and place spread",c[8:],ok(q)[0],save(i,q,"exact.py: fewer repeated meetings"));break
            c[8]+=1;c[9]+=1
        break

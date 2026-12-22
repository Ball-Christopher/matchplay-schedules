"""words.py ID FILE [secs]: ZERO lines of six.c -> draws, polished by sa and seated, kept if better."""
from sweep import *
def draw(ws,M):
    B=len(ws[0]);d=[[[x for x,w in enumerate(ws) if int(w[b])==p] for p in range(M)] for b in range(B)]
    assert all(len(g)==len(ws)//M for b in d for g in b);return d
if __name__=="__main__":
    i,f=sys.argv[1:3];secs=float(sys.argv[3]) if len(sys.argv)>3 else 3;M=SCH[i]["M"]
    caps=list(key(zero(SCH[i]["draw"]))[0][0])
    for n,l in enumerate(x.split()[1:] for x in open(f) if x.startswith("ZERO")):
        d=draw(l,M);r=ck(d);w=model.walk(d);k,d2,e=sa(i,d,secs,2,n+1,caps=caps)
        print(r,w["stays"],w["quick_returns"],"->",k,end=" ",flush=True)
        if k[0]==0:
            q=order(d2,caps,20);print("noseat" if q is None else save(i,q,"six.c words"),end="")
        print(flush=True)

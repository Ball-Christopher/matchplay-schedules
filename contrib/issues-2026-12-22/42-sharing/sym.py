"""sym.py SECONDS SEEDS ids: draws that a turn of the pairs maps to themselves (fast.c mode 4), then seated, W workers"""
from share import *
def job(a):
    i,secs,seed,h=a;d=current(i);caps=list(key(d)[0][0]);old=ck(d)
    k,q,e=fast(i,d,secs,6,seed,sym=h)
    new=(k[1],k[2],*k[3:7]) if SCH[i]["B"]<SCH[i]["M"] else tuple(k[3:7]);o=old if SCH[i]["B"]<SCH[i]["M"] else old[2:]
    if k[0] or not new<o[:len(new)]:return i,h,o,k[:7],"-"
    s,note=seat(i,q,caps,4);return i,h,o,k[:7],note,"SAVED" if s is not None and save(i,s,f"fast.c, turned by {h}") else "no"
if __name__=="__main__":
    secs,seeds=float(sys.argv[1]),int(sys.argv[2]);J=[(i,secs,sd,h) for sd in range(1,seeds+1) for i in sys.argv[3:] for h in range(SCH[i]["M"],1,-1) if SCH[i]["M"]%h==0]
    with Pool(int(os.environ.get("W","1"))) as p:
        for r in p.imap_unordered(job,J):print(*r,flush=True)

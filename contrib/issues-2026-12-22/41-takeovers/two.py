"""two.py SECONDS SEEDS ids: groups and lanes first with the bowling order ignored (fast mode 2), then seats (mode 128), then everything together
from there (mode 0) to clear the last seat faults. W workers."""
from sweep import *
def work(a):
    i,secs,seeds=a
    if os.path.exists(H+'/work/STOP'):return i,['stopped']
    d0=current(i);caps=list(key(d0)[0][0]);old=ck(d0);out=[]
    for seed in seeds:
        os.environ["B0"]=str((5,12,3)[seed%3]);os.environ["B1"]=str((.5,1.,.3)[seed%3])
        k,d,e=sa(i,d0,secs,2,seed,prog="fast3",wl=0.05)
        if k[0] or not k[1:7]<old[:6]:out.append(f"{seed}: nothing");continue
        kk,q,e=sa(i,d,secs/2,128,seed,prog="seat",caps=caps);h=kk[0]
        if h:
            os.environ["B0"]="4";os.environ["B1"]=".3";kk,q,e=sa(i,q,secs,0,seed,prog="fast3",caps=caps)
        ok=kk[0]==0 and save(i,q,"fast.c: groups first, seats after");out.append(f"{seed}: {k[3:7]} seat faults {h} -> {kk[:7]} {'SAVED' if ok else ''}")
        if ok:d0=current(i);old=ck(d0)
    return i,out
if __name__=="__main__":
    ids=sys.argv[3:]
    with Pool(int(os.environ.get("W","1"))) as p:
        for i,o in p.imap_unordered(work,[(i,float(sys.argv[1]),range(1,int(sys.argv[2])+1)) for i in ids]):print(i,ck(zero(SCH[i]["draw"]))[2:6],*o,sep="\n   ",flush=True)

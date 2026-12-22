"""polish.py SECONDS: for every new draw: exact block order (gap, total), a pass at the takeover and sharing totals with everything above
held, then lambda2 and walking. 1 worker."""
from share import *
def pol(i,secs):
    out=[]
    for rnd in range(2):
        d=current(i);n0=key(d)[0]
        o,e=best_order(i,d);out.append("order" if key(e)[0]<n0 and save(i,e,load()[i]["how"]+"; order.c") else "")
        for sd in (1,2):
            d=current(i);caps=list(key(d)[0][0])
            k,q,x=fast(i,d,secs,0 if SCH[i]["K"]>2 else 2,sd+10*rnd,wl=.35)
            if k[0]==0:
                if SCH[i]["K"]==2:q=order(q,caps,20)
                if q and save(i,q,load()[i]["how"]+"; totals and walking"):out.append("totals/walk")
        if key(current(i))[0]==n0:break
    return out
if __name__=="__main__":
    for i in sys.argv[2:] or sorted(load()):
        a=ck(current(i));o=pol(i,float(sys.argv[1]));r=key(current(i))[0][1];print(i,a,"->",ck(current(i)),r[3],o,flush=True)

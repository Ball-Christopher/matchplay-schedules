"""last pass: exact block order, then less walking (and higher lambda2) with everything above held; W workers"""
from reorder import *
def pol(i):
    d=current(i);o,e=best_order(i,d);a=key(e)[0]<key(d)[0] and save(i,e,"order.c");s=SCH[i];caps=list(key(current(i))[0][0])
    ns=2 if s["K"]==2 else 0
    k,q,x=sa(i,current(i),2.5,32|ns,1,prog="fast4",wl=0);b=False
    if k[0]==0:b=save(i,q if s["K"]>2 else order(q,caps),"walking pass")
    k,q,x=sa(i,current(i),1.5,33,1,prog="sa");c=k[0]==0 and save(i,q,"walking pass, groups fixed")
    return i,o,"order SAVED" if a else "","walk SAVED" if b or c else ""
if __name__=="__main__":
    with Pool(int(os.environ.get("W","1"))) as p:
        for r in p.imap_unordered(pol,[i for i in SCH if SCH[i]["B"]>=5 and i not in NESTED]):print(*r,flush=True)

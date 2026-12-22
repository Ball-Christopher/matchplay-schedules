"""reorder.py [--start] [ids]: exact block order for each current draw (or the published one with --start); saves gains.
Brute-force control: --brute checks order.c against every order scored by model.succession on a small draw."""
from sweep import *
import itertools
def best_order(i,d,lim=3*10**8):
    s=SCH[i];P=[[next(p for p,g in enumerate(b) if x in g) for x in range(s["M"]*s["K"])] for b in d]
    o=subprocess.run(["nice","-n","10",H+"/order",*map(str,(s["M"],s["K"],s["B"],*gate(s),lim))],input=" ".join(str(x) for r in P for x in r),capture_output=True,text=True).stdout.strip()
    return o,[d[t] for t in map(int,o.split("|")[1].split())]
def work(a):
    i,st=a;d=zero(SCH[i]["draw"]) if st else current(i);o,e=best_order(i,d);return i,o,e,save(i,e,"order.c") if key(e)[0]<key(d)[0] else False
if __name__=="__main__":
    A=sys.argv[1:]
    if "--brute" in A:
        for i in("M4_K3_B7","M5_K4_B7","M3_K5_B7"):
            d=zero(SCH[i]["draw"]);g=gate(SCH[i]);b=min((lambda r,w:(r["succ_max"],r["succ_sum"],*model.walk_key(w)) if w["stays"]<=g[0] and w["quick_returns"]<=g[1] else (99,))(model.succession(e),model.walk(e)) for e in map(list,itertools.permutations(d)))
            print(i,b,best_order(i,d)[0])
        sys.exit()
    st="--start" in A;ids=[a for a in A if a[0]=="M"] or [i for i in SCH if SCH[i]["B"]>=5 and i not in NESTED]
    with Pool(int(os.environ.get("W","2"))) as p:
        for i,o,e,s in p.imap_unordered(work,[(i,st) for i in ids]):print(i,o,"SAVED" if s else "-",flush=True)

"""compare work/q/schemes.json (rebuilt with links/) with the library"""
import json,os
H=os.path.dirname(os.path.abspath(__file__));L=lambda p:{s["id"]:s for s in json.load(open(p))["schemes"]}
a=L(H+"/../../../qualifying/schemes.json");b=L(H+"/work/q/schemes.json");new={f[:-5] for f in os.listdir(H+"/links")}
same=lambda i:b[i]["draw"]==json.load(open(f"{H}/links/{i}.json"))["draw"]
print("files",len(new),"picked",sum(same(i) for i in new),"not picked",[i for i in new if not same(i)],"other draws changed",[i for i in a if i not in new and a[i]["draw"]!=b[i]["draw"]])
print("type changes",[(i,a[i]["type"],b[i]["type"]) for i in a if a[i]["type"]!=b[i]["type"]],"optimal flags lost",[i for i in a if a[i]["optimal"] and not b[i]["optimal"]])

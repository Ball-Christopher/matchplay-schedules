"""Collect the best two-block matrices (label on the enum2 lists; k2.py for ten pairs of 2) into work/two.json."""
import subprocess,os,json
H=os.path.dirname(os.path.abspath(__file__));o={"M10_K2_B2":[6,12,24,33,3,768,528,96,192,384]}
for f in sorted(os.listdir(H+"/work")):
    if f.startswith("e_") and f!="e_10_2.txt" and os.path.getsize(H+"/work/"+f):
        M,K=f[2:-4].split("_");r=subprocess.run([H+"/label",M],stdin=open(H+"/work/"+f),capture_output=True,text=True).stdout
        a,b=r.split("|");o[f"M{M}_K{K}_B2"]=[int(x) for x in b.split()];print(M,K,"longest, total:",a)
json.dump(o,open(H+"/work/two.json","w"))

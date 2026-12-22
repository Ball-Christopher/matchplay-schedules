"""Turning draws (sym.c) for every multi-block draw, at the targets ladder.py reached and tighter ones."""
import subprocess,os,re,json
H=os.path.dirname(os.path.abspath(__file__));W=H+"/work/";os.environ["VECLIB_MAXIMUM_THREADS"]="1"
#      id          lo hi  [(S,H)...]
Z={"M10_K4_B4":(5,6,[(1,3),(2,2),(2,3)]),"M8_K4_B4":(6,7,[(1,3),(2,2),(2,3)]),"M10_K5_B3":(3,4,[(1,2),(1,3)]),"M8_K3_B4":(5,6,[(1,3),(2,2),(2,3)]),
   "M9_K2_B4":(3,3,[(1,2),(1,3),(2,2)]),"M10_K2_B4":(2,3,[(1,2)]),"M10_K3_B3":(2,2,[(1,2)]),"M6_K4_B3":(4,5,[(1,2),(1,3),(2,2),(2,3)]),
   "M10_K2_B3":(1,2,[(1,1),(1,2)]),"M8_K2_B3":(1,2,[(1,1),(1,2)]),"M6_K2_B3":(2,3,[(1,2),(1,3)]),"M10_K4_B3":(2,3,[(1,2)])}
out=open(W+"sym.txt","a")
for i,(lo,hi,sh) in Z.items():
    M,K,B=[int(t[1:]) for t in i.split("_")]
    for S,Hh in sh:
        ok=False
        for s in [d for d in range(1,M) if M%d==0]:
            r=subprocess.run([H+"/sym"]+[str(x) for x in (M,K,B,7,12 if s==1 else 22,lo,hi,S,Hh,s)],capture_output=True,text=True).stdout
            h,P=r.split("|");h=h.split();ok|=h[0]=="0";print(i,"S",S,"H",Hh,"turn",s,"viol",h[0],"sum",h[1],"over",h[2],"lam",h[3],"|",P.strip(),file=out,flush=True)
        if ok:break

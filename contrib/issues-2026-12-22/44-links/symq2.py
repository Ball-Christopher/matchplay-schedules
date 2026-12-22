"""Longer turning searches where symq.py was short of restarts."""
import subprocess,os
H=os.path.dirname(os.path.abspath(__file__));os.environ["VECLIB_MAXIMUM_THREADS"]="1"
Q=[(6,4,3,4,5,2,2,3,60),(6,4,3,4,5,2,3,3,40),(10,5,3,3,4,1,2,2,110),(10,4,4,5,6,2,2,2,110),(10,5,3,3,4,1,3,2,90),(8,4,4,6,7,2,3,2,80),(8,4,4,6,7,2,2,2,60),(8,3,4,5,6,1,3,2,60),(8,3,4,5,6,2,2,2,60),(9,2,4,3,3,1,2,3,40),(10,2,4,2,3,1,2,2,50),(10,4,3,2,3,1,2,2,50)]
for M,K,B,lo,hi,S,Hh,s,t in Q:
    h,P=subprocess.run([H+"/sym"]+[str(x) for x in (M,K,B,23,t,lo,hi,S,Hh,s)],capture_output=True,text=True).stdout.split("|");h=h.split()
    print(f"M{M}_K{K}_B{B}","S",S,"H",Hh,"turn",s,"viol",h[0],"sum",h[1],"over",h[2],"lam",h[3],"|",P.strip(),file=open(H+"/work/sym.txt","a"),flush=True)

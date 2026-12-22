"""Every action of Z4 and Z2^2 that passes the involution counts (sweep.py), finished with grpb. usage: sweep4.py seconds out.txt"""
import sys,subprocess,ast
for name in ('Z4','Z2^2'):
    r=subprocess.run([sys.executable,'sweep.py',name,'1','x','list'],capture_output=True,text=True,check=True).stdout.split('\n');jobs=ast.literal_eval(r[1]);print(r[0],flush=True)
    for p,w in jobs:
        a=[','.join(map(str,x)) for x in (p,w)];g=subprocess.run([sys.executable,'G.py',name,*a],capture_output=True,text=True,check=True).stdout
        r=subprocess.run(['nice','-n','10','./grpb','100000','run','0','1',sys.argv[1],sys.argv[2]],input=g,capture_output=True,text=True)
        print(name,*a,'exit',r.returncode,r.stdout.strip().replace('\n',' '),flush=True)
print('SWEEP END')

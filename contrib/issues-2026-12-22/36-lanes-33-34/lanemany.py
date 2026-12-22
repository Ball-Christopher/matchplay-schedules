"""complete lane search on every different cover (up to renaming) in a file. usage: lanemany.py layout file prefix ; skips certificates already in certs.txt"""
import sys,os,json,subprocess,hashlib,collections
import pynauty
name,mf,pre=sys.argv[1:4];os.environ['V']=name[:2]
import layout
def cert(V,W):
    adj={};k=V;gs=[]
    for w in W:
        for g in w:adj[k]=[p-1 for p in g];gs.append(k);k+=1
    q=V;wk=[]
    for w in W:adj[k]=list(range(q,q+len(w)));q+=len(w);wk.append(k);k+=1
    return hashlib.sha1(pynauty.certificate(pynauty.Graph(k,adjacency_dict=adj,vertex_coloring=[set(range(V)),set(gs),set(wk)]))).hexdigest()
done=set(open('certs.txt').read().split()) if os.path.exists('certs.txt') else set()
n=len(json.load(open(f'cfgs/{name}.json'))['reps']);L=open(mf).read().split('\n');k=0
for i in range(0,len(L)//n*n,n):
    open('tmp_l'+pre,'w').write('\n'.join(L[i:i+n])+'\n');W=layout.expand(name,'tmp_l'+pre);W.sort(key=lambda w:-len(w));c=cert(layout.N,W)
    if c in done:continue
    done.add(c);open('certs.txt','a').write(c+'\n');f=f's/{pre}_{c[:6]}.txt'
    open(f,'w').write(f'{layout.N} 9 12\n'+''.join(f"{len(w)} "+' '.join(f"{len(g)} "+' '.join(map(str,g)) for g in w)+'\n' for w in W))
    print(f,subprocess.run(['./col',f,'1'],capture_output=True,text=True).stdout.split('\n')[-2][22:60],subprocess.run(['./lan',f,'1','4','0.45','0.2','20','-1'],capture_output=True,text=True).stdout.strip()[-60:],flush=True);k+=1
print(k,'new')

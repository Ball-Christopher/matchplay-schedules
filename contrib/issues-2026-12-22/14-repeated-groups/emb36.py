"""collect F embeddings: tmp/f36_T_... with their types -> tmp/emb36 (slots of F, names of slots); tmp/r1_36 = round 1's trios"""
import json,glob,re
src=open('ftypes36.py').read().split("E=lambda")[0].replace("random.seed(int(sys.argv[1]))","random.seed(5)"); exec(src)
one=json.load(open('../05-pattern-lanes-trios/v36.json'))['weeks']; open('tmp/r1_36','w').write('\n'.join(' '.join(map(str,w[i:i+3])) for w in one for i in range(0,36,3)))
ty={3:((3,3,2,0),(0,3,3,2)),8:((0,4,6,0),(3,4,6,0)),13:((1,3,2,6),(0,3,6,5))}
out=[]
for f in sorted(glob.glob('tmp/f36_*')):
    t=int(f.split('_')[1]); W=json.load(open(f)); F=[week(*x) for x in ty[t]]; m={}
    for w in range(2):
        for a,b in zip(F[w],W[35+w]): assert m.setdefault(a,b)==b
    assert len(m)==36; out.append([x-1 for w in F for x in w]+[m[i] for i in range(1,37)])
open('tmp/emb36','w').write('\n'.join(' '.join(map(str,o)) for o in out)+'\n'); print(len(out))

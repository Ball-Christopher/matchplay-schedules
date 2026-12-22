"""six.py V OUT ORDER [SRC.json] : round 1 = new vV, round 2 = SRC (default the same round) with its patterns in ORDER; limits all 0 except running lane gap"""
import json,sys,os
v=int(sys.argv[1]);D='../05-pattern-lanes-trios/';d=json.load(open(D+f'v{v}.json'));s=json.load(open(sys.argv[4])) if len(sys.argv)>4 else d
W=d['weeks'];n=v-1;B=d['blocks'];b=s['blocks'];st=[sum(b[:i]) for i in range(len(b))];o=list(map(int,sys.argv[3]));R=[w for i in o for w in s['weeks'][st[i]:st[i]+b[i]]]
bl=[i for i,x in enumerate(B+[b[i] for i in o]) for _ in range(x)]
gap=os.environ.get('GAPLIM','2')
open(sys.argv[2],'w').write('\n'.join([f'{v} {v//3} {n} '+' '.join(map(str,bl))]+[' '.join(map(str,w)) for w in W+R]+[f'0 0 0 0 {gap} 2 0 0 0 0 0'])+'\n')

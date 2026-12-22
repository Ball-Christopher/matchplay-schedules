"""w2p.py REF OUT WEEKS.json : problem file with REF's header and limits and these weeks"""
import json,sys
L=open(sys.argv[1]).read().strip().split('\n'); W=json.load(open(sys.argv[3])); open(sys.argv[2],'w').write('\n'.join([L[0]]+[' '.join(map(str,w)) for w in W]+[L[-1]])+'\n')

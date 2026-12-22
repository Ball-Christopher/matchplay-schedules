import sys
k=False
for l in sys.stdin:
    if l.startswith('case'): k=l.split()[1] in sys.argv[1:]
    if k: print(l,end='')

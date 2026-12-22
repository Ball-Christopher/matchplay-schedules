one () {
	python3 cyc.py $1 $2 $3 $4 $5 | python3 -c "
import sys
k=False
for l in sys.stdin:
    if l.startswith('case'): k=any(l.split()[1]==x for x in sys.argv[1:])
    if k: print(l,end='')" ${@:6}
}

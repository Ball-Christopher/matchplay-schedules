"""Round lines -> 35 lines of 36 for dp (ROUND=1)."""
import sys
from expand import expand
for l in open(sys.argv[1]):
    for w in expand(l)[1]: print(*[p for g in w for p in g])

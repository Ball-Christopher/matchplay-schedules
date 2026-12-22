"""Pick rounds by (off, stay, opp) from ALL and its dp log: picks.py ALL LOG "expr" OUT"""
import sys
L=open(sys.argv[1]).readlines(); D=[l.split() for l in open(sys.argv[2])]; f=eval('lambda o,s,c:'+sys.argv[3])
open(sys.argv[4],'w').writelines(l for l,d in zip(L,D) if f(int(l.split('|')[0]),int(d[3]),int(d[5])))

"""Make hybrid_anneal.c from lanecover.c: lanes ignored, every bowler needs the mix a2/a3/a4."""
import re, sys
t = open('lanecover.c').read()
t = t.replace('static int unc,lan;', 'static int unc,lan,want[5],h[MV][5];')
t = re.sub(r'static inline void vis\(.*?\n', 'static int curw;\nstatic inline void vis2(int P,int k,int d){int o=abs(h[P][k]-want[k]);h[P][k]+=d;lan+=abs(h[P][k]-want[k])-o;}\n', t)
t = t.replace('vis(P,A,-1);vis(P,B,1);vis(Q,B,-1);vis(Q,A,1);', 'int sa=sz[w][A],sb=sz[w][B];if(sa!=sb){vis2(P,sa,-1);vis2(P,sb,1);vis2(Q,sb,-1);vis2(Q,sa,1);}')
t = re.sub(r'static void swapl.*?int main', 'int main', t, flags=re.S)
t = t.replace('if(rnd()%16==0){swapl(w,A,B);int d=unc+lan-o;if(d>0&&ur()>=exp(-d/T))swapl(w,A,B);}\n      else', '')
t = t.replace('for(int i=0;i<v;i++)for(int L=0;L<n;L++)lan+=f(0);', 'memset(h,0,sizeof h);lan=v*(want[2]+want[3]+want[4]);').replace('vis(P,L,1)', 'vis2(P,sz[w][L],1)')
t = t.replace('int want=atoi(a[6])', 'int nw=atoi(a[6]);sscanf(a[7],"%d-%d-%d",want+2,want+3,want+4);int').replace('int got=0', 'got=0').replace('got<want', 'got<nw').replace('int,got=0', 'int got=0')
open('hybrid_anneal.c', 'w').write(t)

// For every 9-week pattern on stdin and every symmetry mu of order 3 (on couple classes) with P, mu P, mu^2 P missing disjoint
// classes: look for the 8-week pattern that completes the season with perfect lanes everywhere.
// usage: mujoin L|H < patterns    L: lane[36] per line; H: hweek output
#include "p4find.hpp"
int main(int c,char**v){init();initP4();bool HF=v[1][0]=='H';
 // self test: covers of random perfect 8-week patterns must be found again
 struct Pm{Sym y;array<unsigned char,70>o;};vector<Pm> mus;unordered_set<string> sn;allsym([&](const Sym&y){Pm m;m.y=y;for(int o=0;o<70;o++)m.o[o]=idp[y.f(rp[o][0])][y.f(rp[o][1])];bool id=1,o3=1;for(int o=0;o<70;o++){id&=m.o[o]==o;o3&=m.o[m.o[m.o[o]]]==o;}if(o3&&!id&&sn.insert(string((char*)m.o.data(),70)).second)mus.push_back(m);});
 fprintf(stderr,"foursome types %zu, order-3 symmetries %zu\n",allK.size(),mus.size());
 if(c>2){int n=0;u64 a,b;FILE*f=fopen(v[2],"r");int k=0;while(fscanf(f,"%llu %llu",&a,&b)==2){k++;n+=findP4(((u128)a<<64)|b);}fprintf(stderr,"control: %d of %d known perfect covers found\n",n,k);}
 char*l=0;size_t z=0;long pat=0,trip=0,cov=0,nodes=0,sp=0,wk=0,found=0;unordered_set<u128,H128> seen,seenM;
 while(getline(&l,&z,stdin)>0){pat++;char*p=l;u128 u=0;if(HF){for(int i=0;i<4;i++)strtol(p,&p,10);for(int k=0;k<9;k++){strtol(p,&p,10);int q[4];for(int&x:q)x=strtol(p,&p,10);for(int i=0;i<4;i++)for(int j=0;j<i;j++)u|=bit(idp[q[i]][q[j]]);}}else{int L[36];for(int&x:L)x=strtol(p,&p,10);u=ALL&~missing(L);}
  u128 M=ALL&~u;if(pc(M)!=16||!seenM.insert(M).second)continue;
  for(auto&m:mus){u128 a=0,b=0;bool ok=1;for(u128 x=M;x;x&=x-1){int o=m.o[ctz(x)];if(M>>o&1){ok=0;break;}a|=bit(o);}if(!ok)continue;for(u128 x=a;x;x&=x-1)b|=bit(m.o[ctz(x)]);if(b&(a|M))continue;trip++;u128 C=M|a|b;if(!seen.insert(C).second)continue;cov++;pn=psol=pwk=0;if(getenv("DIAG")){int fx=0;for(int o=0;o<70;o++)fx+=m.o[o]==o;fprintf(stderr,"mu g%d pi%d%d%d%d fixed %d purecover %d mixed",m.y.g,m.y.pi[0],m.y.pi[1],m.y.pi[2],m.y.pi[3],fx,pc(C&65535));for(int i=0;i<6;i++)fprintf(stderr," %d",pc(C>>(16+9*i)&511));}bool r=findP4(C);if(getenv("DIAG")){fprintf(stderr," splits %ld types",psol);if(psol)for(int i=0;i<8;i++)fprintf(stderr," %d%d%d%d",sel[i].p[0]/9,sel[i].p[1]/9,sel[i].p[2]/9,sel[i].p[3]/9);fprintf(stderr,"\n");}nodes+=pn;sp+=psol;wk+=pwk;
   if(r){found++;printf("%d %d %d %d %d %d %d %d %d |%s | %s",m.y.g,m.y.pi[0],m.y.pi[1],m.y.pi[2],m.y.pi[3],m.y.c[0],m.y.c[1],m.y.c[2],m.y.c[3],pout.c_str(),l);fflush(stdout);}}
  if(pat%50==0)fprintf(stderr,"patterns %ld (%zu missing sets) triples %ld covers %ld nodes %ld splits %ld in weeks %ld PERFECT %ld\n",pat,seenM.size(),trip,cov,nodes,sp,wk,found);}
 if(getenv("DIAG")){for(int i=0;i<9;i++)fprintf(stderr,"T%d:%ld ",i,diagT[i]);for(int i=0;i<60;i++)if(diagH[i])fprintf(stderr,"h%d:%ld ",i,diagH[i]);fprintf(stderr,"\n");}
 fprintf(stderr,"patterns %ld (%zu missing sets) triples %ld covers %ld nodes %ld splits %ld in weeks %ld PERFECT %ld\n",pat,seenM.size(),trip,cov,nodes,sp,wk,found);}

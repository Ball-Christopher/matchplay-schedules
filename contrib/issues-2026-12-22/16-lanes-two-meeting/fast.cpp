/* polish.cpp with every score updated incrementally: only the bowlers a move touches are looked at. Many short restarts from exact starts.
   usage: fast roundA roundB starts.txt seed restarts iterations WS WR WG [T0 T1]   (starts: lanes of all groups, then the renaming; or
   without a renaming one is found by random matching). Prints BEST lines like polish; checks the running score against a full recount. */
#include "lay.h"
#include <unordered_set>
#include <string>
int v,n,W,RA;double WS,WR,WG;Round R[2];
struct Grp{int s,p[4];};static vector<Grp> g[64];static vector<int> of[64]; /* of[slot]: (week<<8|group) in round 2 */
struct St{int8_t l[64][16];int ord[64],pos[64],pm[64],inv[64];} s;static int8_t at[66][64];static int c[2][64][16];int S,Q,X,Mv;unordered_set<uint64_t> big;int ps[64],pr[2][64];
inline int dcount(int r,int b,int a,int d){int*q=c[r][b],*o=c[!r][b];int e;S-=ps[q[a]+o[a]]+ps[q[d]+o[d]];Q-=pr[r][q[a]]+pr[r][q[d]];q[a]--;q[d]++;S+=ps[q[a]+o[a]]+ps[q[d]+o[d]];Q+=pr[r][q[a]]+pr[r][q[d]];return 0;}
inline void setat(int t,int b,int x){Mv-=(at[t][b]==at[t+1][b])+(at[t][b]==at[t+2][b]);/* at is shifted by one */at[t+1][b]=x;Mv+=(at[t][b]==x)+(at[t+2][b]==x);}
inline void movg(int w,int i,int x){int r=w>=RA,a=s.l[w][i],t=s.pos[w];for(int j=0;j<g[w][i].s;j++){int b=g[w][i].p[j];if(r)b=s.pm[b];dcount(r,b,a,x);int o=at[t+1][b];Mv+=(at[t][b]==x)+(at[t+2][b]==x)-(at[t][b]==o)-(at[t+2][b]==o);at[t+1][b]=x;}s.l[w][i]=x;}
int rep(int w,int i){uint64_t m=0;for(int j=0;j<g[w][i].s;j++)m|=1ULL<<s.pm[g[w][i].p[j]];return big.count(m)?(g[w][i].s>2?3:1):0;}
void full(int&S,int&Q,int&X,int&M,bool store){static int k[2][64][16];static int8_t A[66][64];memset(k,0,sizeof k);memset(A,-1,sizeof A);memset(A[W+1],-2,64);memset(A[0],-2,64);S=Q=X=M=0;for(int w=0;w<W;w++){int r=w>=RA;for(size_t i=0;i<g[w].size();i++){if(r)X+=rep(w,i);for(int j=0;j<g[w][i].s;j++){int b=g[w][i].p[j];if(r)b=s.pm[b];k[r][b][s.l[w][i]]++;A[s.pos[w]+1][b]=s.l[w][i];}}}
  for(int b=0;b<v;b++)for(int x=0;x<n;x++){S+=ps[k[0][b][x]+k[1][b][x]];Q+=pr[0][k[0][b][x]]+pr[1][k[1][b][x]];}for(int t=1;t<W;t++)for(int b=0;b<v;b++)M+=A[t][b]==A[t+1][b];if(store){memcpy(c,k,sizeof k);memcpy(at,A,sizeof A);}}
inline double cost(){return WS*S+WR*Q+WG*X+Mv;}
void wkswap(int a,int b){ /* positions */if(a>b)swap(a,b);auto pair=[&](int t){int m=0;for(int x=0;x<v;x++)m+=at[t][x]==at[t+1][x];return m;};int ts[4]={a,a+1,b,b+1},m=0;for(int i=0;i<4;i++)if(!(i==2&&b==a+1))m-=pair(ts[i]);int8_t t[64];memcpy(t,at[a+1],64);memcpy(at[a+1],at[b+1],64);memcpy(at[b+1],t,64);for(int i=0;i<4;i++)if(!(i==2&&b==a+1))m+=pair(ts[i]);Mv+=m;swap(s.ord[a],s.ord[b]);s.pos[s.ord[a]]=a;s.pos[s.ord[b]]=b;}
void names(int x,int y){int a=s.pm[x],b=s.pm[y];for(int z:of[x])X-=rep(z>>8,z&255);for(int z:of[y]){bool d=false;for(int j=0;j<g[z>>8][z&255].s;j++)d|=g[z>>8][z&255].p[j]==x;if(!d)X-=rep(z>>8,z&255);}
  swap(s.pm[x],s.pm[y]);for(int z:of[x])X+=rep(z>>8,z&255);for(int z:of[y]){bool d=false;for(int j=0;j<g[z>>8][z&255].s;j++)d|=g[z>>8][z&255].p[j]==x;if(!d)X+=rep(z>>8,z&255);}
  for(int l=0;l<n;l++){S-=ps[c[0][a][l]+c[1][a][l]]+ps[c[0][b][l]+c[1][b][l]];swap(c[1][a][l],c[1][b][l]);S+=ps[c[0][a][l]+c[1][a][l]]+ps[c[0][b][l]+c[1][b][l]];}
  Mv-=(at[RA][a]==at[RA+1][a])+(at[RA][b]==at[RA+1][b]);for(int t=RA+1;t<=W;t++)swap(at[t][a],at[t][b]);Mv+=(at[RA][a]==at[RA+1][a])+(at[RA][b]==at[RA+1][b]);}
int main(int ac,char**av){R[0].read(av[1]);R[1].read(av[2]);v=R[0].v;n=R[0].n;RA=R[0].W;W=RA+R[1].W;rs^=(atoll(av[4])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)rnd();int RS=atoi(av[5]);long IT=atol(av[6]);WS=atof(av[7]);WR=atof(av[8]);WG=atof(av[9]);int RM=getenv("RM")?atoi(getenv("RM")):99; /* skip starts with more repeats */double T0=ac>10?atof(av[10]):1,T1=ac>11?atof(av[11]):.15;
  auto pn=[&](int N,int x){int l=N/n,h=(N+n-1)/n;return x<l?l-x:x>h?x-h:0;};for(int x=0;x<64;x++){ps[x]=pn(W,x);pr[0][x]=pn(RA,x);pr[1][x]=pn(W-RA,x);}
  for(int w=0;w<W;w++){auto&z=w<RA?R[0].g[w]:R[1].g[w-RA];for(size_t i=0;i<z.size();i++){Grp q;q.s=z[i].s;uint64_t m=0;for(int j=0;j<q.s;j++){q.p[j]=z[i].p[j];m|=1ULL<<q.p[j];if(w>=RA)of[q.p[j]].push_back(w<<8|i);}g[w].push_back(q);if(w<RA)big.insert(m);}}
  vector<vector<int>> A;FILE*f=fopen(av[3],"r");static char buf[1<<16];while(fgets(buf,sizeof buf,f)){vector<int> x;char*p=buf,*q;for(;;){long z=strtol(p,&q,10);if(q==p)break;x.push_back(z);p=q;}A.push_back(x);}size_t ng=0;for(int w=0;w<W;w++)ng+=g[w].size();
  double best=1e9;long acc=0,tot=0,ok=0;clock_t t0=clock();int hist[400]={0};
  for(int z=0;z<RS;z++){auto&a=A[rnd()%A.size()];size_t k=0;for(int w=0;w<W;w++){s.ord[w]=s.pos[w]=w;for(size_t i=0;i<g[w].size();i++)s.l[w][i]=a[k++];}for(int i=0;i<v;i++)s.pm[i]=i;full(S,Q,X,Mv,true);
    if(k<a.size())for(int i=0;i<v;i++)s.pm[i]=a[k++];else{vector<vector<int>> e(v);for(int q=0;q<v;q++)for(int b=0;b<v;b++){bool y=true;for(int x=0;x<n;x++)y&=!ps[c[0][b][x]+c[1][q][x]];if(y)e[q].push_back(b);}int own[64],bx=999;int bp[64];for(int tr=0;tr<100&&bx;tr++){memset(own,-1,sizeof own);struct D{static bool go(int q,vector<vector<int>>&e,int*own,uint64_t&u){for(int i=e[q].size()-1;i>0;i--)swap(e[q][i],e[q][rnd()%(i+1)]);for(int b:e[q]){if(u>>b&1)continue;u|=1ULL<<b;if(own[b]<0||go(own[b],e,own,u)){own[b]=q;return true;}}return false;}};bool y=true;for(int q=0;q<v&&y;q++){uint64_t u=0;y=D::go(q,e,own,u);}if(!y)break;for(int b=0;b<v;b++)s.pm[own[b]]=b;int m=0;for(int w=RA;w<W;w++)for(size_t i=0;i<g[w].size();i++)m+=rep(w,i);if(m<bx){bx=m;memcpy(bp,s.pm,sizeof bp);}}if(bx==999||bx>RM){z--;continue;}memcpy(s.pm,bp,sizeof bp);}
    full(S,Q,X,Mv,true);double C=cost(),rb=1e9;St bs=s;int B[4];double T=T0;const double lim[2]={0,0};
    for(long it=0;it<IT;it++){if(!(it&255))T=T0*pow(T1/T0,(double)it/IT);double u=ur();double th=C-T*log(ur()+1e-12);tot++;
      if(u<.1){int r=rnd()&1,o=r?RA:0,m=r?W-RA:RA,a=o+rnd()%m,b=o+rnd()%m;if(a==b)continue;wkswap(a,b);double e=cost();if(e<=th)C=e,acc++;else wkswap(a,b);}
      else if(u<.35){int a=rnd()%v,b=rnd()%v;if(a==b)continue;names(a,b);double e=cost();if(e<=th)C=e,acc++;else names(a,b);}
      else{int w=rnd()%W;auto&G=g[w];int K=G.size();if(u<.8){int a=rnd()%n,b=rnd()%n;if(a==b)continue;for(int i=0;i<K;i++){if(s.l[w][i]==a)movg(w,i,b);else if(s.l[w][i]==b)movg(w,i,a);}double e=cost();if(e<=th)C=e,acc++;else for(int i=0;i<K;i++){if(s.l[w][i]==a)movg(w,i,b);else if(s.l[w][i]==b)movg(w,i,a);}}
        else{int x=rnd()%K,y=rnd()%K;if(G[x].s!=2||G[y].s!=2||s.l[w][x]==s.l[w][y])continue;int a=s.l[w][x],b=s.l[w][y];movg(w,x,b);movg(w,y,a);double e=cost();if(e<=th)C=e,acc++;else{movg(w,x,a);movg(w,y,b);}}}
      double key=C+1000*(S>0);if(key<rb-1e-9){rb=key;bs=s;B[0]=S;B[1]=Q;B[2]=X;B[3]=Mv;if(!S&&!Q&&!X&&!Mv)break;}}
    int a1,b1,c1,d1;full(a1,b1,c1,d1,false);if(a1!=S||b1!=Q||c1!=X||d1!=Mv){printf("DRIFT %d %d %d %d / %d %d %d %d\n",S,Q,X,Mv,a1,b1,c1,d1);return 1;}
    if(!B[0]&&!B[1]&&!B[2])ok++,hist[min(B[3],399)]++;if(rb<best){best=rb;printf("BEST %d %d %d %d |",B[0],B[1],B[2],B[3]);for(int t=0;t<W;t++)printf(" %d",bs.ord[t]);printf(" |");for(int w=0;w<W;w++)for(size_t i=0;i<g[w].size();i++)printf(" %d",bs.l[w][i]);printf(" |");for(int i=0;i<v;i++)printf(" %d",bs.pm[i]);printf("\n");fflush(stdout);if(!rb)break;}}
  fprintf(stderr,"moves %ld, %.2f million/s, accepted %.1f%%; perfect-lane restarts %ld, same-lane moves:",tot,tot/((clock()-t0)/1e6)/1e6,100.*acc/tot,ok);for(int i=0;i<400;i++)if(hist[i])fprintf(stderr," %d:%d",i,hist[i]);fprintf(stderr,"\n");}

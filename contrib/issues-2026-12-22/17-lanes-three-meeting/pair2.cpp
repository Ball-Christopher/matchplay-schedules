/* Joint search for large seasons. Moves: rename two bowlers of a class in a round; swap two lane pairs in all weeks of a round; and the
   two-lane move: for two lane pairs a,b of one round, score every one of the 2^(weeks-1) ways to swap them week by week (Gray code,
   one table look-up per bowler moved) and draw one with Boltzmann weights. A plain one-week swap moves 8 bowlers at once and is
   almost always refused. This did NOT work better: from random starts it stops at 7-12 visits out per round for 37 and 38. Kept as a record.
   usage: pair2 seed sweeps restarts < in   (in, output: as lanes3.cpp)   env POOL=1: random starts, print every exact layout found; WS WR (integers) T0 T1 REN (renames per two-lane move) */
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <ctime>
using namespace std;
static uint64_t rs;static inline unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);}static inline double ur(){return (rnd()&0xffffff)/16777216.0;}
struct G{int s,p[4];};int v,n,L,W,RW[4],st[5],cls[4][64],slo,shi,rlo[4],rhi[4],WS,WR;vector<G> g[64];vector<int> l[64];int nm[4][64];/* slot->name */int sl[4][64];
int S[64][12],Q[4][64][12];/* by name; by slot */double ET[4096];static unsigned short cc[1<<15];
static inline int ex(int x,int a,int b){return x<a?a-x:x>b?x-b:0;}static inline int es(int x){return WS*ex(x,slo,shi);}static inline int er(int r,int x){return WR*ex(x,rlo[r],rhi[r]);}
void count(){memset(S,0,sizeof S);memset(Q,0,sizeof Q);for(int r=0;r<L;r++)for(int w=st[r];w<st[r+1];w++)for(size_t i=0;i<g[w].size();i++)for(int j=0;j<g[w][i].s;j++){int s=g[w][i].p[j];Q[r][s][l[w][i]]++;S[nm[r][s]][l[w][i]]++;}}
int season(){int e=0;for(int b=0;b<v;b++)for(int x=0;x<n;x++)e+=ex(S[b][x],slo,shi);return e;}int rounds(){int e=0;for(int r=0;r<L;r++)for(int b=0;b<v;b++)for(int x=0;x<n;x++)e+=ex(Q[r][b][x],rlo[r],rhi[r]);return e;}
int off(){int o=0;for(int b=0;b<v;b++){int e=0;for(int x=0;x<n;x++)e+=ex(S[b][x],slo,shi);o+=e>0;}return o;}
int F[64][33];
int two(int r,int a,int b){ /* returns the change of cost */
  int R=RW[r],cur[64];for(int s=0;s<v;s++){int x=Q[r][s][a],y=Q[r][s][b],m=x+y,N=nm[r][s],sa=S[N][a]-x,sb=S[N][b]-y;cur[s]=x;for(int c=0;c<=m;c++)F[s][c]=es(sa+c)+es(sb+m-c)+er(r,c)+er(r,m-c);}
  static int ls[16][8],ns[16],sg[16][8];for(int k=0;k<R;k++){ns[k]=0;int w=st[r]+k;for(size_t i=0;i<g[w].size();i++)if(l[w][i]==a||l[w][i]==b)for(int j=0;j<g[w][i].s;j++){ls[k][ns[k]]=g[w][i].p[j];sg[k][ns[k]++]=l[w][i]==a?-1:1;}}
  int C0=0;for(int s=0;s<v;s++)C0+=F[s][cur[s]];int C=C0,mn=C0;cc[0]=C;unsigned M=1u<<(R-1);
  for(unsigned i=1;i<M;i++){int k=__builtin_ctz(i);int*p=ls[k],*q=sg[k];for(int j=0;j<ns[k];j++){int s=p[j];C-=F[s][cur[s]];cur[s]+=q[j];C+=F[s][cur[s]];q[j]=-q[j];}cc[i]=C;if(C<mn)mn=C;}
  double z=0;for(unsigned i=0;i<M;i++)z+=ET[cc[i]-mn];double u=ur()*z;unsigned i=0;for(;i+1<M;i++){u-=ET[cc[i]-mn];if(u<0)break;}
  unsigned mask=i^(i>>1);for(int k=0;k<R;k++)if(mask>>k&1){int w=st[r]+k;for(size_t j=0;j<g[w].size();j++){int x=l[w][j];if(x!=a&&x!=b)continue;int y=x==a?b:a;l[w][j]=y;for(int t=0;t<g[w][j].s;t++){int s=g[w][j].p[t];Q[r][s][x]--;Q[r][s][y]++;S[nm[r][s]][x]--;S[nm[r][s]][y]++;}}}
  return cc[i]-C0;}
int main(int ac,char**a){rs=88172645463325252ULL^((strtoull(a[1],0,10)+1)*0x9E3779B97F4A7C15ULL);for(int i=0;i<20;i++)rnd();long SW=atol(a[2]);int RS=atoi(a[3]);auto E=[](const char*k,double d){const char*s=getenv(k);return s?atof(s):d;};
  WS=E("WS",2);WR=E("WR",1);double T0=E("T0",2),T1=E("T1",.4);bool POOL=E("POOL",0)>0;int REN=E("REN",300);
  if(scanf("%d %d %d",&v,&n,&L)!=3)return 1;for(int r=0;r<L;r++){scanf("%d",RW+r);st[r+1]=st[r]+RW[r];rlo[r]=RW[r]/n;rhi[r]=(RW[r]+n-1)/n;}W=st[L];slo=W/n;shi=(W+n-1)/n;
  for(int w=0;w<W;w++){int K;scanf("%d",&K);while(K--){int x;G q;scanf("%d %d",&x,&q.s);for(int i=0;i<q.s;i++)scanf("%d",q.p+i);g[w].push_back(q);l[w].push_back(x);}}for(int r=0;r<L;r++)for(int i=0;i<v;i++)scanf("%d",&cls[r][i]);
  vector<int> L0[64];for(int w=0;w<W;w++)L0[w]=l[w];int all=1<<20;clock_t t0=clock();
  for(int z=0;z<RS;z++){for(int w=0;w<W;w++){l[w]=L0[w];if(POOL){int p[12];for(int i=0;i<n;i++)p[i]=i;for(int i=n-1;i;i--)swap(p[i],p[rnd()%(i+1)]);for(int&x:l[w])x=p[x];}}for(int r=0;r<L;r++)for(int i=0;i<v;i++)nm[r][i]=i;count();int C=WS*season()+WR*rounds(),B=1<<20,bs=0,br=0;long moved=0,ra=0,rt=0;
    if(!z)fprintf(stderr,"start: season out %d, rounds out %d\n",season(),rounds());
    for(long it=0;it<SW;it++){double T=T0*pow(T1/T0,(double)it/SW);if(it%64==0)for(int i=0;i<4096;i++)ET[i]=exp(-i/T);
      int r=rnd()%L,x=rnd()%n,y=rnd()%n;if(x!=y){int d=two(r,x,y);C+=d;moved+=d!=0;}
      for(int k=0;k<REN;k++){int r=rnd()%L,p=rnd()%v,q=rnd()%v;if(p==q||cls[r][p]!=cls[r][q])continue;int d=0,*sp=S[nm[r][p]],*sq=S[nm[r][q]],*cp=Q[r][p],*cq=Q[r][q];for(int u=0;u<n;u++){int e=cq[u]-cp[u];if(e)d+=es(sp[u]+e)-es(sp[u])+es(sq[u]-e)-es(sq[u]);}
        rt++;if(d<=0||ur()<ET[min(d,4095)]){ra++;C+=d;for(int u=0;u<n;u++){int e=cq[u]-cp[u];sp[u]+=e;sq[u]-=e;}swap(nm[r][p],nm[r][q]);}}
      if(C<B){B=C;bs=season();br=rounds();if(POOL&&!B){printf("LAY");for(int w=0;w<W;w++)for(int x:l[w])printf(" %d",x);printf("\n");fflush(stdout);}else if(!POOL&&B<all){all=B;printf("BEST %d %d %d %d 0 0 |",B,bs,off(),br);for(int t=0;t<W;t++)printf(" %d",t);printf(" |");for(int w=0;w<W;w++)for(int x:l[w])printf(" %d",x);printf(" |");for(int r=0;r<L;r++)for(int i=0;i<v;i++)printf(" %d",nm[r][i]);printf("\n");fflush(stdout);}if(!B)break;}}
    fprintf(stderr,"run %d best %d: season out %d rounds out %d; end %d; two-lane moves changing cost %.2f, renames taken %.3f, %.0f s cpu\n",z,B,bs,br,C,moved/(double)SW,ra/(double)max(rt,1L),(double)(clock()-t0)/CLOCKS_PER_SEC);if(!all&&!POOL)break;}
}

// Annealer on the quotient by Z_m (m prime). Reads a problem from stdin (see qanneal.py). Weeks keep their shape and their
// own symmetry; moves swap two bowlers (with all their images). cost = sum (cover-target)^2/unit + mix penalty.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <time.h>
#include <stdint.h>
#define V 48
static uint64_t s0,s1; static inline uint64_t rn(){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
static inline double ru(){return (rn()>>11)*(1.0/9007199254740992.0);}
int v,m,np,no,R,pid[V][V],sz[V*V],po[V],tgt[V][5],cop[40],H[40][V],ho[40],blk[40][V],mem[40][V][4],cnt[40][V],bs[40][V],nb[40];
int cov[V*V],deg[V][5]; int mw;
static inline int addp(int k,int d){int a=cov[k]-sz[k];cov[k]+=d;return (2*a+d)*d;}
static inline int addd(int o,int s,int d){int a=deg[o][s]-tgt[o][s];deg[o][s]+=d;return (abs(a+d)-abs(a))*mw;}
static int pull(int w,int p){int b=blk[w][p],n=cnt[w][b],e=0,i,j=-1;for(i=0;i<n;i++){int q=mem[w][b][i];if(q==p)j=i;else e+=addp(pid[p][q],-cop[w]);}
 mem[w][b][j]=mem[w][b][n-1];cnt[w][b]--;e+=addd(po[p],bs[w][b],-cop[w]);return e;}
static int push(int w,int p,int b){int n=cnt[w][b],e=0,i;for(i=0;i<n;i++)e+=addp(pid[p][mem[w][b][i]],cop[w]);mem[w][b][n]=p;cnt[w][b]++;blk[w][p]=b;e+=addd(po[p],bs[w][b],cop[w]);return e;}
int main(int c,char**a){double T0=atof(a[1]),T1=atof(a[2]);long N=atol(a[3]);double lim=atof(a[4]);s0=atol(a[5])*7919+1;s1=88172645463325252ULL^s0;mw=atoi(a[6]);
 for(int i=0;i<20;i++)rn();
 if(scanf("%d %d %d %d %d",&v,&m,&np,&no,&R)!=5)return 2;
 for(int i=0;i<v;i++)for(int j=0;j<v;j++)scanf("%d",&pid[i][j]);
 for(int i=0;i<np;i++)scanf("%d",&sz[i]);
 for(int i=0;i<v;i++)scanf("%d",&po[i]);
 for(int i=0;i<no;i++)for(int s=2;s<5;s++)scanf("%d",&tgt[i][s]);
 for(int w=0;w<R;w++){scanf("%d %d %d",&cop[w],&ho[w],&nb[w]);for(int i=0;i<v;i++)scanf("%d",&H[w][i]);for(int i=0;i<v;i++){scanf("%d",&blk[w][i]);}}
 for(int w=0;w<R;w++)for(int i=0;i<v;i++)bs[w][blk[w][i]]++;
 long E=0;for(int i=0;i<np;i++)E+=sz[i]*sz[i];for(int i=0;i<no;i++)for(int s=2;s<5;s++)E+=tgt[i][s]*mw;
 for(int w=0;w<R;w++)for(int i=0;i<v;i++)E+=push(w,i,blk[w][i]);
 long best=1e9;time_t t0=time(0);int run=0;
 while(1){ // reheats
  double T=T0,al=pow(T1/T0,1.0/(N/1000));long rb=1e9;
  for(long it=0;it<N;it++){ if(it%1000==0)T*=al;
   int w=rn()%R,d=ho[w],p=rn()%v,q=rn()%v; if(p==q||blk[w][p]==blk[w][q]&&d==1)continue;
   int P[8],Q[8],bp[8],bq[8];
   int fp=H[w][p]==p,fq=H[w][q]==q; if(fp!=fq)continue; int dd=fp?1:d;
   P[0]=p;Q[0]=q;for(int i=1;i<dd;i++){P[i]=H[w][P[i-1]];Q[i]=H[w][Q[i-1]];}
   int same=0;for(int i=1;i<dd;i++)if(P[i]==q)same=1; int e=0;
   for(int i=0;i<dd;i++){bp[i]=blk[w][P[i]];bq[i]=blk[w][Q[i]];}
   if(same){if(bp[0]==bq[0])continue;for(int i=0;i<dd;i++)e+=pull(w,P[i]);for(int i=0;i<dd;i++)e+=push(w,P[i],bq[i]);}
   else{for(int i=0;i<dd;i++){e+=pull(w,P[i]);e+=pull(w,Q[i]);}for(int i=0;i<dd;i++){e+=push(w,P[i],bq[i]);e+=push(w,Q[i],bp[i]);}}
   if(e<=0||ru()<exp(-e/T)){E+=e;if(E<rb)rb=E;if(E==0)goto done;}
   else if(same){for(int i=0;i<dd;i++)pull(w,P[i]);for(int i=0;i<dd;i++)push(w,P[i],bp[i]);}
   else{for(int i=0;i<dd;i++){pull(w,P[i]);pull(w,Q[i]);}for(int i=0;i<dd;i++){push(w,P[i],bp[i]);push(w,Q[i],bq[i]);}}
  }
  run++; if(rb<best)best=rb; if(run%20==1){fprintf(stderr,"run %d last %ld best %ld %lds\n",run,rb,best,(long)(time(0)-t0));}
  if(difftime(time(0),t0)>lim){fprintf(stderr,"NONE runs %d best %ld\n",run,best);return 1;}
 }
done: fprintf(stderr,"FOUND run %d %lds\n",run,(long)(time(0)-t0));
 for(int w=0;w<R;w++){for(int i=0;i<v;i++)printf("%d ",blk[w][i]);puts("");}return 0;}

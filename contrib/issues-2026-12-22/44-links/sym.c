/* As sa.c mode 0, but only draws that a turn of the pairs by s (mod M) maps to themselves: orbit o of bowlers has
   base pairs p[o][b], its images add s, 2s, ... usage: sym M K B seed seconds lo hi S H s */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
static int M,K,B,n,lo,hi,S,H,s,R,O,tgt,p[20][4],me[50][50];
static unsigned long long s0;static unsigned rnd(unsigned m){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (s0>>20)%m;}
static double ru(){return (rnd(1<<30)+0.5)/(1<<30);}
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static long viol,ssum,sover;
/* totals over ordered (rep, everyone), times R/2 */
static void eval(){long v=0,ss=0,so=0;static int co[10][10];memset(co,0,sizeof co);
  for(int o=0;o<O;o++)for(int a=0;a<B;a++)for(int b=0;b<a;b++){if(p[o][a]==p[o][b])v+=6;else for(int j=0;j<R;j++){int x=(p[o][a]+s*j)%M,y=(p[o][b]+s*j)%M;co[x][y]++;co[y][x]++;}}
  for(int o=0;o<O;o++)for(int q=0;q<O;q++)for(int j=0;j<R;j++){if(q==o&&!j)continue;int m=0,u=0,d=0;
    for(int b=0;b<B;b++){int y=(p[q][b]+s*j)%M;for(int a=0;a<B;a++)if(p[o][a]==y){if(a==b)m++;else{u++;d+=a<b?1:-1;}}}
    d=abs(d);v+=(m>1?2*(m-1):0)+(d>S?d-S:0)+(u>H?u-H:0);ss+=d;so+=u>tgt?u-tgt:0;}
  long l=0;for(int x=0;x<M;x++)for(int y=0;y<x;y++){int c=co[x][y];l+=c<lo?lo-c:c>hi?c-hi:0;}
  viol=v*R+2*l;ssum=ss*R;sover=so*R;}
static double lam(){static double A[2500],w[50],wk[2000];__LAPACK_int nn=n,lw=2000,info;
  for(int x=0;x<n;x++){int d=0;for(int y=0;y<n;y++){int e=0;if(x!=y)for(int b=0;b<B;b++)e|=(p[x%O][b]+s*(x/O))%M==(p[y%O][b]+s*(y/O))%M;A[x*n+y]=-e;d+=e;}A[x*n+x]=d;}
  dsyev_("N","U",&nn,A,&nn,w,wk,&lw,&info);return floor(w[1]*1000+.5)/1000;}
int main(int c,char**v){M=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);s0=atoll(v[4])*2654435761ULL+88172645463325252ULL;double T=atof(v[5]);
  lo=atoi(v[6]);hi=atoi(v[7]);S=atoi(v[8]);H=atoi(v[9]);s=atoi(v[10]);n=M*K;R=M/s;O=K*s;int tot=M*K*K*B*(B-1)/2,cp=n*(n-1)/2;tgt=(tot+cp-1)/cp;
  for(int i=0;i<20;i++)rnd(2);
  int bp[20][4];long bv=1L<<40,bs=0,bo=0;double bl=0,end=now()+T;long runs=0;
  while(now()<end){runs++;
    for(int b=0;b<B;b++){int r[20];for(int o=0;o<O;o++)r[o]=o%s;if(b)for(int i=O-1;i>0;i--){int j=rnd(i+1),t=r[i];r[i]=r[j];r[j]=t;}for(int o=0;o<O;o++)p[o][b]=b?r[o]+s*rnd(R):r[o];}
    eval();long L=s==1?60000:300000;
    #define COST (12.0*viol+ssum+.05*sover)
    double cc=COST;
    for(long it=0;it<L;it++){double t=R*6*pow(.04,(double)it/L);int b=1+rnd(B-1),o=rnd(O),q=rnd(O),a0=p[o][b],a1=p[q][b];
      if(s>1&&rnd(2)){if(a0==a1)continue;p[o][b]=a1;p[q][b]=a0;}else {p[o][b]=(a0+s*(1+rnd(R-1)))%M;q=o;}
      eval();double e=COST;
      if(e>cc&&ru()>=exp((cc-e)/t)){if(q!=o)p[q][b]=a1;p[o][b]=a0;continue;}
      int mv=e!=cc;cc=e;
      if(viol<bv||(viol==bv&&(ssum<bs||(ssum==bs&&(sover<bo||(sover==bo&&mv)))))){double l=viol?0:lam();if(viol<bv||ssum<bs||sover<bo||l>bl){bv=viol;bs=ssum;bo=sover;bl=l;memcpy(bp,p,sizeof p);}}
    }}
  printf("%ld %ld %ld %.4f %ld 0 0 |",bv/2,bs/2,bo/2,bl,runs);for(int b=0;b<B;b++)for(int x=0;x<n;x++)printf(" %d",(bp[x%O][b]+s*(x/O))%M);puts("");}

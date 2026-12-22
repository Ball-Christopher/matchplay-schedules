/* Groups-only annealing for multi-block draws (B < M, nobody back on a pair, nobody meets twice).
   Bowling order is added afterwards (order.py). usage:
   sa M K B seed seconds lo hi S H mode T0 T1 [initfile]
   mode 0: minimise violations of the targets, then succ_sum, share_over, then lambda2
           (lo..hi bowlers link every two pairs, takeover gap <= S, sharing <= H)
   mode 1: from initfile, keep (violations, succ_sum, share_over) no worse, anneal lambda2
   mode 2: from initfile, keep all that and lambda2, anneal walking
   Prints: viol succ_sum share_over lambda2 w+l worst total | pair of each bowler, block by block */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#define N 50
static int M,K,B,n,lo,hi,S,H,tgt;
static int P[4][N], cell[4][10][5], slot[4][N];
static int me[N][N],U[N][N],D[N][N],V[N][10],co[10][10];
static unsigned long long s0;
static inline unsigned rnd(unsigned m){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (s0>>20)%m;}
static inline double ru(){return (rnd(1<<30)+0.5)/(1<<30);}
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
#define WH 12.0
static long viol,ssum,sover;
static void ac(int a,int b,int s){int d=abs(D[a][b]);
  viol+=s*((me[a][b]>1?2*(me[a][b]-1):0)+(d>S?d-S:0)+(U[a][b]>H?U[a][b]-H:0));
  ssum+=s*d; sover+=s*(U[a][b]>tgt?U[a][b]-tgt:0);}
static void lc(int p,int q,int s){int c=co[p][q];int d=c<lo?lo-c:c>hi?c-hi:0;viol+=s*d*(c==0&&lo>0?2:1);}
/* add/remove visit of x to pair p in block b (x not in cell list) */
static void vis(int x,int b,int p,int s){
  for(int t=0;t<B;t++)for(int k=0;k<K;k++){int z=cell[t][p][k];if(z==x||z<0)continue;
    ac(x,z,-1);
    if(t==b){me[x][z]+=s;me[z][x]=me[x][z];}
    else{U[x][z]+=s;U[z][x]=U[x][z];int g=t<b?s:-s;D[x][z]+=g;D[z][x]=-D[x][z];}
    ac(x,z,1);}
  if(s>0){ if(V[x][p]>=1)viol+=3; V[x][p]++; if(V[x][p]==1)for(int q=0;q<M;q++)if(q!=p&&V[x][q]){lc(p,q,-1);co[p][q]++;co[q][p]++;lc(p,q,1);} }
  else { V[x][p]--; if(V[x][p]>=1)viol-=3; if(V[x][p]==0)for(int q=0;q<M;q++)if(q!=p&&V[x][q]){lc(p,q,-1);co[p][q]--;co[q][p]--;lc(p,q,1);} }
}
static void swp(int b,int x,int y){int p=P[b][x],q=P[b][y],i=slot[b][x],j=slot[b][y];
  cell[b][p][i]=-1;vis(x,b,p,-1);cell[b][q][j]=-1;vis(y,b,q,-1);
  vis(x,b,q,1);cell[b][q][j]=x;P[b][x]=q;slot[b][x]=j;
  vis(y,b,p,1);cell[b][p][i]=y;P[b][y]=p;slot[b][y]=i;}
static void build(int src[4][N]){
  memset(me,0,sizeof me);memset(U,0,sizeof U);memset(D,0,sizeof D);memset(V,0,sizeof V);memset(co,0,sizeof co);
  memset(cell,-1,sizeof cell);viol=ssum=sover=0;
  for(int p=0;p<M;p++)for(int q=p+1;q<M;q++)lc(p,q,1);
  int f[4][10]={{0}};int tmp[4][N];memcpy(tmp,src,sizeof tmp);
  for(int b=0;b<B;b++)for(int x=0;x<n;x++){int p=tmp[b][x];vis(x,b,p,1);int k=f[b][p]++;cell[b][p][k]=x;slot[b][x]=k;P[b][x]=p;}
}
static double lam(){static double A[N*N],w[N],wk[N*40];__LAPACK_int nn=n,lw=N*40,info;
  for(int a=0;a<n;a++){int d=0;for(int b=0;b<n;b++){int e=a!=b&&me[a][b]>0;A[a*n+b]=-e;d+=e;}A[a*n+a]=d;}
  dsyev_("N","U",&nn,A,&nn,w,wk,&lw,&info);return w[1];}
static void walkf(int*w){int W=0,L=0,T=0;for(int x=0;x<n;x++){int s=0;for(int b=1;b<B;b++){int d=abs(P[b][x]-P[b-1][x]);s+=d;if(d>L)L=d;}T+=s;if(s>W)W=s;}w[0]=W+L;w[1]=W;w[2]=T;}
static double r3(double x){return floor(x*1000+0.5);}
int main(int c,char**v){M=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);s0=atoll(v[4])*2654435761ULL+88172645463325252ULL;double T=atof(v[5]);
  lo=atoi(v[6]);hi=atoi(v[7]);S=atoi(v[8]);H=atoi(v[9]);int mode=atoi(v[10]);double T0=atof(v[11]),T1=atof(v[12]);n=M*K;
  int tot=M*K*K*B*(B-1)/2,cp=n*(n-1)/2;tgt=(tot+cp-1)/cp;for(int i=0;i<20;i++)rnd(2);
  int st[4][N];int init=c>13;
  if(init){FILE*f=fopen(v[13],"r");for(int b=0;b<B;b++)for(int x=0;x<n;x++)if(fscanf(f,"%d",&st[b][x])!=1)return 1;fclose(f);}
  else for(int b=0;b<B;b++){for(int x=0;x<n;x++)st[b][x]=x/K;if(b)for(int x=n-1;x>0;x--){int y=rnd(x+1),t=st[b][x];st[b][x]=st[b][y];st[b][y]=t;}}
  build(st);
  int best[4][N];memcpy(best,P,sizeof P);long bv=viol,bs=ssum,bo=sover;double bl=lam();int bw[3];walkf(bw);
  double end=now()+T,beg=now();
  if(mode==0){
    double cyc=T/ (T>40?3:2);
    #define COST(v,s,o) (WH*(v)+(s)*1.0+(o)*0.05)
    double tcur=T0;long it=0;long chk=0;
    while(1){ if((it++&255)==0){double t=now();if(t>end)break;double f=fmod(t-beg,cyc)/cyc;tcur=T0*pow(T1/T0,f);}
      int b=rnd(B),x=rnd(n),y=rnd(n);if(P[b][x]==P[b][y])continue;
      if(V[x][P[b][y]]||V[y][P[b][x]]){ if(rnd(8))continue; }
      double c0=COST(viol,ssum,sover);swp(b,x,y);double d=COST(viol,ssum,sover)-c0;
      if(d>0&&ru()>=exp(-d/tcur)){swp(b,x,y);continue;}
      if(viol<bv||(viol==bv&&(ssum<bs||(ssum==bs&&(sover<bo||(sover==bo&&viol==0&&d!=0&&chk++<200000)))))){
        double l=viol?0:r3(lam());
        if(viol<bv||ssum<bs||sover<bo||l>r3(bl)){bv=viol;bs=ssum;bo=sover;bl=l/1000;memcpy(best,P,sizeof P);}
      }}
  } else {
    double cl=bl;double l0=r3(bl);int cw[3];walkf(cw);long it=0;double tc=T0;
    double ce=mode==1?-cl:cw[0]*20.0+cw[1]*3+cw[2]*0.1;double be=ce;
    /* chain of 1-3 swaps, or a relabelling of two pairs, kept only if the upper key holds */
    while(1){if((it++&63)==0){double t=now();if(t>end)break;double f=fmod(t-beg,T/3)/(T/3);tc=T0*pow(T1/T0,f);}
      int hb[8],hx[8],hy[8],h=0;
      if(mode==2&&rnd(3)==0){int p=rnd(M),q=rnd(M);if(p==q)continue;
        for(int b=0;b<B;b++)for(int x=0;x<n;x++)st[b][x]=P[b][x]==p?q:P[b][x]==q?p:P[b][x];
        int old[4][N];memcpy(old,P,sizeof P);build(st);walkf(cw);double e=cw[0]*20.0+cw[1]*3+cw[2]*0.1;
        if(e<=ce||ru()<exp((ce-e)/tc)){ce=e;goto acc;} build(old);continue;}
      int m=1+rnd(mode==1?2:3);
      for(int i=0;i<m;i++){int b,x,y;b=rnd(B);x=rnd(n);y=rnd(n);if(P[b][x]==P[b][y])continue;swp(b,x,y);hb[h]=b;hx[h]=x;hy[h++]=y;}
      if(!h)continue;
      int ok=viol<bv||(viol==bv&&(ssum<bs||(ssum==bs&&sover<=bo)));
      if(ok){int strict=viol<bv||ssum<bs||sover<bo;double l=0,e;
        if(mode==1){l=lam();e=-l;}
        else{walkf(cw);e=cw[0]*20.0+cw[1]*3+cw[2]*0.1;if(!(e<=ce||ru()<exp((ce-e)/tc)))ok=0;else{l=lam();if(r3(l)<l0)ok=0;}}
        if(ok&&strict){bv=viol;bs=ssum;bo=sover;be=1e18;}
        if(ok&&mode==2&&r3(l)>l0){l0=r3(l);be=1e18;}
        if(ok&&(strict||e<=ce||mode==2||ru()<exp((ce-e)/tc))){ce=e;goto acc;}
      }
      while(h--)swp(hb[h],hx[h],hy[h]);
      continue;
      acc: if(ce<be-1e-9){be=ce;memcpy(best,P,sizeof P);}
    }}
  build(best);bl=lam();walkf(bw);
  printf("%ld %ld %ld %.4f %d %d %d |",viol,ssum,sover,bl,bw[0],bw[1],bw[2]);
  for(int b=0;b<B;b++)for(int x=0;x<n;x++)printf(" %d",P[b][x]);puts("");}

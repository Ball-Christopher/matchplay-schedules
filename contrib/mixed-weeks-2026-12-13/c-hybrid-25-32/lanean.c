// Anneal lanes for fixed weekly groups. stdin: v R n maxwraps, then per week: count, then groups "k p1..pk".
// Prints per week per group the lane (0-based). cost = visits outside floor/ceil. Two 2-groups may share a lane, at most maxwraps in all.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <time.h>
#include <stdint.h>
static uint64_t s0,s1; static inline uint64_t rn(){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
int v,R,n,K,gn[40],gs[40][40],g[40][40][4],sl[40][40][2],c[64][40],lo,hi;
static inline int pen(int x){return x<lo?lo-x:x>hi?x-hi:0;}
static int mv(int w,int i,int L,int d){int e=0;if(i<0)return 0;for(int k=0;k<gs[w][i];k++){int*q=&c[g[w][i][k]][L];e-=pen(*q);*q+=d;e+=pen(*q);}return e;}
int main(int a,char**b){double T0=atof(b[1]),T1=atof(b[2]);long N=atol(b[3]);double lim=atof(b[4]);s0=atol(b[5])*7919+3;s1=s0^88172645463325252ULL;for(int i=0;i<20;i++)rn();
 if(scanf("%d%d%d%d",&v,&R,&n,&K)!=4)return 2;for(int w=0;w<R;w++){scanf("%d",&gn[w]);for(int i=0;i<gn[w];i++){scanf("%d",&gs[w][i]);for(int k=0;k<gs[w][i];k++)scanf("%d",&g[w][i][k]);}}
 lo=R/n;hi=(R+n-1)/n;int wr=0;
 for(int w=0;w<R;w++){for(int L=0;L<n;L++)sl[w][L][0]=sl[w][L][1]=-1;int L=0,ex=gn[w]>n?gn[w]-n:0;wr+=ex;
  for(int i=0;i<gn[w];i++)if(gs[w][i]>2)sl[w][L++][0]=i;int h=-1;
  for(int i=0;i<gn[w];i++)if(gs[w][i]==2){if(h>=0){sl[w][h][1]=i;h=-1;continue;}sl[w][L][0]=i;if(ex){ex--;h=L;}L++;}
  if(L>n||h>=0||ex){fprintf(stderr,"week %d does not fit\n",w+1);return 2;}}
 if(wr>K){fprintf(stderr,"needs %d wraps\n",wr);return 2;}
 long E=0;for(int p=1;p<=v;p++)E+=n*(long)pen(0);for(int w=0;w<R;w++)for(int L=0;L<n;L++)for(int h=0;h<2;h++)E+=mv(w,sl[w][L][h],L,1);
 time_t t0=time(0);long best=1e9;static int bs[40][40][2];
 for(int run=0;;run++){double T=T0,al=pow(T1/T0,1000./N);long rb=1e9;for(long it=0;it<N;it++){if(it%1000==0)T*=al;
  int w=rn()%R,L=rn()%n,M=rn()%n;if(L==M)continue;int h=0,m=0,e=0,dw=0;int*A=sl[w][L],*B=sl[w][M];int a0=A[0],a1=A[1],b0=B[0],b1=B[1];
  int t=rn()&1; int na0=b0,na1=b1,nb0=a0,nb1=a1;
  if(t){ // exchange or move one 2-group between slots
   int da=a0>=0&&gs[w][a0]>2,db=b0>=0&&gs[w][b0]>2;if(da||db)continue;h=rn()&1;m=rn()&1;int x[2]={a0,a1},y[2]={b0,b1};int z=x[h];x[h]=y[m];y[m]=z;
   if(x[0]<0){x[0]=x[1];x[1]=-1;}if(y[0]<0){y[0]=y[1];y[1]=-1;}na0=x[0];na1=x[1];nb0=y[0];nb1=y[1];dw=(na1>=0)+(nb1>=0)-(a1>=0)-(b1>=0);if(wr+dw>K)continue;}
  e+=mv(w,a0,L,-1)+mv(w,a1,L,-1)+mv(w,b0,M,-1)+mv(w,b1,M,-1);e+=mv(w,na0,L,1)+mv(w,na1,L,1)+mv(w,nb0,M,1)+mv(w,nb1,M,1);
  if(e<=0||(rn()>>11)*(1./9007199254740992.)<exp(-e/T)){E+=e;wr+=dw;A[0]=na0;A[1]=na1;B[0]=nb0;B[1]=nb1;if(E<rb){rb=E;if(E<best){best=E;memcpy(bs,sl,sizeof sl);}}if(!E)goto ok;}
  else{mv(w,na0,L,-1);mv(w,na1,L,-1);mv(w,nb0,M,-1);mv(w,nb1,M,-1);mv(w,a0,L,1);mv(w,a1,L,1);mv(w,b0,M,1);mv(w,b1,M,1);}}
  if(rb<best)best=rb;if(difftime(time(0),t0)>lim){fprintf(stderr,"best violations %ld in %d runs\n",best,run+1);for(int w=0;w<R;w++){for(int i=0;i<gn[w];i++)for(int L=0;L<n;L++)if(bs[w][L][0]==i||bs[w][L][1]==i)printf("%d ",L);puts("");}return 1;}}
ok:fprintf(stderr,"exact, wraps %d, %lds\n",wr,(long)(time(0)-t0));for(int w=0;w<R;w++){for(int i=0;i<gn[w];i++)for(int L=0;L<n;L++)if(sl[w][L][0]==i||sl[w][L][1]==i)printf("%d ",L);puts("");}return 0;}

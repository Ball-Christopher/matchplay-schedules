// Share a design's groups among n lane pairs, weeks ignored, so every bowler visits each lane pair lo..hi times and no lane pair has more than R groups.
// If the design comes with weeks ("grid" input), also keep close to them: K = penalty per clash (two groups in one week and lane pair).
// stdin: v R n nb, groups "k p1.."; then nb (week,lane) pairs or -1 -1. usage: lanemap T0 T1 steps count seed clashweight  -> lines: clashes, lane of each group
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <algorithm>
static uint64_t s0,s1;static inline uint64_t rn(){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
static inline int ri(int n){return (int)(((rn()>>32)*(uint64_t)n)>>32);}
int v,R,n,nb,k[128],g[128][4],wk[128],l0[128],at[128],pos[16][16],where[128],cnt[64][16],cell[24][16];
int main(int c,char**a){double T0=atof(a[1]),T1=atof(a[2]);long N=atof(a[3]);int C=atoi(a[4]);uint64_t seed=atol(a[5]);double K=atof(a[6]);s0=seed*0x9E3779B97F4A7C15ULL+3;s1=s0^88172645463325252ULL;for(int i=0;i<30;i++)rn();
  if(scanf("%d%d%d%d",&v,&R,&n,&nb)!=4)return 2;for(int b=0;b<nb;b++){scanf("%d",k+b);for(int i=0;i<k[b];i++){scanf("%d",&g[b][i]);g[b][i]--;}}
  for(int b=0;b<nb;b++)scanf("%d%d",wk+b,l0+b);int lo=R/n,hi=(R+n-1)/n;auto pen=[&](int x){return x<lo?lo-x:x>hi?x-hi:0;};
  for(int run=0;run<C;run++){memset(cnt,0,sizeof cnt);memset(cell,0,sizeof cell);memset(pos,-1,sizeof pos);int o[256];for(int i=0;i<n*R;i++)o[i]=i;for(int i=n*R-1;i>0;i--)std::swap(o[i],o[ri(i+1)]);int m=0;
    if(wk[0]>=0){int f[16]={0},x=0,left[128];for(int b=0;b<nb;b++)if(f[l0[b]]<R)pos[l0[b]][f[l0[b]]++]=b;else left[x++]=b;for(int L=0;L<n&&x;L++)while(x&&f[L]<R)pos[L][f[L]++]=left[--x];}
    else for(int i=0;i<nb;i++)pos[o[i]%n][o[i]/n]=m++;
    int E=0,X=0;for(int L=0;L<n;L++)for(int s=0;s<R;s++)if(pos[L][s]>=0){int b=pos[L][s];for(int i=0;i<k[b];i++)cnt[g[b][i]][L]++;if(wk[b]>=0)X+=cell[wk[b]][L]++;}
    for(int p=0;p<v;p++)for(int L=0;L<n;L++)E+=pen(cnt[p][L]);
    auto mv=[&](int b,int L,int d){int e=0;if(b<0)return 0;for(int i=0;i<k[b];i++){int&q=cnt[g[b][i]][L];e-=pen(q);q+=d;e+=pen(q);}if(wk[b]>=0){if(d>0)X+=cell[wk[b]][L]++;else X-=--cell[wk[b]][L];}return e;};
    double T=T0,al=pow(T1/T0,1000./N);bool ok=false;
    for(long it=0;it<N;it++){if(it%1000==0)T*=al;int L=ri(n),M=ri(n);if(L==M)continue;int s=ri(R),t=ri(R),b=pos[L][s],d=pos[M][t];if(b<0&&d<0)continue;int x0=X,e=mv(b,L,-1)+mv(d,M,-1)+mv(b,M,1)+mv(d,L,1);double f=e+K*(X-x0);
      if(f<=0||(rn()>>11)*0x1p-53<exp(-f/T)){pos[L][s]=d;pos[M][t]=b;E+=e;}else{mv(b,M,-1);mv(d,L,-1);mv(b,L,1);mv(d,M,1);}
      if(!E&&(K==0||(it>N*9/10))){ok=true;break;}}
    if(!ok){fprintf(stderr,"fail E%d\n",E);continue;}for(int L=0;L<n;L++)for(int s=0;s<R;s++)if(pos[L][s]>=0)at[pos[L][s]]=L;printf("%d",X);for(int b=0;b<nb;b++)printf(" %d",at[b]);puts("");}}

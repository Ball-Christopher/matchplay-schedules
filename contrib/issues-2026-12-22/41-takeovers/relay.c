/* Groups fixed: balanced ways to give each block's groups to the lane pairs (all of them, or random samples), and for each the
   exact best block order (as order.c). usage: relay M K B seed seconds staysMax qrMax  (stdin: draw 0-based, bowlers pair by pair)
   compares (links, worst gap, worst sharing, gap total, sharing over) with the draw given; prints the best draw found. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <arm_neon.h>
#define E 1232
typedef signed char i8;typedef unsigned char u8;
static int M,K,B,n,ne,ne16,sm,qm,G[12][10][5],P[12][50],pa[1300],pb[1300],mt[1300],stay[12][12],ord[12],use[12][10],vis[50][10],vlo,vhi,tgt;
static i8 C[12][12][E] __attribute__((aligned(16))),g[13][E] __attribute__((aligned(16)));static u8 (*Rm)[E],par[E];static long nodes,layouts,tried,lnodes;static double tend;
static long bk[7],lk[7];static int bd[12][10][5],have;
static unsigned long long s0;static inline unsigned rnd(unsigned m){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (unsigned)((s0>>20)%m);}
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static int stop;
static int better(long m,long s){long k[7]={lk[0],lk[1],m,lk[3],s,lk[5]};for(int i=0;i<6;i++)if(k[i]!=bk[i])return k[i]<bk[i];return 0;}
static void dfs(int d,int used,int st,int qr){if((nodes++&1023)==0&&now()>tend)stop=1;if(stop)return;int left=((1<<B)-1)&~used;const u8*R=Rm[left];uint8x16_t mx=vdupq_n_u8(0);uint32x4_t sum=vdupq_n_u32(0);
  for(int e=0;e<ne16;e+=16){uint8x16_t a=vreinterpretq_u8_s8(vabsq_s8(vld1q_s8(g[d]+e)));a=vmaxq_u8(vqsubq_u8(a,vld1q_u8(R+e)),vld1q_u8(par+e));mx=vmaxq_u8(mx,a);sum=vpadalq_u16(sum,vpaddlq_u8(a));}
  int m=vmaxvq_u8(mx),s=vaddvq_u32(sum);if(!better(m,s))return;
  if(d==B){long k[6]={lk[0],lk[1],m,lk[3],s,lk[5]};memcpy(bk,k,sizeof k);have=1;for(int t=0;t<B;t++){for(int q=0;q<M;q++)memcpy(bd[t][use[ord[t]][q]],G[ord[t]][q],sizeof bd[0][0]);}return;}
  for(int u=0;u<B;u++)if(left>>u&1){if(u==1&&!(used&1))continue;int s2=st,q2=qr;if(d)s2+=stay[ord[d-1]][u];if(d>1)q2+=stay[ord[d-2]][u];if(s2>sm||q2>qm)continue;
    memcpy(g[d+1],g[d],ne16);for(int v=0;v<B;v++)if(v!=u&&(left>>v&1))for(int e=0;e<ne16;e+=16)vst1q_s8(g[d+1]+e,vaddq_s8(vld1q_s8(g[d+1]+e),vld1q_s8(C[u][v]+e)));
    ord[d]=u;dfs(d+1,used|1<<u,s2,q2);}}
static void layout(void){layouts++;lk[0]=lk[1]=0;if(B<M){int a=99,c=0;for(int p=0;p<M;p++)for(int q=0;q<p;q++){int k=0;for(int x=0;x<n;x++)k+=vis[x][p]&&vis[x][q];if(k<a)a=k;if(k>c)c=k;}lk[0]=a?-a:99;lk[1]=c-a;}
  long sx=0,so=0;for(int e=0;e<ne;e++){int u=-mt[e];for(int p=0;p<M;p++)u+=vis[pa[e]][p]*vis[pb[e]][p];if(u>sx)sx=u;if(u>tgt)so+=u-tgt;par[e]=u&1;}lk[3]=sx;lk[5]=so;long odd=0;for(int e=0;e<ne;e++)odd+=par[e];
  if(!better(odd>0,odd))return;tried++;
  memset(stay,0,sizeof stay);for(int t=0;t<B;t++)for(int u=0;u<B;u++){for(int x=0;x<n;x++)stay[t][u]+=P[t][x]==P[u][x];if(t!=u)for(int e=0;e<ne;e++)C[t][u][e]=(P[u][pa[e]]==P[t][pb[e]])-(P[u][pb[e]]==P[t][pa[e]]);}
  for(int S=1;S<1<<B;S++){int t=__builtin_ctz(S),r=S&(S-1);memcpy(Rm[S],Rm[r],ne16);for(int u=t+1;u<B;u++)if(r>>u&1)for(int e=0;e<ne16;e+=16)vst1q_u8(Rm[S]+e,vaddq_u8(vld1q_u8(Rm[S]+e),vreinterpretq_u8_s8(vabsq_s8(vld1q_s8(C[t][u]+e)))));}
  memset(g[0],0,E);dfs(0,0,0,0);}
static long budget;static int perm[12][10][10],sample;
static void rec(int t,int q){if(stop||budget<0)return;if((lnodes++&4095)==0&&now()>tend){stop=1;return;}
  if(q==M){/* every bowler must still be able to reach the floor */
    for(int x=0;x<n;x++){int need=0,f=0;for(int p=0;p<M;p++){need+=vlo>vis[x][p]?vlo-vis[x][p]:0;f+=vis[x][p]>vlo;}if(need>B-1-t||f>B%M)return;}t++;q=0;}
  if(t==B){layout();return;}budget--;
  unsigned taken=0;for(int i=0;i<q;i++)taken|=1u<<use[t][i];
  for(int i=0;i<M;i++){int p=perm[t][q][i];if(taken>>p&1)continue;int ok=1;for(int k=0;k<K;k++)if(vis[G[t][q][k]][p]>=vhi)ok=0;if(!ok)continue;
    use[t][q]=p;for(int k=0;k<K;k++){vis[G[t][q][k]][p]++;P[t][G[t][q][k]]=p;}rec(t,q+1);for(int k=0;k<K;k++)vis[G[t][q][k]][p]--;if(stop||budget<0)return;}}
int main(int c,char**v){M=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);s0=atoll(v[4])*2654435761ULL+88172645463325252ULL;double T=atof(v[5]);sm=atoi(v[6]);qm=atoi(v[7]);n=M*K;for(int i=0;i<20;i++)rnd(2);
  for(int b=0;b<B;b++)for(int p=0;p<M;p++)for(int k=0;k<K;k++){if(scanf("%d",&G[b][p][k])!=1)return 1;P[b][G[b][p][k]]=p;}
  vlo=B/M;vhi=(B+M-1)/M;for(int a=0;a<n;a++)for(int b=0;b<a;b++){pa[ne]=a;pb[ne]=b;for(int t=0;t<B;t++)mt[ne]+=P[t][a]==P[t][b];ne++;}ne16=(ne+15)/16*16;Rm=calloc(1<<B,E);
  long tot=0;for(int p=0;p<M;p++)tot+=(long)K*K*(B*(B-1)/2);{long q=B/M,r=B%M;tot-=(long)n*(r*(q+1)*q/2+(M-r)*q*(q-1)/2);}tgt=(tot+ne-1)/ne;
  tend=now()+T;for(int b=0;b<B;b++)for(int p=0;p<M;p++)use[b][p]=p;for(int b=0;b<B;b++)for(int x=0;x<n;x++)vis[x][P[b][x]]++;
  /* the draw as given sets the mark to beat */
  bk[0]=1000;long mm=0,ss=0;for(int e=0;e<ne;e++){int d=0;for(int t=0;t<B;t++)for(int u=t+1;u<B;u++)d+=(P[u][pa[e]]==P[t][pb[e]])-(P[u][pb[e]]==P[t][pa[e]]);d=abs(d);ss+=d;if(d>mm)mm=d;}
  layout();/* its own layout: best order */
  {long k[6]={lk[0],lk[1],mm,lk[3],ss,lk[5]};int z=0;for(int i=0;i<6&&!z;i++)z=k[i]<bk[i]?-1:k[i]>bk[i];if(z<=0){memcpy(bk,k,sizeof k);have=0;}}
  printf("given %ld %ld %ld %ld %ld %ld ",lk[0],lk[1],mm,lk[3],ss,lk[5]);
  int full=0;for(int round=0;!stop&&!full;round++){memset(vis,0,sizeof vis);for(int t=0;t<B;t++)for(int q=0;q<M;q++){for(int i=0;i<M;i++)perm[t][q][i]=i;if(round)for(int i=M-1;i>0;i--){int j=rnd(i+1),z=perm[t][q][i];perm[t][q][i]=perm[t][q][j];perm[t][q][j]=z;}}
    for(int q=0;q<M;q++){use[0][q]=q;for(int k=0;k<K;k++){vis[G[0][q][k]][q]++;P[0][G[0][q][k]]=q;}}budget=round?200000L:20000000L;rec(1,0);if(!stop&&budget>=0)full=1;}
  printf("best %ld %ld %ld %ld %ld %ld layouts %ld ordered %ld nodes %ld %s\n",bk[0],bk[1],bk[2],bk[3],bk[4],bk[5],layouts-1,tried,nodes,full?"ALL":"partial");
  if(have)for(int b=0;b<B;b++){for(int p=0;p<M;p++)for(int k=0;k<K;k++)printf("%d ",bd[b][p][k]);puts("");}}

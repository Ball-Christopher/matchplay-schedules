/* Exact best block order for fixed groups and lanes. For every two blocks t,u and couple a,b the takeover balance
   C[t][u][ab] = [a on b's old pair] - [b on a's old pair] is worked out once; an order's gaps are sums of these bytes.
   Depth-first over orders with, at every node, the least gap each couple can still end on (|gap so far| - what is left, or its parity).
   usage: order M K B staysMax qrMax limitNodes (stdin: P[b][x], block by block). Order 0 counts as one of its reversal pair.
   prints best (max, sum), then walking, nodes, complete?, and the order. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <arm_neon.h>
#define E 1232
typedef signed char i8;typedef unsigned char u8;
static int M,K,B,n,ne,ne16,sm,qm,P[12][50],stay[12][12],wk[12][12],lng[12][12],ord[12],bo[12];
static i8 C[12][12][E] __attribute__((aligned(16)));static u8 (*Rm)[E];static u8 par[E];static i8 g[13][E] __attribute__((aligned(16)));
static long nodes,lim;static int bm=99,bs=1<<30,bw[3]={999,999,9999};
static void leaf(int m,int s){int W=0,L=0,T=0;for(int t=1;t<B;t++){int l=lng[ord[t-1]][ord[t]];if(l>L)L=l;}for(int x=0;x<n;x++){int q=0;for(int t=1;t<B;t++)q+=abs(P[ord[t]][x]-P[ord[t-1]][x]);T+=q;if(q>W)W=q;}
  if(m<bm||(m==bm&&s<bs)||(W+L<bw[0]||(W+L==bw[0]&&(W<bw[1]||(W==bw[1]&&T<bw[2]))))){bm=m;bs=s;bw[0]=W+L;bw[1]=W;bw[2]=T;memcpy(bo,ord,sizeof bo);}}
static void dfs(int d,int used,int st,int qr){if(nodes++>lim)return;
  int left=((1<<B)-1)&~used;const u8*R=Rm[left];uint8x16_t mx=vdupq_n_u8(0);uint32x4_t sum=vdupq_n_u32(0);
  for(int e=0;e<ne16;e+=16){uint8x16_t a=vreinterpretq_u8_s8(vabsq_s8(vld1q_s8(g[d]+e)));a=vmaxq_u8(vqsubq_u8(a,vld1q_u8(R+e)),vld1q_u8(par+e));mx=vmaxq_u8(mx,a);sum=vpadalq_u16(sum,vpaddlq_u8(a));}
  int m=vmaxvq_u8(mx),s=vaddvq_u32(sum);if(m>bm||(m==bm&&s>bs))return;
  if(d==B){leaf(m,s);return;}
  for(int u=0;u<B;u++)if(left>>u&1){if(u==1&&!(used&1))continue;int s2=st,q2=qr;if(d)s2+=stay[ord[d-1]][u];if(d>1)q2+=stay[ord[d-2]][u];if(s2>sm||q2>qm)continue;
    /* u goes next: it precedes everything still left */
    memcpy(g[d+1],g[d],ne16);for(int v=0;v<B;v++)if(v!=u&&(left>>v&1))for(int e=0;e<ne16;e+=16)vst1q_s8(g[d+1]+e,vaddq_s8(vld1q_s8(g[d+1]+e),vld1q_s8(C[u][v]+e)));
    ord[d]=u;dfs(d+1,used|1<<u,s2,q2);}}
int main(int c,char**v){M=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);sm=atoi(v[4]);qm=atoi(v[5]);lim=atol(v[6]);n=M*K;for(int b=0;b<B;b++)for(int x=0;x<n;x++)if(scanf("%d",&P[b][x])!=1)return 1;
  for(int a=0;a<n;a++)for(int b=0;b<a;b++,ne++)for(int t=0;t<B;t++)for(int u=0;u<B;u++)if(t!=u)C[t][u][ne]=(P[u][a]==P[t][b])-(P[u][b]==P[t][a]);
  ne16=(ne+15)/16*16;Rm=calloc(1<<B,E);
  for(int S=0;S<1<<B;S++)for(int e=0;e<ne;e++){int r=0;for(int t=0;t<B;t++)if(S>>t&1)for(int u=0;u<t;u++)if(S>>u&1)r+=abs(C[t][u][e]);Rm[S][e]=r;if(S==(1<<B)-1)par[e]=r&1;}
  for(int t=0;t<B;t++)for(int u=0;u<B;u++)for(int x=0;x<n;x++){stay[t][u]+=P[t][x]==P[u][x];int d=abs(P[t][x]-P[u][x]);if(d>lng[t][u])lng[t][u]=d;}
  /* start from the given order so that only better or equal ones are looked at */
  {int s=0,q=0,m=0,z=0;for(int t=1;t<B;t++){s+=stay[t-1][t];if(t>1)q+=stay[t-2][t];}for(int e=0;e<ne;e++){int d=0;for(int t=0;t<B;t++)for(int u=t+1;u<B;u++)d+=C[t][u][e];d=abs(d);z+=d;if(d>m)m=d;}if(s<=sm&&q<=qm){for(int t=0;t<B;t++)ord[t]=t;leaf(m,z);}printf("start %d %d -> ",m,z);}
  dfs(0,0,0,0);
  printf("%d %d walk %d %d %d nodes %ld %s |",bm,bs,bw[0],bw[1],bw[2],nodes,nodes>lim?"STOPPED":"all");for(int t=0;t<B;t++)printf(" %d",bo[t]);puts("");}

// Best walk_key over every renumbering of the pairs, and over every block order that keeps takeovers, stays and quick returns.
// usage: orders M K B stays quick succ_max succ_sum maxperms   (stdin: draw, 0-based). Any limit on renumberings tried is maxperms.
// Phase 1: published order, all M!/2 renumberings. Phase 2: every admissible order (up to reversal) x all renumberings.
// Output line 1: key1  key2 orders done(1/0) perms ; line 2: numbering for phase 1; line 3: order; line 4: numbering for phase 2
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
#include <vector>
#include <numeric>
#include <arm_neon.h>
using namespace std; typedef unsigned char u8; typedef signed char i8;
static int M,K,B,n,capst,capqr,smax,ssum,nc; static u8 P[12][64] __attribute__((aligned(16)));
static vector<array<u8,16>> perms; static long tried=0,maxp;
struct Key{int a,w,t;bool operator<(const Key&o)const{return a!=o.a?a<o.a:w!=o.w?w<o.w:t<o.t;}};
static Key best; static int bo[12]; static array<u8,16> bn;
static inline Key eval(const int*o,const u8*num){uint8x16_t tb=vld1q_u8(num),mx=vdupq_n_u8(0),W=mx;uint32_t T=0;
  static const u8 mk[32]={255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,0};
  for(int i=0;i<n;i+=16){uint8x16_t m=i+16<=n?vdupq_n_u8(255):vld1q_u8(mk+16-(n-i)),pv=vqtbl1q_u8(tb,vld1q_u8(P[o[0]]+i)),s=vdupq_n_u8(0);
    for(int t=1;t<B;t++){uint8x16_t c=vqtbl1q_u8(tb,vld1q_u8(P[o[t]]+i)),d=vandq_u8(vabdq_u8(c,pv),m);s=vaddq_u8(s,d);mx=vmaxq_u8(mx,d);pv=c;}
    W=vmaxq_u8(W,s);T+=vaddlvq_u8(s);}
  int w=vmaxvq_u8(W),l=vmaxvq_u8(mx);return {w+l,w,(int)T};}
static bool runperms(const int*o){for(auto&p:perms){Key k=eval(o,p.data());if(k<best){best=k;memcpy(bo,o,sizeof bo);bn=p;}}tried+=perms.size();return tried<maxp;}
static i8 S[12][12][1280] __attribute__((aligned(16))); static u8 A[12][12][1280]; static int stc[12][12]; static long norders=0; static bool full=true;
static int o[12]; static i8 kn[13][1280]; static bool used[12];
static void dfs(int d,int st,int qr){ if(!full)return;
  if(d==B){ if(o[0]>o[B-1])return; norders++; if(!runperms(o))full=false; return;}
  for(int b=0;b<B;b++)if(!used[b]){ int s=st+(d?stc[o[d-1]][b]:0),q=qr+(d>1?stc[o[d-2]][b]:0); if(s>capst||q>capqr)continue;
    used[b]=true;o[d]=b; u8 rem[1280];memset(rem,0,nc); memcpy(kn[d+1],kn[d],nc);
    for(int u=0;u<B;u++)if(!used[u]){for(int c=0;c<nc;c++)kn[d+1][c]+=S[b][u][c];for(int v=u+1;v<B;v++)if(!used[v])for(int c=0;c<nc;c++)rem[c]+=A[u][v][c];}
    int sum=0,mx=0;for(int c=0;c<nc;c++){int x=abs(kn[d+1][c])-rem[c];x=x>0?x:0;sum+=x;mx=max(mx,x);}
    if(mx<=smax&&sum<=ssum)dfs(d+1,s,q); used[b]=false; if(!full)return; } }
int main(int c,char**v){M=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);capst=atoi(v[4]);capqr=atoi(v[5]);smax=atoi(v[6]);ssum=atoi(v[7]);maxp=atol(v[8]);n=M*K;
  for(int b=0;b<B;b++)for(int p=0;p<M;p++)for(int k=0;k<K;k++){int x;if(scanf("%d",&x)!=1)return 1;P[b][x]=p;}
  array<u8,16> a{};for(int i=0;i<M;i++)a[i]=i;do{if(a[0]<a[M-1])perms.push_back(a);}while(next_permutation(a.begin(),a.begin()+M));
  int id[12];iota(id,id+12,0);best={9999,0,0};runperms(id);Key k1=best;auto n1=bn;
  for(int t=0;t<B;t++)for(int u=0;u<B;u++){for(int x=0;x<n;x++)stc[t][u]+=P[t][x]==P[u][x];nc=0;for(int x=0;x<n;x++)for(int y=x+1;y<n;y++){S[t][u][nc]=(P[u][x]==P[t][y])-(P[u][y]==P[t][x]);A[t][u][nc]=abs(S[t][u][nc]);nc++;}}
  dfs(0,0,0);
  printf("%d %d %d %d %d %d %ld %d %ld\n",k1.a,k1.w,k1.t,best.a,best.w,best.t,norders,(int)full,tried);
  for(int i=0;i<M;i++)printf("%d ",n1[i]);puts("");for(int i=0;i<B;i++)printf("%d ",bo[i]);puts("");for(int i=0;i<M;i++)printf("%d ",bn[i]);puts("");}

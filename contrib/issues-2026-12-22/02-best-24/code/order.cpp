// Best week order for given groups and lanes: see dp().
// (from) Lanes for designs A, sA, s2A, D that respect s (lane pairs move by pi=(0 1 2)(3 4 5)).
// Anneals exact season lanes + lane gap <= 2 at the three pattern boundaries; then an exact search of all week orders
// inside patterns and all pattern orders (shortest path over subsets) for the fewest bowler-weeks at gap 3+.
// usage: lanes designs var seed restarts moves T0 T1 WS out [from to]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <vector>
#include <map>
#include <algorithm>
using namespace std;typedef uint8_t u8;typedef uint32_t G;typedef u8 Fr[6][24];
static uint64_t s_[2];static inline uint64_t rn(){uint64_t a=s_[0],b=s_[1];s_[0]=b;a^=a<<23;s_[1]=a^b^(a>>17)^(b>>26);return s_[1]+b;}static inline double ru(){return (rn()>>11)*0x1.0p-53;}static inline int rk(int n){return (int)(((rn()>>32)*(uint64_t)n)>>32);}
static int sg[24],PI[6]={1,2,0,4,5,3};static G W[23][6];static int P[720][6],T[720][15];
static G ap(G g){G r=0;while(g){r|=1u<<sg[__builtin_ctz(g)];g&=g-1;}return r;}
struct Opt{Fr f[4];};
struct Orb{vector<int> wk;vector<array<u8,18>> at;vector<Opt> o;bool free_;}; // at[k][3*..] lanes for each week in the orbit: at[k][6*j+g]
static inline int gapc(const Fr&f){u8 v[24];for(int x=0;x<24;x++){u8 a=f[0][x],b=a;for(int l=1;l<6;l++){a=max(a,f[l][x]);b=min(b,f[l][x]);}u8 d=a-b;v[x]=d>2?d-2:0;}int s=0;for(int x=0;x<24;x++)s+=v[x];return s;}
static inline int seac(const Fr&f){int s=0;for(int l=0;l<6;l++)for(int x=0;x<24;x++){u8 c=f[l][x];u8 a=c>4?c-4:0,b=c<3?3-c:0;s+=(u8)(a+b);}return s;}
static int L[23][6]; // lane of group g in week w
static Fr wc[23];
static int bs[5]={0,6,12,18,23};
static int dp(int*order,int lim){ // over all 24 pattern orders; returns min bowler-weeks with gap>2
  memset(wc,0,sizeof wc);for(int w=0;w<23;w++)for(int g=0;g<6;g++)for(G x=W[w][g];x;x&=x-1)wc[w][L[w][g]][__builtin_ctz(x)]=1;
  static int c[16][4];static signed char pr[16][4][64];static Fr base[16];static Fr sub[64];
  auto bad=[&](const Fr&f){u8 v[24];for(int x=0;x<24;x++){u8 a=f[0][x],b=a;for(int l=1;l<6;l++){a=max(a,f[l][x]);b=min(b,f[l][x]);}v[x]=(u8)(a-b)>2;}int s=0;for(int x=0;x<24;x++)s+=v[x];return s;};
  for(int S=0;S<16;S++){memset(base[S],0,sizeof(Fr));for(int b=0;b<4;b++)if(S>>b&1)for(int w=bs[b];w<bs[b+1];w++)for(int l=0;l<6;l++)for(int x=0;x<24;x++)base[S][l][x]+=wc[w][l][x];}
  int D[16],fb[16];D[0]=0;for(int S=1;S<16;S++)D[S]=1e9;
  for(int S=0;S<15;S++)if(D[S]<lim)for(int b=0;b<4;b++)if(!(S>>b&1)){int n=bs[b+1]-bs[b];if(D[S]+bad(base[S|1<<b])>=lim)continue;static int e[64];memcpy(sub[0],base[S],sizeof(Fr));e[0]=0;
    for(int m=1;m<1<<n;m++){int w=__builtin_ctz(m);const Fr&q=sub[m&(m-1)];for(int l=0;l<6;l++)for(int x=0;x<24;x++)sub[m][l][x]=q[l][x]+wc[bs[b]+w][l][x];int k=bad(sub[m]),be=1e9,bi=0;for(int i=0;i<n;i++)if(m>>i&1)if(e[m^1<<i]<be){be=e[m^1<<i];bi=i;}e[m]=min((int)1e9,be+k);pr[S][b][m]=bi;}
    int t=D[S]+e[(1<<n)-1];if(t<D[S|1<<b]){D[S|1<<b]=t;fb[S|1<<b]=b;}}
  if(D[15]<lim&&order){int S=15,p=23;while(S){int b=fb[S];S^=1<<b;int m=(1<<(bs[b+1]-bs[b]))-1;while(m){int i=pr[S][b][m];order[--p]=bs[b]+i;m^=1<<i;}}}
  return D[15];}
int main(int c,char**v){ // usage: order states out [only write if at most lim]
 FILE*f=fopen(v[1],"r"),*o=fopen(v[2],"a");int lim=c>3?atoi(v[3]):1000,a,b,d,best=1e9;map<int,int> H;while(fscanf(f,"%d %d %d |",&a,&b,&d)==3){int k[4]={0,6,12,18};for(int t=0;t<23;t++){int p;if(fscanf(f,"%d",&p)!=1)return 1;int w=k[p]++;for(int l=0;l<6;l++){if(fscanf(f,"%u",&W[w][l])!=1)return 1;L[w][l]=l;}}
  int ord[23];int q=dp(ord,lim+1);H[q>1e8?-1:q]++;best=min(best,q);if(q<=lim){fprintf(o,"%d %d %d |",q,b,d);for(int t=0;t<23;t++){int w=ord[t];fprintf(o," %d",min(w/6,3));for(int l=0;l<6;l++)fprintf(o," %u",W[w][l]);}fputs("\n",o);}}
 printf("best %d |",best);for(auto&h:H)printf(" %d:%d",h.first,h.second);puts("");}

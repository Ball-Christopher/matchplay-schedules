// 32 bowlers with a group of order 21: x->x+1 on 4 layers of Z7 (point 7i+b, fixed bowlers 28..31) and
// alpha: (i,b)->(pi i,2b), fixed bowlers likewise, pi=(0)(1 2 3); lane pairs l->l+1 and l->2l on Z7, lane 7 fixed.
// Patterns: W+T, alpha(W+T), alpha^2(W+T) (T = invariant week: fixed four on lane 7, a transversal developed) and W0 = alpha(W0).
// W0 (excess at most maxW0) and T are sampled, W is found by exact cover. Output: lines for lanes32.
// usage: f21dfs seed samples nodelimit maxW0excess
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <algorithm>
#include <map>
#include <vector>
using namespace std; typedef unsigned long long u64; static u64 s[2]; static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;} static inline double ru(){return (rn()>>11)*0x1.0p-53;} static inline int rk(int n){return (int)(((rn()>>32)*(u64)n)>>32);}
const int PI[4]={0,2,3,1};int cls[32][32],mx[4][4],al[32],orb[71],osz[71],ocl[4][8],osc[4][8],no,nco;
int cn[71],tt[71],tg[71],of[4][8],ot[32],ow[32],des_,sea,exc; // per orbit totals
int L[32],g[8][4],sl[32],fw[4],G0[8][4];
static inline int ab(int x){return x<0?-x:x;}
static inline void pr(int k,int d){int&c=cn[k];if(k==70){des_+=3*d;c+=d;return;}int o=orb[k];int w=osz[k]==1?3:1;if(d>0){if(c++)des_++;}else if(--c)des_--;des_-=ab(tt[o]-tg[o]);tt[o]+=d*w;des_+=ab(tt[o]-tg[o]);}
static inline int fs(int x){return x>4?x-4:x<3?3-x:0;}
static inline void ofs(int i,int o,int d){int&c=of[i][o];exc+=ab(c+d-1)-ab(c-1);int k=ocl[i][o];sea-=fs(ot[k]);ot[k]+=osc[i][o]==1?3*d:d;sea+=fs(ot[k]);c+=d;}
static inline void pt(int x,int l,int d){if(x<28)ofs(x/7,l==7?7:(l-x%7+7)%7,d);else if(l==7)des_+=4*d;}
static void fwk(int d){int*q=fw;for(int i=0;i<4;i++){ofs(i,(q[0]-(i?q[i]:0)+7)%7,d);for(int j=i+1;j<4;j++)pr(cls[7*i+(i?q[i]:0)][7*j+q[j]],d);}}

typedef unsigned __int128 u128;struct Q{unsigned p;u64 c0;unsigned c1;u128 use;unsigned char x[4];};struct AQ{Q q;int k[6];};static vector<AQ> allq;static long nodes,NL;static bool done;static int sol[8][4],cur_[8][4];static u128 GD;
static void rec(int d,const vector<Q>&ls,unsigned used,int,u128 rem){if(d==8){done=true;memcpy(sol,cur_,sizeof sol);return;}if(++nodes>NL)return;
 int cnt[32]={};for(auto&q:ls)for(int i=0;i<4;i++)cnt[q.x[i]]++;int b=-1;for(int p=0;p<32;p++)if(!(used>>p&1)&&(b<0||cnt[p]<cnt[b]))b=p;if(!cnt[b])return;
 vector<int> ch;for(int i=0;i<(int)ls.size();i++)if(ls[i].p>>b&1)ch.push_back(i);for(int i=ch.size()-1;i>0;i--)swap(ch[i],ch[rk(i+1)]);vector<Q> n;n.reserve(ls.size());
 for(int i:ch){const Q&q=ls[i];u128 r2=rem-q.use;if((r2&GD)!=GD)continue;n.clear();for(auto&z:ls)if(!(z.p&q.p)&&!(z.c0&q.c0)&&!(z.c1&q.c1)&&((r2-z.use)&GD)==GD)n.push_back(z);for(int a=0;a<4;a++)cur_[d][a]=q.x[a];rec(d+1,n,used|q.p,0,r2);if(done||nodes>NL)return;}}
int main(int c,char**v){s[0]=atol(v[1])*0x9E3779B97F4A7C15ull+1;s[1]=5;for(int i=0;i<30;i++)rn();long RS=atol(v[2]),M=atol(v[3]);
 int k=12;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){mx[i][j]=k;k+=7;}for(int p=0;p<32;p++)for(int q=0;q<32;q++)if(p!=q){if(p>=28&&q>=28)cls[p][q]=70;else if(p>=28)cls[p][q]=54+4*(p-28)+q/7;else if(q>=28)cls[p][q]=54+4*(q-28)+p/7;else{int i=p/7,j=q/7,d=(q%7-p%7+7)%7;if(i==j)cls[p][q]=3*i+min(d,7-d)-1;else cls[p][q]=i<j?mx[i][j]+d:mx[j][i]+(7-d)%7;}}
 for(int p=0;p<28;p++)al[p]=7*PI[p/7]+2*(p%7)%7;for(int a=0;a<4;a++)al[28+a]=28+PI[a];
 memset(orb,-1,sizeof orb);for(int p=0;p<32;p++)for(int q=0;q<32;q++)if(p!=q){int a=cls[p][q];if(a==70||orb[a]>=0)continue;int x=p,y=q,n=0;int m[3];for(int t=0;t<3;t++){int z=cls[x][y];bool nw=true;for(int u=0;u<n;u++)nw&=m[u]!=z;if(nw)m[n++]=z;x=al[x];y=al[y];}for(int u=0;u<n;u++){orb[m[u]]=no;osz[m[u]]=n;}no++;}
 memset(ocl,-1,sizeof ocl);for(int i=0;i<4;i++)for(int o=0;o<8;o++)if(ocl[i][o]<0){int x=i,y=o,n=0;do{ocl[x][y]=nco;x=PI[x];y=y==7?7:2*y%7;n++;}while(x!=i||y!=o);do{osc[x][y]=n;x=PI[x];y=y==7?7:2*y%7;}while(x!=i||y!=o);nco++;}
 fprintf(stderr,"couple orbits %d, lane-offset orbits %d\n",no,nco);
 int rep[10],nr=0;{bool dn[32]={};for(int p=0;p<32;p++)if(!dn[p]){int x=p,n=0;while(!dn[x]){dn[x]=true;x=al[x];n++;}if(n==3)rep[nr++]=p;}}
 for(int a=0;a<32;a++)for(int b=a+1;b<32;b++)for(int d=b+1;d<32;d++)for(int e=d+1;e<32;e++){AQ q;int x[4]={a,b,d,e};q.q={0,0,0,0,{(unsigned char)a,(unsigned char)b,(unsigned char)d,(unsigned char)e}};bool k=true;int m=0;for(int i=0;i<4&&k;i++){q.q.p|=1u<<x[i];for(int j=0;j<i;j++){int z=cls[x[i]][x[j]];if(z==70||(z<64?q.q.c0>>z&1:q.q.c1>>(z-64)&1)){k=false;break;}if(z<64)q.q.c0|=1ull<<z;else q.q.c1|=1u<<(z-64);q.q.use+=(u128)1<<(3*orb[z]);q.k[m++]=z;}}if(k)allq.push_back(q);}
 for(int o=0;o<no;o++)GD|=(u128)4<<(3*o);long tries=0,dsam=0,found=0,tn=0;NL=atol(v[3]);int mx0=atoi(v[4]);
 for(long r=0;r<RS;r++){int e0;int u[71],w0[32];
  for(;;){tries++;int P[10];for(int i=0;i<10;i++)P[i]=rep[i];for(int i=9;i;i--)swap(P[i],P[rk(i+1)]);auto im=[&](int x,int t){while(t--)x=al[x];return x;};
   G0[0][0]=28;G0[7][0]=0;for(int t=0;t<3;t++){G0[0][t+1]=im(P[0],t);G0[7][t+1]=im(P[1],t);}for(int a=0;a<4;a++){G0[1][a]=im(P[2+a],rk(3));G0[3][a]=im(P[6+a],rk(3));}for(int a=0;a<4;a++){G0[2][a]=al[G0[1][a]];G0[4][a]=al[G0[2][a]];G0[6][a]=al[G0[3][a]];G0[5][a]=al[G0[6][a]];}
   bool ok=true;memset(u,0,sizeof u);for(int l=0;l<8&&ok;l++)for(int a=0;a<4&&ok;a++)for(int b=0;b<a;b++){int z=cls[G0[l][a]][G0[l][b]];if(z==70||u[z]++||osz[z]==1){ok=false;break;}}if(!ok)continue;
   int f[4][8]={};for(int l=0;l<8;l++)for(int a=0;a<4;a++){int x=G0[l][a];if(x<28)f[x/7][l==7?7:(l-x%7+7)%7]++;else if(l==7)ok=false;}if(!ok)continue;e0=0;for(auto&q:f)for(int x:q)e0+=max(0,x-1);if(e0>mx0)continue;for(int i=0;i<4;i++)for(int o=0;o<8;o++)w0[ocl[i][o]]=f[i][o];break;}
  // exact cover for W: every class at most once, not one of T's, every couple orbit exactly as often as still needed
  int T_[4]={0,rk(7),rk(7),rk(7)};int need[71];for(int z=0;z<70;z++)need[orb[z]]=osz[z]==1?1:3-u[z];bool cap[71];for(int z=0;z<71;z++)cap[z]=z<70;bool ok=true;
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){int z=cls[7*i+T_[i]][7*j+T_[j]];if(!cap[z])ok=false;cap[z]=false;if(--need[orb[z]]<0)ok=false;}if(!ok)continue;
  u128 rem=0;for(int o=0;o<no;o++)rem|=(u128)(need[o]+4)<<(3*o);
  vector<Q> ls;for(auto&q:allq){bool k=true;int cnt[24]={};for(int z:q.k){if(!cap[z]||++cnt[orb[z]]>need[orb[z]]){k=false;break;}}if(k)ls.push_back(q.q);}
  nodes=0;done=false;dsam++;rec(0,ls,0u,0,rem);tn+=nodes;if(!done)continue;found++;
  printf("%d",0);{ // base weeks W, aW, a2W, W0, then the three transversals
   int cg[8][4];memcpy(cg,sol,sizeof cg);int t4[3][4];for(int i=0;i<4;i++)t4[0][i]=T_[i];for(int t=1;t<3;t++)for(int i=0;i<4;i++)t4[t][PI[i]]=2*t4[t-1][i]%7;
   for(int t=0;t<3;t++){for(auto&q:cg)for(int&x:q){printf(" %d",x);x=al[x];}}for(auto&q:G0)for(int x:q)printf(" %d",x);for(auto&q:t4)for(int x:q)printf(" %d",x);puts("");fflush(stdout);}
 }
 fprintf(stderr,"samples %ld designs %ld nodes %ld\n",dsam,found,tn);}

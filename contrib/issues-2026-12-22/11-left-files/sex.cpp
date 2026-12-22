/* Which sets of m bowler cycles can have exact lanes (each lane pair once) under a symmetry of order 3 with four cycles of lane pairs: complete.
   For each set: every way one cycle of lane pairs can show the set exactly (exact cover), then four disjoint ways. usage: sex season perm 0 m out */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <ctime>
#include <vector>
#include <algorithm>
#include <map>
#include <array>
using namespace std;typedef uint64_t U;static U s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int v,G,R,q,F,g[64],cls[64],sh[64],nc;static vector<vector<vector<int>>> W;
struct Gp{vector<pair<int,int>> m;int w,i;bool fx;};static vector<Gp> gp;/* representatives: (cycle, shift) of each member that counts */
struct Wk{bool fx;vector<int> at;int w;};/* moving: at[lane]=group or -1. fixed: at[slot]: slot<F fixed lanes, then F+j = lane cycle j; off[] = start in the cycle */
static vector<Wk> wk;static int lam[16][8];static int cnt[64][16],dev[64],D[64],pen[40];static int st[256];
static inline int L(int l,int a){return lam[l][a];}
static int put(int x,int l,int d){int e=0;for(auto&[c,a]:gp[x].m){int z=lam[l][a];int&k=cnt[c][z];int p=pen[k+d]-pen[k];k+=d;if(p){e+=D[dev[c]+p]-D[dev[c]];dev[c]+=p;}}return e;}
typedef uint64_t U64;static int m_;static vector<U64> colv[4];static long nodes=0,ncol=0,sols=0;static U64 X36;static int NB;static vector<int> bwk,bfix;static U64 msk[80][3];static vector<array<int,2>> op[36];static int wused[16];static long lim_=-1;
static void cdfs(int t,U64 un,U64 used){nodes++;if(!un){colv[t].push_back(used);ncol++;return;}
  int b=-1,bc=1<<30;for(U64 z=un;z;z&=z-1){int i=__builtin_ctzll(z),c=0;for(auto&o:op[i]){U64 M=msk[o[0]][o[1]];if((M&~un)||(wused[bwk[o[0]]]&(bfix[o[0]]?7:1<<o[1]))||(used>>o[0]&1))continue;c++;}if(c<bc){bc=c;b=i;if(!c)return;}}
  for(auto&o:op[b]){U64 M=msk[o[0]][o[1]];int bit=bfix[o[0]]?7:1<<o[1];if((M&~un)||(wused[bwk[o[0]]]&bit)||(used>>o[0]&1))continue;wused[bwk[o[0]]]|=bit;cdfs(t,un&~M,used|1ULL<<o[0]);wused[bwk[o[0]]]^=bit;}}
static U64 pick[4];static vector<array<U64,4>> found;
static void join(int d,U64 u,U64 need,vector<U64>*A){if(d==4){if(u==need){sols++;if(found.size()<1000)found.push_back({pick[0],pick[1],pick[2],pick[3]});}return;}
  int b=-1;for(int i=0;i<4;i++)if(!pick[i]&&(b<0||A[i].size()<A[b].size()))b=i;for(U64 c:A[b]){pick[b]=c;vector<U64> N[4];U64 can=u|c;bool ok=true;for(int i=0;i<4&&ok;i++)if(!pick[i]){for(U64 x:A[i])if(!(x&c)){N[i].push_back(x);can|=x;}ok=!N[i].empty();}if(ok&&(can&need)==need)join(d+1,u|c,need,N);pick[b]=0;}}
int main(int ac,char**a){FILE*f=fopen(a[1],"r");if(fscanf(f,"%d %d %d",&v,&G,&R)!=3)return 1;W.resize(R);map<vector<int>,pair<int,int>> ix;for(int w=0;w<R;w++){int n;if(fscanf(f,"%d",&n)!=1)return 1;W[w].resize(n);for(int i=0;i<n;i++){int k;if(fscanf(f,"%d",&k)!=1)return 1;W[w][i].resize(k);for(int&x:W[w][i])if(fscanf(f,"%d",&x)!=1)return 1;auto t=W[w][i];sort(t.begin(),t.end());ix[t]={w,i};}}
 f=fopen(a[2],"r");for(int i=0;i<v;i++)if(fscanf(f,"%d",&g[i])!=1)return 1;F=atoi(a[3]);int B=0;
 memset(cls,-1,sizeof cls);for(int i=0;i<v;i++)if(cls[i]<0){int x=i,k=0;do{cls[x]=nc;sh[x]=k++;x=g[x];}while(x!=i);if(!q)q=k;if(k!=q){puts("cycles differ");return 1;}nc++;}
 if((G-F)%q){puts("lanes");return 1;}for(int l=0;l<G;l++)for(int k=0;k<q;k++)lam[l][k]=l<F?l:F+(l-F)/q*q+((l-F)%q-k+q)%q;
 auto img=[&](pair<int,int> p){auto t=W[p.first][p.second];for(int&x:t)x=g[x];sort(t.begin(),t.end());auto it=ix.find(t);if(it==ix.end()){puts("not a symmetry");exit(1);}return it->second;};
 vector<int> dw(R,0);for(int w=0;w<R;w++)if(!dw[w]){int w2=img({w,0}).first;for(size_t i=0;i<W[w].size();i++)if(img({w,(int)i}).first!=w2){puts("weeks not kept");return 1;}Wk k;k.w=w;k.fx=w2==w;for(int x=w;!dw[x];x=img({x,0}).first)dw[x]=1;
   vector<int> dg(W[w].size(),0);vector<int> fx,mv;for(size_t i=0;i<W[w].size();i++)if(!dg[i]){Gp z;z.w=w;z.i=i;z.fx=false;if(k.fx){auto j=img({w,(int)i});z.fx=j.second==(int)i;for(auto p=j;p.second!=(int)i;p=img(p))dg[p.second]=1;}if(z.fx)z.m.push_back({cls[W[w][i][0]],0});else for(int x:W[w][i])z.m.push_back({cls[x],sh[x]});(z.fx?fx:mv).push_back(gp.size());gp.push_back(z);}
   if(!k.fx){for(int x:fx)mv.push_back(x);k.at.assign(G,-1);if((int)mv.size()>G){puts("groups");return 1;}for(size_t i=0;i<mv.size();i++)k.at[i]=mv[i];}else{int C=(G-F)/q;if((int)fx.size()>F||(int)mv.size()>C){printf("does not fit: week %d has %zu kept groups and %zu cycles\n",w+1,fx.size(),mv.size());return 1;}k.at.assign(F+C,-1);for(size_t i=0;i<fx.size();i++)k.at[i]=fx[i];for(size_t i=0;i<mv.size();i++)k.at[F+i]=mv[i];}wk.push_back(k);}
 int lo=R/G,hi=(R+G-1)/G;for(int x=0;x<40;x++)pen[x]=x<lo?lo-x:x>hi?x-hi:0;for(int x=0;x<64;x++)D[x]=10*x+(x?B:0);printf("order %d, cycles %d, base weeks %zu, group cycles %zu\n",q,nc,wk.size(),gp.size());

 /* complete: every set of m cycles of bowlers that can all be exact */
 m_=atoi(a[4+0]);if(F){puts("needs F=0");return 1;}int tw=-1;NB=gp.size();for(size_t w=0;w<wk.size();w++)for(int x:wk[w].at)if(x>=0){}
 bwk.resize(NB);bfix.resize(NB);for(size_t w=0;w<wk.size();w++){for(int x:wk[w].at)if(x>=0){bwk[x]=w;bfix[x]=wk[w].fx;}int n=0;for(int x:wk[w].at)n+=x>=0;if(wk[w].fx&&n==4)tw=w;}
 vector<int> tr;for(int x:wk[tw].at)if(x>=0)tr.push_back(x);FILE*O=fopen(a[5],"w");long good=0,tried=0;
 for(int S=0;S<1<<nc;S++)if(__builtin_popcount(S)==m_){tried++;X36=0;for(int c=0;c<nc;c++)if(S>>c&1)X36|=7ULL<<(3*c);for(auto&o:op)o.clear();U64 need=0;
  for(int x=0;x<NB;x++)for(int z=0;z<3;z++){U64 M=0;for(auto&[c,sft]:gp[x].m)M|=1ULL<<(3*c+(z-sft+3)%3);msk[x][z]=M&X36;if(msk[x][z]&&bwk[x]!=tw){need|=1ULL<<x;for(U64 y=msk[x][z];y;y&=y-1)op[__builtin_ctzll(y)].push_back({x,z});}}
  bool ok=true;for(int t=0;t<4&&ok;t++){colv[t].clear();memset(wused,0,sizeof wused);wused[tw]=7;cdfs(t,X36&~msk[tr[t]][0],1ULL<<tr[t]);ok=!colv[t].empty();}if(!ok)continue;for(int t:tr)need|=1ULL<<t;long s0=sols;memset(pick,0,sizeof pick);found.clear();join(0,0,need,colv);if(sols>s0){good++;for(auto&f:found){fprintf(O,"%d",S);for(U64 z:f)fprintf(O," %llu",(unsigned long long)z);fputs("\n",O);}}}
 printf("sets of %d cycles: %ld tried, %ld can be exact (%d bowlers off); columns %ld, covers %ld, nodes %ld, %.0fs\n",m_,tried,good,(nc-m_)*q,ncol,sols,nodes,clock()/1e6);}

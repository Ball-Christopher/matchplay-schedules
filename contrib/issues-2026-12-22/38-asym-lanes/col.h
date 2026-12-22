/* Exact lane solver for fixed weeks, no wrapped lanes. A "column" is what one lane pair holds over the season: one group or nothing
   each week. Bowlers it serves fewer than lo or more than hi times are off. G columns must use every group exactly once, with at most K
   bowlers off in all. Lane pairs are told apart by their group in a week that uses all G (or, if none does, by a dummy group). Complete. */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#include <ctime>
using namespace std;typedef unsigned __int128 M128;
struct Season{int v,G,R;vector<vector<vector<int>>> w;};
struct Col{M128 g;uint32_t off;};
struct ColSolver{
 int v,G,R,K,lo,hi,ng;vector<vector<uint32_t>> gm;vector<vector<int>> gid;vector<int> ord;long nodes=0,limit=-1,ncol=0;bool capped=false;vector<vector<Col>> C;vector<M128> sol;vector<int> avail;
 /* bit-sliced counters: one,two,over = bowlers with count>=1, >=2, >=3 (hi==2), generic for lo=1,hi=2 */
 void gen(size_t k,uint32_t c1,uint32_t c2,uint32_t ov,M128 g,int slack,int lane,const vector<uint32_t>&rest){
  if(__builtin_popcount(ov)>K)return;if(__builtin_popcount(~(c1|rest[k])&((v==32)?~0u:((1u<<v)-1)))+0>K)return;
  if(k==ord.size()){uint32_t o=ov|(~c1&((1u<<v)-1));if(__builtin_popcount(o)<=K)C[lane].push_back({g,o});return;}
  int w=ord[k];for(size_t i=0;i<gm[w].size();i++){uint32_t m=gm[w][i];gen(k+1,c1|m,c2|(c1&m),ov|(c2&m),g|(M128)1<<gid[w][i],slack,lane,rest);}
  if((int)gm[w].size()<G)gen(k+1,c1,c2,ov,g,slack,lane,rest);}
 bool dfs(vector<vector<Col>>&A,M128 used,uint32_t off,int left){
  if(!left)return true;if(limit>=0&&nodes>limit){capped=true;return false;}nodes++;
  int b=-1;for(size_t i=0;i<A.size();i++)if(!A[i].empty()||avail[i]){if(avail[i]&&(b<0||A[i].size()<A[b].size()))b=i;}
  if(A[b].empty())return false;avail[b]=0;
  /* groups still needed must appear somewhere */
  for(auto&c:A[b]){uint32_t o=off|c.off;if(__builtin_popcount(o)>K)continue;M128 u=used|c.g;vector<vector<Col>> N(A.size());bool ok=true;M128 can=u;
   for(size_t i=0;i<A.size()&&ok;i++)if(avail[i]){for(auto&d:A[i])if(!(d.g&c.g)&&__builtin_popcount(d.off|o)<=K){N[i].push_back(d);can|=d.g;}ok=!N[i].empty();}
   if(left>1&&ok){M128 full=(((M128)1)<<ng)-1;ok=can==full;}else if(left==1){ok=u==(((M128)1)<<ng)-1;}
   if(ok){sol.push_back(c.g);if(dfs(N,u,o,left-1))return true;sol.pop_back();}if(capped)break;}
  avail[b]=1;return false;}
 /* 1 solved, 0 impossible, -1 node limit */
 int solve(const Season&s,int k,long lim=-1){v=s.v;G=s.G;R=s.R;K=k;limit=lim;nodes=0;capped=false;sol.clear();lo=R/G;hi=(R+G-1)/G;if(lo!=1||hi!=2){puts("only for one or two visits");exit(1);}
  gm.assign(R,{});gid.assign(R,{});ng=0;int w0=-1;for(int w=0;w<R;w++){for(auto&g:s.w[w]){uint32_t m=0;for(int p:g)m|=1u<<p;gm[w].push_back(m);gid[w].push_back(ng++);}if((int)gm[w].size()==G&&w0<0)w0=w;}
  if(w0<0){puts("needs a full week");exit(1);}ord.clear();for(int w=0;w<R;w++)if(w!=w0)ord.push_back(w);
  uint32_t all=(1u<<v)-1;vector<uint32_t> rest(ord.size()+1,all);rest[ord.size()]=0;
  C.assign(G,{});for(int l=0;l<G;l++)gen(0,gm[w0][l],0,0,(M128)1<<gid[w0][l],0,l,rest);
  ncol=0;for(auto&c:C)ncol+=c.size();avail.assign(G,1);vector<vector<Col>> A=C;bool r=dfs(A,0,0,G);return r?1:capped?-1:0;}
 /* lanes of the groups, in input order */
 vector<vector<int>> lanes(){vector<vector<int>> L(R);for(int w=0;w<R;w++)for(int x:gid[w]){int l=-1;for(int i=0;i<G;i++)if(sol[i]>>x&1)l=i;L[w].push_back(l);}return L;}
};

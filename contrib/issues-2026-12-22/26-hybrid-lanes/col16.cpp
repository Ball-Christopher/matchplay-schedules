/* 16 bowlers in 7 weeks (3/0/4) on 4 lane pairs: every split of the TD(4,4) fours and the 24 leftover couples into 7 weeks, and for each
   every lane layout with at most K bowlers off. Lane pairs hold one four or two couples and are never empty (28 places, 16 + 12).
   usage: col16 groups.txt K   (groups.txt: 40 lines "size members") */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <ctime>
using namespace std;typedef uint64_t U;static uint16_t g[40];static int K;static vector<U> W;static vector<int> at[40];
struct C{U u;uint16_t off;};struct X{uint16_t m;U u;};static long nodes=0;
static void par(uint16_t c,U u){if(c==0xFFFF){W.push_back(u);return;}int p=__builtin_ctz(~c);for(int i=0;i<40;i++)if(g[i]>>p&1&&!(g[i]&c))par(c|g[i],u|1ULL<<i);}
static vector<X> cont(U w){vector<X> r;vector<int> two;for(int i=0;i<40;i++)if(w>>i&1){if(__builtin_popcount(g[i])==4)r.push_back({g[i],1ULL<<i});else two.push_back(i);}for(size_t a=0;a<two.size();a++)for(size_t b=0;b<a;b++)r.push_back({(uint16_t)(g[two[a]]|g[two[b]]),1ULL<<two[a]|1ULL<<two[b]});return r;}
static void gen(vector<vector<X>>&w,size_t k,uint16_t a,uint16_t b,uint16_t o,U u,vector<C>&out){if(__builtin_popcount(o)>K)return;if(k==w.size()){uint16_t f=o|(uint16_t)~a;if(__builtin_popcount(f)<=K)out.push_back({u,f});return;}for(auto&x:w[k])gen(w,k+1,a|x.m,b|(a&x.m),o|(b&x.m),u|x.u,out);}
static bool dfs(vector<vector<C>>&L,int l,U used,uint16_t off){nodes++;if(l==4)return used==(1ULL<<40)-1;for(auto&c:L[l])if(!(c.u&used)&&__builtin_popcount(c.off|off)<=K&&dfs(L,l+1,used|c.u,c.off|off))return true;return false;}
static bool lanes(const vector<U>&s){vector<vector<X>> w;for(U x:s)w.push_back(cont(x));int b=0;for(int i=0;i<7;i++)if(w[i].size()<w[b].size())b=i;swap(w[0],w[b]);vector<vector<X>> rest(w.begin()+1,w.end());
 /* fix the least varied week: every way of pairing its couples up, lane pairs named by what they hold */
 vector<vector<X>> ways;U all=0;for(auto&x:w[0])all|=x.u;auto rec=[&](auto&&self,U u,vector<X>&c)->void{if(u==all){ways.push_back(c);return;}int i=__builtin_ctzll(all&~u);for(auto&x:w[0])if(x.u>>i&1&&!(x.u&u)){c.push_back(x);self(self,u|x.u,c);c.pop_back();}};vector<X> c;rec(rec,0,c);
 for(auto&y:ways){if(y.size()!=4){puts("bad");exit(1);}vector<vector<C>> L(4);for(int l=0;l<4;l++)gen(rest,0,y[l].m,0,0,y[l].u,L[l]);if(dfs(L,0,0,0))return true;}return false;}
int main(int c,char**a){FILE*f=fopen(a[1],"r");K=atoi(a[2]);for(int i=0;i<40;i++){int n,x;if(fscanf(f,"%d",&n)!=1)return 1;g[i]=0;while(n--){if(fscanf(f,"%d",&x)!=1)return 1;g[i]|=1<<x;}}par(0,0);for(size_t k=0;k<W.size();k++)for(int i=0;i<40;i++)if(W[k]>>i&1)at[i].push_back(k);
 long n=0,ok=0;vector<U> s;clock_t t=clock();auto rec=[&](auto&&self,U u)->void{if(u==(1ULL<<40)-1){if(s.size()==7){n++;ok+=lanes(s);}return;}if(s.size()==7)return;int b=-1,bn=1<<30;for(int i=0;i<40;i++)if(!(u>>i&1)){int m=0;for(int k:at[i])m+=!(W[k]&u);if(m<bn){bn=m;b=i;if(!m)return;}}for(int k:at[b])if(!(W[k]&u)){s.push_back(W[k]);self(self,u|W[k]);s.pop_back();}};rec(rec,0);
 printf("weeks %zu, splits %ld, with at most %d off: %ld, %ld nodes, %.1fs\n",W.size(),n,K,ok,nodes,(clock()-t)/1e6);}

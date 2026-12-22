/* Fewest visits out in a round where every week has exactly one group on every lane pair: a lane pair's column takes one group from every week, and
   the columns share out the groups. Lists every column by its own visits out, then finds by exact cover the least total. usage: colpart in.txt [round] */
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;
int v,n,L,m,lo,hi;vector<vector<uint64_t>> F;struct C{uint64_t g;};vector<vector<uint64_t>> col(64);long nodes;int mx;
void gen(int w,uint64_t u,uint64_t t,uint64_t h,uint64_t f,int ex,uint64_t g){/* visited once, twice, three times, exactly tracked as counters */
  if(ex>mx)return;if(w==m){int e=ex+(lo>=1?__builtin_popcountll(((1ULL<<v)-1)&~u):0);if(e<=mx)col[e].push_back(g);return;}
  for(int i=0;i<n;i++){uint64_t x=F[w][i];int e=ex+(hi==1?__builtin_popcountll(u&x):hi==2?__builtin_popcountll(t&x):0);gen(w+1,u|x,t|(u&x),h,f,e,g|1ULL<<(w*n+i));}}
/* exact cover: next uncovered group of week 1 names the lane pair */
vector<vector<pair<int,uint64_t>>> by;
bool cover(int l,uint64_t used,int left,int mn){nodes++;if(l==n)return true;if(left<mn*(n-l))return false;for(auto&c:by[l]){if(c.first>left-mn*(n-l-1))break;if(!(c.second&used)&&cover(l+1,used|c.second,left-c.first,mn))return true;}return false;}
int main(int ac,char**av){FILE*f=fopen(av[1],"r");int R=ac>2?atoi(av[2]):0,len[4],x,o=0;if(fscanf(f,"%d %d %d",&v,&n,&L)!=3)return 1;for(int i=0;i<L;i++)if(fscanf(f,"%d",len+i)!=1)return 1;for(int i=0;i<3;i++)if(fscanf(f,"%d",&x)!=1)return 1;for(int i=0;i<R;i++)o+=len[i];m=len[R];lo=m/n;hi=(m+n-1)/n;if(lo!=1||hi!=2)return 3;
  for(int w=0;w<o+m;w++){int k,s;if(fscanf(f,"%d",&k)!=1)return 1;vector<uint64_t> g(k,0);for(auto&q:g){if(fscanf(f,"%d %d",&x,&s)!=2)return 1;for(int j=0;j<s;j++)if(fscanf(f,"%d",&x)!=1)return 1;else q|=1ULL<<x;}if(w>=o){if(k!=n)return 2;F.push_back(g);}}
  mx=6;gen(0,0,0,0,0,0,0);int mn=-1;printf("columns by visits out:");for(int e=0;e<=mx;e++)if(!col[e].empty()){if(mn<0)mn=e;printf(" %d:%zu",e,col[e].size());}printf("\n");
  by.resize(n);for(int e=0;e<=mx;e++)for(uint64_t c:col[e])by[__builtin_ctzll(c)].push_back({e,c});
  for(int T=mn*n;;T++){if(T-mn*(n-1)>mx){printf("total %d needs columns above %d: stopped, so at least %d\n",T,mx,T);return 0;}nodes=0;bool y=cover(0,0,T,mn);printf("total %d: %s (%ld nodes)\n",T,y?"POSSIBLE":"impossible",nodes);fflush(stdout);if(y)return 0;}}

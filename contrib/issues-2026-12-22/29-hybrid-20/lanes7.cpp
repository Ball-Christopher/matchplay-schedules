/* Complete lane answers on N lane pairs (default 7) for each grouping on stdin: for w = 0, 1, 2 wraps (two doubles of a week sharing a lane pair),
   the fewest bowlers off lane balance (each lane pair once or twice in 8 weeks), by listing every season one lane pair can have with some bowlers excused
   and covering the groups with N disjoint ones. usage: lanes7 maxoff maxwraps [N] < groupings */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;typedef uint64_t u;static const uint32_t FULL=(1u<<20)-1;static int N=7;
static int ng,gn[8],id[8][10];static uint32_t gm[64],ex;static vector<u> col;static u ch[10];static long nodes;
static void rec(int w,uint32_t o,uint32_t t,u s){if(__builtin_popcount(FULL&~(o|ex))>4*(8-w))return;if(w==8){if(s)col.push_back(s);return;}
  for(int i=0;i<gn[w];i++){uint32_t m=gm[id[w][i]];if(m&t&~ex)continue;rec(w+1,o|m,t|(o&m),s|1ull<<id[w][i]);}if(gn[w]<N)rec(w+1,o,t,s);}
static bool cov(int d,u un,const vector<u>&L){nodes++;if(!un)return true;if(d==N)return false;int c[64]={0};for(u x:L)for(u m=x;m;m&=m-1)c[__builtin_ctzll(m)]++;int b=-1;for(u m=un;m;m&=m-1){int g=__builtin_ctzll(m);if(b<0||c[g]<c[b])b=g;}if(!c[b])return false;
  for(u x:L)if(x>>b&1){vector<u>K;for(u y:L)if(!(x&y))K.push_back(y);ch[d]=x;if(cov(d+1,un&~x,K))return true;}return false;}
static bool test(int k){/* some set of k excused bowlers works */for(uint32_t s=(1u<<k)-1;s<=FULL;){ex=s;col.clear();rec(0,0,0,0);if(cov(0,(1ull<<ng)-1,col))return true;if(!k)return false;uint32_t c=s&-s,r=s+c;s=(((r^s)>>2)/c)|r;}return false;}
int main(int c,char**v){int mo=atoi(v[1]),mw=atoi(v[2]);if(c>3)N=atoi(v[3]);char ln[400];int q=0;while(fgets(ln,400,stdin)){if(strlen(ln)<167)continue;q++;vector<vector<uint32_t>> W(8);for(int w=0;w<8;w++)for(int g=0;g<10;g++){uint32_t m=0;for(int p=0;p<20;p++)if(ln[w*21+p]=='0'+g)m|=1u<<p;if(m)W[w].push_back(m);}
    int over=0;for(auto&w:W)over+=max(0,(int)w.size()-N);printf("grouping %d (groups",q);for(auto&w:W)printf(" %zu",w.size());printf(")");
    for(int wr=0;wr<=mw;wr++){if(wr<over){printf(" | %d wraps: no room",wr);continue;}
      /* all sets of wr wraps */vector<vector<vector<uint32_t>>> S{W};for(int i=0;i<wr;i++){vector<vector<vector<uint32_t>>> T;for(auto&X:S)for(int w=0;w<8;w++)for(size_t a=0;a<X[w].size();a++)for(size_t b=0;b<a;b++)if(__builtin_popcount(X[w][a])==2&&__builtin_popcount(X[w][b])==2){auto Y=X;Y[w][b]|=Y[w][a]|1u<<31;Y[w].erase(Y[w].begin()+a);for(auto&g:Y)sort(g.begin(),g.end());T.push_back(Y);}sort(T.begin(),T.end());T.erase(unique(T.begin(),T.end()),T.end());S=T;}
      int best=-1;for(int k=0;k<=mo&&best<0;k++)for(auto&X:S){bool ok=true;ng=0;for(int w=0;w<8;w++){gn[w]=X[w].size();if(gn[w]>N)ok=false;for(int i=0;i<gn[w]&&ok;i++){gm[ng]=X[w][i]&FULL;id[w][i]=ng++;}}if(!ok)continue;if(test(k)){best=k;break;}}
      printf(" | %d wraps (%zu ways): ",wr,S.size());if(best<0)printf("more than %d off",mo);else{printf("%d off",best);if(best==0||wr==0){printf(" lanes");for(int d=0;d<N;d++){printf(" /");for(u m=ch[d];m;m&=m-1)printf(" %x",gm[__builtin_ctzll(m)]);}}}fflush(stdout);}
    puts("");}}

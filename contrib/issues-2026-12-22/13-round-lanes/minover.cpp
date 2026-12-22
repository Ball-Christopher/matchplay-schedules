/* Bound for rounds of uniform weeks: one trio week that fills every lane pair, the rest foursomes, weeks = lane pairs (so everyone should visit each once).
   m(q) = fewest bowlers without a visit on a lane pair that gets a trio and q foursomes, by exact search on the number of repeat visits allowed.
   Then min over ways to share the foursomes among the lane pairs. Visits out = 2 x bowlers without a visit. usage: minover in.txt [round] [maxrepeats] */
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;
int v,n,L,W4;vector<uint64_t> tri;vector<vector<uint64_t>> F;long nodes;uint64_t ALL;
/* c = visited, ov = repeats still allowed, sk = weeks still allowed to be skipped */
bool go(int w,uint64_t c,int ov,int sk){nodes++;if(w==W4)return true;for(uint64_t g:F[w]){int o=__builtin_popcountll(g&c);if(o<=ov&&go(w+1,c|g,ov-o,sk))return true;}return sk&&go(w+1,c,ov,sk-1);}
int main(int ac,char**av){FILE*f=fopen(av[1],"r");int R=ac>2?atoi(av[2]):0,mo=ac>3?atoi(av[3]):40;int len[4],x,o=0;if(fscanf(f,"%d %d %d",&v,&n,&L)!=3)return 1;for(int i=0;i<L;i++)if(fscanf(f,"%d",len+i)!=1)return 1;for(int i=0;i<3;i++)if(fscanf(f,"%d",&x)!=1)return 1;for(int i=0;i<R;i++)o+=len[i];ALL=(1ULL<<v)-1;
  for(int w=0;w<o+len[R];w++){int k;if(fscanf(f,"%d",&k)!=1)return 1;vector<uint64_t> g(k,0);int s=0;for(auto&m:g){if(fscanf(f,"%d %d",&x,&s)!=2)return 1;for(int j=0;j<s;j++)if(fscanf(f,"%d",&x)!=1)return 1;else m|=1ULL<<x;}if(w<o)continue;if(s==3)tri=g;else F.push_back(g);}
  W4=F.size();if(W4!=len[R]-1||(int)tri.size()!=n)return 2;int tot=0;for(auto&w:F)tot+=w.size();vector<int> m(W4+1);
  for(int q=W4;q>=0;q--){int ov=max(0,3+4*q-v);bool y=false,cut=false;for(;!y;ov++){if(ov>mo){cut=true;break;}for(uint64_t t:tri)if(go(0,t,ov,W4-q)){y=true;break;}if(y)break;}m[q]=v-3-4*q+ov;printf("%d foursomes: at least %d without a visit%s (nodes so far %ld)\n",q,m[q],cut?" (cut)":"",nodes);fflush(stdout);if(q<=1)continue;}
  vector<int> d(tot+1,1<<20);d[0]=0;vector<vector<int>> from;for(int l=0;l<n;l++){vector<int> e(tot+1,1<<20),h(tot+1,-1);for(int t=0;t<=tot;t++)for(int q=0;q<=min(W4,t);q++)if(d[t-q]+m[q]<e[t])e[t]=d[t-q]+m[q],h[t]=q;d=e;from.push_back(h);}
  printf("round: at least %d without a visit, %d visits out; foursomes per lane pair",d[tot],2*d[tot]);for(int l=n-1,t=tot;l>=0;l--){printf(" %d",from[l][t]);t-=from[l][t];}printf("\n");}

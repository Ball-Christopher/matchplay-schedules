/* One round's lane layouts by annealing. Groups fixed; moves: swap two lane pairs in a week, swap two separate twos in a week. */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <ctime>
using namespace std;
static uint64_t rs=88172645463325252ULL; static inline unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);} static inline double ur(){return (rnd()&0xffffff)/16777216.0;}
struct G{int s,p[4];};
struct Round{int v,n,W; vector<vector<G>> g; vector<vector<int>> l0;
  bool read(const char*f){FILE*h=fopen(f,"r");if(!h||fscanf(h,"%d %d %d",&v,&n,&W)!=3)return false;g.resize(W);l0.resize(W);
    for(int w=0;w<W;w++)for(int l=0;l<n;l++){int k;if(fscanf(h,"%d",&k)!=1)return false;while(k--){G x;if(fscanf(h,"%d",&x.s)!=1)return false;for(int i=0;i<x.s;i++)if(fscanf(h,"%d",&x.p[i])!=1)return false;g[w].push_back(x);l0[w].push_back(l);}}fclose(h);return true;}};
typedef vector<vector<int>> Lay;
struct Walk{Round&R;Lay l;int c[64][16];int lo,hi;int cost;double T;
  Walk(Round&r):R(r),l(r.l0){lo=R.W/R.n;hi=(R.W+R.n-1)/R.n;T=.35;shuffle();}
  int pen(int x){return x<lo?lo-x:x>hi?x-hi:0;}
  void count(){memset(c,0,sizeof c);cost=0;for(int w=0;w<R.W;w++)for(size_t i=0;i<l[w].size();i++)for(int j=0;j<R.g[w][i].s;j++)c[R.g[w][i].p[j]][l[w][i]]++;for(int b=0;b<R.v;b++)for(int x=0;x<R.n;x++)cost+=pen(c[b][x]);}
  void shuffle(){for(auto&w:l){vector<int>p(R.n);for(int i=0;i<R.n;i++)p[i]=i;for(int i=R.n-1;i;i--)swap(p[i],p[rnd()%(i+1)]);for(int&x:w)x=p[x];}count();}
  int mv(const G&g,int a,int b){int d=0;for(int i=0;i<g.s;i++){int*q=c[g.p[i]];d-=pen(q[a])+pen(q[b]);q[a]--;q[b]++;d+=pen(q[a])+pen(q[b]);}return d;}
  bool step(){int w=rnd()%R.W;auto&L=l[w];auto&g=R.g[w];int d=0;
    if(ur()<.6){int a=rnd()%R.n,b=rnd()%R.n;if(a==b)return false;for(size_t i=0;i<L.size();i++){if(L[i]==a){d+=mv(g[i],a,b);L[i]=b;}else if(L[i]==b){d+=mv(g[i],b,a);L[i]=a;}}
      if(d<=0||ur()<exp(-d/T)){cost+=d;return true;}
      for(size_t i=0;i<L.size();i++){if(L[i]==a){mv(g[i],a,b);L[i]=b;}else if(L[i]==b){mv(g[i],b,a);L[i]=a;}}return false;}
    int x=rnd()%L.size(),y=rnd()%L.size();if(g[x].s!=2||g[y].s!=2||L[x]==L[y])return false;int a=L[x],b=L[y];d=mv(g[x],a,b)+mv(g[y],b,a);
    if(d<=0||ur()<exp(-d/T)){L[x]=b;L[y]=a;cost+=d;return true;}mv(g[x],b,a);mv(g[y],a,b);return false;}
  bool solve(double T0,double T1,long it){for(long i=0;i<it;i++){if(i%256==0)T=T0*pow(T1/T0,(double)i/it);step();if(!cost)return true;}return false;}
};

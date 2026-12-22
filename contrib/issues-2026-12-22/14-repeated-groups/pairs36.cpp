// 36 bowlers: is there a clash-free pair of weeks that both avoid round 1's last pattern?  Complete: lists every week (exact cover on
// the most constrained bowler), then compares all pairs by bitmask of the free couples, split by the trio holding bowler 1.
//   pairs36 PROBLEM(V, tail weeks, then the tail's rows)
#include <cstdio>
#include <vector>
#include <map>
#include <cstdint>
#include <cstring>
#include <algorithm>
using namespace std;typedef uint64_t M;struct B{M a[5];};int V;M fr[41];int eid[41][41],ne;vector<B> wk;vector<int> key_;struct T{M m;B e;int id;};vector<vector<T>> by;long nodes;
void go(M f,B e,int k){nodes++;if(!f){wk.push_back(e);key_.push_back(k);return;}int bx=0,bc=1e9;for(M y=f;y;y&=y-1){int x=__builtin_ctzll(y),c=0;for(auto&t:by[x])c+=!(t.m&~f);if(c<bc){bc=c;bx=x;if(c<2)break;}}for(auto&t:by[bx])if(!(t.m&~f)){B n=e;for(int i=0;i<5;i++)n.a[i]|=t.e.a[i];go(f&~t.m,n,(t.m>>1&1)?t.id:k);}}
int main(int c,char**v){FILE*f=fopen(v[1],"r");int t;fscanf(f,"%d%d",&V,&t);for(int p=1;p<=V;p++)fr[p]=(((1ull<<V)-1)<<1)&~(1ull<<p);vector<int>w(V);for(int i=0;i<t;i++){for(int&x:w)fscanf(f,"%d",&x);for(int j=0;j<V;j++)for(int q=j/3*3;q<j/3*3+3;q++)fr[w[j]]&=~(1ull<<w[q]);}
 for(int p=1;p<=V;p++)for(int q=1;q<p;q++)if(fr[p]>>q&1)eid[p][q]=eid[q][p]=ne++;by.resize(V+1);int nt=0;for(int a=1;a<=V;a++)for(int b=a+1;b<=V;b++)if(fr[a]>>b&1)for(int d=b+1;d<=V;d++)if(fr[a]>>d&1&&fr[b]>>d&1){T x;memset(&x,0,sizeof x);x.m=1ull<<a|1ull<<b|1ull<<d;x.id=nt++;for(int e:{eid[a][b],eid[a][d],eid[b][d]})x.e.a[e/64]|=1ull<<e%64;for(int p:{a,b,d})by[p].push_back(x);}
 go(((1ull<<V)-1)<<1,B{},0);printf("V %d tail %d free couples %d trios %d weeks %zu nodes %ld\n",V,t,ne,nt,wk.size(),nodes);fflush(stdout);
 map<int,vector<B>>g;for(size_t i=0;i<wk.size();i++)g[key_[i]].push_back(wk[i]);long cmp=0,hit=0;map<int,long> per;for(auto&x:g){auto&X=x.second;for(auto&y:g)if(x.first<y.first){ // bowler 1's trios must share only bowler 1
   bool ok=false;for(auto&s:by[1])if(s.id==x.first)for(auto&r:by[1])if(r.id==y.first)ok=!((s.m&r.m)&~2ull);if(!ok)continue;auto&Y=y.second;for(auto&p:X)for(auto&q:Y){cmp++;if(!((p.a[0]&q.a[0])|(p.a[1]&q.a[1])|(p.a[2]&q.a[2])|(p.a[3]&q.a[3])|(p.a[4]&q.a[4]))){hit++;if(hit<=20){printf("PAIR");for(auto*z:{&p,&q}){for(int a=1;a<=V;a++)for(auto&tt:by[a])if(__builtin_ctzll(tt.m)==a){bool in=true;for(int i=0;i<5;i++)in&=!(tt.e.a[i]&~z->a[i]);if(in){M m=tt.m;for(;m;m&=m-1)printf(" %d",__builtin_ctzll(m));}}}puts("");}}}}}
 printf("compared %ld clash-free pairs %ld\n",cmp,hit);}

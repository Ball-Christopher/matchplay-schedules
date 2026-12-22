/* Exact: fewest visits out within the rounds over three copies of a five-week round on 4 lane pairs with 4 groups every week, when every bowler
   is exact over the season (15 weeks: 3 or 4 visits everywhere). Bowlers may be renamed freely between rounds.
   All layouts of the round are reduced to types (the multiset of the bowlers' visit counts, up to renaming lane pairs). Triples of types are taken
   in order of total, with every lane renaming of rounds 2 and 3, and an exact three-way matching of bowlers is searched for.
   usage: join3 in.txt maxtotal */
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <cstdint>
using namespace std;
typedef uint16_t V;int v,n,L;struct G{int s,p[4],l;};
static V pack(const int*c){return c[0]|c[1]<<4|c[2]<<8|c[3]<<12;}
int P4[24][4];static V per(V x,int k){V r=0;for(int l=0;l<4;l++)r|=(x>>(4*l)&15)<<(4*P4[k][l]);return r;}
typedef vector<pair<V,int>> MS;static MS ms(vector<V> a){sort(a.begin(),a.end());MS m;for(V x:a)if(!m.empty()&&m.back().first==x)m.back().second++;else m.push_back({x,1});return m;}
static bool okv(int s){for(int l=0;l<4;l++){int x=s>>(4*l)&15;if(x<3||x>4)return false;}return true;}
struct Join{MS a,b,c;vector<vector<vector<int>>> t;long nodes=0; /* t[i][j] = index in c completing a[i]+b[j], or empty */
  bool go(){int bi=-1,bo=1e9;for(size_t i=0;i<a.size();i++)if(a[i].second){int o=0;for(size_t j=0;j<b.size();j++)if(b[j].second)for(int k:t[i][j])o+=min(b[j].second,c[k].second);if(o<a[i].second)return false;if(o<bo)bo=o,bi=i;}
    if(bi<0)return true;nodes++;a[bi].second--;for(size_t j=0;j<b.size();j++)if(b[j].second)for(int k:t[bi][j])if(c[k].second){b[j].second--;c[k].second--;if(go())return true;b[j].second++;c[k].second++;}a[bi].second++;return false;}
  bool run(){t.assign(a.size(),vector<vector<int>>(b.size()));for(size_t i=0;i<a.size();i++){int o=0;for(size_t j=0;j<b.size();j++)for(size_t k=0;k<c.size();k++)if(okv((int)a[i].first+b[j].first+c[k].first))t[i][j].push_back(k),o++;if(!o)return false;}return go();}};
int main(int ac,char**av){FILE*f=fopen(av[1],"r");int len,x;if(fscanf(f,"%d %d %d",&v,&n,&L)!=3)return 1;for(int i=0;i<L;i++)if(fscanf(f,"%d",&len)!=1)return 1;for(int i=0;i<3;i++)if(fscanf(f,"%d",&x)!=1)return 1;if(n!=4||len!=5||L!=3)return 2;vector<vector<G>> W(5);
  for(auto&w:W){int k;if(fscanf(f,"%d",&k)!=1||k!=4)return 1;w.resize(4);for(auto&g:w){if(fscanf(f,"%d %d",&g.l,&g.s)!=2)return 1;for(int j=0;j<g.s;j++)if(fscanf(f,"%d",g.p+j)!=1)return 1;}}
  int p[4]={0,1,2,3};for(int k=0;k<24;k++){for(int i=0;i<4;i++)P4[k][i]=p[i];next_permutation(p,p+4);}
  map<int,set<vector<V>>> ty;for(int q=0;q<331776;q++){int k[5]={0,q%24,q/24%24,q/576%24,q/13824};vector<int> c(v*4,0);for(int w=0;w<5;w++)for(int i=0;i<4;i++)for(int j=0;j<W[w][i].s;j++)c[W[w][i].p[j]*4+P4[k[w]][i]]++;int e=0;for(int y:c)e+=y<1?1:y>2?y-2:0;
    vector<V> a(v),best;for(int b=0;b<v;b++)a[b]=pack(&c[b*4]);for(int z=0;z<24;z++){vector<V> r(v);for(int b=0;b<v;b++)r[b]=per(a[b],z);sort(r.begin(),r.end());if(best.empty()||r<best)best=r;}ty[e].insert(best);}
  vector<pair<int,vector<V>>> A;printf("types by visits out:");for(auto&t:ty){printf(" %d:%zu",t.first,t.second.size());for(auto&a:t.second)A.push_back({t.first,a});}printf("\n");int mx=atoi(av[2]);
  for(int T=3*A[0].first;T<=mx;T++){long tr=0,js=0,nd=0;bool hit=false;for(size_t i=0;i<A.size();i++)for(size_t j=i;j<A.size();j++)for(size_t k=j;k<A.size();k++){if(A[i].first+A[j].first+A[k].first>T)break;if(A[i].first+A[j].first+A[k].first!=T)continue;tr++;
        for(int y=0;y<24&&!hit;y++){vector<V> b;for(V q:A[j].second)b.push_back(per(q,y));for(int z=0;z<24&&!hit;z++){vector<V> c;for(V q:A[k].second)c.push_back(per(q,z));Join J;J.a=ms(A[i].second);J.b=ms(b);J.c=ms(c);js++;hit=J.run();nd+=J.nodes;}}if(hit){printf("total %d POSSIBLE with %d + %d + %d\n",T,A[i].first,A[j].first,A[k].first);return 0;}}
    printf("total %d: %ld triples of types, %ld joins, %ld nodes, none\n",T,tr,js,nd);fflush(stdout);}}

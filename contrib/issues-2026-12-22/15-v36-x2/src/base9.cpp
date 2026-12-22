// 11-week clash-free runs of 36 in fours: nine weeks from one base week moved by a group G of order 9,
// two weeks transversal ({(x+a_i, i)}). Bowlers 9*layer+x. Unmet couples: 4 mixed differences, two per layer.
// Extra symmetry of order 2: (x,i) -> (m x, pi(i)).
// usage: base9 z9|z33 m(0:id 1:minus 2:reflection) pi0 pi1 pi2 pi3 [maxout maxnodes seed]
// output: unmet differences "ijd" x4 | T1 | T2 | base week (36 bowlers in fours)
#include <cstdio>
#include <vector>
#include <cstring>
#include <cstdlib>
#include <cstdint>
#include <algorithm>
#include <array>
#include <random>
using namespace std; typedef uint64_t u64; typedef unsigned __int128 u128;
int add_[9][9],neg_[9],mul_[9],pi_[4],did_[4][4][9];
struct Q{vector<int> p;u64 pt;u128 d;};
vector<Q> by[36]; long nsol=0,nbase=0,nok=0,nodes=0,maxout=1000,maxnodes=1L<<60;
struct T{int a[4];u128 d;}; vector<T> trans;
vector<const Q*> sel; u128 PURE=0,PM[4][4];
int sub(int a,int b){return add_[a][neg_[b]];}
int im(int p){return 9*pi_[p/9]+mul_[p%9];}
int pc(u128 x){return __builtin_popcountll((u64)x)+__builtin_popcountll((u64)(x>>64));}
bool dm(const int*p,u128&d){d=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){u128 b=(u128)1<<did_[p[i]/9][p[j]/9][sub(p[j]%9,p[i]%9)];if(d&b)return false;d|=b;}return true;}
void leaf(u128 used){
  nbase++; if((used&PURE)!=PURE)return;
  u128 M=~used&((((u128)1)<<70)-1);
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(pc(M&PM[i][j])<2)return;
  nok++;
  vector<const T*> c;for(auto&t:trans)if(!(t.d&~M))c.push_back(&t);
  for(size_t i=0;i<c.size();i++)for(size_t j=0;j<i;j++)if(!(c[i]->d&c[j]->d)){
    u128 L=M&~c[i]->d&~c[j]->d; int deg[4]={0};
    for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){int k=pc(L&PM[a][b]);deg[a]+=k;deg[b]+=k;}
    if(deg[0]!=2||deg[1]!=2||deg[2]!=2||deg[3]!=2)continue;
    if(nsol++>=maxout)return;
    for(int a=0;a<4;a++)for(int b=a+1;b<4;b++)for(int d=0;d<9;d++)if(L>>did_[a][b][d]&1)printf("%d%d%d ",a,b,d);
    for(auto t:{c[i],c[j]})printf("| %d %d %d %d ",t->a[0],t->a[1],t->a[2],t->a[3]);
    printf("|");for(auto q:sel)for(int x:q->p)printf(" %d",x);puts("");fflush(stdout);}
}
void rec(u64 pt,u128 used){
  nodes++; if(nsol>=maxout||nodes>maxnodes)return;
  if(pt==(1ull<<36)-1){leaf(used);return;}
  int v=__builtin_ctzll(~pt);
  for(auto&q:by[v])if(!(q.pt&pt)&&!(q.d&used)){
    u128 u=used|q.d;bool ok=true;for(int i=0;i<4&&ok;i++)for(int j=i+1;j<4;j++)if(pc(u&PM[i][j])>7){ok=false;break;}
    if(!ok)continue; sel.push_back(&q);rec(pt|q.pt,u);sel.pop_back();}
}
int main(int c,char**v){
  bool z9=!strcmp(v[1],"z9");int m=atoi(v[2]);for(int i=0;i<4;i++)pi_[i]=atoi(v[3+i]);if(c>7)maxout=atol(v[7]);if(c>8)maxnodes=atol(v[8]);
  for(int a=0;a<9;a++)for(int b=0;b<9;b++)add_[a][b]=z9?(a+b)%9:((a/3+b/3)%3)*3+(a+b)%3;
  for(int a=0;a<9;a++)for(int b=0;b<9;b++)if(!add_[a][b])neg_[a]=b;
  for(int a=0;a<9;a++)mul_[a]=m==0?a:m==1?neg_[a]:(a/3)*3+(3-a%3)%3;
  int n=0;memset(did_,-1,sizeof did_);
  for(int i=0;i<4;i++)for(int j=i;j<4;j++){PM[i][j]=0;for(int d=0;d<9;d++){if(i==j&&!d)continue;if(did_[i][j][d]<0){did_[i][j][d]=did_[j][i][neg_[d]]=n++;}
    u128 b=(u128)1<<did_[i][j][d];if(i==j)PURE|=b;else PM[i][j]|=b;}}
  for(int a=0;a<9;a++)for(int b=0;b<9;b++)for(int e=0;e<9;e++){T t{{0,a,b,e}};int p[4]={0,9+a,18+b,27+e};dm(p,t.d);trans.push_back(t);}
  long nq=0;
  for(int a=0;a<36;a++)for(int b=a+1;b<36;b++)for(int d=b+1;d<36;d++)for(int e=d+1;e<36;e++){
    array<int,4> p{a,b,d,e},q{im(a),im(b),im(d),im(e)};sort(q.begin(),q.end());if(q<p)continue;
    Q x;x.p={a,b,d,e};if(!dm(p.data(),x.d))continue;x.pt=0;for(int y:p)x.pt|=1ull<<y;
    if(q!=p){u128 d2;dm(q.data(),d2);u64 p2=0;for(int y:q)p2|=1ull<<y;if((p2&x.pt)||(d2&x.d))continue;x.pt|=p2;x.d|=d2;x.p.insert(x.p.end(),q.begin(),q.end());}
    by[__builtin_ctzll(x.pt)].push_back(x);nq++;}
  if(c>9){mt19937 r(atoi(v[9]));for(auto&b:by)shuffle(b.begin(),b.end(),r);}
  rec(0,0);
  fprintf(stderr,"%s m%d pi%d%d%d%d orbits %ld points %d nodes %ld base weeks %ld right counts %ld solutions %ld%s\n",v[1],m,pi_[0],pi_[1],pi_[2],pi_[3],nq,n,nodes,nbase,nok,nsol,(nsol>=maxout||nodes>maxnodes)?" (stopped)":"");
}

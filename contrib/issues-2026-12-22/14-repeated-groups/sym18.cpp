// 18 trios, 5 patterns: the 8- and 7-week parts of round 2 with round 1's own rotation of order 3 (b -> next bowler of its three).
// Exact cover of couple kinds (51 orbits, one bit each) by base weeks (developed over 3 weeks) and weeks fixed by the rotation. No round-1 trio.
//   sym18 PROBLEM Q CAP       prints: matching index, then the Q weeks
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <cstring>
#include <algorithm>
using namespace std;typedef uint64_t M;int V=18,n=17;int F[18][18],orb[18][18],norb;static bool old_[18][18][18];int sh(int x){return x/3*3+(x+1)%3;}
struct T{int a,b,c;M p,o;bool cls;};vector<T> tr,at[18];struct Fx{M o;vector<T> t;};vector<Fx> fx;int mt[18];vector<vector<int>>Ms;long cap,nsol,nodes;vector<T> stk;vector<int> fch;int Q,mi;
void match(){int x=0;while(x<V&&mt[x]>=0)x++;if(x==V){for(int i=0;i<V;i++)if(mt[sh(i)]!=sh(mt[i]))return;Ms.push_back(vector<int>(mt,mt+V));return;}for(int y=x+1;y<V;y++)if(mt[y]<0&&F[x][y]){mt[x]=y;mt[y]=x;match();mt[x]=mt[y]=-1;}}
void out(){nsol++;if(nsol>cap)return;printf("%d",mi);for(int i:fch)for(auto&t:fx[i].t)printf(" %d %d %d",t.a+1,t.b+1,t.c+1);for(size_t w=0;w<stk.size();w+=6)for(int s=0;s<3;s++)for(int i=0;i<6;i++){int z[3]={stk[w+i].a,stk[w+i].b,stk[w+i].c};for(int&x:z){for(int k=0;k<s;k++)x=sh(x);printf(" %d",x+1);}}puts("");}
void base(M R,M pts,int need);
// a base week must hold the lowest couple kind left (fixing which one, not which shift: bowler of the trio holding it is normalised by the first trio)
void start(M R,int need){if(!need){if(!R)out();return;}int o=__builtin_ctzll(R);for(auto&t:tr)if(!t.cls&&(t.o>>o&1)&&!(t.o&~R)){ // take one shift only
  int z=min(min(t.a,t.b),t.c);if(z%3)continue;stk.push_back(t);base(R&~t.o,((1u<<V)-1)&~t.p,need);stk.pop_back();}}
void base(M R,M pts,int need){nodes++;if(!pts){start(R,need-1);return;}int bx=0,bc=1e9;for(M y=pts;y;y&=y-1){int x=__builtin_ctzll(y),c=0;for(auto&t:at[x])c+=!(t.p&~pts)&&!(t.o&~R);if(c<bc){bc=c;bx=x;if(!c)return;if(c==1)break;}}for(auto&t:at[bx])if(!(t.p&~pts)&&!(t.o&~R)){stk.push_back(t);base(R&~t.o,pts&~t.p,need);stk.pop_back();}}
void fixedw(M R,size_t i,int need,int nb){if(!need){start(R,nb);return;}for(;i<fx.size();i++)if(!(fx[i].o&~R)){fch.push_back(i);fixedw(R&~fx[i].o,i+1,need-1,nb);fch.pop_back();}}
int main(int a,char**v){FILE*f=fopen(v[1],"r");auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(1);return x;};rd();rd();rd();for(int i=0;i<34;i++)rd();for(int i=0;i<19;i++)for(int l=0;l<6;l++){int z[3];for(int&x:z)x=rd()-1;sort(z,z+3);if(i<n)do old_[z[0]][z[1]][z[2]]=1;while(next_permutation(z,z+3));else for(int q=0;q<3;q++)for(int r=0;r<3;r++)if(q!=r)F[z[q]][z[r]]=1;}
 for(int x=0;x<V;x++)for(int y=0;y<V;y++)if(F[x][y]&&!F[sh(x)][sh(y)]){puts("F not invariant");return 1;}for(int x=0;x<V;x++)for(int y=0;y<V;y++)for(int z=0;z<V;z++)if(old_[x][y][z]!=old_[sh(x)][sh(y)][sh(z)]){puts("round 1 not invariant");return 1;}
 memset(orb,-1,sizeof orb);for(int x=0;x<V;x++)for(int y=x+1;y<V;y++)if(orb[x][y]<0){int p=x,q=y;for(int k=0;k<3;k++){orb[p][q]=orb[q][p]=norb;p=sh(p);q=sh(q);}norb++;}
 for(int x=0;x<V;x++)for(int y=x+1;y<V;y++)for(int z=y+1;z<V;z++)if(!old_[x][y][z]){T t{x,y,z,1ull<<x|1ull<<y|1ull<<z,0,x/3==y/3&&y/3==z/3};int o[3]={orb[x][y],orb[x][z],orb[y][z]};if(!t.cls&&(o[0]==o[1]||o[0]==o[2]||o[1]==o[2]))continue;for(int i:o)t.o|=1ull<<i;tr.push_back(t);if(!t.cls)for(int i:{x,y,z})at[i].push_back(t);}
 // fixed weeks: halves on three classes each, either a transversal trio's orbit or three whole classes
 for(int A=1;A<64;A++)if(__builtin_popcount(A)==3&&(A&1)){int B=63^A;auto half=[&](int S){vector<vector<T>>h;vector<T>c;for(auto&t:tr){int cs=1<<t.a/3|1<<t.b/3|1<<t.c/3;if(t.cls&&(cs&S))c.push_back(t);if(cs==S&&t.a%3==0){vector<T>w;for(auto&u:tr)if(u.o==t.o)w.push_back(u);if(w.size()==3)h.push_back(w);}}if(c.size()==3)h.push_back(c);return h;};for(auto&x:half(A))for(auto&y:half(B)){Fx w;w.o=0;for(auto*h:{&x,&y})for(auto&t:*h)w.o|=t.o,w.t.push_back(t);if(all_of(w.t.begin(),w.t.end(),[](const T&t){return t.cls;})&&A!=7)continue;fx.push_back(w);}}
 memset(mt,-1,sizeof mt);match();Q=atoi(v[2]);cap=atol(v[3]);fprintf(stderr,"kinds %d trios %zu fixed weeks %zu invariant matchings %zu\n",norb,tr.size(),fx.size(),Ms.size());
 for(mi=0;mi<(int)Ms.size();mi++){M m1=0,h=0;for(int x=0;x<V;x++){m1|=1ull<<orb[x][Ms[mi][x]];for(int y=0;y<V;y++)if(F[x][y])h|=1ull<<orb[x][y];}M R=((1ull<<norb)-1)&~(Q==8?m1:h&~m1);for(int nb=2;nb>=0;nb--){nsol=nodes=0;fixedw(R,0,Q-3*nb,nb);fprintf(stderr,"matching %d Q%d base weeks %d fixed %d: solutions %ld nodes %ld\n",mi,Q,nb,Q-3*nb,nsol,nodes);}}}

// Exhaustive: 18 bowlers = 6 classes x Z_3, lanes = 2 rotating tracks of 3, patterns of 6+6+5 weeks, zero excess.
// A pattern = b base weeks (developed mod 3) + f fixed weeks: 6 = (2,0),(1,3),(0,6); 5 = (1,2),(0,5).
// Zero excess: in a 6-week pattern each class has each of its 6 lane residues once; in the 5-week one, at most once.
// Signature of a pattern = 51-bit set of pair orbits met.  A round = 6-week patterns A,B whose missed sets are disjoint, and a
// 5-week pattern meeting exactly (missed A) u (missed B).
// Group N = class permutations x shifts of each class x negation (order 6!*3^6*2 = 1049760) keeps all of this, so pattern A runs
// over one signature per N-orbit of 6-week signatures, pattern B over all, pattern C by exact cover.
// usage: exhaust18 [control]    control = 1: ignore the lane condition in the 5-week pattern (known to be solvable)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <array>
#include <vector>
#include <algorithm>
#include <chrono>
#include <unordered_set>
using namespace std; typedef unsigned long long u64; const u64 ALL=(1ull<<51)-1;
int orb[18][18],tid[18][18][18]; struct T{u64 o;int p[3];u64 r[6];}; vector<T> tr; vector<int> by[18],byo[51]; struct F{u64 r,o;int cl;int t;}; vector<F> fx[2][3],ftr[2]; u64 PURE=0;
vector<array<short,6>> G; vector<u64> GM; short cur[6]; bool ctl=false; long c3=0;
void go(int d,int pts,u64 m){ if(d==6){G.push_back({cur[0],cur[1],cur[2],cur[3],cur[4],cur[5]});GM.push_back(m);return;} int p=__builtin_ctz(~pts); for(int i:by[p]){auto&t=tr[i];int q=1<<t.p[0]|1<<t.p[1]|1<<t.p[2]; if(q&pts||t.o&m)continue;cur[d]=i;go(d+1,pts|q,m|t.o);} }
template<class C> void fixw(int left,u64 used,u64 m,int first,u64 allow,C&&cb){ if(!left){cb(m);return;} for(int r=first;r<6;r++){ if(used>>r&1)continue; int t=r/3; for(auto&a:fx[t][r%3]){ if(a.r&used||a.o&m||a.o&~allow)continue; u64 m2=m|a.o,u2=used|a.r; for(auto&b:ftr[1-t]){ if(b.cl!=(63^a.cl)||b.r&u2||b.o&m2||b.o&~allow)continue; fixw(left-1,u2|b.r,m2|b.o,r+1,allow,cb);} } } }
template<class C> void lanes(const short*g,int d,int ls,u64 used,C&&cb){ if(d==6){cb(used);return;} for(int l=0;l<6;l++)if(!(ls>>l&1)&&!(tr[g[d]].r[l]&used))lanes(g,d+1,ls|1<<l,used|tr[g[d]].r[l],cb); }
// 5-week pattern meeting exactly the orbits in X
bool okC(const short*g,u64 X,u64 m){ bool f=false; if(ctl){ // groups only: split the rest into two fixed weeks
    u64 R=X&~m; int c=0; for(auto&a:ftr[0])if(!(a.o&~R)&&(a.o&(R&-R)))for(auto&b:ftr[1])if(b.cl==(63^a.cl)&&!(b.o&~(R&~a.o))){u64 R2=R&~a.o&~b.o;for(auto&x:ftr[0])if(!(x.o&~R2)&&(x.o&(R2&-R2)))for(auto&y:ftr[1])if(y.cl==(63^x.cl)&&y.o==(R2&~x.o))c++;} return c>0; }
  lanes(g,0,0,0,[&](u64 u){ if(!f)fixw(2,u,m,0,X,[&](u64 z){if(z==X)f=true;}); }); return f; }
bool dfsC(int d,int pts,u64 m,u64 X,short*s){ if(d==6){ if((X&PURE)&~m)return false; c3++; return okC(s,X,m);} int p=__builtin_ctz(~pts); for(int i:by[p]){auto&t=tr[i]; if(t.o&~X||t.o&m)continue; int q=1<<t.p[0]|1<<t.p[1]|1<<t.p[2]; if(q&pts)continue; s[d]=i; if(dfsC(d+1,pts|q,m|t.o,X,s))return true;} return false; }
bool patternC(u64 X,short*s){ if(!(X&PURE)){bool f=false;fixw(5,0,0,0,X,[&](u64 z){if(z==X)f=true;});if(f)return true;} return dfsC(0,0,0,X,s); }
int main(int c,char**a){ ctl=c>1&&atoi(a[1]); setvbuf(stdout,0,_IOLBF,0); map<array<int,3>,int> id; for(int p=0;p<18;p++)for(int r=p+1;r<18;r++){int e=(r%3-p%3+3)%3;if(p/3==r/3)e=1;array<int,3>x={p/3,r/3,e};if(!id.count(x)){int z=id.size();id[x]=z;}orb[p][r]=orb[r][p]=id[x];} for(auto&e:id)if(e.first[0]==e.first[1])PURE|=1ull<<e.second;
  for(int p=0;p<18;p++)for(int q=p+1;q<18;q++)for(int r=q+1;r<18;r++){ u64 x=1ull<<orb[p][q],y=1ull<<orb[p][r],z=1ull<<orb[q][r]; if(x==y||y==z||x==z)continue; T t;t.o=x|y|z;t.p[0]=p;t.p[1]=q;t.p[2]=r; for(int l=0;l<6;l++){t.r[l]=0;for(int s:t.p)t.r[l]|=1ull<<(6*(s/3)+l/3*3+(l%3-s%3+3)%3);} int k=tr.size(); by[p].push_back(k);int v[3]={p,q,r};sort(v,v+3);do tid[v[0]][v[1]][v[2]]=k;while(next_permutation(v,v+3)); tr.push_back(t);
    if(p/3!=q/3&&q/3!=r/3)for(int w=0;w<2;w++){F f;f.o=t.o;f.r=0;f.cl=0;for(int s:t.p){f.r|=1ull<<(6*(s/3)+w*3+(3-s%3)%3);f.cl|=1<<s/3;} ftr[w].push_back(f); for(int s:t.p)if(s/3==0)fx[w][(3-s%3)%3].push_back(f);} }
  auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; go(0,0,0);
  // group N as orbit permutations, applied to 51-bit sets through byte tables
  vector<array<unsigned char,18>> N; int pm[6]={0,1,2,3,4,5}; do for(int s=0;s<729;s++)for(int ng=0;ng<2;ng++){array<unsigned char,18> h;int z=s;for(int k=0;k<6;k++){int sh=z%3;z/=3;for(int x=0;x<3;x++)h[3*k+x]=3*pm[k]+((ng?3-x:x)+sh)%3;}N.push_back(h);}while(next_permutation(pm,pm+6));
  auto rep=[&](int k){int p,q;for(p=0;p<18;p++)for(q=p+1;q<18;q++)if(orb[p][q]==k)return array<int,2>{p,q};return array<int,2>{0,0};}; vector<array<int,2>> rp;for(int k=0;k<51;k++)rp.push_back(rep(k));
  typedef array<array<u64,256>,7> Tab; auto table=[&](const array<unsigned char,18>&h,Tab&t){u64 b[56]={0};for(int k=0;k<51;k++)b[k]=1ull<<orb[h[rp[k][0]]][h[rp[k][1]]];for(int i=0;i<7;i++){t[i][0]=0;for(int v=1;v<256;v++){int j=__builtin_ctz(v);t[i][v]=t[i][v&(v-1)]|b[8*i+j];}}};
  auto ap=[](const Tab&t,u64 m){u64 r=0;for(int i=0;i<7;i++)r|=t[i][m>>8*i&255];return r;};
  // base-week types under N
  printf("base weeks %zu, |N| %zu (%.0fs)\n",G.size(),N.size(),el()); auto key=[](array<short,6> g){sort(g.begin(),g.end());u64 h=0;for(int x:g)h=h*1024+x;return h;}; // 60 bits, exact
  vector<u64> K(G.size());for(size_t i=0;i<G.size();i++)K[i]=key(G[i]); vector<int> ix(G.size());for(size_t i=0;i<ix.size();i++)ix[i]=i;sort(ix.begin(),ix.end(),[&](int x,int y){return K[x]<K[y];}); vector<u64> SK(K.size());for(size_t i=0;i<ix.size();i++)SK[i]=K[ix[i]]; vector<char> seen(G.size(),0); vector<int> R;
  for(size_t i=0;i<G.size();i++)if(!seen[i]){R.push_back(i);for(auto&h:N){array<short,6> g;for(int j=0;j<6;j++){int*p=tr[G[i][j]].p;g[j]=tid[h[p[0]]][h[p[1]]][h[p[2]]];} size_t z=lower_bound(SK.begin(),SK.end(),key(g))-SK.begin(); if(z>=SK.size()||SK[z]!=key(g)){puts("BUG");return 1;} seen[ix[z]]=1;}}
  printf("types of base week %zu (%.0fs)\n",R.size(),el());
  // signatures of 6-week patterns containing a base-week representative (every N-orbit of such signatures shows up)
  unordered_set<u64> s13,s20; long n20=0; for(int i:R){ u64 m=GM[i]; vector<u64> free; lanes(&G[i][0],0,0,0,[&](u64 u){fixw(3,u,m,0,ALL,[&](u64 z){s13.insert(z);});free.push_back((1ull<<36)-1&~u);}); sort(free.begin(),free.end());free.erase(unique(free.begin(),free.end()),free.end());
    if(free.size())for(size_t j=0;j<G.size();j++)if(!(GM[j]&m)){ n20++; if(s20.count(m|GM[j]))continue; bool f=false; lanes(&G[j][0],0,0,0,[&](u64 u){if(!f&&binary_search(free.begin(),free.end(),u))f=true;}); if(f)s20.insert(m|GM[j]);} }
  printf("signatures with a representative base week: (1,3) %zu, (2,0) %zu (from %ld disjoint pairs) (%.0fs)\n",s13.size(),s20.size(),n20,el());
  vector<Tab> TB(1440),TS(729); // element (class map, shift, negation) = shift after (class map, negation): 1440 + 729 tables, not 10^6
  for(int p=0;p<720;p++)for(int ng=0;ng<2;ng++)table(N[p*1458+ng],TB[2*p+ng]); for(int z=0;z<729;z++)table(N[2*z],TS[z]);
  // reduce to one per N-orbit
  vector<u64> reps,full; { unordered_set<u64> done; for(auto*s:{&s13,&s20})for(u64 z:*s)if(!done.count(z)){reps.push_back(z);vector<u64> im;im.reserve(N.size());for(auto&t:TB){u64 w=ap(t,z);for(auto&q:TS)im.push_back(ap(q,w));}sort(im.begin(),im.end());im.erase(unique(im.begin(),im.end()),im.end());for(u64 y:im)if(s->count(y))done.insert(y);full.insert(full.end(),im.begin(),im.end());} }
  sort(full.begin(),full.end());full.erase(unique(full.begin(),full.end()),full.end()); printf("6-week signatures: %zu types, %zu in all (%.0fs)\n",reps.size(),full.size(),el());
  long pairs=0,found=0; unordered_set<u64> bad; for(size_t i=0;i<reps.size();i++){ u64 M=ALL&~reps[i]; for(u64 y:full)if(!(M&~y)){ pairs++; u64 X=M|(ALL&~y); short s[6]; if(patternC(X,s)){ if(found++<5)printf("FOUND %llx %llx %llx\n",reps[i],y,X); } } if(ctl&&found>5)break; }
  printf("pairs of 6-week patterns %ld, base weeks tried for the third %ld, rounds FOUND %ld (%.0fs)\n",pairs,c3,found,el());
  // Rounds with an all-fixed 6-week pattern (0,6): it meets no pair inside a class, so the other two meet all six kinds; the
  // other 6-week pattern is a rep with all of PURE, the 5-week one is (1,2) with a base week meeting all of PURE; (0,6) must then be exact.
  long rp6=0,five=0,tr6=0,f6=0; vector<int> D; for(size_t i=0;i<G.size();i++)if((GM[i]&PURE)==PURE)D.push_back(i); unordered_set<u64> s12; for(int i:D)lanes(&G[i][0],0,0,0,[&](u64 u){fixw(2,u,GM[i],0,ALL,[&](u64 z){s12.insert(z);});}); five=s12.size();
  for(u64 r:reps)if((r&PURE)==PURE){rp6++;u64 M=ALL&~r;for(u64 z:s12)if(!(M&~z)){tr6++;u64 X=M|(ALL&~z);bool f=false;fixw(6,0,0,0,X,[&](u64 y){if(y==X)f=true;});f6+=f;}}
  printf("with a (0,6) pattern: %ld types, %ld 5-week signatures, %ld pairs, rounds FOUND %ld (%.0fs)\n",rp6,five,tr6,f6,el()); }

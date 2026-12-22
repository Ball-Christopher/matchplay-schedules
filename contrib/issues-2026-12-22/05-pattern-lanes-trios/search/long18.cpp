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
// Long pattern (7 or 8 weeks, met set exactly T).  Each class must have every residue once or twice.
long gsol=0,lsol=0,nodes=0; bool nolane=false;
// split R exactly into f fixed weeks as groups only; cb(list of class-0 trio + partner per week)
struct FW{int a,b;}; // trio indices
template<class C> void fg(int f,u64 R,vector<FW>&v,C&&cb){ if(!f){if(!R)cb(v);return;} if(__builtin_popcountll(R)!=6*f)return; int e=__builtin_ctzll(R); for(auto i:byo[e]){auto&x=tr[i]; if(x.o&~R)continue; int cl=0;for(int s:x.p)cl|=1<<s/3; if(__builtin_popcount(cl)!=3)continue; u64 R2=R&~x.o; for(size_t k=0;k<ftr[0].size();k++){auto&y=ftr[0][k]; if(y.cl!=(63^cl)||y.o&~R2)continue; v.push_back({i,y.t});fg(f-1,R2&~y.o,v,cb);v.pop_back();} } }
bool SHORT=false; struct Sol{vector<array<short,6>> D;vector<FW> v;vector<array<char,6>> L;vector<array<char,3>> S;}; // groups + lanes of one pattern
map<u64,Sol>*OUT; Sol cs; // residues used twice (long pattern) or missing (short pattern) -> one example
void lan(int d,int ls,u64 one,u64 two,size_t w,size_t k){ if(w<cs.D.size()){ if(d==6){lan(0,0,one,two,w+1,k);return;} for(int l=0;l<6;l++){u64 r=tr[cs.D[w][d]].r[l]; if(ls>>l&1||r&two||(SHORT&&r&one))continue; cs.L[w][d]=l; lan(d+1,ls|1<<l,one|r,two|(one&r),w,k);} return; }
  if(k==cs.v.size()){ if(!SHORT&&one!=(1ull<<36)-1)return; lsol++; u64 key=SHORT?(1ull<<36)-1&~one:two; {auto it=OUT->find(key); if(it==OUT->end())OUT->emplace(key,cs); else if(lsol%7==0)it->second=cs;} return; }
  for(int s=0;s<2;s++)for(int i=0;i<3;i++){u64 r=tr[cs.v[k].a].r[3*s+i]; if(r&two||(SHORT&&r&one))continue; u64 o2=one|r,t2=two|(one&r); for(int j=0;j<3;j++){ u64 q=tr[cs.v[k].b].r[3*(1-s)+j]; if(q&t2||(SHORT&&q&o2))continue; cs.S[k]={(char)s,(char)i,(char)j}; lan(0,0,o2|q,t2|(o2&q),w,k+1); } } }
void done(const vector<const short*>&D,vector<FW>&v){ gsol++; cs=Sol(); for(auto g:D)cs.D.push_back({g[0],g[1],g[2],g[3],g[4],g[5]}); cs.v=v; cs.L.resize(D.size());cs.S.resize(v.size()); lan(0,0,0,0,0,0); }
// Live trios as a bitset: a trio leaves as soon as one of its pair orbits is used.
const int NW=13; struct Bs{u64 w[NW];}; Bs conf[832],pt[18]; int tq[832];
void prep(){ memset(pt,0,sizeof pt);memset(conf,0,sizeof conf);for(size_t i=0;i<tr.size();i++){tq[i]=1<<tr[i].p[0]|1<<tr[i].p[1]|1<<tr[i].p[2];for(int k=0;k<18;k++)if(tq[i]>>k&1)pt[k].w[i>>6]|=1ull<<(i&63);for(size_t j=0;j<tr.size();j++)if(tr[i].o&tr[j].o)conf[i].w[j>>6]|=1ull<<(j&63);} }
void dv(int d,int pts,u64 m,u64 T,const Bs&lv,short*g,int b,int stage,short*g1){ nodes++;
  if(d==6){ u64 R=T&~m; if(!(R&PURE)){vector<const short*> D;if(stage)D={g1,g};else D={g};vector<FW> v;fg(b-3*(stage+1),R,v,[&](vector<FW>&x){done(D,x);});}
    if(!stage&&b>=6){short g2[6];dv(0,0,m,T,lv,g2,b,1,g);} return; }
  int p,left=~pts&0x3ffff; if(stage){ // second week: branch on the bowler with fewest live trios
    int bc=1e9;p=-1;for(int z=left;z;z&=z-1){int k=__builtin_ctz(z),c=0;for(int w=0;w<NW;w++)for(u64 x=lv.w[w]&pt[k].w[w];x;x&=x-1)if(!(tq[w*64+__builtin_ctzll(x)]&pts))c++;if(c<bc){bc=c;p=k;if(!c)return;}} } else p=__builtin_ctz(left);
  for(int w=0;w<NW;w++)for(u64 x=lv.w[w]&pt[p].w[w];x;x&=x-1){int i=w*64+__builtin_ctzll(x); if(tq[i]&pts)continue; g[d]=i; if(stage&&(tq[i]&1)&&i<g1[0])continue; Bs n;for(int k=0;k<NW;k++)n.w[k]=lv.w[k]&~conf[i].w[k]; dv(d+1,pts|tq[i],m|tr[i].o,T,n,g,b,stage,g1);} }
void dev(int,int,u64,u64 T,short*g,int b,int,short*){ Bs l;memset(&l,0,sizeof l);for(size_t i=0;i<tr.size();i++)if(!(tr[i].o&~T))l.w[i>>6]|=1ull<<(i&63); dv(0,0,0,T,l,g,b,0,0); }
int main(int c,char**a){ ctl=c>1&&atoi(a[1]); setvbuf(stdout,0,_IOLBF,0); map<array<int,3>,int> id; for(int p=0;p<18;p++)for(int r=p+1;r<18;r++){int e=(r%3-p%3+3)%3;if(p/3==r/3)e=1;array<int,3>x={p/3,r/3,e};if(!id.count(x)){int z=id.size();id[x]=z;}orb[p][r]=orb[r][p]=id[x];} for(auto&e:id)if(e.first[0]==e.first[1])PURE|=1ull<<e.second;
  for(int p=0;p<18;p++)for(int q=p+1;q<18;q++)for(int r=q+1;r<18;r++){ u64 x=1ull<<orb[p][q],y=1ull<<orb[p][r],z=1ull<<orb[q][r]; if(x==y||y==z||x==z)continue; T t;t.o=x|y|z;t.p[0]=p;t.p[1]=q;t.p[2]=r; for(int l=0;l<6;l++){t.r[l]=0;for(int s:t.p)t.r[l]|=1ull<<(6*(s/3)+l/3*3+(l%3-s%3+3)%3);} int k=tr.size(); by[p].push_back(k);int v[3]={p,q,r};sort(v,v+3);do tid[v[0]][v[1]][v[2]]=k;while(next_permutation(v,v+3)); tr.push_back(t);
    if(p/3!=q/3&&q/3!=r/3)for(int w=0;w<2;w++){F f;f.o=t.o;f.r=0;f.cl=0;for(int s:t.p){f.r|=1ull<<(6*(s/3)+w*3+(3-s%3)%3);f.cl|=1<<s/3;} ftr[w].push_back(f); for(int s:t.p)if(s/3==0)fx[w][(3-s%3)%3].push_back(f);} }
  auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; go(0,0,0);
  // group N as orbit permutations, applied to 51-bit sets through byte tables
  vector<array<unsigned char,18>> N; int pm[6]={0,1,2,3,4,5}; do for(int s=0;s<729;s++)for(int ng=0;ng<2;ng++){array<unsigned char,18> h;int z=s;for(int k=0;k<6;k++){int sh=z%3;z/=3;for(int x=0;x<3;x++)h[3*k+x]=3*pm[k]+((ng?3-x:x)+sh)%3;}N.push_back(h);}while(next_permutation(pm,pm+6));
  auto rep=[&](int k){int p,q;for(p=0;p<18;p++)for(q=p+1;q<18;q++)if(orb[p][q]==k)return array<int,2>{p,q};return array<int,2>{0,0};}; vector<array<int,2>> rp;for(int k=0;k<51;k++)rp.push_back(rep(k));
  typedef array<array<u64,256>,7> Tab; auto table=[&](const array<unsigned char,18>&h,Tab&t){u64 b[56]={0};for(int k=0;k<51;k++)b[k]=1ull<<orb[h[rp[k][0]]][h[rp[k][1]]];for(int i=0;i<7;i++){t[i][0]=0;for(int v=1;v<256;v++){int j=__builtin_ctz(v);t[i][v]=t[i][v&(v-1)]|b[8*i+j];}}};
  auto ap=[](const Tab&t,u64 m){u64 r=0;for(int i=0;i<7;i++)r|=t[i][m>>8*i&255];return r;};

  for(size_t i=0;i<tr.size();i++)for(int e=0;e<51;e++)if(tr[i].o>>e&1)byo[e].push_back(i); for(auto&f:ftr[0])for(size_t i=0;i<tr.size();i++)if(tr[i].o==f.o)f.t=i;
  prep(); if(tr.size()>NW*64)return 1;
  // usage: long18 [pairs file] [output] [solutions kept per pair]
  // every bowler and lane pair: visits = 1 + (long twice) + (short 1 not missing) + (short 2 not missing) must be 2 or 3
  FILE*f=fopen(c>1?a[1]:"pairs18.txt","r"); int b; u64 z,y; long n=0,good=0,least=999; FILE*o=fopen(c>2?a[2]:"zero18.txt","w"); int cap=c>3?atoi(a[3]):1; auto print=[&](const Sol&s,int k){ for(size_t w=0;w<s.D.size();w++){fprintf(o," 0 %d",k);for(int l=0;l<6;l++)for(int i=0;i<6;i++)if(s.L[w][i]==l)for(int p:tr[s.D[w][i]].p)fprintf(o," %d",p);}
     for(size_t w=0;w<s.v.size();w++){int q[2][3];for(int h=0;h<2;h++){int t=h?s.v[w].b:s.v[w].a,rt=h?s.S[w][2]:s.S[w][1],tk=h?1-s.S[w][0]:s.S[w][0];for(int i=0;i<3;i++){int p=tr[t].p[i];q[tk][i]=p/3*3+(p%3-rt+3)%3;}} fprintf(o," 1 %d",k);for(int t=0;t<2;t++)for(int i=0;i<3;i++)fprintf(o," %d",q[t][i]);} };
  while(fscanf(f,"%d %llx %llx",&b,&z,&y)==3){ u64 T=ALL&~(z&y); short g[6]; map<u64,Sol> A,B,C; long g0=gsol; SHORT=false;OUT=&A;dev(0,0,0,T,g,b,0,0); long gl=gsol-g0; n++; if(A.empty()){if(gl)printf("pair %ld (%d weeks): groupings %ld, none can be even\n",n,b,gl);continue;}
    SHORT=true; OUT=&B;dev(0,0,0,z,g,__builtin_popcountll(z)/6,0,0); OUT=&C;dev(0,0,0,y,g,__builtin_popcountll(y)/6,0,0);
    long ok=0; int best=99; for(auto&p:A)for(auto&q:B)for(auto&r:C){ u64 u=(p.first&~(q.first|r.first))|(q.first&r.first&~p.first); int k=__builtin_popcountll(u); if(k<best)best=k; if(!u){ if(ok++<cap){fprintf(o,"%d+%d+%d excess 0 season 0 |",b,__builtin_popcountll(z)/6,__builtin_popcountll(y)/6);print(p.second,0);print(q.second,1);print(r.second,2);fprintf(o,"\n");fflush(o);} } } good+=ok>0; if(best<least)least=best;
    printf("[%.0fs, %ld lanings] ",el(),lsol);printf("pair %ld (%d weeks): groupings %ld, residue sets %zu x %zu x %zu, least season misses (class residues) %d%s\n",n,b,gl,A.size(),B.size(),C.size(),best,ok?"  ZERO EXCESS WITH EXACT SEASON":"");fflush(stdout); }
  fflush(stdout);printf("pairs %ld, solved %ld, least season misses %ld, nodes %ld (%.0fs)\n",n,good,least,nodes,el()); }

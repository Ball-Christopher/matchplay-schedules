// Every way to seat f fixed bowlers in F fixed weeks: who scores whom, night by night. Swapped couples are anonymous units.
// Rules: every two fixed bowlers score once; each fixed bowler has one night of 1, one of 2, the rest 3; every week is
// (1,1,8), (0,3,7) or (3,1,7) in (pairs, trios, fours), at most one of the last two; pairs, paths and partial fours fit one of
// the 14 season patterns. Up to renaming the fixed bowlers and ordering the weeks.
// seat f F [nolow|noshape]  : nolow drops the nights of 1 and 2, noshape drops the week shapes and patterns (controls)
#include "guard.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <set>
#include <map>
#include <unordered_map>
#include <algorithm>
#include <numeric>
#include <ctime>
using namespace std;typedef unsigned u32;typedef unsigned long long u64;
int f,F,np,pi_[8][8];bool nolow=false,noshape=false,own=false;
enum{STAR,PATH4,CYC,PAW,DIA,PAIRS,PATH3,TRI,NK};
// pattern caps: star path4 cycle paw diamond | pairs, path3, triangles
const int PT[14][8]={{1,0,0,0,1,12,5,10},{0,0,0,1,1,12,6,9},{3,0,0,0,0,13,1,12},{2,0,0,1,0,13,2,11},{1,1,0,0,1,13,3,10},{1,0,1,0,1,13,4,9},{1,0,0,2,0,13,3,10},{0,1,0,1,1,13,4,9},{0,0,1,1,1,13,5,8},{0,0,0,3,0,13,4,9},{1,0,0,0,3,13,4,9},{0,0,0,1,3,13,5,8},{1,0,0,0,1,15,2,11},{0,0,0,1,1,15,3,10}};
struct Comp{char t;signed char a,b,c,d;int g;}; // t: P pair ab; T three fixed (g=centre or -1); C fixed a + couple (g 0 tri 1 path); Q four fixed, g edge mask; R fixed a,b + couple, g 0..7
// R kinds: 0 full 1 dia(a,b don't score) 2 dia(couple doesn't) 3 paw centre a 4 paw centre b 5 star centre a 6 star centre b 7 cycle (neither)
struct Wk{u32 m;u32 lo1,lo2;int k[NK];int sh;vector<Comp>c;int orb;}; vector<Wk> W; // sh: 0 ordinary, 1 (0,3,7), 2 (3,1,7), 3 any
bool fits(const int*k,int odd){ if(noshape)return true; for(int p=0;p<14;p++){if(odd==1&&p>1)continue;if(odd==2&&p<12)continue;bool ok=true;for(int i=0;i<NK;i++)if(k[i]>PT[p][i])ok=false;if(ok)return true;}return false;}
int gdeg(int g,int n,int*d){static const int A[6]={0,0,1,0,1,2},B_[6]={1,2,2,3,3,3};int m=0;for(int i=0;i<n;i++)d[i]=0;for(int e=0;e<n*(n-1)/2;e++)if(g>>e&1){d[A[e]]++;d[B_[e]]++;m++;}return m;}
bool conn(int g,int n){static const int A[6]={0,0,1,0,1,2},B_[6]={1,2,2,3,3,3};int r=1;for(int z=0;z<3;z++)for(int e=0;e<n*(n-1)/2;e++)if(g>>e&1&&((r>>A[e]&1)|(r>>B_[e]&1)))r|=1<<A[e]|1<<B_[e];return r==(1<<n)-1;}
void addweek(vector<Comp>&c){ Wk w;w.m=w.lo1=w.lo2=0;memset(w.k,0,sizeof w.k);w.c=c;int P=0,T=0,Q=0;static const int A[6]={0,0,1,0,1,2},B_[6]={1,2,2,3,3,3};
  auto E=[&](int a,int b){w.m|=1u<<pi_[a][b];};auto L=[&](int v,int d){if(d==1)w.lo1|=1u<<v;if(d==2)w.lo2|=1u<<v;};
  for(auto&x:c){int v[4]={x.a,x.b,x.c,x.d},d[4];
    if(x.t=='P'){P++;E(x.a,x.b);L(x.a,1);L(x.b,1);w.k[PAIRS]++;}
    if(x.t=='T'){T++;w.k[x.g<0?TRI:PATH3]++;for(int i=0;i<3;i++)for(int j=0;j<i;j++)if(x.g<0||x.g==i||x.g==j)E(v[i],v[j]);for(int i=0;i<3;i++)L(v[i],x.g<0||x.g==i?2:1);}
    if(x.t=='C'){T++;w.k[x.g?PATH3:TRI]++;L(x.a,2);}
    if(x.t=='Q'){Q++;int m=gdeg(x.g,4,d);for(int e=0;e<6;e++)if(x.g>>e&1)E(v[A[e]],v[B_[e]]);for(int i=0;i<4;i++)L(v[i],d[i]);int mx=*max_element(d,d+4),mn=*min_element(d,d+4);if(m==3)w.k[mx==3?STAR:PATH4]++;if(m==4)w.k[mn==1?PAW:CYC]++;if(m==5)w.k[DIA]++;}
    if(x.t=='R'){Q++;int g=x.g;if(g!=1&&g!=7)E(x.a,x.b);if(g==1){L(x.a,2);L(x.b,2);w.k[DIA]++;}if(g==2)w.k[DIA]++;if(g==3||g==4){L(g==3?x.b:x.a,1);w.k[PAW]++;}if(g==5||g==6){L(g==5?x.b:x.a,1);w.k[STAR]++;}if(g==7){L(x.a,2);L(x.b,2);w.k[CYC]++;}}}
  int part=0;for(int i=0;i<5;i++)part+=w.k[i];if(noshape){w.sh=3;W.push_back(w);return;}
  if(!(T&1))return; // the number of trios is odd every week and all-mover trios are swapped in twos
  if(T>3||P>3||Q>8)return; for(int sh=0;sh<3;sh++){int p=sh==1?0:sh==2?3:1,t=sh==1?3:1,q=sh?7:8;if(P>p||T>t||Q>q)continue;if(!fits(w.k,sh))continue;w.sh=sh;W.push_back(w);} }
void parts(int left,vector<Comp>&c){ if(!left){addweek(c);return;} int a=__builtin_ctz(left);left&=left-1;
  for(int g=0;g<2;g++){c.push_back({'C',(signed char)a,0,0,0,g});parts(left,c);c.pop_back();}
  for(int b=a+1;b<f;b++)if(left>>b&1){int l=left&~(1<<b);c.push_back({'P',(signed char)a,(signed char)b,0,0,0});parts(l,c);c.pop_back();
    for(int g=0;g<8;g++){c.push_back({'R',(signed char)a,(signed char)b,0,0,g});parts(l,c);c.pop_back();}
    for(int d=b+1;d<f;d++)if(l>>d&1){int l2=l&~(1<<d);for(int g=-1;g<3;g++){c.push_back({'T',(signed char)a,(signed char)b,(signed char)d,0,g});parts(l2,c);c.pop_back();}
      for(int e=d+1;e<f;e++)if(l2>>e&1)for(int g=0;g<64;g++)if(conn(g,4)){c.push_back({'Q',(signed char)a,(signed char)b,(signed char)d,(signed char)e,g});parts(l2&~(1<<e),c);c.pop_back();}}}}
typedef vector<int> Code;
Code code(const Wk&w,const int*p){ static const int A[6]={0,0,1,0,1,2},B_[6]={1,2,2,3,3,3};static int EI[4][4];for(int e=0;e<6;e++)EI[A[e]][B_[e]]=EI[B_[e]][A[e]]=e; Code r;r.push_back(w.sh);vector<int>q;
  for(auto&x:w.c){int n=x.t=='P'||x.t=='R'?2:x.t=='C'?1:x.t=='T'?3:4;int v[4]={x.a,x.b,x.c,x.d},o[4]={0,1,2,3};for(int i=0;i<n;i++)v[i]=p[v[i]];sort(o,o+n,[&](int i,int j){return v[i]<v[j];});int g=x.g;
    if(x.t=='R'&&g>=3&&g<=6&&o[0]==1)g=((g-3)^1)+3; if(x.t=='T'&&g>=0){for(int i=0;i<3;i++)if(o[i]==x.g)g=i;} if(x.t=='Q'){g=0;for(int i=0;i<4;i++)for(int j=0;j<i;j++)if(x.g>>EI[o[i]][o[j]]&1)g|=1<<EI[i][j];}
    int k=(x.t=='P'?1:x.t=='T'?2:x.t=='C'?3:x.t=='Q'?4:5);for(int i=0;i<4;i++)k=k*9+(i<n?v[o[i]]+1:0);k=k*70+g+1;q.push_back(k);}
  sort(q.begin(),q.end());r.insert(r.end(),q.begin(),q.end());return r;}
vector<vector<int>> perms;set<vector<int>> found;unordered_map<u64,int>memo;map<Code,int>ids;vector<Code>names;u64 raw=0,nodes=0;
vector<vector<int>> stabs,toRep; // perms fixing the current representative week; per week, one perm taking it to its representative
// own: at least this many couples score their own match in the fixed weeks (an odd pair or four left over is kept by the symmetry)
bool ownok(const vector<int>&sel){int in=0,k[NK]={0},odd=0;for(int i:sel){const Wk&w=W[i];int P=0,Q=0;if(w.sh)odd=w.sh;for(int q=0;q<NK;q++)k[q]+=w.k[q];for(auto&x:w.c){if(x.t=='P')P++;if(x.t=='C')in+=!x.g;if(x.t=='Q')Q++;if(x.t=='R'){Q++;in+=x.g==0||x.g==1||x.g==3||x.g==4;}}
    int p=w.sh==1?0:w.sh==2?3:1,q=w.sh?7:8;in+=(p-P)%2+2*((q-Q)%2);}
  for(int p=0;p<14;p++){if((p<2)!=(odd==1)||(p>11)!=(odd==2))continue;bool ok=true;for(int i=0;i<NK;i++)if(k[i]>PT[p][i])ok=false;if(ok&&in-2*(PT[p][CYC]-k[CYC])-(PT[p][DIA]-k[DIA])-(PT[p][PATH4]-k[PATH4])<=(37-f)/2)return true;}return false;}
void done(const vector<int>&sel){if(own&&!ownok(sel))return;raw++;vector<int>best;int o=W[sel[0]].orb;for(int j:sel)if(W[j].orb==o)for(auto&g:stabs){int p[8];for(int i=0;i<f;i++)p[i]=g[toRep[j][i]];
    int pr=0;for(int i=0;i<f;i++)pr=pr*8+p[i];vector<int>c;for(int i:sel){u64 key=(u64)i<<24|pr;auto it=memo.find(key);if(it==memo.end()){Code z=code(W[i],p);auto q=ids.emplace(z,(int)names.size());if(q.second)names.push_back(z);it=memo.emplace(key,q.first->second).first;}c.push_back(it->second);}sort(c.begin(),c.end());if(best.empty()||c<best)best=c;}found.insert(best);}
struct Lt{u64 q;int i;}; u64 item(const Wk&w){return nolow?w.m:(u64)w.m|(u64)w.lo1<<np|(u64)w.lo2<<(np+f);} // each item is met exactly once: couples, nights of 1, nights of 2
void rec(vector<int>&sel,const vector<Lt>&cand,u64 left,const int*k,int odd){ nodes++;int n=F-(int)sel.size();
  if(!n){if(!left)done(sel);return;}
  int ct[40]={0},mx=0,bp=-1;for(auto&x:cand){for(u64 y=x.q;y;y&=y-1)ct[__builtin_ctzll(y)]++;mx=max(mx,__builtin_popcountll(x.q));}
  if(__builtin_popcountll(left)>mx*n)return;for(u64 y=left;y;y&=y-1){int e=__builtin_ctzll(y);if(bp<0||ct[e]<ct[bp])bp=e;}
  if(bp>=0&&!ct[bp])return; int need=__builtin_popcountll(left);
  u64 L2=nolow?0:((1ull<<f)-1)<<(np+f);int two=__builtin_popcountll(left&L2)-(n-1); // every week has a trio with a fixed bowler scoring two: keep one such night for each week to come
  if(!nolow&&two<1)return;
  for(auto&x:cand){const Wk&w=W[x.i];if(bp>=0?!(x.q>>bp&1):(x.i<sel.back()))continue; if(n==1&&x.q!=left)continue;if(!nolow&&__builtin_popcountll(x.q&L2)>two)continue;
    int k2[NK];for(int q=0;q<NK;q++)k2[q]=k[q]+w.k[q];int od=odd;if(w.sh==1||w.sh==2){if(odd)continue;od=w.sh;}if(!fits(k2,od))continue;
    vector<Lt>c;u64 l2=left&~x.q;int t2=nolow?0:__builtin_popcountll(l2&L2)-(n-2);int r2=need-__builtin_popcountll(x.q);if(n>1)for(auto&j:cand)if(!(j.q&~l2)&&(nolow||n<3||__builtin_popcountll(j.q&L2)<=t2)&&__builtin_popcountll(j.q)+mx*(n-2)>=r2&&!(od&&(W[j.i].sh==1||W[j.i].sh==2)))c.push_back(j);
    sel.push_back(x.i);rec(sel,c,l2,k2,od);sel.pop_back();}}
void show(const Code&c){ // codes back to text
  printf("%d",c[0]);for(size_t i=1;i<c.size();i++){int k=c[i];int g=k%70-1;k/=70;int v[4];for(int j=3;j>=0;j--){v[j]=k%9-1;k/=9;}printf(" %c",".PTCQR"[k]);for(int j=0;j<4;j++)if(v[j]>=0)printf("%d",v[j]);printf(":%d",g);}}
int main(int c,char**v){f=atoi(v[1]);F=atoi(v[2]);for(int i=3;i<c;i++){if(!strcmp(v[i],"nolow"))nolow=true;if(!strcmp(v[i],"noshape"))noshape=true;if(!strcmp(v[i],"own"))own=true;}
  for(int i=0;i<f;i++)for(int j=i+1;j<f;j++)pi_[i][j]=pi_[j][i]=np++;vector<Comp>cc;parts((1<<f)-1,cc);
  vector<int>p(f);iota(p.begin(),p.end(),0);do perms.push_back(p);while(next_permutation(p.begin(),p.end()));
  // orbits of weeks; id grows with the number of couples scored
  toRep.resize(W.size());map<Code,int>id;vector<Code>cd(W.size());for(size_t i=0;i<W.size();i++){cd[i]=code(W[i],perms[0].data());id[cd[i]]=i;W[i].orb=-1;}
  vector<int>o(W.size());iota(o.begin(),o.end(),0);stable_sort(o.begin(),o.end(),[&](int a,int b){return __builtin_popcountll(item(W[a]))<__builtin_popcountll(item(W[b]));});vector<int>rep;
  for(int i:o)if(W[i].orb<0){for(auto&q:perms){auto it=id.find(code(W[i],q.data()));if(it==id.end()){puts("orbit error");return 1;}if(W[it->second].orb<0){W[it->second].orb=rep.size();vector<int>v(f);for(int z=0;z<f;z++)v[q[z]]=z;toRep[it->second]=v;}}rep.push_back(i);}
  fprintf(stderr,"f %d F %d week types %zu orbits %zu\n",f,F,W.size(),rep.size());
  u64 full=(1ull<<(nolow?np:np+2*f))-1;int sh=getenv("SH")?atoi(getenv("SH")):0,ns=getenv("NS")?atoi(getenv("NS")):1;
  for(size_t r=0;r<rep.size();r++){const Wk&w=W[rep[r]];u64 q=item(w);if((getenv("MAXREP")&&(int)r>atoi(getenv("MAXREP")))||(int)r%ns!=sh||(!nolow&&!noshape&&__builtin_popcount(w.lo2)>f-F+1)||__builtin_popcountll(q)*F<__builtin_popcountll(full))continue;int od=w.sh==3?0:w.sh;vector<Lt>cand;for(int i=0;i<(int)W.size();i++)if(W[i].orb<=(int)r&&!(item(W[i])&q)&&!(od&&(W[i].sh==1||W[i].sh==2)))cand.push_back({item(W[i]),i});
    stabs.clear();for(auto&g:perms)if(code(w,g.data())==cd[rep[r]])stabs.push_back(g);vector<int>sel{rep[r]};rec(sel,cand,full&~q,w.k,od);if(getenv("V"))fprintf(stderr,"rep %zu items %d cand %zu nodes %llu found %zu cpu %.0f\n",r,__builtin_popcountll(q),cand.size(),nodes,found.size(),clock()/1e6);}
  vector<vector<Code>>all;for(auto&x:found){vector<Code>c;for(int i:x)c.push_back(names[i]);sort(c.begin(),c.end());all.push_back(c);}sort(all.begin(),all.end());
  for(auto&s:all){for(size_t i=0;i<s.size();i++){if(i)printf(" | ");show(s[i]);}puts("");}
  fprintf(stderr,"found %zu seatings (raw %llu, nodes %llu)\n",found.size(),raw,nodes);}

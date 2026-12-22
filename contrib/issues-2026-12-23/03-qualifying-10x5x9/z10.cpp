// Every draw of 10 lane pairs x K bowlers with a symmetry of order ten that moves the lane pairs in one cycle.
// A bowler is (type t, x), x in Z10; on lane l in block b his offset is l-x. Move every group to lane 0: a draw is then a set of
// base groups, each K points (t,o) of the K x Z10 array, all disjoint, with every difference (t,u,o-o') used at most once
// (within a type +-1..+-4; +-5 never). Blocks: a fixed block is one group with one point of each type. A swapped couple of blocks is two
// groups G,H with two points of each type: parities o (in G), o+1 (in H) differ. A five-cycle of blocks is five groups g_0..g_4 with
// residues o+b mod 5 all different for each type.
// argv: K shape part nparts      shape "221" etc: number of fixed blocks, swapped couples, five-cycles, e.g. "0 2 1"
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#include <functional>
#include <set>
#include <map>
#include <chrono>
using namespace std;
typedef uint64_t u64;typedef unsigned __int128 u128;
static int K,NF,NS,NV;static int did[50][50];
struct S{u64 p;u128 d;};
typedef vector<int> G;               // points 10t+o
static vector<G> chosen;static long leaves,sols,cliq,nodes;static bool slow=false;
static inline u128 bit(int i){return (u128)1<<i;}
// add point x to a group with points g[0..n): false if a difference is used
static inline bool add(S&s,const int*g,int n,int x){if(s.p>>x&1)return false;u128 d=s.d;for(int i=0;i<n;i++){int e=did[g[i]][x];if(e<0||(d>>e&1))return false;d|=bit(e);}s.d=d;s.p|=1ull<<x;return true;}
static void report(){sols++;printf("BASE");for(auto&g:chosen){printf(" |");for(int x:g)printf(" %d",x);}puts("");fflush(stdout);}
// fixed blocks
static int hi0=10;        // offsets of type 0 allowed in gen1: lo <= o < hi0
template<class F>static void gen1(S s,int t,int*g,int lo,F&&f){if(t==K){f(s,g);return;}for(int o=(t?0:lo);o<(t?10:hi0);o++){S q=s;if(add(q,g,t,10*t+o)){g[t]=10*t+o;gen1(q,t+1,g,lo,f);}}}
// swapped couples: mode per type 0 one point in each, 1 both in G, 2 both in H
template<class F>static void gen2(S s,int t,int*g,int n,int*h,int m,int nz,F&&f){if(n>K||m>K)return;if(t==K){if(n==K&&m==K)f(s,g,h);return;}
 for(int o=0;o<10;o++){S q=s;if(!add(q,g,n,10*t+o))continue;g[n]=10*t+o;for(int e=o%2;e<10;e+=2){S r=q;if(!add(r,h,m,10*t+e))continue;h[m]=10*t+e;gen2(r,t+1,g,n+1,h,m+1,nz,f);}}
 for(int md=1;md<=(nz?2:1);md++){int*a=md==1?g:h;int c=md==1?n:m;if(c+2>K)continue;for(int o=0;o<10;o++){S q=s;if(!add(q,a,c,10*t+o))continue;a[c]=10*t+o;for(int e=o+1;e<10;e+=2){S r=q;if(!add(r,a,c+1,10*t+e))continue;a[c+1]=10*t+e;gen2(r,t+1,g,n+(md==1?2:0),h,m+(md==2?2:0),1,f);}}}
}
// five-cycle leaf
struct C{u64 p;u128 d;uint32_t r[5];int x[5];};
static uint32_t PM[5][5][32];static vector<C> by[50];static int perm24[24][5];
static void initpm(){int q[4]={1,2,3,4},n=0;do{perm24[n][0]=0;for(int i=0;i<4;i++)perm24[n][i+1]=q[i];n++;}while(next_permutation(q,q+4));
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int m=0;m<32;m++){PM[i][j][m]=0;for(int z=0;z<24;z++)if(m>>((perm24[z][j]-perm24[z][i]+5)%5)&1)PM[i][j][m]|=1u<<z;}}
static const C*st[5];static int np,ptt[50],pti[50];
static void rec5(int k,u64 rem,u128 d,uint32_t pm,int*om){nodes++;if(k==5){size_t z0=chosen.size();for(;pm;pm&=pm-1){int z=__builtin_ctz(pm);G gs[5];for(int i=0;i<5;i++)gs[perm24[z][i]]=G(st[i]->x,st[i]->x+K);for(int b=0;b<5;b++)chosen.push_back(gs[b]);report();chosen.resize(z0);}return;}
 if(!rem)return;int i=__builtin_ctzll(rem);
 for(const C&c:by[i]){if((c.p&~rem)||(c.d&d))continue;uint32_t q=pm;for(int j=0;j<k&&q;j++){int a=0;for(int e=1;e<5;e++)if(!(st[j]->r[0]&c.r[e]))a|=1<<e;q&=PM[j][k][a];}if(!q)continue;st[k]=&c;rec5(k+1,rem&~c.p,d|c.d,q,om);}
 int t=ptt[i];if(om[t]){om[t]--;rec5(k,rem&~(1ull<<i),d,pm,om);om[t]++;}}
static void leaf5(S s){leaves++;int om[5];np=0;for(int t=0;t<K;t++){int c=0;for(int o=0;o<10;o++)if(!(s.p>>(10*t+o)&1)){ptt[np]=t;pti[np++]=10*t+o;c++;}om[t]=c-5;if(c<5)return;}
 
 u64 adj[50];for(int i=0;i<np;i++){by[i].clear();adj[i]=0;for(int j=i+1;j<np;j++){int e=did[pti[i]][pti[j]];if(e>=0&&!(s.d>>e&1))adj[i]|=1ull<<j;}}
 int x[5];
 auto rec=[&](auto&&self,int k,u64 cand,u64 pts,u128 d)->void{if(k==K){C c;c.p=pts;c.d=d;uint32_t r=0;for(int i=0;i<K;i++){c.x[i]=pti[x[i]];r|=1u<<(5*(c.x[i]/10)+c.x[i]%5);}
    // rotated by e: residue o' + e
    for(int e=0;e<5;e++){uint32_t z=0;for(int t=0;t<K;t++){uint32_t w=r>>(5*t)&31;w=((w<<e)|(w>>(5-e)))&31;z|=w<<(5*t);}c.r[e]=z;}by[x[0]].push_back(c);cliq++;return;}
   while(cand){int i=__builtin_ctzll(cand);cand&=cand-1;u128 q=d;bool ok=true;for(int j=0;j<k;j++){int e=did[pti[x[j]]][pti[i]];if(q>>e&1){ok=false;break;}q|=bit(e);}if(!ok)continue;x[k]=i;self(self,k+1,cand&adj[i],pts|1ull<<i,q);}};
 for(int i=0;i<np;i++){x[0]=i;rec(rec,1,adj[i],1ull<<i,0);}
 rec5(0,(1ull<<np)-1,s.d,0xffffff,om);}
// canonical form of a set of groups under type permutations, units, and a shift of each type that brings some point of it to 0
static vector<G> canon(const vector<G>&v,long*stab=nullptr){static const int U[4]={1,3,7,9};vector<int> pi(K);for(int i=0;i<K;i++)pi[i]=i;vector<vector<int>> pts(K);for(auto&g:v)for(int x:g)pts[x/10].push_back(x%10);
 vector<G> best;long hits=0;do{for(int a:U){vector<int> ix(K,0);while(true){vector<G> w=v;for(auto&g:w){for(int&x:g){int t=x/10;x=10*pi[t]+(a*(x%10-pts[t][ix[t]]+10))%10;}sort(g.begin(),g.end());}sort(w.begin(),w.end());if(best.empty()||w<best){best=w;hits=0;}if(w==best)hits++;int t=0;while(t<K&&++ix[t]==(int)pts[t].size())ix[t++]=0;if(t==K)break;}}}while(next_permutation(pi.begin(),pi.end()));if(stab)*stab=hits;return best;}
static S apply(S s,const vector<G>&v){for(auto&g:v)for(int i=0;i<(int)g.size();i++)if(!add(s,g.data(),i,g[i])){puts("bad");exit(1);}return s;}
static int part,npart;static long top;
// the remaining nf fixed blocks and ns swapped couples, then a leaf
static void tail(S s,int nf,int ns,int lo,u64 last){
 if(nf){int g[5];int keep=hi0;if(!ns&&!NV){int left=0;for(int o=lo;o<10;o++)left+=!(s.p>>o&1);if(left<nf)return;int skip=left-nf,o=lo;for(;o<10;o++)if(!(s.p>>o&1)&&skip--==0)break;hi0=o+1;}
  gen1(s,0,g,lo,[&](S q,int*h){chosen.push_back(G(h,h+K));int z=hi0;hi0=10;tail(q,nf-1,ns,h[0]+1,0);hi0=z;chosen.pop_back();});hi0=keep;return;}
 if(ns){int g[5],h[5];gen2(s,0,g,0,h,0,0,[&](S q,int*a,int*b){chosen.push_back(G(a,a+K));chosen.push_back(G(b,b+K));tail(q,nf,ns-1,0,0);chosen.pop_back();chosen.pop_back();});return;}
 if(NV)leaf5(s);else{leaves++;report();}}
int main(int c,char**v){K=atoi(v[1]);NF=atoi(v[2]);NS=atoi(v[3]);NV=atoi(v[4]);part=c>5?atoi(v[5]):0;npart=c>6?atoi(v[6]):1;initpm();
 int n=0;int mx[5][5];for(int t=0;t<K;t++)for(int u=t+1;u<K;u++){mx[t][u]=n;n+=10;}int pu[5];for(int t=0;t<K;t++){pu[t]=n;n+=4;}
 for(int a=0;a<10*K;a++)for(int b=0;b<10*K;b++){int t=a/10,u=b/10,d;if(t==u){d=(a-b+10)%10;d=min(d,10-d);did[a][b]=d==0||d==5?-1:pu[t]+d-1;}else if(t<u)did[a][b]=mx[t][u]+(a%10-b%10+10)%10;else did[a][b]=mx[u][t]+(b%10-a%10+10)%10;}
 auto t0=chrono::steady_clock::now();S z{0,0};map<vector<G>,long> cls;long tot=0;
 if(NS){int g[5],h[5];gen2(z,0,g,0,h,0,0,[&](S,int*a,int*b){ // representatives: each type's first point at 0
    bool ok=true;bool seen[5]={0};for(int i=0;i<K;i++){int t=a[i]/10;if(!seen[t]){seen[t]=1;if(a[i]%10)ok=false;}}for(int i=0;i<K;i++){int t=b[i]/10;if(!seen[t]){seen[t]=1;if(b[i]%10)ok=false;}}if(!ok)return;tot++;long st;auto q=canon({G(a,a+K),G(b,b+K)},&st);cls[q]=st;});
  fprintf(stderr,"swapped couples: %ld normalised, %zu classes\n",tot,cls.size());
  int ci=0;for(auto&kv:cls){long l0=leaves,s0=sols;chosen=kv.first;S s=apply(z,kv.first);
    // split the work on the next choice
    long idx=0;auto next=[&](S q,int nf,int ns,int lo){if((idx++)%npart==part)tail(q,nf,ns,lo,0);};
    if(NF&&NS<2){int g2[5];gen1(s,0,g2,0,[&](S q,int*x){chosen.push_back(G(x,x+K));next(q,NF-1,NS-1,x[0]+1);chosen.pop_back();});}
    else if(NS>1){int g2[5],h2[5];gen2(s,0,g2,0,h2,0,0,[&](S q,int*x,int*y){chosen.push_back(G(x,x+K));chosen.push_back(G(y,y+K));next(q,NF,NS-2,0);chosen.pop_back();chosen.pop_back();});}
    else next(s,0,0,0);
    fprintf(stderr,"class %d (stabiliser %ld): leaves %ld solutions %ld  %.0f s\n",ci++,kv.second,leaves-l0,sols-s0,chrono::duration<double>(chrono::steady_clock::now()-t0).count());}
 }else if(NF){ // first fixed block all zero; second a K-subset of the nonzero offsets, one per class under units and permutation
  G f;for(int t=0;t<K;t++)f.push_back(10*t);S s=apply(z,{f});set<int> done;static int cl[1024];int nc=0;memset(cl,-1,sizeof cl);
  for(int m=0;m<1024;m+=2)if(__builtin_popcount(m)==K&&cl[m]<0){for(int a:{1,3,7,9}){int w=0;for(int i=0;i<10;i++)if(m>>i&1)w|=1<<(a*i%10);cl[w]=nc;}nc++;}
  auto clp=[&](const G&a,const G&b){int m=0;for(int t=0;t<K;t++)m|=1<<((b[t]-a[t]+10)%10);return cl[m];};
  fprintf(stderr,"second fixed block: %d classes\n",nc);vector<char> did2(nc,0);
  for(int m=0;m<1024;m+=2)if(__builtin_popcount(m)==K&&!did2[cl[m]]){int id=cl[m];did2[id]=1;long l0=leaves,s0=sols;G g;int t=0;for(int i=0;i<10;i++)if(m>>i&1)g.push_back(10*t+i),t++;chosen={f,g};S q=apply(s,{g});long idx=0;
    function<void(S,int,int)> more=[&](S r,int nf,int lo){if(!nf){if(idx++%npart==part)tail(r,0,0,0,0);return;}int x[5];gen1(r,0,x,lo,[&](S w,int*y){G h(y,y+K);for(auto&o:chosen)if(clp(o,h)<id)return;chosen.push_back(h);more(w,nf-1,y[0]+1);chosen.pop_back();});};
    // later blocks in order of the offset of type 0
    more(q,NF-2,0);fprintf(stderr,"class %d: leaves %ld solutions %ld  %.0f s\n",id,leaves-l0,sols-s0,chrono::duration<double>(chrono::steady_clock::now()-t0).count());}
 }
 printf("END K %d fixed %d swapped %d five %d part %d/%d: leaves %ld groups %ld nodes %ld solutions %ld  %.0f s\n",K,NF,NS,NV,part,npart,leaves,cliq,nodes,sols,chrono::duration<double>(chrono::steady_clock::now()-t0).count());}

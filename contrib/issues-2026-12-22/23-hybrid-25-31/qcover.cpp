// Complete search for one action of a group on bowlers and weeks (case file from qsweep.py with DUMP=dir). Bitmask exact cover on orbits.
// Items: couple orbits, and each orbit of places in each base week. Options: orbits of groups under the week's own symmetry.
// Capacities (trios and fours per week, fours per bowler) are packed in one 128-bit word and tested with one subtraction.
// First levels: only one option from each class under every relabelling that keeps the action (closure kept up to a size cap).
// usage: qcover case [secs] [est probes | part parts]     prints SAT + weeks, UNSAT, or TIME
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <set>
#include <unordered_set>
#include <map>
#include <array>
#include <chrono>
#include <functional>
using namespace std; 
#ifdef C64
typedef uint64_t C;   /* capacities fit 64 bits when there are at most 12 fields */
#else
typedef unsigned __int128 C;
#endif
 typedef vector<int> P;
#ifndef NW
#define NW 4   /* 64-bit words per mask; build with -DNW=5 for order three */
#endif
struct M{uint64_t w[NW]; bool operator<(const M&o)const{return lexicographical_compare(w,w+NW,o.w,o.w+NW);} bool operator==(const M&o)const{return !memcmp(w,o.w,8*NW);}};
struct O{M m;C c;int id;};
static int v,D4,nG,nW,NI,np;static vector<P> G;static M ALL;static C GUARD=0,CAP0;
struct Week{vector<P> H;int a,b;vector<int> po;};static vector<Week> W;
static vector<vector<vector<int>>> blocks;static long nodes=0,sols=0;static double lim=1e18;static chrono::steady_clock::time_point t0;
static double el(){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}
static vector<int> chosen;static bool stop_=false;static int part=0,parts=1,leafno=0,est=0;static double estsum=0;
static inline bool ok(const O&o,const M&u,C cap){uint64_t h=0;for(int k=0;k<NW;k++)h|=o.m.w[k]&u.w[k];return !h&&(((cap|GUARD)-o.c)&GUARD)==GUARD;}
static void report(){sols++;printf("SAT\n");for(int id:chosen){printf("w");const O*o=0;(void)o;for(int x:blocks[id][0])printf(" %d",x);printf(" :");for(size_t i=1;i<blocks[id].size();i++){for(int x:blocks[id][i])printf(" %d",x);printf(" ,");}puts("");}stop_=true;}
static int pickitem(const O*L,int n,const M&u,int&cnt){ // least-covered open item; cnt = number of options (exact)
  uint64_t p0[NW]={0},p1[NW]={0},p2[NW]={0},p3[NW]={0},ov[NW]={0};
  for(int i=0;i<n;i++)for(int k=0;k<NW;k++){uint64_t x=L[i].m.w[k],c=p0[k]&x;p0[k]^=x;x=c;c=p1[k]&x;p1[k]^=x;x=c;c=p2[k]&x;p2[k]^=x;x=c;c=p3[k]&x;p3[k]^=x;ov[k]|=c;}
  uint64_t cand[NW],any=0;for(int k=0;k<NW;k++){cand[k]=ALL.w[k]&~u.w[k]&~ov[k];any|=cand[k];}
  if(any){int val=0;uint64_t*pl[4]={p3,p2,p1,p0};for(int b=0;b<4;b++){uint64_t z[NW],a=0;for(int k=0;k<NW;k++){z[k]=cand[k]&~pl[b][k];a|=z[k];}if(a)memcpy(cand,z,8*NW);else val|=8>>b;}
    cnt=val;for(int k=0;k<NW;k++)if(cand[k])return 64*k+__builtin_ctzll(cand[k]);}
  static int c[64*NW];memset(c,0,sizeof c);for(int i=0;i<n;i++)for(int k=0;k<NW;k++)for(uint64_t x=L[i].m.w[k];x;x&=x-1)c[64*k+__builtin_ctzll(x)]++;
  int b=-1;for(int i=0;i<NI;i++)if(!(u.w[i>>6]>>(i&63)&1)&&(b<0||c[i]<c[b]))b=i;cnt=b<0?0:c[b];return b;}
static vector<vector<O>> stk(80);
static inline M orr(M a,const M&b){for(int k=0;k<NW;k++)a.w[k]|=b.w[k];return a;}
static void dfs(int d,const O*L,int n,M u,C cap){
  if((++nodes&0xfff)==0&&el()>lim){stop_=true;return;}if(u==ALL){report();return;}
  int c,it=pickitem(L,n,u,c);if(!c)return;auto&K=stk[d];if((int)K.size()<n)K.resize(n);
  for(int i=0;i<n&&!stop_;i++)if(L[i].m.w[it>>6]>>(it&63)&1){M x=orr(u,L[i].m);C q=cap-L[i].c;int m=0;for(int j=0;j<n;j++){K[m]=L[j];m+=ok(L[j],x,q);}
    chosen.push_back(L[i].id);dfs(d+1,K.data(),m,x,q);chosen.pop_back();}}
#if defined(C64) && NW==3 && defined(__ARM_NEON)
#include <arm_neon.h>
// Same search with an option in two vector registers (three mask words and the capacity word) and a separate id list.
struct V2{uint64x2_t a,b;};struct Lv{vector<V2> o;vector<int> id;};static vector<Lv> vs(80);
static int vpick(const V2*L,int n,uint64x2_t na,uint64x2_t nb,int&cnt){ // na,nb = items still open
  uint64x2_t z=vdupq_n_u64(0),p0=z,p1=z,p2=z,p3=z,ov=z,q0=z,q1=z,q2=z,q3=z,ow=z,x,c;
  for(int i=0;i<n;i++){x=L[i].a;c=vandq_u64(p0,x);p0=veorq_u64(p0,x);x=vandq_u64(p1,c);p1=veorq_u64(p1,c);c=vandq_u64(p2,x);p2=veorq_u64(p2,x);ov=vorrq_u64(ov,vandq_u64(p3,c));p3=veorq_u64(p3,c);
    x=L[i].b;c=vandq_u64(q0,x);q0=veorq_u64(q0,x);x=vandq_u64(q1,c);q1=veorq_u64(q1,c);c=vandq_u64(q2,x);q2=veorq_u64(q2,x);ow=vorrq_u64(ow,vandq_u64(q3,c));q3=veorq_u64(q3,c);}
  uint64_t C1[3]={vgetq_lane_u64(vbicq_u64(na,ov),0),vgetq_lane_u64(vbicq_u64(na,ov),1),vgetq_lane_u64(vbicq_u64(nb,ow),0)};
  if(!(C1[0]|C1[1]|C1[2])){static int k[192];memset(k,0,sizeof k);for(int i=0;i<n;i++){uint64_t w[3]={vgetq_lane_u64(L[i].a,0),vgetq_lane_u64(L[i].a,1),vgetq_lane_u64(L[i].b,0)};for(int t=0;t<3;t++)for(uint64_t y=w[t];y;y&=y-1)k[64*t+__builtin_ctzll(y)]++;}
    uint64_t w[3]={vgetq_lane_u64(na,0),vgetq_lane_u64(na,1),vgetq_lane_u64(nb,0)};int b=-1;for(int i=0;i<NI;i++)if(w[i>>6]>>(i&63)&1&&(b<0||k[i]<k[b]))b=i;cnt=k[b];return b;}
  uint64x2_t pa[4]={p3,p2,p1,p0},pb[4]={q3,q2,q1,q0};int val=0;for(int b=0;b<4;b++){uint64_t y[3]={C1[0]&~vgetq_lane_u64(pa[b],0),C1[1]&~vgetq_lane_u64(pa[b],1),C1[2]&~vgetq_lane_u64(pb[b],0)};if(y[0]|y[1]|y[2])memcpy(C1,y,24);else val|=8>>b;}
  cnt=val;for(int k=0;k<3;k++)if(C1[k])return 64*k+__builtin_ctzll(C1[k]);return -1;}
static void vdfs(int d,const V2*L,const int*id,int n,uint64x2_t na,uint64_t nb,uint64_t cap){
  if((++nodes&0xfff)==0&&el()>lim){stop_=true;return;}if(!(vgetq_lane_u64(na,0)|vgetq_lane_u64(na,1)|nb)){report();return;}
  int c,it=vpick(L,n,na,vcombine_u64(vcreate_u64(nb),vcreate_u64(0)),c);if(!c)return;auto&K=vs[d];if((int)K.o.size()<n+1){K.o.resize(n+1);K.id.resize(n+1);}V2*Ko=K.o.data();int*Ki=K.id.data();
  for(int i=0;i<n&&!stop_;i++){uint64_t w=it<64?vgetq_lane_u64(L[i].a,0):it<128?vgetq_lane_u64(L[i].a,1):vgetq_lane_u64(L[i].b,0);if(!(w>>(it&63)&1))continue;
    uint64x2_t A=L[i].a;uint64_t B=vgetq_lane_u64(L[i].b,0),q=cap-vgetq_lane_u64(L[i].b,1),g=q|(uint64_t)GUARD;int m=0;
    /* fits if (mask & taken)==0 and no capacity field borrows */
    uint64x2_t T=vcombine_u64(vcreate_u64(B),vcreate_u64(0)),Gd=vcombine_u64(vcreate_u64(0),vcreate_u64((uint64_t)GUARD)),Gq=vcombine_u64(vcreate_u64(0),vcreate_u64(g));
    for(int j=0;j<n;j++){Ko[m]=L[j];Ki[m]=id[j];uint64x2_t h=vandq_u64(L[j].a,A),k=vandq_u64(L[j].b,T),r=vbicq_u64(Gd,vsubq_u64(Gq,L[j].b));
      h=vorrq_u64(h,vorrq_u64(k,r));m+=(vgetq_lane_u64(h,0)|vgetq_lane_u64(h,1))==0;}
    chosen.push_back(id[i]);vdfs(d+1,Ko,Ki,m,vbicq_u64(na,A),nb&~B,q);chosen.pop_back();}}
static void run(int d,const O*L,int n,M u,C cap){vector<V2>o(n);vector<int>id(n);for(int i=0;i<n;i++){uint64_t a[2]={L[i].m.w[0],L[i].m.w[1]},b[2]={L[i].m.w[2],L[i].c};o[i]={vld1q_u64(a),vld1q_u64(b)};id[i]=L[i].id;}
  uint64_t a[2]={ALL.w[0]&~u.w[0],ALL.w[1]&~u.w[1]};vdfs(d,o.data(),id.data(),n,vld1q_u64(a),ALL.w[2]&~u.w[2],cap);}
#else
#define run dfs
#endif
static uint64_t rs=88172645463325252ULL;static uint64_t rn(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static double probe(const O*L0,int n0,M u,C cap){vector<O>A(L0,L0+n0),B;double w=1,t=0;for(;;){t+=w;if(u==ALL)return t;int c,it=pickitem(A.data(),A.size(),u,c);if(!c)return t;w*=c;int k=rn()%c;O o{};for(auto&x:A)if(x.m.w[it>>6]>>(it&63)&1&&!k--){o=x;break;}u=orr(u,o.m);cap-=o.c;B.clear();for(auto&x:A)if(ok(x,u,cap))B.push_back(x);swap(A,B);}}
#if NW>4
typedef array<uint16_t,64*NW> IP;
#else
#ifndef NB
#define NB 256
#endif
typedef array<uint8_t,NB> IP;   /* -DNB=144 saves memory when the case has at most 144 items */
#endif
struct HP{size_t operator()(const IP&a)const{uint64_t h=1469598103934665603ULL,x;for(size_t i=0;i+8<=sizeof(IP);i+=8){memcpy(&x,(const char*)a.data()+i,8);h=(h^x)*0x9E3779B97F4A7C15ULL;h^=h>>29;}return h;}};
static M act(const IP&g,const M&m){M r{};for(int k=0;k<NW;k++)for(uint64_t x=m.w[k];x;x&=x-1){int j=g[64*k+__builtin_ctzll(x)];r.w[j>>6]|=1ULL<<(j&63);}return r;}
static vector<long> lv(80);
static void sym(int d,vector<O>&L,M u,C cap,vector<IP>&S){lv[d]++;
  if(stop_)return;if(S.size()<=1||L.empty()){static const int from=getenv("FROM")?atoi(getenv("FROM")):0;   // FROM=n resumes a stopped search
    int me=leafno++;if(me%parts!=part||me<from)return;if(est){double s=0;for(int i=0;i<est;i++)s+=probe(L.data(),L.size(),u,cap);estsum+=s/est;return;}run(d,L.data(),L.size(),u,cap);if(leafno%2000<parts){fprintf(stderr,"start %d nodes %ld %.0fs\n",leafno,nodes,el());}return;}
  nodes++;if(u==ALL){report();return;}int c,it=pickitem(L.data(),L.size(),u,c);if(!c)return;
  vector<IP*>F;for(auto&g:S)if(g[it]==it)F.push_back(&g);vector<const O*>R;for(auto&o:L)if(o.m.w[it>>6]>>(it&63)&1)R.push_back(&o);
  set<M> seen;for(auto*o:R){if(seen.count(o->m))continue;vector<IP>T;for(auto*g:F){M x=act(*g,o->m);if(x==o->m)T.push_back(*g);else seen.insert(x);}seen.insert(o->m);
    /* two options with one mask but different capacities are both kept */
    for(auto*q:R)if(q->m==o->m){M x=orr(u,q->m);C z=cap-q->c;vector<O>K;for(auto&y:L)if(ok(y,x,z))K.push_back(y);chosen.push_back(q->id);sym(d+1,K,x,z,T);chosen.pop_back();if(stop_)return;}}}
int main(int ac,char**av){t0=chrono::steady_clock::now();FILE*f=fopen(av[1],"r");if(ac>2)lim=atof(av[2]);if(ac>3&&!strcmp(av[3],"est"))est=atoi(av[4]);else if(ac>4){part=atoi(av[3]);parts=atoi(av[4]);}
  auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(3);return x;};v=rd();D4=rd();nG=rd();G.assign(nG,P(v));for(auto&g:G)for(int&x:g)x=rd();nW=rd();W.resize(nW);
  for(auto&w:W){int h=rd();w.H.assign(h,P(v));for(auto&g:w.H)for(int&x:g)x=rd();w.a=rd();w.b=rd();}
  vector<vector<int>> pid(v,vector<int>(v,-1));vector<int> psz;for(int a=0;a<v;a++)for(int b=a+1;b<v;b++)if(pid[a][b]<0){int c=0;for(auto&g:G)if(pid[g[a]][g[b]]<0){pid[g[a]][g[b]]=pid[g[b]][g[a]]=np;c++;}psz.push_back(c);np++;}
  vector<int> orb(v,-1),osz;for(int a=0;a<v;a++)if(orb[a]<0){int c=0;for(auto&g:G)if(orb[g[a]]<0){orb[g[a]]=osz.size();c++;}osz.push_back(c);}int no=osz.size();
  NI=np;for(auto&w:W){w.po.assign(v,-1);for(int a=0;a<v;a++)if(w.po[a]<0){for(auto&g:w.H)w.po[g[a]]=NI;NI++;}}if(NI>64*NW||5*(2*nW+no)>(int)(8*sizeof(C))){puts("too big");return 2;}
  for(int i=0;i<NI;i++)ALL.w[i>>6]|=1ULL<<(i&63);auto fld=[&](int i,int x){return (C)x<<(5*i);};for(int i=0;i<2*nW+no;i++)GUARD|=fld(i,16);CAP0=0;for(int i=0;i<nW;i++)CAP0|=fld(2*i,W[i].a)|fld(2*i+1,W[i].b);for(int i=0;i<no;i++)CAP0|=fld(2*nW+i,D4);
  vector<O>L;for(int w=0;w<nW;w++){set<tuple<M,uint64_t,uint64_t>> dd;auto&H=W[w].H;int cop=nG/H.size();
    for(int s=3;s<5;s++){vector<int>b(s);for(int i=0;i<s;i++)b[i]=i;do{set<vector<int>>B;bool good=true;for(auto&h:H){vector<int>q;for(int x:b)q.push_back(h[x]);sort(q.begin(),q.end());if(q<b){good=false;break;}B.insert(q);}
      if(good){vector<int>use(v,0),pc(np,0),oc(no,0);M m{};for(auto&q:B)for(int i=0;i<s;i++){if(use[q[i]]++)good=false;oc[orb[q[i]]]++;int t=W[w].po[q[i]];m.w[t>>6]|=1ULL<<(t&63);for(int j=0;j<i;j++)pc[pid[q[i]][q[j]]]++;}
        if((int)B.size()>(s==3?W[w].a:W[w].b))good=false;C c=fld(2*w+(s==4),min<int>(B.size(),15));for(int k=0;k<np&&good;k++)if(pc[k]){if(pc[k]*cop>psz[k])good=false;else{if(pc[k]*cop!=psz[k]){puts("odd");return 2;}m.w[k>>6]|=1ULL<<(k&63);}}
        if(good&&s==4)for(int i=0;i<no;i++){int z=oc[i]*cop;if(z%osz[i]){puts("odd4");return 2;}if(z/osz[i]>D4){good=false;break;}c+=fld(2*nW+i,z/osz[i]);}
        if(good&&dd.insert({m,(uint64_t)c,(uint64_t)(c>>(4*sizeof(C))>>(4*sizeof(C)-1)>>1)}).second){vector<vector<int>>bb{{w}};for(auto&q:B)bb.push_back(q);L.push_back({m,c,(int)blocks.size()});blocks.push_back(bb);}}
      int i=s-1;while(i>=0&&b[i]==v-s+i)i--;if(i<0)break;b[i]++;for(i++;i<s;i++)b[i]=b[i-1]+1;}while(1);}}
  // relabellings as item permutations
  vector<IP> gen;auto fromPts=[&](const P&c){IP r{};for(int a=0;a<v;a++)for(int b=a+1;b<v;b++)r[pid[a][b]]=pid[c[a]][c[b]];for(auto&w:W)for(int a=0;a<v;a++)r[w.po[a]]=w.po[c[a]];return r;};
  auto stab=[&](int a){vector<int>s;for(int i=0;i<nG;i++)if(G[i][a]==a)s.push_back(i);return s;};
  vector<int> rep(no,-1);for(int a=v-1;a>=0;a--)rep[orb[a]]=a;
  for(int o=0;o<no;o++){int p=rep[o];auto sp=stab(p);for(int q=0;q<v;q++)if(q!=p&&orb[q]==o&&stab(q)==sp){P c(v);for(int i=0;i<v;i++)c[i]=i;for(auto&g:G)c[g[p]]=g[q];gen.push_back(fromPts(c));}
    for(int o2=o+1;o2<no;o2++){int q=-1;for(int x=0;x<v&&q<0;x++)if(orb[x]==o2&&stab(x)==sp)q=x;if(q<0)continue;P c(v);for(int i=0;i<v;i++)c[i]=i;for(auto&g:G){c[g[p]]=g[q];c[g[q]]=g[p];}gen.push_back(fromPts(c));break;}}
  bool ab=true;for(auto&g:G)for(auto&h:G)for(int i=0;i<v;i++)if(g[h[i]]!=h[g[i]])ab=false;
  if(ab){P c(v);for(int o=0;o<no;o++)for(auto&g:G){P inv(v);for(int i=0;i<v;i++)inv[g[i]]=i;c[g[rep[o]]]=inv[rep[o]];}gen.push_back(fromPts(c));}   // x -> -x
  for(int w=0;w<nW;w++){auto HS=set<P>(W[w].H.begin(),W[w].H.end());for(auto&g:G){if(HS.count(g))continue;bool nm=true;P inv(v);for(int i=0;i<v;i++)inv[g[i]]=i;for(auto&h:W[w].H){P x(v);for(int i=0;i<v;i++)x[i]=g[h[inv[i]]];if(!HS.count(x))nm=false;}
      if(!nm)continue;IP r{};for(int i=0;i<NI;i++)r[i]=i;for(int a=0;a<v;a++)r[W[w].po[a]]=W[w].po[g[a]];gen.push_back(r);}
    for(int x=w+1;x<nW;x++)if(W[x].H==W[w].H&&W[x].a==W[w].a&&W[x].b==W[w].b){IP r{};for(int i=0;i<NI;i++)r[i]=i;for(int a=0;a<v;a++){r[W[w].po[a]]=W[x].po[a];r[W[x].po[a]]=W[w].po[a];}gen.push_back(r);break;}}
  // closure, adding generators while the group stays under the cap (any subgroup is sound)
  IP e{};if(NI>(int)e.size()){puts("raise NB");return 2;}for(int i=0;i<NI;i++)e[i]=i;vector<IP> S{e};size_t capN=getenv("CAP")?atol(getenv("CAP")):400000;vector<IP> used;
  // grow by cosets: a new generator is kept if the bigger group fits under the cap
  for(auto&g:gen){if(find(S.begin(),S.end(),g)!=S.end())continue;auto u2=used;u2.push_back(g);unordered_set<IP,HP>T(S.begin(),S.end());vector<IP>q=S;size_t s0=S.size();vector<IP>cr{e};bool big=false;
    auto mul=[&](const IP&a,const IP&b){IP r{};for(int k=0;k<NI;k++)r[k]=b[a[k]];return r;};   // a then b
    for(size_t i=0;i<cr.size()&&!big;i++)for(auto&h:u2){IP r=mul(cr[i],h);if(T.count(r))continue;if(q.size()+s0>capN){big=true;break;}cr.push_back(r);for(size_t j=0;j<s0;j++){IP z=mul(S[j],r);T.insert(z);q.push_back(z);}}
    if(!big){S.swap(q);used=u2;}}
  printf("orbits %d items %d options %zu relabellings %zu (%zu of %zu generators) %.0fs\n",np,NI,L.size(),S.size(),used.size(),gen.size(),el());fflush(stdout);
  M u{};sym(0,L,u,CAP0,S);printf("levels");for(int i=0;i<80&&lv[i];i++)printf(" %ld",lv[i]);puts("");
  if(est)printf("estimated nodes %.3g over %d starts, %.0fs\n",estsum*1.0,leafno,el());else printf("%s nodes %ld starts %d %.1fs\n",sols?"FOUND":stop_?"TIME":"UNSAT",nodes,leafno,el());}

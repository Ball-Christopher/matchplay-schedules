/* Exact cover with bitmasks and symmetry removal, for one-meeting rounds (with or without a symmetry group imposed).
   Input (xprob.py): atoms (bowlers + weeks) A, items I (<=256), size budgets for k=2,3,4 (-1 = free),
     options: k, items, images "week mask" (all copies of the group under the imposed symmetry), fixed options, generators of the relabelling
     group as permutations of the atoms (they must map options to options).
   Search: branch on the item with the fewest options left. While the relabelling group that fixes the partial round is not trivial, one option per
   orbit is tried, and a whole orbit is banned once its representative is finished.
   usage: xcover problem seconds [part parts depth]   part of parts: takes every parts-th node at the given depth
          xcover problem est N seed                   Knuth's estimate of the number of nodes from N random dives */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <vector>
#include <array>
#include <unordered_map>
#include <unordered_set>
#include <algorithm>
#include <chrono>
using namespace std; typedef uint64_t u64; typedef unsigned __int128 u128;
struct M{u64 w[4];}; static inline bool hit(const M&a,const M&b){return (a.w[0]&b.w[0])|(a.w[1]&b.w[1])|(a.w[2]&b.w[2])|(a.w[3]&b.w[3]);}
int A,I,nO,bud[5],nF; vector<M> mk; vector<uint8_t> sz,ni; vector<array<uint8_t,16>> it; vector<u64> rep; unordered_map<u64,int> id;
typedef array<uint8_t,40> Pm; vector<Pm> grp; int nB; /* nB bowlers, weeks after */
static inline u64 key(int w,u64 m){return m|((u64)w<<40);}
static inline int img(const Pm&p,int o){u64 k=rep[o],m=k&((1ull<<40)-1),r=0;int w=k>>40;while(m){int b=__builtin_ctzll(m);m&=m-1;r|=1ull<<p[b];}auto f=id.find(key(p[nB+w]-nB,r));return f==id.end()?-1:f->second;}
double nodes=0,sols=0,limit=1e18;auto T0=chrono::steady_clock::now();double el(){return chrono::duration<double>(chrono::steady_clock::now()-T0).count();}
bool stop=false;long part=0,parts=1,pc=0;int pdep=-1;vector<int> path;u64 rs=88172645463325252ull;static inline u64 rn(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
double prof[64];
struct Lv{vector<int> live;}; static Lv L[64];
/* returns chosen item or -1 (dead) ; fills nothing else */
static int pick(const vector<int>&v,const M&un,int&cnt){static thread_local uint16_t c[256];memset(c,0,sizeof c);for(int o:v){const auto&t=it[o];for(int i=0;i<ni[o];i++)c[t[i]]++;}
  int b=-1,bc=1<<30;for(int w=0;w<4;w++){u64 m=un.w[w];while(m){int i=w*64+__builtin_ctzll(m);m&=m-1;if(c[i]<bc){bc=c[i];b=i;if(!bc){cnt=0;return b;}}}}cnt=bc;return b;}
/* The problem file may end with two numbers per bowler: the most 2-way and 3-way groups allowed (99 = no limit).
   slack of a bowler = 3*(weeks left) - (opponents left) = 2*(2-way nights left) + (3-way nights left); used when no symmetry is imposed (plain).
   sl: 3 bits per bowler; a 2-way group needs slack 2 for its bowlers, a 3-way group 1. */
bool plain=false;static vector<uint32_t> mem;
int cap2[40],cap3[40];
struct Sl{uint32_t z,o;uint8_t d[20],c2[20],c3[20];uint32_t n2,n3;}; /* z,o: bowlers with slack 0 / 1; c2,c3: 2- and 3-way groups still allowed; n2,n3: none left */
static inline Sl use(const Sl&s,int o){Sl t=s;int c=4-sz[o];if(!plain||!c)return t;uint32_t m=mem[o];while(m){int b=__builtin_ctz(m);m&=m-1;t.d[b]-=c;if(c==2){if(!--t.c2[b])t.n2|=1u<<b;}else if(!--t.c3[b])t.n3|=1u<<b;if(t.d[b]==0){t.z|=1u<<b;t.o&=~(1u<<b);}else if(t.d[b]==1)t.o|=1u<<b;}return t;}
static inline bool bad(const uint32_t*f,int o){return mem[o]&f[sz[o]];}
/* the same search without the symmetry bookkeeping, for when the relabelling group left is trivial */
static int FL[64][24000];static int FN[64];static uint8_t fdead[24000];
void fast(int d,const M&un,const int*bg,const Sl&sk){
  nodes++;prof[d]++;if(((long)nodes&65535)==0&&el()>limit){stop=true;return;}
  const int*v=FL[d];int n=FN[d];if(!(un.w[0]|un.w[1]|un.w[2]|un.w[3])){sols++;if(sols<=1){printf("SOLUTION");for(int o:path)printf(" %llu:%llu",(unsigned long long)(rep[o]>>40),(unsigned long long)(rep[o]&((1ull<<40)-1)));puts("");fflush(stdout);}return;}
  uint16_t c[256];memset(c,0,sizeof c);
  for(int q=0;q<n;q++){const uint8_t*t=it[v[q]].data();switch(ni[v[q]]){default:for(int i=10;i<ni[v[q]];i++)c[t[i]]++;case 10:c[t[9]]++;case 9:c[t[8]]++;case 8:c[t[7]]++;case 7:c[t[6]]++;case 6:c[t[5]]++;case 5:c[t[4]]++;case 4:c[t[3]]++;case 3:c[t[2]]++;case 2:c[t[1]]++;case 1:c[t[0]]++;case 0:;}}
  int x=-1,bc=1<<30;for(int w=0;w<4;w++){u64 m=un.w[w];while(m){int i=w*64+__builtin_ctzll(m);m&=m-1;if(c[i]<bc){bc=c[i];x=i;if(!bc)return;}}}
  int br[4096],nb=0;for(int q=0;q<n;q++)if(mk[v[q]].w[x>>6]>>(x&63)&1)br[nb++]=v[q];
  int*z=FL[d+1];
  for(int q=0;q<nb&&!stop;q++){int o=br[q];const M a=mk[o];M u2;for(int i=0;i<4;i++)u2.w[i]=un.w[i]&~a.w[i];int b2[5]={0,0,bg[2],bg[3],bg[4]};if(bud[sz[o]]>=0)b2[sz[o]]-=it[o][15];
    if(b2[2]>=0&&b2[3]>=0&&b2[4]>=0||bud[2]<0){int m=0;bool lim[5]={0,0,b2[2]==0,b2[3]==0,b2[4]==0};if(bud[2]<0)lim[2]=lim[3]=lim[4]=false;
      Sl s2=use(sk,o);uint32_t fb[5]={0,0,s2.z|s2.o|s2.n2,s2.z|s2.n3,0};
      for(int j=0;j<n;j++){int p=v[j];const M&e=mk[p];z[m]=p;m+=!((a.w[0]&e.w[0])|(a.w[1]&e.w[1])|(a.w[2]&e.w[2])|(a.w[3]&e.w[3]))&!lim[sz[p]]&!bad(fb,p);}
      FN[d+1]=m;path.push_back(o);fast(d+1,u2,b2,s2);path.pop_back();}
  }}
/* bitset form of fast(): one bit per live option, a row per item. A row popcount gives the options left for an item; placing an option clears the
   rows of its items. Rebuilt with fewer words whenever the options left fit in half the words. */
template<int Q>struct Tab{u64 row[256][Q];u64 p2[20][Q],p3[20][Q];u64 k[5][Q];int id[Q*64];};
template<int Q>void bs(int d,const M&un,const int*bg,const Sl&sk,const Tab<Q>&T,const u64*lv);
template<int Q>void enter(int d,const M&un,const int*bg,const Sl&sk,const int*v,int n){
  if(Q>2&&n<=Q*32){enter<(Q>2?Q/2:Q)>(d,un,bg,sk,v,n);return;}
  static Tab<Q> P[64];Tab<Q>&T=P[d];u64 m;for(int w=0;w<4;w++){m=un.w[w];while(m){int i=w*64+__builtin_ctzll(m);m&=m-1;memset(T.row[i],0,sizeof T.row[i]);}}
  memset(T.p2,0,sizeof T.p2);memset(T.p3,0,sizeof T.p3);memset(T.k,0,sizeof T.k);u64 lv[Q]={0};
  for(int j=0;j<n;j++){int o=v[j];u64 b=1ull<<(j&63);int w=j>>6;T.id[j]=o;lv[w]|=b;for(int i=0;i<ni[o];i++)T.row[it[o][i]][w]|=b;T.k[sz[o]][w]|=b;
    if(plain&&sz[o]<4){uint32_t z=mem[o];while(z){int x=__builtin_ctz(z);z&=z-1;(sz[o]==2?T.p2:T.p3)[x][w]|=b;}}}
  bs<Q>(d,un,bg,sk,T,lv);}
template<int Q>void bs(int d,const M&un,const int*bg,const Sl&sk,const Tab<Q>&T,const u64*lv){
  nodes++;prof[d]++;if(((long)nodes&65535)==0&&el()>limit){stop=true;return;}
  if(!(un.w[0]|un.w[1]|un.w[2]|un.w[3])){sols++;if(sols<=1){printf("SOLUTION");for(int o:path)printf(" %llu:%llu",(unsigned long long)(rep[o]>>40),(unsigned long long)(rep[o]&((1ull<<40)-1)));puts("");fflush(stdout);}return;}
  int x=-1,bc=1<<30;for(int w=0;w<4;w++){u64 m=un.w[w];while(m){int i=w*64+__builtin_ctzll(m);m&=m-1;const u64*r=T.row[i];int c=0;for(int q=0;q<Q;q++)c+=__builtin_popcountll(r[q]&lv[q]);if(c<bc){bc=c;x=i;if(!c)return;}}}
  if(Q>2){int c=0;for(int q=0;q<Q;q++)c+=__builtin_popcountll(lv[q]);if(c<=Q*24&&bc>1){int v[Q*64],n=0;for(int q=0;q<Q;q++){u64 m=lv[q];while(m){v[n++]=T.id[q*64+__builtin_ctzll(m)];m&=m-1;}}nodes--;prof[d]--;enter<(Q>2?Q/2:Q)>(d,un,bg,sk,v,n);return;}}
  for(int q=0;q<Q&&!stop;q++){u64 m=T.row[x][q]&lv[q];while(m&&!stop){int o=T.id[q*64+__builtin_ctzll(m)];m&=m-1;const M&a=mk[o];M u2;for(int i=0;i<4;i++)u2.w[i]=un.w[i]&~a.w[i];
    int b2[5]={0,0,bg[2],bg[3],bg[4]};bool free=bud[2]<0;if(!free){b2[sz[o]]-=it[o][15];if(b2[sz[o]]<0)continue;}
    u64 k[Q];const u64*r=T.row[it[o][0]];for(int i=0;i<Q;i++)k[i]=r[i];for(int j=1;j<ni[o];j++){r=T.row[it[o][j]];for(int i=0;i<Q;i++)k[i]|=r[i];}
    if(!free)for(int z=2;z<5;z++)if(!b2[z])for(int i=0;i<Q;i++)k[i]|=T.k[z][i];
    Sl s2=use(sk,o);if(plain&&sz[o]<4){uint32_t f=(s2.z|s2.o|s2.n2|s2.n3)&mem[o],f2=s2.z|s2.o|s2.n2,f3=s2.z|s2.n3;while(f){int y=__builtin_ctz(f);f&=f-1;if(f2>>y&1)for(int i=0;i<Q;i++)k[i]|=T.p2[y][i];if(f3>>y&1)for(int i=0;i<Q;i++)k[i]|=T.p3[y][i];}}
    for(int i=0;i<Q;i++)k[i]=lv[i]&~k[i];
    path.push_back(o);bs<Q>(d+1,u2,b2,s2,T,k);path.pop_back();}}}
bool est=false;double wgt=1;
void rec(int d,M un,int*bg,const vector<Pm>*G,Sl sk){
  nodes+=wgt;prof[d]+=wgt;if(((long)nodes&4095)==0&&!est&&el()>limit){stop=true;return;}
  if(d==pdep&&!est){if((pc++)%parts!=part)return;}
  static int GD=getenv("GD")?atoi(getenv("GD")):99; /* depth at which symmetry removal stops */
  if(!est&&(!G||G->size()<=1||d>=GD)&&d>pdep){auto&l=L[d].live;if(l.size()<=2048&&!getenv("SLOW")){nodes--;prof[d]--;enter<32>(d,un,bg,sk,l.data(),l.size());return;}FN[d]=l.size();memcpy(FL[d],l.data(),l.size()*sizeof(int));nodes--;prof[d]--;fast(d,un,bg,sk);return;}
  auto&v=L[d].live;if(!(un.w[0]|un.w[1]|un.w[2]|un.w[3])){sols+=wgt;if(sols<=1||est){printf("SOLUTION");for(int o:path)printf(" %llu:%llu",(unsigned long long)(rep[o]>>40),(unsigned long long)(rep[o]&((1ull<<40)-1)));puts("");fflush(stdout);}return;}
  int cnt,x=pick(v,un,cnt);if(!cnt)return;
  vector<int> br;for(int o:v)if(mk[o].w[x>>6]>>(x&63)&1)br.push_back(o);
  vector<vector<int>> orb; if(G&&G->size()>1){unordered_set<int> in(br.begin(),br.end()),seen;/* the orbit is taken in the whole live set */
    unordered_set<int> lv(v.begin(),v.end());
    for(int o:br)if(!seen.count(o)){unordered_set<int> ob;for(auto&p:*G){int j=img(p,o);if(j>=0)ob.insert(j);}vector<int> w;for(int j:ob){seen.insert(j);w.push_back(j);}w.insert(w.begin(),o);orb.push_back(w);}}
  else for(int o:br)orb.push_back({o});
  size_t a=0,b=orb.size();double sw=wgt;if(est){a=rn()%b;/* bans of the earlier ones still apply */ wgt*=b;}
  vector<char> ban;bool anyban=false;static vector<char> dead;if(dead.empty())dead.assign(nO,0);
  vector<int> undo;auto killorb=[&](vector<int>&w){for(int j:w)if(!dead[j]){dead[j]=1;undo.push_back(j);}};
  if(est)for(size_t i=0;i<a;i++)killorb(orb[i]);
  for(size_t q=a;q<(est?a+1:b)&&!stop;q++){int o=orb[q][0];if(dead[o])continue;
    M u2=un;for(int i=0;i<4;i++)u2.w[i]&=~mk[o].w[i];int nb[5];memcpy(nb,bg,sizeof nb);if(bud[sz[o]]>=0)nb[sz[o]]-=it[o][15];
    auto&n=L[d+1].live;n.clear();bool ok=nb[2]>=0&&nb[3]>=0&&nb[4]>=0;
    Sl s2=use(sk,o);uint32_t fb[5]={0,0,s2.z|s2.o|s2.n2,s2.z|s2.n3,0};
    if(ok){for(int j:v)if(!bad(fb,j)&&!hit(mk[j],mk[o])&&!dead[j]&&(bud[sz[j]]<0||it[j][15]<=nb[sz[j]]))n.push_back(j);
      vector<Pm> S;if(G&&G->size()>1)for(auto&p:*G)if(img(p,o)==o)S.push_back(p);
      path.push_back(o);rec(d+1,u2,nb,&S,s2);path.pop_back();}
    if(!est)killorb(orb[q]);}
  for(int j:undo)dead[j]=0;wgt=sw;}
int main(int c,char**a){FILE*f=fopen(a[1],"r");if(!f||fscanf(f,"%d%d%d%d%d%d%d",&A,&nB,&I,bud+2,bud+3,bud+4,&nO)!=7)return 9;mk.resize(nO);sz.resize(nO);ni.resize(nO);it.resize(nO);rep.resize(nO);
  for(int o=0;o<nO;o++){int k,n,m,cp;fscanf(f,"%d%d",&k,&cp);sz[o]=k;fscanf(f,"%d",&n);ni[o]=n;memset(&mk[o],0,sizeof(M));for(int i=0;i<n;i++){int x;fscanf(f,"%d",&x);it[o][i]=x;mk[o].w[x>>6]|=1ull<<(x&63);}it[o][15]=cp;
    fscanf(f,"%d",&m);for(int i=0;i<m;i++){int w;unsigned long long s;fscanf(f,"%d%llu",&w,&s);if(!i)rep[o]=key(w,s);id[key(w,s)]=o;}}
  fscanf(f,"%d",&nF);vector<int> fx(nF);for(int&x:fx)fscanf(f,"%d",&x);int g;fscanf(f,"%d",&g);vector<Pm> gen(g);for(auto&p:gen){p.fill(0);for(int i=0;i<A;i++){int x;fscanf(f,"%d",&x);p[i]=x;}}
  for(int i=0;i<40;i++)cap2[i]=cap3[i]=99;{int x,y,i=0;while(i<nB&&fscanf(f,"%d%d",&x,&y)==2){cap2[i]=x;cap3[i]=y;i++;}}
  /* closure, keeping only elements that keep the set of fixed options */
  {struct H{size_t operator()(const Pm&p)const{u64 h=1469598103934665603ull;for(int i=0;i<40;i++)h=(h^p[i])*1099511628211ull;return h;}};Pm e;e.fill(0);for(int i=0;i<A;i++)e[i]=i;
   /* generators are added one at a time; one that would take the group past the limit is left out (less symmetry removed, still correct) */
   size_t cap=getenv("GCAP")?atol(getenv("GCAP")):4000000;grp={e};vector<Pm> use_;for(auto&g0:gen){vector<Pm> tr=use_;tr.push_back(g0);unordered_set<Pm,H> S;S.insert(e);vector<Pm> q={e};bool big=false;
     for(size_t i=0;i<q.size()&&!big;i++)for(auto&x:tr){Pm r;r.fill(0);for(int k=0;k<A;k++)r[k]=x[q[i][k]];if(S.insert(r).second){q.push_back(r);if(q.size()>cap){big=true;break;}}}
     if(!big){use_=tr;grp=q;}}
   vector<Pm> K;for(auto&p:grp){bool ok=true;for(int o:fx){int j=img(p,o);ok&=find(fx.begin(),fx.end(),j)!=fx.end();}for(int i=0;i<nB;i++)ok&=cap2[i]==cap2[p[i]]&&cap3[i]==cap3[p[i]];if(ok)K.push_back(p);}grp=K;}
  plain=true;for(int o=0;o<nO;o++)plain&=it[o][15]==1;mem.resize(nO);for(int o=0;o<nO;o++)mem[o]=plain?rep[o]&0xffffffff:0;Sl sk;sk.z=sk.o=0;for(int i=0;i<nB&&i<20;i++)sk.d[i]=3*(A-nB)-(nB-1);sk.n2=sk.n3=0;for(int i=0;i<nB&&i<20;i++){sk.c2[i]=cap2[i];sk.c3[i]=cap3[i];if(!cap2[i])sk.n2|=1u<<i;if(!cap3[i])sk.n3|=1u<<i;}
  M un={{0,0,0,0}};for(int i=0;i<I;i++)un.w[i>>6]|=1ull<<(i&63);int bg[5];memcpy(bg,bud,sizeof bg);vector<int> v;for(int o=0;o<nO;o++)v.push_back(o);
  for(int o:fx){sk=use(sk,o);for(int i=0;i<4;i++)un.w[i]&=~mk[o].w[i];if(bud[sz[o]]>=0)bg[sz[o]]-=it[o][15];path.push_back(o);vector<int> n;for(int j:v)if(!hit(mk[j],mk[o]))n.push_back(j);v=n;}
  uint32_t f0[5]={0,0,sk.z|sk.o|sk.n2,sk.z|sk.n3,0};
  for(int o:v)if(!bad(f0,o))if(bud[sz[o]]<0||it[o][15]<=bg[sz[o]])L[0].live.push_back(o);
  if(c>3&&!strcmp(a[2],"est")){est=true;long N=atol(a[3]);if(c>4)rs^=(u64)atol(a[4])*0x9E3779B97F4A7C15ull;auto l0=L[0].live;double mx=0;for(long i=0;i<N;i++){L[0].live=l0;double n0=nodes;wgt=1;rec(0,un,bg,&grp,sk);mx=max(mx,nodes-n0);}
    printf("group %zu, options %zu, estimate %.3g nodes (largest dive %.3g), solutions %.3g\n  by depth:",grp.size(),l0.size(),nodes/N,mx,sols/N);for(int i=0;i<64;i++)if(prof[i])printf(" %.2g",prof[i]/N);puts("");return 0;}
  limit=atof(a[2]);if(c>5){part=atol(a[3]);parts=atol(a[4]);pdep=atoi(a[5]);}
  rec(0,un,bg,&grp,sk);printf("%s nodes %.4g solutions %.0f group %zu %.1fs %.2gM nodes/s\n",stop?"UNFINISHED":sols?"SOLVED":"IMPOSSIBLE",nodes,sols,grp.size(),el(),nodes/1e6/el());}

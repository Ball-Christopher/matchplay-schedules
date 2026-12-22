/* Complete search for 26 bowlers in 9 weeks (1/0/8) with a symmetry s of order two: f fixed bowlers, the rest swapped, F fixed weeks.
   Row = a group in a base week with its image under s. Items covered exactly once: couple orbits, bowlers of each base week, each bowler's
   double, and the one double of every week that isn't listed as free.
   Phase 1: breadth first, one representative per isomorphism class of partial draws (nauty), branching on the item with the fewest row classes.
   Phase 2: depth first with bitsets from each class kept.
   usage: solve f F freeweeks(comma list or -) maxclasses seconds [part parts] [sample n]    base weeks: fixed ones first, then moving ones
   V and R can be changed (-DVV=.. -DRR=.. -DDBL=doubles per bowler, 0 or 1) for controls. */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <map>
#include <set>
#include <unordered_map>
#include <unordered_set>
#include <algorithm>
#include <chrono>
extern "C"{
#include "nauty.h"
#include "nautinv.h"
}
#ifndef VV
#define VV 26
#endif
#ifndef RR
#define RR 9
#endif
#ifndef T1
#define T1 16
#endif
#ifndef T2
#define T2 32
#endif
#ifndef B1
#define B1 2
#endif
#ifndef B2
#define B2 4
#endif
#ifndef DBL
#define DBL 1
#endif
using std::vector;using std::unordered_map;using std::unordered_set;using std::pair;using std::max;using std::min;using std::swap;using std::sort;using std::unique; namespace chrono=std::chrono; typedef uint64_t u64; typedef uint32_t u32;
#ifndef IW
#define IW 6
#endif
#define WR 9
int nb,nG,ng,P[8][VV+RR],gen_[3][VV+RR],pid[VV][VV],K,nit,item_w[RR][VV],item_d[RR],item_o[VV],rep_[RR],bw[RR],to_[RR];bool fr[RR];vector<int> S_[RR];
struct Row{u32 s;uint8_t w,n;uint8_t ni;uint16_t it[24];u64 m[IW];};
vector<Row> R;unordered_map<u64,int> ix;
static inline u32 ap(int g,u32 s){u32 t=0;while(s){t|=1u<<P[g][__builtin_ctz(s)];s&=s-1;}return t;}
static inline u64 key(int w,u32 s){return (u64)w<<32|s;}
static u32 cano(int w,u32 s){u32 b=s;for(int g:S_[w])b=std::min(b,ap(g,s));return b;}
void addrow(int w,u32 s,int n){if(cano(w,s)!=s)return;int inwk=0;{std::set<u32> o;for(int g:S_[w])o.insert(ap(g,s));for(u32 x:o)for(u32 y:o)if(x!=y&&(x&y))return;inwk=o.size();}
  std::set<pair<int,u32>> all;for(int g=0;g<nG;g++)all.insert({P[g][VV+rep_[w]],ap(g,s)});
  std::set<int> I;std::set<u32> prs;u32 dbl=0;for(auto&x:all){for(u32 a=x.second;a;a&=a-1)for(u32 b=a&(a-1);b;b&=b-1){u32 e=(a&-a)|(b&-b);if(!prs.insert(e).second)return;I.insert(pid[__builtin_ctz(a)][__builtin_ctz(b)]);}
    if(n==2){if(dbl&x.second)return;dbl|=x.second;}}
  for(int g:S_[w])for(u32 a=ap(g,s);a;a&=a-1)I.insert(item_w[w][__builtin_ctz(a)]);
  if(n==2){if(!DBL)return;for(u32 a=dbl;a;a&=a-1)I.insert(item_o[__builtin_ctz(a)]);if(item_d[w]>=0){if(inwk>1)return;I.insert(item_d[w]);}}
  Row r;memset(&r,0,sizeof r);r.s=s;r.w=w;r.n=n;if(I.size()>24)exit(8);for(int x:I){r.it[r.ni++]=x;r.m[x>>6]|=1ULL<<(x&63);}ix[key(w,s)]=R.size();R.push_back(r);}
struct Node{vector<int> c;};
/* ---- phase 1 ---- */
static vector<vector<int>> gens;static void saveg(int,int*p,int*,int,int,int n){gens.push_back(vector<int>(p,p+n));}
static double grpsize;typedef pair<u64,u64> H2;
#define MM 3
#define MN 192
static H2 canon(const vector<int>&c,bool wantg){static graph g[MN*MM],cg[MN*MM];static int lab[MN],ptn[MN],orb[MN];static DEFAULTOPTIONS_DIGRAPH(o);statsblk st;const int m=MM,A=VV+RR;
  static vector<pair<int,u32>> B;B.clear();for(int r:c){size_t b0=B.size();for(int q=0;q<nG;q++){pair<int,u32> x={P[q][VV+rep_[R[r].w]],ap(q,R[r].s)};bool dup=false;for(size_t i=b0;i<B.size();i++)dup|=B[i]==x;if(!dup)B.push_back(x);}}
  int n=A*(1+ng)+B.size();if(n>MN)exit(7);EMPTYGRAPH(g,m,n);for(int k=0;k<ng;k++)for(int i=0;i<A;i++){int l=A*(k+1);ADDONEEDGE(g,i,l+i,m);ADDONEARC(g,l+i,l+gen_[k][i],m);}
  int z=A*(1+ng);for(auto&x:B){for(u32 y=x.second;y;y&=y-1)ADDONEEDGE(g,z,__builtin_ctz(y),m);ADDONEEDGE(g,z,x.first,m);z++;}
  int p=0;auto cell=[&](int l,int h){for(int i=l;i<h;i++){lab[p]=i;ptn[p++]=1;}if(h>l)ptn[p-1]=0;};cell(0,VV);for(int f=0;f<2;f++){int p0=p;for(int w=0;w<RR;w++)if(fr[bw[w]]==(bool)f){lab[p]=VV+w;ptn[p++]=1;}if(p>p0)ptn[p-1]=0;}for(int k=0;k<ng;k++)cell(A*(k+1),A*(k+2));cell(A*(1+ng),n);
  o.getcanon=TRUE;o.defaultptn=FALSE;o.userautomproc=wantg?saveg:NULL;gens.clear();densenauty(g,lab,ptn,orb,&o,&st,m,n,cg);grpsize=st.grpsize1;for(int i=0;i<st.grpsize2;i++)grpsize*=10;
  u64 a=n*0x9E3779B97F4A7C15ULL,b=n*0xC2B2AE3D27D4EB4FULL;for(int i=0;i<m*n;i++){a=(a^cg[i])*0xff51afd7ed558ccdULL;a^=a>>32;b=(b+cg[i])*0xc4ceb9fe1a85ec53ULL;b^=b>>29;}return {a,b};}
static int imgrow(int r,const vector<int>&g){u32 t=0;for(u32 s=R[r].s;s;s&=s-1)t|=1u<<g[__builtin_ctz(s)];int w=g[VV+rep_[R[r].w]]-VV;t=cano(bw[w],ap(to_[w],t));auto it=ix.find(key(bw[w],t));return it==ix.end()?-1:it->second;}
static void livei(const vector<int>&c,vector<int>&L){L.clear();u64 m[IW]={0};for(int r:c)for(int i=0;i<IW;i++)m[i]|=R[r].m[i];for(int j=0;j<(int)R.size();j++){u64 t=0;for(int i=0;i<IW;i++)t|=R[j].m[i]&m[i];if(!t)L.push_back(j);}}
static int fd(vector<int>&p,int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;}
/* ---- phase 2 ---- */
static double CAP=1e18,nstart=0;static bool capped=false;static double nodes=0;static long sols=0;static vector<int> path;static u64 needg[IW];
static auto T0=chrono::steady_clock::now();static double el(){return chrono::duration<double>(chrono::steady_clock::now()-T0).count();}
static void report(){sols++;printf("SOLUTION");for(int r:path)printf(" %d:%u",R[r].w,R[r].s);puts("");fflush(stdout);}
template<int Q>struct Tab{int n,ni;int id[Q*64];uint16_t items[IW*64];u64 row[IW*64][Q];u64 cf[Q*64][Q];uint16_t oi[Q*64][24];uint8_t on[Q*64],done[Q*64];};
/* dfs: lv live options, un uncovered items (local numbers), b the item to branch on and bc its count. A child is scanned while its item list is built,
   and dropped at the first item with no option left; that item moves to the front of the parent's list so that its siblings meet it early. */
template<int Q>static void dfs(const Tab<Q>&T,const u64*lv,uint16_t*un,int nu,int b,int d);
template<int Q>static inline const u64*conf(const Tab<Q>&T0,int j){Tab<Q>&T=const_cast<Tab<Q>&>(T0);u64*c=T.cf[j];if(!T.done[j]){T.done[j]=1;memset(c,0,Q*8);for(int i=0;i<T.on[j];i++){const u64*q=T.row[T.oi[j][i]];for(int k=0;k<Q;k++)c[k]|=q[k];}}return c;}
static void go(const int*v,int n,const uint16_t*un,int nu,int d);
template<int Q>static void enter(const int*v,int n,const uint16_t*un,int nu,int d){ /* un: uncovered global items */
  static vector<Tab<Q>*> P(80,nullptr);if(!P[d])P[d]=(Tab<Q>*)aligned_alloc(64,(sizeof(Tab<Q>)+63)/64*64);Tab<Q>&T=*P[d];T.n=n;T.ni=nu;static int loc[IW*64];uint16_t u2[IW*64];
  for(int i=0;i<nu;i++){T.items[i]=un[i];loc[un[i]]=i;u2[i]=i;memset(T.row[i],0,sizeof T.row[i]);}
  u64 lv[Q]={0};for(int j=0;j<n;j++){const Row&r=R[v[j]];T.id[j]=v[j];lv[j>>6]|=1ULL<<(j&63);T.on[j]=r.ni;for(int i=0;i<r.ni;i++){int l=loc[r.it[i]];T.oi[j][i]=l;T.row[l][j>>6]|=1ULL<<(j&63);}}
  int b=-1,bc=1<<30;for(int i=0;i<nu;i++){int c=0;for(int k=0;k<Q;k++)c+=__builtin_popcountll(T.row[i][k]);if(c<bc){bc=c;b=i;if(!c)return;}}
  for(int j=0;j<n;j++)T.done[j]=0;
  dfs<Q>(T,lv,u2,nu,b,d);}
template<int Q>static void dfs(const Tab<Q>&T,const u64*lv,uint16_t*un,int nu,int b,int d){
  const u64*rb=T.row[b];
  for(int k=0;k<Q;k++)for(u64 m=rb[k]&lv[k];m;m&=m-1){int o=k*64+__builtin_ctzll(m);u64 l2[Q];const u64*c=conf<Q>(T,o);for(int i=0;i<Q;i++)l2[i]=lv[i]&~c[i];
    if(capped)return;nodes++;if(nodes-nstart>CAP){capped=true;return;}u64 cov[IW]={0};for(int i=0;i<T.on[o];i++)cov[T.oi[o][i]>>6]|=1ULL<<(T.oi[o][i]&63);
    uint16_t u2[IW*64];uint8_t qc[IW*64];int n2=0,b2=-1,bc=1<<30;bool dead=false;
    for(int i=0;i<nu;i++){int x=un[i];if(cov[x>>6]>>(x&63)&1)continue;const u64*r=T.row[x];int q=0;for(int k2=0;k2<Q;k2++)q+=__builtin_popcountll(r[k2]&l2[k2]);if(!q){dead=true;if(i){int j=i/2;un[i]=un[j];un[j]=x;}break;}qc[n2]=q<16?q:16;u2[n2++]=x;if(q<bc){bc=q;b2=x;}}
    if(dead)continue;path.push_back(T.id[o]);if(bc>1){int h[18]={0};for(int i=0;i<n2;i++)h[qc[i]+1]++;for(int i=1;i<18;i++)h[i]+=h[i-1];uint16_t u3[IW*64];for(int i=0;i<n2;i++)u3[h[qc[i]]++]=u2[i];memcpy(u2,u3,n2*2);}
    if(!n2)report();else{bool go=true;if constexpr(Q>1){if(bc>=B1){int z=0;for(int i=0;i<Q;i++)z+=__builtin_popcountll(l2[i]);
        if(z<=Q*(bc>=B2?T2:T1)){int v[Q*64],n=0;for(int i=0;i<Q;i++)for(u64 w=l2[i];w;w&=w-1)v[n++]=T.id[i*64+__builtin_ctzll(w)];uint16_t g[IW*64];for(int i=0;i<n2;i++)g[i]=T.items[u2[i]];::go(v,n,g,n2,d+1);go=false;}}}
      if(go)dfs<Q>(T,l2,u2,n2,b2,d+1);}
    path.pop_back();}}
static void go(const int*v,int n,const uint16_t*un,int nu,int d){int q=(n+63)/64;
#define TRY(Q) if(q<=Q){enter<Q>(v,n,un,nu,d);return;}
  TRY(1)TRY(2)TRY(3)TRY(4)TRY(6)TRY(8)TRY(10)TRY(12)TRY(16)TRY(20)TRY(24)TRY(32)TRY(48)TRY(64)TRY(128)TRY(256)exit(6);}
int main(int c,char**a){FILE*fi=fopen(a[1],"r");if(!fi||fscanf(fi,"%d",&ng)!=1)return 9;for(int k=0;k<ng;k++)for(int i=0;i<VV+RR;i++)if(fscanf(fi,"%d",&gen_[k][i])!=1)return 9;
  {std::vector<std::vector<int>> Q;std::vector<int> e(VV+RR);for(int i=0;i<VV+RR;i++)e[i]=i;Q.push_back(e);for(size_t q=0;q<Q.size();q++)for(int k=0;k<ng;k++){std::vector<int> y(VV+RR);for(int i=0;i<VV+RR;i++)y[i]=gen_[k][Q[q][i]];bool in=false;for(auto&z:Q)in|=z==y;if(!in)Q.push_back(y);}nG=Q.size();if(nG>8)return 9;for(int g=0;g<nG;g++)for(int i=0;i<VV+RR;i++)P[g][i]=Q[g][i];}
  for(int w=0;w<RR;w++)bw[w]=-1;for(int w=0;w<RR;w++)if(bw[w]<0){rep_[nb]=w;for(int g=0;g<nG;g++){int x=P[g][VV+w]-VV;bw[x]=nb;if(x==w)S_[nb].push_back(g);}nb++;}
  for(int w=0;w<RR;w++)for(int g=0;g<nG;g++)if(P[g][VV+w]-VV==rep_[bw[w]]){to_[w]=g;break;}
  /* free weeks: "all", "-" or a list of base weeks */
  if(!strcmp(a[2],"all"))for(int w=0;w<nb;w++)fr[w]=true;else if(strcmp(a[2],"-")){char b[99];strcpy(b,a[2]);char*t=strtok(b,",");while(t){fr[atoi(t)]=true;t=strtok(0,",");}}
  size_t LIM=atol(a[3]);double lim=atof(a[4]);long part=0,parts=1,samp=0;if(c>6){part=atol(a[5]);parts=atol(a[6]);}if(c>7)samp=atol(a[7]);if(getenv("CAP"))CAP=atof(getenv("CAP"));
  memset(pid,-1,sizeof pid);for(int i=0;i<VV;i++)for(int j=0;j<i;j++)if(pid[i][j]<0){for(int g=0;g<nG;g++){int x=P[g][i],y=P[g][j];pid[x][y]=pid[y][x]=K;}K++;}
  nit=K;for(int w=0;w<nb;w++){for(int i=0;i<VV;i++)item_w[w][i]=-1;for(int i=0;i<VV;i++)if(item_w[w][i]<0){for(int g:S_[w])item_w[w][P[g][i]]=nit;nit++;}item_d[w]=(fr[w]||!DBL)?-1:nit++;}
  memset(item_o,-1,sizeof item_o);if(DBL)for(int i=0;i<VV;i++)if(item_o[i]<0){for(int g=0;g<nG;g++)item_o[P[g][i]]=nit;nit++;}if(nit>IW*64)return 9;for(int i=0;i<nit;i++)needg[i>>6]|=1ULL<<(i&63);
  for(int w=0;w<nb;w++)for(int i=0;i<VV;i++)for(int j=0;j<i;j++){addrow(w,1u<<i|1u<<j,2);for(int k=0;k<j;k++)for(int l=0;l<k;l++)addrow(w,1u<<i|1u<<j|1u<<k|1u<<l,4);}
  printf("%s order %d free %s rows %zu items %d (couple orbits %d) base weeks %d\n",a[1],nG,a[2],R.size(),nit,K,nb);
  vector<Node> L(1);if(getenv("PLANT")){/* control: start from given groups, one per line: week and set */FILE*g=fopen(getenv("PLANT"),"r");int w;u32 x;while(fscanf(g,"%d%u",&w,&x)==2){x=ap(to_[w],x);auto it=ix.find(key(bw[w],cano(bw[w],x)));if(it==ix.end()){puts("planted group is not a row");return 4;}L[0].c.push_back(it->second);}auto&v=L[0].c;sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());printf("planted %zu rows\n",v.size());}int lev=0;vector<int> lv;
  if(getenv("LOAD")){FILE*o=fopen(getenv("LOAD"),"rb");int m;if(fread(&m,4,1,o)!=1)return 3;L.resize(m);for(auto&x:L){if(fread(&m,4,1,o)!=1)return 3;x.c.resize(m);if((int)fread(x.c.data(),4,m,o)!=m)return 3;}fclose(o);printf("loaded %zu classes\n",L.size());LIM=0;}
  while(L.size()<LIM&&!L.empty()){vector<Node> N;struct Hh{size_t operator()(const H2&h)const{return h.first;}};unordered_set<H2,Hh> S;long kids=0;double gm=0;
    for(auto&nd:L){canon(nd.c,true);gm=max(gm,grpsize);auto G=gens;livei(nd.c,lv);u64 un[IW];memcpy(un,needg,sizeof un);for(int r:nd.c)for(int i=0;i<IW;i++)un[i]&=~R[r].m[i];bool any=false;for(int i=0;i<IW;i++)any|=un[i]!=0;if(!any){path=nd.c;report();continue;}
      vector<int> p(lv.size());for(int i=0;i<(int)p.size();i++)p[i]=i;static vector<int> at;at.assign(R.size(),-1);for(int i=0;i<(int)lv.size();i++)at[lv[i]]=i;
      if(grpsize>nG+.5)for(int i=0;i<(int)lv.size();i++)for(auto&g:G){int j=imgrow(lv[i],g);if(j<0||at[j]<0){puts("image missing");return 5;}int x=fd(p,i),y=fd(p,at[j]);if(x!=y)p[max(x,y)]=min(x,y);}
      vector<vector<int>> cl(nit);for(int i=0;i<(int)lv.size();i++){const Row&r=R[lv[i]];int z=fd(p,i);for(int k=0;k<r.ni;k++)cl[r.it[k]].push_back(z);}
      int bi=-1;long bk=1L<<60;bool dead=false;for(int i=0;i<nit;i++)if(un[i>>6]>>(i&63)&1){auto&v=cl[i];if(v.empty()){dead=true;break;}long cn=v.size();sort(v.begin(),v.end());long k=(unique(v.begin(),v.end())-v.begin())*100000L+cn;if(k<bk){bk=k;bi=i;}}
      if(dead)continue;std::set<int> used;
      for(int i=0;i<(int)lv.size();i++)if(R[lv[i]].m[bi>>6]>>(bi&63)&1){if(!used.insert(fd(p,i)).second)continue;Node x=nd;x.c.push_back(lv[i]);sort(x.c.begin(),x.c.end());kids++;if(S.insert(canon(x.c,false)).second)N.push_back(x);}}
    lev++;L.swap(N);printf("level %d classes %zu (children %ld, largest group %.0f) %.0fs\n",lev,L.size(),kids,gm,el());fflush(stdout);}
  if(getenv("SAVE")){FILE*o=fopen(getenv("SAVE"),"wb");int m=L.size();fwrite(&m,4,1,o);for(auto&x:L){m=x.c.size();fwrite(&m,4,1,o);fwrite(x.c.data(),4,m,o);}fclose(o);if(getenv("STOP"))return 0;}
  if(L.empty()){printf("COMPLETE in phase 1, solutions %ld\n",sols);return 0;}
  /* phase 2 */
  srand48(12345);for(size_t i=L.size()-1;i>0;i--)swap(L[i],L[(size_t)(drand48()*(i+1))]);
  auto t1=el();clock_t ck=clock();long dn=0,tot=0;for(size_t i=0;i<L.size();i++)if((long)(i%parts)==part)tot++;double nx=60;double mxn=0;long ncap=0;
  for(size_t i=part;i<L.size();i+=parts){if(samp&&dn>=samp)break;if(el()>lim)break;double n0=nodes;nstart=nodes;capped=false;path=L[i].c;livei(path,lv);u64 un[IW];memcpy(un,needg,sizeof un);for(int r:path)for(int k=0;k<IW;k++)un[k]&=~R[r].m[k];uint16_t U[IW*64];int nu=0;for(int k=0;k<nit;k++)if(un[k>>6]>>(k&63)&1)U[nu++]=k;
    if(lv.size()>16384){puts("too many rows");return 6;}go(lv.data(),lv.size(),U,nu,0);dn++;ncap+=capped;mxn=max(mxn,nodes-n0);if(el()-t1>nx){nx+=300;fprintf(stderr,"%s %s %ld/%ld %.3g nodes %.0fs sols %ld\n",a[1],a[2],dn,tot,nodes,el()-t1,sols);}}
  double t=double(clock()-ck)/CLOCKS_PER_SEC;printf("%s %s free %s part %ld/%ld classes %ld of %ld nodes %.5g (%.2gM/s, per class %.3g, max %.3g) %.1f cpu s solutions %ld; whole job about %.3g nodes, %ld classes capped\n",dn==tot&&!ncap?"COMPLETE":"PARTIAL",a[1],a[2],part,parts,dn,tot,nodes,nodes/t/1e6,nodes/dn,mxn,t,sols,nodes/dn*L.size(),ncap);}

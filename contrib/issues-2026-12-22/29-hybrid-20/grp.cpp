/* Complete listing of 20-bowler 1/3/4 eight-week groupings, at most 7 groups a week, kept by a given symmetry group acting on bowlers and weeks.
   Exact cover on orbits. The first choices are made breadth first, keeping one partial draw of each kind up to relabelling (nauty, with the symmetry drawn in);
   once there are CAP kinds each is finished by a bitset search. stdin: nElements nGenerators, then per element 20 + 8 images (generators first).
   usage: grp CAP est probes | grp CAP run part parts seconds out.txt */
#include "nauty/nauty.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <unordered_set>
#include <string>
#include <algorithm>
#include <random>
#include <ctime>
#include <type_traits>
using namespace std;typedef uint64_t u;enum{I=4};
#include "lanes.h"
static int ne,ng_,gp[64][20],gw[64][8];static mt19937_64 rg(5);
struct It{u w[I];};struct Op{It t;vector<pair<uint32_t,int>> im;};static vector<Op> ops;static int ni;static It all;
struct Key{u a,b;bool operator==(const Key&k)const{return a==k.a&&b==k.b;}};struct KH{size_t operator()(const Key&k)const{return k.a;}};
static bool clash(const It&a,const It&b){return (a.w[0]&b.w[0])|(a.w[1]&b.w[1])|(a.w[2]&b.w[2])|(a.w[3]&b.w[3]);}
static inline void AE(graph*g,int a,int b,int m){g[m*a+(b>>6)]|=bit[b&63];g[m*b+(a>>6)]|=bit[a&63];}
static Key canon(const vector<int>&s,bool withG){static graph g[192*3],cg[192*3];static int lab[192],ptn[192],o_[192];static DEFAULTOPTIONS_GRAPH(op);statsblk st;op.getcanon=TRUE;op.defaultptn=FALSE;
  const int m=3;memset(g,0,sizeof g);int col[192];int n=28;for(int i=0;i<28;i++)col[i]=i<20?0:1;for(int i:s)for(auto&b:ops[i].im){for(uint32_t t=b.first;t;t&=t-1)AE(g,n,__builtin_ctz(t),m);AE(g,n,20+b.second,m);col[n++]=2;}
  if(withG)for(int k=0;k<ng_;k++){bool two=true;for(int p=0;p<20;p++)if(gp[k][gp[k][p]]!=p)two=false;for(int w=0;w<8;w++)if(gw[k][gw[k][w]]!=w)two=false;
    for(int x=0;x<28;x++){int y=x<20?gp[k][x]:20+gw[k][x-20];if(x==y)continue;if(two){if(x<y){AE(g,n,x,m);AE(g,n,y,m);col[n++]=3+2*k;}}else{AE(g,n,x,m);AE(g,n,n+1,m);AE(g,n+1,y,m);col[n++]=3+2*k;col[n++]=4+2*k;}}}
  if(n>192){puts("graph too big");exit(1);}int q=0;for(int c=0;c<20;c++){int q0=q;for(int i=0;i<n;i++)if(col[i]==c){lab[q]=i;ptn[q++]=1;}if(q>q0)ptn[q-1]=0;}
  densenauty(g,lab,ptn,o_,&op,&st,m,n,cg);Key k={(u)n*0x9E3779B97F4A7C15ULL,(u)n};for(int i=0;i<m*n;i++){k.a=mix(k.a^cg[i])+0x9E3779B97F4A7C15ULL*(i+1);k.b=mix(k.b*3+cg[i]*0xD1B54A32D192ED03ULL+i);}return k;}
#ifndef TH
#define TH 6
#endif
static long nodes,nsol;static bool to_;static double tlim;static time_t T0;static int stk[256];static int sp;static void onsol();
template<int W> struct P{int no,ni;vector<int> id;vector<u> im,ok,om;};
template<int W> void build(P<W>&p,const vector<It>&o,const vector<int>&ids,const It&un){int mp[I*64],n=0;for(int x=0;x<I*64;x++)mp[x]=un.w[x/64]>>(x%64)&1?n++:-1;p.no=o.size();p.ni=n;p.id=ids;p.im.assign(n*W,0);p.ok.assign(p.no*W,0);p.om.assign(p.no*I,0);
 for(int a=0;a<p.no;a++)for(int j=0;j<I;j++)for(u t=o[a].w[j];t;t&=t-1){int x=mp[j*64+__builtin_ctzll(t)];p.im[x*W+a/64]|=1ull<<(a%64);p.om[a*I+x/64]|=1ull<<(x%64);}
 for(int a=0;a<p.no;a++){u h[W]={};for(int j=0;j<I;j++)for(u t=p.om[a*I+j];t;t&=t-1){int x=j*64+__builtin_ctzll(t);for(int i=0;i<W;i++)h[i]|=p.im[x*W+i];}for(int i=0;i<W;i++)p.ok[a*W+i]=~h[i];}}
template<int W> void crec(const P<W>&p,const u*live,const u*unc);
template<int W> void start(const vector<It>&o,const vector<int>&ids,const It&un){P<W> q;build<W>(q,o,ids,un);vector<u> L(W,0);u X[I]={};for(int i=0;i<q.no;i++)L[i/64]|=1ull<<(i%64);for(int i=0;i<q.ni;i++)X[i/64]|=1ull<<(i%64);crec<W>(q,L.data(),X);}
template<int W,int V> void shrink(const P<W>&p,const u*live,const u*unc){vector<It> o;vector<int> ids;for(int i=0;i<W;i++)for(u m=live[i];m;m&=m-1){int a=i*64+__builtin_ctzll(m);ids.push_back(p.id[a]);It t;memcpy(t.w,&p.om[a*I],sizeof t);o.push_back(t);}It un;memcpy(un.w,unc,sizeof un);start<V>(o,ids,un);}
template<int W> void crec(const P<W>&p,const u*live,const u*unc){if(!(++nodes&0xfffff)&&time(0)-T0>tlim){to_=true;return;}
 bool e=true;for(int j=0;j<I;j++)if(unc[j])e=false;if(e){nsol++;onsol();return;}
 if constexpr(W>TH){constexpr int V=W>40?40:W>16?16:TH;int c=0;for(int i=0;i<W;i++)c+=__builtin_popcountll(live[i]);if(c<=64*TH){shrink<W,TH>(p,live,unc);return;}if(V>TH&&c<=64*V){shrink<W,V>(p,live,unc);return;}}
 int b=-1,bc=1<<30;for(int j=0;j<I;j++)for(u m=unc[j];m;m&=m-1){int x=j*64+__builtin_ctzll(m);const u*q=&p.im[x*W];int c=0;for(int i=0;i<W;i++)c+=__builtin_popcountll(q[i]&live[i]);if(c<bc){bc=c;b=x;if(!c)return;if(c==1)goto done;}}
 done:
 for(int i=0;i<W;i++)for(u m=p.im[b*W+i]&live[i];m;m&=m-1){int o=i*64+__builtin_ctzll(m);u L[W],X[I];for(int k=0;k<W;k++)L[k]=live[k]&p.ok[o*W+k];for(int k=0;k<I;k++)X[k]=unc[k]&~p.om[o*I+k];stk[sp++]=p.id[o];crec<W>(p,L,X);sp--;if(to_)return;}}
static const vector<int>*cur;static unordered_set<Key,KH> fin;static long usable,distinct,solved;static FILE*fo;
static bool wide(const vector<int>&s){/* some week can't be finished in 7 groups */int c[8]={0},f[8]={0};for(int i:s)for(auto&b:ops[i].im){c[b.second]++;f[b.second]+=__builtin_popcount(b.first);}for(int w=0;w<8;w++)if(c[w]+(23-f[w])/4>7)return true;return false;}
static void onsol(){vector<int> s=*cur;s.insert(s.end(),stk,stk+sp);if(wide(s))return;usable++;if(!fin.insert(canon(s,false)).second)return;distinct++;int at[8][20],c[8]={0};for(int i:s)for(auto&b:ops[i].im){for(uint32_t t=b.first;t;t&=t-1)at[b.second][__builtin_ctz(t)]=c[b.second];c[b.second]++;}
  load(at);bool y=ng==50&&lanes();solved+=y;for(int w=0;w<8;w++){for(int p=0;p<20;p++)fputc('0'+at[w][p],fo);fputc(w<7?'|':' ',fo);}fprintf(fo,"seasons %zu depth %d %s\n",col.size(),maxd,y?"SOLVED":"no");fflush(fo);if(y)puts("SOLVED");}
static void live(const vector<int>&s,vector<int>&L,It&un){un=all;for(int i:s)for(int j=0;j<I;j++)un.w[j]&=~ops[i].t.w[j];L.clear();for(size_t i=0;i<ops.size();i++){bool ok=true;for(int j=0;j<I;j++)if(ops[i].t.w[j]&~un.w[j]){ok=false;break;}if(ok)L.push_back(i);}}
static int pick(const vector<int>&L,const It&un,int*cn){memset(cn,0,sizeof(int)*I*64);for(int i:L)for(int j=0;j<I;j++)for(u m=ops[i].t.w[j];m;m&=m-1)cn[j*64+__builtin_ctzll(m)]++;int b=-1;for(int j=0;j<I;j++)for(u m=un.w[j];m;m&=m-1){int x=j*64+__builtin_ctzll(m);if(b<0||cn[x]<cn[b])b=x;}return b;}
int main(int c,char**v){long cap=atol(v[1]);string mode=v[2];scanf("%d %d",&ne,&ng_);for(int e=0;e<ne;e++){for(int i=0;i<20;i++)scanf("%d",&gp[e][i]);for(int i=0;i<8;i++)scanf("%d",&gw[e][i]);}
  int co[20][20],nc=0,wp[8][20],bo[20];memset(co,-1,sizeof co);memset(wp,-1,sizeof wp);memset(bo,-1,sizeof bo);
  for(int a=0;a<20;a++)for(int b=0;b<a;b++)if(co[a][b]<0){for(int e=0;e<ne;e++)co[gp[e][a]][gp[e][b]]=co[gp[e][b]][gp[e][a]]=nc;nc++;}
  for(int w=0;w<8;w++)for(int p=0;p<20;p++)if(wp[w][p]<0){for(int e=0;e<ne;e++)wp[gw[e][w]][gp[e][p]]=nc;nc++;}
  for(int p=0;p<20;p++)if(bo[p]<0){for(int e=0;e<ne;e++)bo[gp[e][p]]=nc;nc++;}ni=nc;if(ni>I*64){printf("items %d\n",ni);return 1;}memset(&all,0,sizeof all);for(int i=0;i<ni;i++)all.w[i/64]|=1ull<<(i%64);
  vector<uint32_t> bl;for(int a=0;a<20;a++)for(int b=a+1;b<20;b++){bl.push_back(1u<<a|1u<<b);for(int x=b+1;x<20;x++){bl.push_back(1u<<a|1u<<b|1u<<x);for(int y=x+1;y<20;y++)bl.push_back(1u<<a|1u<<b|1u<<x|1u<<y);}}
  for(int w=0;w<8;w++){bool rep=true;for(int e=0;e<ne;e++)if(gw[e][w]<w)rep=false;if(!rep)continue;for(uint32_t m:bl){vector<pair<uint32_t,int>> im;for(int e=0;e<ne;e++){uint32_t r=0;for(uint32_t t=m;t;t&=t-1)r|=1u<<gp[e][__builtin_ctz(t)];im.push_back({r,gw[e][w]});}
      bool f=true;for(int e=0;e<ne&&f;e++)if(im[e].second==w&&im[e].first<m)f=false;if(!f)continue;sort(im.begin(),im.end());im.erase(unique(im.begin(),im.end()),im.end());
      bool ok=true;uint32_t us[8]={0},db=0;static bool met[20][20];memset(met,0,sizeof met);Op o;memset(&o.t,0,sizeof o.t);auto S=[&](int x){o.t.w[x/64]|=1ull<<(x%64);};
      for(auto&b:im){if(us[b.second]&b.first)ok=false;us[b.second]|=b.first;if(__builtin_popcount(b.first)==2){if(db&b.first)ok=false;db|=b.first;}
        for(uint32_t t=b.first;t;t&=t-1){int p=__builtin_ctz(t);S(wp[b.second][p]);for(uint32_t r=t&(t-1);r;r&=r-1){int q=__builtin_ctz(r);if(met[p][q])ok=false;met[p][q]=true;S(co[p][q]);}}}
      if(!ok)continue;for(uint32_t t=db;t;t&=t-1)S(bo[__builtin_ctz(t)]);o.im=im;ops.push_back(o);}}
  shuffle(ops.begin(),ops.end(),rg);
  vector<vector<int>> Q(1);vector<int>L;It un;int cn[I*64];time_t t0=time(0);double tl0=mode=="run"?atof(v[5]):600;int lev=0;long complete=0;
  if(mode=="run"){fo=fopen(v[6],"a");}
  /* breadth first */
  while(!Q.empty()&&(long)Q.size()<cap){unordered_set<Key,KH> seen;vector<vector<int>> N;bool full=false;for(auto&s:Q){live(s,L,un);int b=pick(L,un,cn);if(b<0){full=true;N.push_back(s);continue;}for(int i:L)if(ops[i].t.w[b/64]>>(b%64)&1){auto t=s;t.push_back(i);if(wide(t))continue;if(seen.insert(canon(t,true)).second)N.push_back(t);}}
    Q=N;lev++;if(full||time(0)-t0>900)break;}
  if(mode=="run")fflush(stdout);printf("options %zu items %d | %d choices made, kinds %zu, %lds",ops.size(),ni,lev,Q.size(),(long)(time(0)-t0));
  if(mode=="est"){int pr=atoi(v[3]);double s=0,mx=0;long n=0;for(int i=0;i<pr&&!Q.empty();i++){vector<int> A;It U0;live(Q[rg()%Q.size()],A,U0);for(int j=0;j<10;j++){L=A;un=U0;double w=1,x=1;for(;;){int b=pick(L,un,cn);if(b<0||!cn[b])break;w*=cn[b];x+=w;int k=rg()%cn[b],q=-1;for(int a:L)if(ops[a].t.w[b/64]>>(b%64)&1&&!k--){q=a;break;}vector<int>K;for(int a:L)if(!clash(ops[a].t,ops[q].t))K.push_back(a);L=K;for(int k=0;k<I;k++)un.w[k]&=~ops[q].t.w[k];}s+=x;n++;mx=max(mx,x);}}
    printf(" | est nodes %.2e top share %.2f\n",n?s/n*Q.size():0.0,s?mx/s:0.0);return 0;}
  shuffle(Q.begin(),Q.end(),rg);int part=atoi(v[3]),parts=atoi(v[4]);T0=time(0);tlim=tl0;size_t i=part;long done=0;time_t tp=T0;fprintf(stderr,"  kinds %zu after %d choices, %lds\n",Q.size(),lev,(long)(T0-t0));
  for(;i<Q.size()&&!to_;i+=parts){cur=&Q[i];sp=0;live(Q[i],L,un);vector<It>o;for(int a:L)o.push_back(ops[a].t);size_t n=L.size();if(n<=384)start<6>(o,L,un);else if(n<=1024)start<16>(o,L,un);else if(n<=2560)start<40>(o,L,un);else if(n<=6400)start<100>(o,L,un);else if(n<=20480)start<320>(o,L,un);else{puts(" too many options");return 1;}if(!to_)done++;if(time(0)-tp>=60){tp=time(0);fprintf(stderr,"  %lds done %ld of %zu nodes %.2e sols %ld distinct %ld solved %ld\n",(long)(tp-T0),done,Q.size()/parts,(double)nodes,nsol,distinct,solved);}}
  printf(" | %s kinds done %ld nodes %ld sols %ld usable %ld distinct %ld SOLVED %ld %lds\n",to_?"STOPPED":"COMPLETE",done,nodes,nsol,usable,distinct,solved,(long)(time(0)-T0));}

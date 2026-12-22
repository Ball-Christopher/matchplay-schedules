// Exhaustive search for physical draws under an involution, one swapped couple ("axis") at a time.
// Input: mkroutes.py. An axis route = its seats in every representative week. Two axes share blocks
// exactly 2+e times; which mate sits where is a linear system mod 2, checked as axes are added.
// routes jobindex [secs] [slack] [shard nshards]   slack=1: positive control (|meet-2-e|<=1, no signs)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <cmath>
#include <vector>
#include <array>
#include <algorithm>
using namespace std; typedef unsigned long long u64; typedef unsigned char u8;
struct Bl{int cap,mt,fx,ty,w;}; Bl B[64]; int nb,nw; int fixw[12],st[12],en[12]; int f,F,N,na,cs;
struct Rt{u8 n;u8 b[10];u8 m[10];u64 o,d,key;}; u64 M2; // blocks used and seats
int sd[12],ss[12],sx[12][8],e[12][12]; vector<vector<vector<int>>> D; int slack=0,G0=0; // G0: every axis has 3-G0 low units (controls)
vector<Rt> rt[13]; double secs=1e18; double T0; int shard=0,nsh=1; u64 nodes=0,leaves=0,spn=0,lv[14]; bool stop_=false;
static inline int meet(const Rt&a,const Rt&b){u64 x=a.o&b.o;return __builtin_popcountll(x)+__builtin_popcountll(x&M2)+__builtin_popcountll(a.d&b.o)+__builtin_popcountll(a.o&b.d)+__builtin_popcountll(a.d&b.d);} // doubles only where mt=1
bool same(int a,int b){return B[a].cap==B[b].cap&&B[a].mt==B[b].mt&&B[a].fx==B[b].fx&&B[a].ty==B[b].ty&&B[a].w==B[b].w;}
bool samew(int a,int b){if(fixw[a]!=fixw[b]||en[a]-st[a]!=en[b]-st[b])return false;for(int i=0;i<en[a]-st[a];i++){Bl x=B[st[a]+i],y=B[st[b]+i];if(x.cap!=y.cap||x.mt!=y.mt||x.fx!=y.fx||x.ty!=y.ty)return false;}return true;}
void gen(int a){ rt[a].clear(); Rt r;r.n=0;int d=a<na?sd[a]:G0,s=a<na?ss[a]:0; int X[8]={0},need[8];for(int i=0;i<f;i++)need[i]=1+(a<na?sx[a][i]:0);
  // recursive over weeks
  struct G{int d,s,*need;vector<Rt>*o; void go(int w,Rt r,int S,int A,int C,int*X){
      if(S>1+s||A>1||A+C>2||2*A+C>3-d)return;for(int i=0;i<f;i++)if(X[i]>need[i])return;
      if(w==nw){if(S!=1+s||2*A+C!=3-d)return;for(int i=0;i<f;i++)if(X[i]!=need[i])return;o->push_back(r);return;}
      for(int b=st[w];b<en[w];b++){ int Y[8]; if(!B[b].cap)continue;
        auto put=[&](int b,Rt&r,int&A,int&C,int*Y){if(r.n&&r.b[r.n-1]==b)r.m[r.n-1]++;else{r.b[r.n]=b;r.m[r.n++]=1;} if(B[b].ty==2)A++;if(B[b].ty==3)C++;for(int i=0;i<f;i++)if(B[b].fx>>i&1)Y[i]++;};
        if(fixw[w]){Rt q=r;int A2=A,C2=C;memcpy(Y,X,sizeof Y);put(b,q,A2,C2,Y);go(w+1,q,S+(B[b].mt==2),A2,C2,Y);}
        else for(int c=b;c<en[w];c++){if(!B[c].cap||(c==b&&B[b].cap<2))continue;Rt q=r;int A2=A,C2=C;memcpy(Y,X,sizeof Y);put(b,q,A2,C2,Y);put(c,q,A2,C2,Y);go(w+1,q,S+2*(b==c),A2,C2,Y);} } } } g{d,s,need,&rt[a]};
  g.go(0,r,0,0,0,X);}
int bcl[64],wcl[12]; // classes of identical blocks and weeks
void finish(vector<Rt>&v){for(auto&r:v){r.o=r.d=0;vector<u64>ks;for(int i=0;i<r.n;i++){r.o|=1ull<<r.b[i];if(r.m[i]>1)r.d|=1ull<<r.b[i];}
  for(int w=0;w<nw;w++){u64 k=wcl[w];int same2=0,pb=-1;for(int i=0;i<r.n;i++)if(B[r.b[i]].w==w)for(int z=0;z<r.m[i];z++){k=k*64+bcl[r.b[i]]-st[w];same2=pb==r.b[i];pb=r.b[i];}k=k*2+same2;ks.push_back(k);}
  sort(ks.begin(),ks.end());u64 h=1469598103934665603ull;for(u64 k:ks){h^=k;h*=1099511628211ull;h^=h>>29;}r.key=h;}}
bool swp[12]; // axis a is interchangeable with axis a-1
typedef vector<u64> BS; int R,RW; vector<BS> bb; vector<u64> gg; bool big=false;
const Rt* sel[13]; int caps[64]; // remaining axis seats
int cls[64]; // identical-block class: index of the previous interchangeable block or -1 (depends on occupancy)
u8 occ[13][64];
static bool canon(const Rt&r,int k){ // blocks identical so far must be filled in order
  for(int i=0;i<r.n;i++){int b=r.b[i];if(b==st[B[b].w])continue; int p=b-1; if(!same(p,b))continue; bool eq=true;for(int j=0;j<k;j++)if(occ[j][p]!=occ[j][b]){eq=false;break;} if(!eq)continue;
    int mp=(i&&r.b[i-1]==p)?r.m[i-1]:0; if(mp<r.m[i])return false;} return true;}
static bool canonw(const Rt&r){ for(int w=1;w<nw;w++)if(samew(w-1,w)){ int x[4]={9999,9999,0,0},y[4]={9999,9999,0,0};int p=0,q=0;
    for(int i=0;i<r.n;i++){if(B[r.b[i]].w==w-1)for(int z=0;z<r.m[i];z++)x[p++]=r.b[i]-st[w-1];if(B[r.b[i]].w==w)for(int z=0;z<r.m[i];z++)y[q++]=r.b[i]-st[w];}
    if(lexicographical_compare(y,y+4,x,x+4))return false;} return true;}
struct Lin{int n;u64 q[130][3];int pv[130];}; // rows with pivot; third word: rhs
static int VAR(int ax,int slot){return ax*10+slot;}
static bool addrow(Lin&L,u64 a,u64 b,u64 r){ for(int i=0;i<L.n;i++){int p=L.pv[i];if((p<64?a>>p:b>>(p-64))&1){a^=L.q[i][0];b^=L.q[i][1];r^=L.q[i][2];}}
  if(!a&&!b)return !r; int p=a?__builtin_ctzll(a):64+__builtin_ctzll(b);L.q[L.n][0]=a;L.q[L.n][1]=b;L.q[L.n][2]=r;L.pv[L.n++]=p;return true;}
static inline void sb(u64&a,u64&b,int v){if(v<64)a^=1ull<<v;else b^=1ull<<(v-64);}
bool addaxis(Lin&L,int k){ if(slack)return true;const Rt&r=*sel[k]; // opposite seats in a moved week
  for(int i=0;i+1<r.n;i++)if(B[r.b[i]].w==B[r.b[i+1]].w){u64 a=0,b=0;sb(a,b,VAR(k,i));sb(a,b,VAR(k,i+1));if(!addrow(L,a,b,1))return false;}
  for(int j=0;j<k;j++){ if(j<na&&k<na&&e[k][j])continue;const Rt&s=*sel[j];int x=0,y=0,c=0;u64 a=0,b=0;while(x<r.n&&y<s.n){if(r.b[x]<s.b[y])x++;else if(r.b[x]>s.b[y])y++;else{ if(B[r.b[x]].mt==1&&r.m[x]==1&&s.m[y]==1){c++;sb(a,b,VAR(k,x));sb(a,b,VAR(j,y));}x++;y++;}}
    if(c==2&&!addrow(L,a,b,1))return false;} return true;}
bool place(const vector<int>&q){for(int b=0;b<nb;b++){if((q[0]==3)!=(B[b].ty==3)||B[b].ty==2)continue;if(q[1]&~B[b].fx)continue;bool ok=true;for(int i=0;i<na&&ok;i++)if(q[2+i]>B[b].mt*occ[i][b])ok=false;if(ok)return true;}return false;}
bool places(){for(auto&d:D){bool ok=true;for(auto&q:d)if(!place(q)){ok=false;break;}if(ok)return true;}return false;}
void leaf(){leaves++;if(leaves<=50){printf("LEAF %d",cs);for(int i=0;i<N;i++){printf(" |");for(int z=0;z<sel[i]->n;z++)for(int c=0;c<sel[i]->m[z];c++)printf(" %d",sel[i]->b[z]);}puts("");fflush(stdout);} if(slack)stop_=true;}
inline void put(int k,const Rt&r,int s){for(int i=0;i<r.n;i++){caps[r.b[i]]-=s*r.m[i];occ[k][r.b[i]]=s>0?r.m[i]:0;}}
inline bool fits(const Rt&r){for(int i=0;i<r.n;i++)if(r.m[i]>caps[r.b[i]])return false;return true;}
// local search on a compact candidate list
struct Loc{int n,W;vector<const Rt*>r;vector<u64>g,bk;};
void ldfs(int k,Loc&L,const u64*cand,const Lin&lin){ nodes++;lv[k]++; if((nodes&0xfff)==0&&(clock()-T0)/CLOCKS_PER_SEC>secs)stop_=true; if(stop_)return; if(k==N){leaf();return;}
  int W=L.W,bestb=-1,bc=1<<30;for(int b=0;b<nb;b++)if(caps[b]>0){int c=0;const u64*q=&L.bk[(size_t)b*W];for(int w=0;w<W;w++)c+=__builtin_popcountll(cand[w]&q[w]);if(c<bc){bc=c;bestb=b;if(!c)return;}}
  // first block of its identical class
  while(bestb>st[B[bestb].w]&&same(bestb-1,bestb)){bool eq=true;for(int j=0;j<k;j++)if(occ[j][bestb-1]!=occ[j][bestb]){eq=false;break;}if(!eq)break;bestb--;}
  u64 cur[1100],n[1100];memcpy(cur,cand,8*W);const u64*bq=&L.bk[(size_t)bestb*W];
  for(int w=0;w<W;w++){u64 m=cand[w]&bq[w];while(m){int j=w*64+__builtin_ctzll(m);m&=m-1;const Rt&r=*L.r[j];if(!canon(r,k)||!fits(r))continue; cur[w]&=~(1ull<<(j&63));
      Lin l2=lin;sel[k]=&r;if(!addaxis(l2,k))continue; put(k,r,1);const u64*gq=&L.g[(size_t)j*W];for(int z=0;z<W;z++)n[z]=cur[z]&gq[z];
      for(int b=0;b<nb;b++)if(!caps[b]&&occ[k][b]){const u64*q=&L.bk[(size_t)b*W];for(int z=0;z<W;z++)n[z]&=~q[z];} ldfs(k+1,L,n,l2);put(k,r,-1);if(stop_)return;}}}
void enter(int k,vector<const Rt*>&c,const Lin&lin); 
u64 maxloc=0;
bool places(int a){ // some reading of the surplus whose requirements on the first a axes all hold
  for(auto&d:D){bool ok=true;for(auto&q:d){bool in=true;for(int i=a;i<na;i++)if(q[2+i])in=false;if(in&&!place(q)){ok=false;break;}}if(ok)return true;}return false;}
// ls[i]: routes still open to special axis i>=a; ls[na]: to ordinary axes
void special(int a,vector<vector<const Rt*>>&ls,const Lin&lin){ if(stop_)return; if(a==na){if(!places())return;spn++;if((int)(spn%nsh)!=shard)return;enter(na,ls[na],lin);return;}
  for(auto rp:ls[a]){const Rt&r=*rp;if(stop_)return;if(!canon(r,a)||(a==0&&!canonw(r))||(a&&swp[a]&&r.key<sel[a-1]->key))continue;
    Lin l2=lin;sel[a]=&r;if(!addaxis(l2,a))continue;put(a,r,1);
    if(places(a+1)){vector<vector<const Rt*>>n(na+1);bool ok=true;for(int i=a+1;i<=na&&ok;i++){int t=2+(i<na?e[i][a]:0);for(auto p:ls[i])if(abs(meet(r,*p)-t)<=slack&&fits(*p))n[i].push_back(p);if(n[i].empty())ok=false;}
      if(ok)special(a+1,n,l2);}
    put(a,r,-1);}}
void enter(int k,vector<const Rt*>&c,const Lin&lin){ nodes++;lv[k]++; maxloc=max(maxloc,(u64)c.size()); if((clock()-T0)/CLOCKS_PER_SEC>secs)stop_=true; if(stop_)return;
  if(c.size()>6000){ // branch without a matrix
    vector<int>ct(nb,0);for(auto p:c)for(int i=0;i<p->n;i++)ct[p->b[i]]++;int bb=-1;for(int b=0;b<nb;b++)if(caps[b]>0&&(bb<0||ct[b]<ct[bb]))bb=b;if(!ct[bb])return;
    while(bb>st[B[bb].w]&&same(bb-1,bb)){bool eq=true;for(int j=0;j<k;j++)if(occ[j][bb-1]!=occ[j][bb])eq=false;if(!eq)break;bb--;}
    vector<char>gone(c.size(),0);for(size_t i=0;i<c.size();i++){const Rt&r=*c[i];bool has=false;for(int z=0;z<r.n;z++)if(r.b[z]==bb)has=true;if(!has||!canon(r,k)||(k==0&&!canonw(r)))continue;gone[i]=1;
      Lin l2=lin;sel[k]=&r;if(!addaxis(l2,k))continue;put(k,r,1);vector<const Rt*>n;for(size_t j=0;j<c.size();j++)if((!gone[j]||false)&&abs(meet(r,*c[j])-2)<=slack&&fits(*c[j]))n.push_back(c[j]);enter(k+1,n,l2);put(k,r,-1);if(stop_)return;}
    return;}
  Loc L;L.r=c;L.n=c.size();L.W=(L.n+63)/64;if(!L.n){return;}int W=L.W;L.g.assign((size_t)L.n*W,0);L.bk.assign((size_t)nb*W,0);
  for(int i=0;i<L.n;i++){for(int z=0;z<c[i]->n;z++)L.bk[(size_t)c[i]->b[z]*W+(i>>6)]|=1ull<<(i&63);for(int j=0;j<=i;j++)if(abs(meet(*c[i],*c[j])-2)<=slack){L.g[(size_t)i*W+(j>>6)]|=1ull<<(j&63);L.g[(size_t)j*W+(i>>6)]|=1ull<<(i&63);}}
  vector<u64>all(W,~0ull);if(L.n%64)all[W-1]=(1ull<<(L.n%64))-1;ldfs(k,L,all.data(),lin);}
int main(int c,char**v){if(getenv("G0"))G0=atoi(getenv("G0"));int want=atoi(v[1]);if(c>2)secs=atof(v[2]);if(c>3)slack=atoi(v[3]);if(c>5){shard=atoi(v[4]);nsh=atoi(v[5]);}
  char s[16];int ix=0;while(scanf("%15s %d %d %d %d %d %d",s,&cs,&f,&F,&N,&na,&nw)==7){
    for(int i=0;i<na;i++){scanf("%d %d",&sd[i],&ss[i]);for(int x=0;x<f;x++)scanf("%d",&sx[i][x]);}memset(e,0,sizeof e);for(int i=0;i<na;i++)for(int j=0;j<i;j++){scanf("%d",&e[i][j]);e[j][i]=e[i][j];}
    nb=0;for(int w=0;w<nw;w++){int k;scanf("%d %d",&fixw[w],&k);st[w]=nb;for(int i=0;i<k;i++){Bl b;scanf("%d %d %d %d",&b.cap,&b.mt,&b.fx,&b.ty);b.w=w;B[nb++]=b;}en[w]=nb;}
    int nd;scanf("%d",&nd);D.assign(nd,{});for(auto&d:D){int k;scanf("%d",&k);d.assign(k,vector<int>(na+2));for(auto&q:d)for(int&x:q)scanf("%d",&x);}
    if(ix++!=want&&want>=0)continue;
    T0=clock();nodes=leaves=spn=0;stop_=false;maxloc=0;memset(lv,0,sizeof lv);memset(occ,0,sizeof occ);for(int b=0;b<nb;b++)caps[b]=B[b].cap;
    M2=0;for(int b=0;b<nb;b++){if(B[b].mt==2)M2|=1ull<<b;bcl[b]=b;while(bcl[b]>st[B[b].w]&&same(bcl[b]-1,b))bcl[b]--;}for(int w=0;w<nw;w++){wcl[w]=w;for(int x=w-1;x>=0;x--)if(samew(x,w))wcl[w]=wcl[x];}
    for(int a=0;a<=na;a++){gen(a);finish(rt[a]);}
    for(int a=1;a<na;a++){swp[a]=sd[a]==sd[a-1]&&ss[a]==ss[a-1];for(int x=0;x<f;x++)swp[a]&=sx[a][x]==sx[a-1][x];for(int j=0;j<na;j++)if(j!=a&&j!=a-1)swp[a]&=e[a][j]==e[a-1][j];
      if(swp[a])for(auto d:D){for(auto&q:d)swap(q[2+a],q[1+a]);sort(d.begin()+2,d.end());bool in=false;for(auto g:D){sort(g.begin()+2,g.end());in|=g==d;}swp[a]&=in;}}printf("job %d case %d routes",ix-1,cs);for(int a=0;a<=na;a++)printf(" %zu",rt[a].size());puts("");fflush(stdout);
    if(getenv("PLANT")){ // control: the special axes' routes are given; are they generated and accepted?
      FILE*p=fopen(getenv("PLANT"),"r");Lin L;L.n=0;bool good=true;static Rt pl[12];for(int a=0;a<na;a++){int k;fscanf(p,"%d",&k);vector<int>x(k);for(int&y:x)fscanf(p,"%d",&y);sort(x.begin(),x.end());Rt r;r.n=0;for(int y:x)if(r.n&&r.b[r.n-1]==y)r.m[r.n-1]++;else{r.b[r.n]=y;r.m[r.n++]=1;}
        const Rt*h=0;for(auto&q:rt[a])if(q.n==r.n&&!memcmp(q.b,r.b,r.n)&&!memcmp(q.m,r.m,r.n))h=&q;if(!h){puts("PLANT not generated");good=false;break;}
        for(int j=0;j<a;j++)if(meet(*h,*sel[j])!=2+e[a][j]){puts("PLANT meets differ");good=false;}sel[a]=h;if(!fits(*h)){puts("PLANT capacity");good=false;}if(!addaxis(L,a)){puts("PLANT signs");good=false;}put(a,*h,1);}
      if(good&&!places()){puts("PLANT places");good=false;}if(good)puts("PLANT accepted");return 0;}
    vector<vector<const Rt*>>all(na+1);for(int i=0;i<=na;i++)for(auto&r:rt[i])all[i].push_back(&r);Lin L;L.n=0;special(0,all,L);
    printf("  %s special %llu nodes %llu leaves %llu maxlist %llu sec %.1f levels",stop_?"STOPPED":"COMPLETE",spn,nodes,leaves,maxloc,(clock()-T0)/CLOCKS_PER_SEC);for(int i=0;i<=N;i++)printf(" %llu",lv[i]);puts("");fflush(stdout);}
}

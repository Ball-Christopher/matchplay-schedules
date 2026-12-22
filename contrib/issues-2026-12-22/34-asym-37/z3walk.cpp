/* 37 in 13 with a symmetry of order three (7 fixed bowlers X, 10 cycles; 4 fixed weeks, 3 moved base weeks), odd week 3 pairs + 1 trio.
   Stage 1: anneal the quotient (which cycle sits where; every two cycles together three times, every X with every cycle once).
   Stage 2: the shifts mod 3. "Three differences distinct" = sum 0 and not all equal, so the sums are a linear system over GF(3) and
   what is left is a point where up to 75 linear forms are all nonzero: complete search per quotient.
   usage: z3lift seed seconds T0 T1 Msteps pattern(0 a,1 b,2 c) out */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <ctime>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;typedef unsigned __int128 u128;typedef uint64_t u64;
static u64 s[2];static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline int ri(int n){return (int)((rn()>>32)*(u64)n>>32);}static inline double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
struct Bl{int n,x,path,type;int sl[4];}; /* type 0 transverse group, 1 solo cycle */
vector<Bl> B;int wk[200],bl[200],nS,ws[8],we[8],low1[200],low2[200];int v[200];int nw;
int adj[200][3],na[200];/* slots scored with this slot */
void add(int w,int n,int x,int path,int type){Bl b;b.n=n;b.x=x;b.path=path;b.type=type;for(int i=0;i<n;i++){int q=nS++;b.sl[i]=q;wk[q]=w;bl[q]=B.size();low1[q]=low2[q]=0;}
  if(type==0){for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j&&!(path&&i&&j)){adj[b.sl[i]][na[b.sl[i]]++]=b.sl[j];}for(int i=0;i<n;i++){int d=na[b.sl[i]]+(x>=0);if(d==1)low1[b.sl[i]]=1;if(d==2)low2[b.sl[i]]=1;}}
  else if(x<0)low2[b.sl[0]]=1;B.push_back(b);}
int cp[10][10],cx[7][10],c1[10],c2[10],cb[200][10];int cost;const int WS=3;
static inline void bump(int&c,int t,int d){cost+=2*d*(c-t)+1;c+=d;}
static inline void slot(int q,int d){int p=v[q];const Bl&b=B[bl[q]];if(b.x>=0)bump(cx[b.x][p],1,d);if(low1[q])bump(c1[p],1,d);if(low2[q])bump(c2[p],1,d);
  if(b.type==0)for(int i=0;i<b.n;i++)if(b.sl[i]!=q&&v[b.sl[i]]==p)cost+=d*WS;
  for(int i=0;i<na[q];i++){int o=v[adj[q][i]];if(o!=p){int a=min(o,p),z=max(o,p);bump(cp[a][z],3,d);}}}
/* stage 2 */
struct F3{u128 a,b;}; /* value 1 bits, value 2 bits */
static inline F3 addf(F3 x,F3 y){u128 t=(x.a|y.b)^(x.b|y.a);F3 r;r.a=(x.a|x.b|0)?0:0;/*filled below*/
  u128 x0=~(x.a|x.b),y0=~(y.a|y.b);r.a=(x.a&y0)|(x0&y.a)|(x.b&y.b);r.b=(x.b&y0)|(x0&y.b)|(x.a&y.a);(void)t;return r;}
static inline F3 neg(F3 x){swap(x.a,x.b);return x;}
static inline int get(const F3&x,int i){return (int)(x.a>>i&1)+2*(int)(x.b>>i&1);}
long lnodes;int rk;vector<vector<pair<int,int>>> chk;/* unused */
int NF;vector<vector<int>> comb;vector<vector<int>> at;int val[80],nb;
bool dfs(int i){lnodes++;if(i==nb)return true;for(int z=1;z<=(i?2:1);z++){val[i]=z;bool ok=true;for(int f:at[i]){int t=0;for(int j=0;j<=i;j++)t+=comb[f][j]*val[j];if(t%3==0){ok=false;break;}}if(ok&&dfs(i+1))return true;}return false;}
int lift(int*out){ /* 1 lifted */
  vector<F3> eq,fm;vector<pair<int,int>> occ[10][10];
  for(auto&b:B)if(b.type==0)for(int i=0;i<b.n;i++)for(int j=0;j<i;j++)if(!(b.path&&j)){int p=b.sl[i],q=b.sl[j];if(v[p]>v[q])swap(p,q);occ[v[p]][v[q]].push_back({p,q});}
  auto E=[](int p,int c){F3 f{0,0};if(c==1)f.a=(u128)1<<p;else f.b=(u128)1<<p;return f;};
  for(int a=0;a<10;a++)for(int z=a+1;z<10;z++){auto&o=occ[a][z];if(o.size()!=3)return -1;F3 d[3];for(int k=0;k<3;k++)d[k]=addf(E(o[k].second,1),E(o[k].first,2));eq.push_back(addf(addf(d[0],d[1]),d[2]));fm.push_back(addf(d[0],neg(d[1])));}
  for(int w=0;w<3;w++)for(int p=0;p<10;p++){int q[3],n=0;for(int t=ws[w];t<we[w];t++)if(v[t]==p)q[n++]=t;if(n!=3)return -1;eq.push_back(addf(addf(E(q[0],1),E(q[1],1)),E(q[2],1)));fm.push_back(addf(E(q[0],1),E(q[1],2)));}
  /* row-reduce the equations, then reduce the forms by them */
  vector<F3> R;vector<int> pv;auto red=[&](F3 f){for(size_t i=0;i<R.size();i++){int c=get(f,pv[i]);if(c)f=addf(f,c==1?neg(R[i]):R[i]);}return f;};
  auto lead=[&](const F3&f){u128 t=f.a|f.b;for(int i=0;i<128;i++)if(t>>i&1)return i;return -1;};
  auto ins=[&](F3 f){f=red(f);int l=lead(f);if(l<0)return false;if(get(f,l)==2)f=neg(f);for(auto&r:R){int c=get(r,l);if(c)r=addf(r,c==1?neg(f):f);}R.push_back(f);pv.push_back(l);return true;};
  for(auto&f:eq)ins(f);rk=R.size();for(auto&f:fm){f=red(f);if(lead(f)<0)return 0;}
  /* choose a basis among the forms greedily so that many other forms close early */
  int n=fm.size();vector<char> used(n,0);vector<F3> bs;comb.assign(n,vector<int>(60,0));at.assign(60,{});nb=0;
  /* echelon of chosen basis with tracking */
  vector<F3> ec;vector<int> ep;vector<vector<int>> et;
  auto express=[&](F3 f,vector<int>&t){t.assign(60,0);for(size_t i=0;i<ec.size();i++){int c=get(f,ep[i]);if(c){f=addf(f,c==1?neg(ec[i]):ec[i]);for(int j=0;j<60;j++)t[j]=(t[j]+c*et[i][j])%3;}}return f;};
  while(true){int best=-1,bs_=-1;vector<int> t;vector<F3> rs(n);for(int i=0;i<n;i++)if(!used[i])rs[i]=express(fm[i],t);
    for(int i=0;i<n;i++)if(!used[i]){F3 a=rs[i],b=neg(a);int c=0;for(int j=0;j<n;j++)if(!used[j]&&((rs[j].a==a.a&&rs[j].b==a.b)||(rs[j].a==b.a&&rs[j].b==b.b)))c++;if(c>bs_){bs_=c;best=i;}}
    if(best<0)break;F3 f=express(fm[best],t);int l=lead(f),c=get(f,l);/* f = fm - sum t; normalise */
    vector<int> tr(60,0);for(int j=0;j<60;j++)tr[j]=(3-t[j])%3;tr[nb]=1;if(c==2){f=neg(f);for(auto&z:tr)z=(3-z)%3;}
    ec.push_back(f);ep.push_back(l);et.push_back(tr);
    for(int i=0;i<n;i++)if(!used[i]){F3 r=express(fm[i],t);if(lead(r)<0){used[i]=1;comb[i]=t;if(i!=best)at[nb].push_back(i);}}
    nb++;}
  if(!dfs(0))return 0;
  /* recover slot values: solve R x=0, basis forms = val */
  vector<F3> M;vector<int> rhs,pp;auto ins2=[&](F3 f,int r){for(size_t i=0;i<M.size();i++){int c=get(f,pp[i]);if(c){f=addf(f,c==1?neg(M[i]):M[i]);r=(r+(3-c)*rhs[i])%3;}}int l=lead(f);if(l<0)return;if(get(f,l)==2){f=neg(f);r=(3-r)%3;}
    for(size_t i=0;i<M.size();i++){int c=get(M[i],l);if(c){M[i]=addf(M[i],c==1?neg(f):f);rhs[i]=(rhs[i]+(3-c)*r)%3;}}M.push_back(f);rhs.push_back(r);pp.push_back(l);};
  for(auto&f:R)ins2(f,0);for(int i=0;i<n;i++){int t=0;for(int j=0;j<nb;j++)t+=comb[i][j]*val[j];ins2(fm[i],t%3);}
  for(int i=0;i<nS;i++)out[i]=0;for(size_t i=0;i<M.size();i++)out[pp[i]]=rhs[i];return 1;}
int main(int c,char**a){int seed=atoi(a[1]);double lim=atof(a[2]),T0=atof(a[3]),T1=atof(a[4]);long NSt=atof(a[5])*1e6;int pat=atoi(a[6]);
  s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed*0xD1B54A32D192ED03ULL+7;for(int i=0;i<50;i++)rn();
  nw=7;for(int w=0;w<3;w++){ws[w]=nS;for(int x=0;x<7;x++)add(w,3,x,0,0);add(w,2,-1,0,0);add(w,3,-1,w==0,0);add(w,4,-1,0,0);we[w]=nS;}
  /* fixed weeks: number of X solos, solo triangles, pair orbits, foursome orbits. Last is the odd week */
  int spec[3][4][4]={{{1,1,0,2},{1,1,0,2},{1,1,0,2},{4,0,1,1}},{{1,1,0,2},{1,1,0,2},{2,0,0,2},{3,1,1,1}},{{1,1,0,2},{1,1,0,2},{5,1,0,1},{0,0,1,2}}};int x=0;
  for(int w=3;w<7;w++){int*q=spec[pat][w-3];ws[w]=nS;for(int i=0;i<q[0];i++)add(w,1,x++,0,1);for(int i=0;i<q[1];i++)add(w,1,-1,0,1);for(int i=0;i<q[2];i++)add(w,2,-1,0,0);for(int i=0;i<q[3];i++)add(w,4,-1,0,0);we[w]=nS;}
  if(nS!=130||x!=7){printf("bad %d %d\n",nS,x);return 3;}
  /* walk at a fixed temperature through quotients without a cycle twice in a block, lifting every new one of cost 0 */
  int E[10][10],ex[7][10],e1[10],e2[10],bm[200],nm[200];double T=T0;u64 thr[64];
  clock_t t0=clock();long quo=0,moves=0,tln=0,dist=0,acc=0,vis[41]={0},dead0=0,rks[130]={0};double tl=0;vector<u64> seen;long NSx=NSt;
  while((double)(clock()-t0)/CLOCKS_PER_SEC<lim){
    for(int w=0;w<7;w++)while(true){int n=we[w]-ws[w];for(int i=0;i<n;i++)v[ws[w]+i]=i%10;for(int i=n-1;i>0;i--)swap(v[ws[w]+i],v[ws[w]+ri(i+1)]);
      bool ok=true;for(int t=0;t<100000;t++){int q=-1;int st=ri(n);for(int k=0;k<n&&q<0;k++){int z=ws[w]+(st+k)%n;const Bl&b=B[bl[z]];for(int i=0;i<b.n;i++)if(b.sl[i]!=z&&v[b.sl[i]]==v[z])q=z;}ok=q<0;if(ok)break;swap(v[q],v[ws[w]+ri(n)]);}if(ok)break;}
    auto full=[&](){for(auto&r:E)for(int&z:r)z=-3;for(auto&r:ex)for(int&z:r)z=-1;for(int i=0;i<10;i++)e1[i]=e2[i]=-1;memset(bm,0,sizeof bm);
      for(int q=0;q<nS;q++){int p=v[q],b=bl[q];bm[b]|=1<<p;nm[q]=0;for(int i=0;i<na[q];i++){E[p][v[adj[q][i]]]++;nm[q]|=1<<v[adj[q][i]];}if(B[b].x>=0)ex[B[b].x][p]++;if(low1[q])e1[p]++;if(low2[q])e2[p]++;}
      int c=0;for(int i=0;i<10;i++){for(int j=0;j<i;j++)c+=E[i][j]*E[i][j];c+=e1[i]*e1[i]+e2[i]*e2[i];}for(auto&r:ex)for(int z:r)c+=z*z;return c;};
    cost=full();
    for(long it=0;it<NSx;it++){if((it&0xfffff)==0){double f=(double)it/NSx;T=f<0.1?T1+(T0-T1)*(1-f/0.1):T1;for(int i=0;i<64;i++)thr[i]=(u64)(exp(-i/T)*4294967295.0);if((double)(clock()-t0)/CLOCKS_PER_SEC>lim)break;}
      moves++;u64 R=rn();int q=(int)((R>>40)*nS>>24),w=wk[q],r=ws[w]+(int)((R>>8&0xffffff)*(we[w]-ws[w])>>24);int p=v[q],u=v[r],bq=bl[q],br=bl[r];
      if(p==u||bq==br||(bm[bq]>>u&1)||(bm[br]>>p&1))continue;
      int d=0;for(int i=0;i<na[q];i++){int o=v[adj[q][i]];d+=E[u][o]-E[p][o];}for(int i=0;i<na[r];i++){int o=v[adj[r][i]];d-=E[u][o]-E[p][o];}
      d+=na[q]+na[r]-2*__builtin_popcount(nm[q]&nm[r]);int xq=B[bq].x,xr=B[br].x;
      if(xq!=xr){if(xq>=0)d+=ex[xq][u]-ex[xq][p]+1;if(xr>=0)d+=ex[xr][p]-ex[xr][u]+1;}
      if(low1[q]!=low1[r])d+=low1[q]?e1[u]-e1[p]+1:e1[p]-e1[u]+1;if(low2[q]!=low2[r])d+=low2[q]?e2[u]-e2[p]+1:e2[p]-e2[u]+1;
      d*=2;if(d>0&&(d>63||(rn()>>32)>thr[d]))continue;
      acc++;cost+=d;for(int i=0;i<na[q];i++){int z=adj[q][i],o=v[z];E[p][o]--;E[o][p]--;E[u][o]++;E[o][u]++;nm[z]^=1<<p|1<<u;}for(int i=0;i<na[r];i++){int z=adj[r][i],o=v[z];E[u][o]--;E[o][u]--;E[p][o]++;E[o][p]++;nm[z]^=1<<p|1<<u;}
      bm[bq]^=1<<p|1<<u;bm[br]^=1<<p|1<<u;if(xq>=0){ex[xq][p]--;ex[xq][u]++;}if(xr>=0){ex[xr][u]--;ex[xr][p]++;}
      if(low1[q]){e1[p]--;e1[u]++;}if(low1[r]){e1[u]--;e1[p]++;}if(low2[q]){e2[p]--;e2[u]++;}if(low2[r]){e2[u]--;e2[p]++;}v[q]=u;v[r]=p;
      if(d)vis[cost<40?cost:40]++;
      if(!cost){if(full()){puts("cost drift");return 5;}cost=0;u64 h=0;for(int z=0;z<nS;z++)h=h*1000003+v[z];quo++;if(find(seen.begin(),seen.end(),h)!=seen.end())continue;seen.push_back(h);dist++;
        int o[200];clock_t t1=clock();lnodes=0;int z=lift(o);tl+=(double)(clock()-t1)/CLOCKS_PER_SEC;tln+=lnodes;if(z<0){puts("quotient check failed");return 4;}rks[rk]++;if(!lnodes)dead0++;
        if(z==1){FILE*f=fopen(a[7],"w");fprintf(f,"%d\n",pat);for(size_t i=0;i<B.size();i++){fprintf(f,"%d %d %d %d",wk[B[i].sl[0]],B[i].x,B[i].path,B[i].type);for(int j=0;j<B[i].n;j++)fprintf(f," %d.%d",v[B[i].sl[j]],o[B[i].sl[j]]);fprintf(f,"\n");}fclose(f);printf("LIFTED pattern %d seed %d after %ld quotients\n",pat,seed,dist);goto end;}}}
    if(full()!=cost){puts("cost drift");return 5;}}
  end:double el=(double)(clock()-t0)/CLOCKS_PER_SEC;
  printf("pat %d seed %d T %.2f moves %.0fM (%.0fM/s, acc %.3f) zero hits %ld distinct %ld dead at once %ld lift nodes %ld %.1fs total %.1fs; visits",pat,seed,T1,moves/1e6,moves/1e6/el,(double)acc/moves,quo,dist,dead0,tln,tl,el);for(int i=0;i<14;i+=2)printf(" %d:%ld",i,vis[i]);
  printf("; rank");for(int i=0;i<130;i++)if(rks[i])printf(" %d:%ld",i,rks[i]);puts("");}

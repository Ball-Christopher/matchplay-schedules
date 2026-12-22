/* Exact lanes for 36 in 12 weeks (0/1/11) on ten lane pairs under a symmetry of order 3 that keeps F = 1, 4 or 7 lane pairs: complete.
   All ways one fixed lane pair sees every cycle once or twice, four disjoint ones, then the rest into the two moving cycles. usage: fix4 season perm F out [cycle excused from every rule] */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <ctime>
#include <vector>
#include <algorithm>
#include <map>
using namespace std;typedef uint64_t U;static U s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int v,G,R,q,F,g[64],cls[64],sh[64],nc;static vector<vector<vector<int>>> W;
struct Gp{vector<pair<int,int>> m;int w,i;bool fx;};static vector<Gp> gp;/* representatives: (cycle, shift) of each member that counts */
struct Wk{bool fx;vector<int> at;int w;};/* moving: at[lane]=group or -1. fixed: at[slot]: slot<F fixed lanes, then F+j = lane cycle j; off[] = start in the cycle */
static vector<Wk> wk;static int lam[16][8];static int cnt[64][16],dev[64],D[64],pen[40];static int st[256];
static inline int L(int l,int a){return lam[l][a];}
static int put(int x,int l,int d){int e=0;for(auto&[c,a]:gp[x].m){int z=lam[l][a];int&k=cnt[c][z];int p=pen[k+d]-pen[k];k+=d;if(p){e+=D[dev[c]+p]-D[dev[c]];dev[c]+=p;}}return e;}
/* counts: 2 bits per cycle for the fixed lane pairs; for a cell of a moving cycle of lane pairs one bit each in "one" and "two" (72 bits) */
typedef unsigned __int128 U128;struct Cl{int8_t b[4];uint16_t two;U used;};static vector<Cl> col;static long tup=0,nodes=0,sols=0;static vector<int> wb[4];static int NC,EXC;static U128 bm[80][9];static int rest[4][9],rn_[4];static int spare0[4];static int visits[4][16];static int fsum[16];static int where_[80];static FILE*OUT;static int CA;
static int slack;/* doubles still allowed in moving cells */
static bool wkf(int w,int i,int used,U128 one,U128 two){nodes++;if(i==rn_[w]){/* cells still empty must fit the visits left */
   if(w==3){for(int c=0;c<nc;c++)if(!(EXC>>c&1)&&(int)((one>>(NC*c))&((1<<NC)-1))!=(1<<NC)-1)return false;sols++;return true;}
   for(int c=0;c<nc;c++){if(EXC>>c&1)continue;int z=NC-__builtin_popcount((unsigned)((one>>(NC*c))&((1<<NC)-1)));if(z>visits[w+1][c])return false;}return wkf(w+1,0,0,one,two);}
  int b=rest[w][i];for(int z=0;z<NC;z++){if(used>>z&1)continue;if(w==0&&i==0&&z)break;U128 m=bm[b][z];if(m&two)continue;where_[b]=z;if(wkf(w,i+1,used|1<<z,one|m,two|(one&m)))return true;}return false;}
static int pickc[8];
static void tuples(int d,int from,U used,const int*emp){if(d==F){tup++;/* remaining blocks */memset(visits,0,sizeof visits);for(int w=0;w<4;w++){rn_[w]=0;for(int x:wb[w])if(!(used>>x&1)){if(rn_[w]==NC)return;rest[w][rn_[w]++]=x;for(auto&m:gp[x].m)visits[w][m.first]++;}}for(int w=2;w>=0;w--)for(int c=0;c<nc;c++)visits[w][c]+=visits[w+1][c];for(int c=0;c<nc;c++)if(!(EXC>>c&1)&&(visits[0][c]<NC||visits[0][c]>NC+2))return;
   if(wkf(0,0,0,0,0)){fprintf(OUT,"0");for(int k=0;k<F;k++)for(int w=0;w<4;w++)fprintf(OUT," %d",col[pickc[k]].b[w]);for(int w=0;w<4;w++)for(int i=0;i<rn_[w];i++)fprintf(OUT," %d:%d",rest[w][i],where_[rest[w][i]]);fputs("\n",OUT);fflush(OUT);}return;}
  for(int i=from;i<(int)col.size();i++){if(col[i].used&used)continue;int e2[4];bool ok=true;for(int w=0;w<4;w++){e2[w]=emp[w]-(col[i].b[w]<0);if(e2[w]<0)ok=false;}if(!ok)continue;for(int c=0;c<nc;c++){fsum[c]+=1+(col[i].two>>c&1);}for(int c=0;c<nc;c++)if(!(EXC>>c&1)&&fsum[c]>F+2)ok=false;if(ok){pickc[d]=i;tuples(d+1,i+1,used|col[i].used,e2);}for(int c=0;c<nc;c++)fsum[c]-=1+(col[i].two>>c&1);}}
int main(int ac,char**a){FILE*f=fopen(a[1],"r");if(fscanf(f,"%d %d %d",&v,&G,&R)!=3)return 1;W.resize(R);map<vector<int>,pair<int,int>> ix;for(int w=0;w<R;w++){int n;if(fscanf(f,"%d",&n)!=1)return 1;W[w].resize(n);for(int i=0;i<n;i++){int k;if(fscanf(f,"%d",&k)!=1)return 1;W[w][i].resize(k);for(int&x:W[w][i])if(fscanf(f,"%d",&x)!=1)return 1;auto t=W[w][i];sort(t.begin(),t.end());ix[t]={w,i};}}
 f=fopen(a[2],"r");for(int i=0;i<v;i++)if(fscanf(f,"%d",&g[i])!=1)return 1;F=atoi(a[3]);int B=0;
 memset(cls,-1,sizeof cls);for(int i=0;i<v;i++)if(cls[i]<0){int x=i,k=0;do{cls[x]=nc;sh[x]=k++;x=g[x];}while(x!=i);if(!q)q=k;if(k!=q){puts("cycles differ");return 1;}nc++;}
 if((G-F)%q){puts("lanes");return 1;}for(int l=0;l<G;l++)for(int k=0;k<q;k++)lam[l][k]=l<F?l:F+(l-F)/q*q+((l-F)%q-k+q)%q;
 auto img=[&](pair<int,int> p){auto t=W[p.first][p.second];for(int&x:t)x=g[x];sort(t.begin(),t.end());auto it=ix.find(t);if(it==ix.end()){puts("not a symmetry");exit(1);}return it->second;};
 vector<int> dw(R,0);for(int w=0;w<R;w++)if(!dw[w]){int w2=img({w,0}).first;for(size_t i=0;i<W[w].size();i++)if(img({w,(int)i}).first!=w2){puts("weeks not kept");return 1;}Wk k;k.w=w;k.fx=w2==w;for(int x=w;!dw[x];x=img({x,0}).first)dw[x]=1;
   vector<int> dg(W[w].size(),0);vector<int> fx,mv;for(size_t i=0;i<W[w].size();i++)if(!dg[i]){Gp z;z.w=w;z.i=i;z.fx=false;if(k.fx){auto j=img({w,(int)i});z.fx=j.second==(int)i;for(auto p=j;p.second!=(int)i;p=img(p))dg[p.second]=1;}if(z.fx)z.m.push_back({cls[W[w][i][0]],0});else for(int x:W[w][i])z.m.push_back({cls[x],sh[x]});(z.fx?fx:mv).push_back(gp.size());gp.push_back(z);}
   if(!k.fx){for(int x:fx)mv.push_back(x);k.at.assign(G,-1);if((int)mv.size()>G){puts("groups");return 1;}for(size_t i=0;i<mv.size();i++)k.at[i]=mv[i];}else{int C=(G-F)/q;if((int)fx.size()>F||(int)mv.size()>C){printf("does not fit: week %d has %zu kept groups and %zu cycles\n",w+1,fx.size(),mv.size());return 1;}k.at.assign(F+C,-1);for(size_t i=0;i<fx.size();i++)k.at[i]=fx[i];for(size_t i=0;i<mv.size();i++)k.at[F+i]=mv[i];}wk.push_back(k);}
 int lo=R/G,hi=(R+G-1)/G;for(int x=0;x<40;x++)pen[x]=x<lo?lo-x:x>hi?x-hi:0;for(int x=0;x<64;x++)D[x]=10*x+(x?B:0);printf("order %d, cycles %d, base weeks %zu, group cycles %zu\n",q,nc,wk.size(),gp.size());

 (void)lo;(void)hi;if(wk.size()!=4||G!=10){puts("only ten lane pairs, four base weeks");return 1;}NC=G-F;EXC=ac>5?1<<atoi(a[5]):0;if(EXC)for(auto&x:gp){auto m=x.m;x.m.clear();for(auto&y:m)if(!(EXC>>y.first&1))x.m.push_back(y);}
 for(int w=0;w<4;w++)for(int x:wk[w].at)if(x>=0){wb[w].push_back(x);for(int z=0;z<NC;z++){U128 m=0;for(auto&[c,k]:gp[x].m)m|=(U128)1<<(NC*c+z/3*3+(z%3-k+3)%3);bm[x][z]=m;}}
 int emp[4];for(int w=0;w<4;w++)emp[w]=10-wb[w].size();
 auto rec=[&](auto&&self,int w,uint32_t one,uint32_t two,U used,Cl k)->void{if(w==4){if((one|EXC)==(1u<<nc)-1){k.two=two;k.used=used;col.push_back(k);}return;}auto add=[&](int x){uint32_t m=0;for(auto&q2:gp[x].m){uint32_t b=1u<<q2.first;if(two&b)return;if(m&b)return;if(one&b)two|=b;one|=b;m|=0;}k.b[w]=x;self(self,w+1,one,two,used|1ULL<<x,k);};uint32_t o0=one,t0=two;for(int x:wb[w]){one=o0;two=t0;add(x);}if(emp[w]){k.b[w]=-1;self(self,w+1,o0,t0,used,k);}};
 rec(rec,0,0,0,0,Cl{});OUT=fopen(a[4],"w");tuples(0,0,0,emp);printf("columns %zu, sets of four %ld, nodes %ld, exact %ld, %.1fs\n",col.size(),tup,nodes,sols,clock()/1e6);}

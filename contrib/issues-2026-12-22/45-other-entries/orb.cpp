// Annealing for qualifying draws invariant under a given permutation group on (bowlers, lanes, blocks).
// Only one block per block orbit is stored. For a couple orbit O, W(O) = sum over stored blocks of
// (couples of O together there) x (size of the block's orbit); every couple of O then meets W/|O| times.
// Lane visits likewise. Cost = excess over LAM meetings + (LO>0) shortfall under LO + visits outside floor/ceil(B/M).
// argv: M K B LAM LO secs_per_case T0 T1 moves_per_run seed stop_after_solutions
// stdin, repeated: "case NAME NGEN" then per generator M*K + M + B images.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cmath>
#include <cstring>
#include <vector>
#include <array>
#include <map>
#include <chrono>
#include <string>
using namespace std;
static uint64_t s[2];static inline uint64_t rnd(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static int M,K,B,LAM,LO,N,lo,hi;
struct El{vector<uint8_t>p,l,b;bool operator<(const El&o)const{return p!=o.p?p<o.p:l!=o.l?l<o.l:b<o.b;}};
static vector<El> G;
static int orb[64][64],osz[2100],W[2100],lorb[64][16],lsz[1100],V[1100],wt[16];
static int8_t lane[16][64],mem[16][16][8];
struct Mv{uint8_t b,n,nr;uint8_t x[64],y[64],inv[64];uint8_t rx[2],ry[2],rs[2];uint64_t in;};
static double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
static inline int fc(int o){int e=W[o]-LAM*osz[o],z=LO*osz[o]-W[o];return e>0?e:z>0?z:0;}
static inline int fl(int o){int e=V[o]-hi*lsz[o],z=lo*lsz[o]-V[o];return e>0?e:z>0?z:0;}
static inline int leave(int b,int p){int l=lane[b][p],d=0,k=0;int8_t*g=mem[b][l];for(int i=0;i<K;i++){int q=g[i];if(q==p){k=i;continue;}if(q<0)continue;int o=orb[p][q];d-=fc(o);W[o]-=2*wt[b];d+=fc(o);}g[k]=-1;int o=lorb[p][l];d-=fl(o);V[o]-=2*wt[b];return d+fl(o);}
static inline int enter(int b,int p,int l){int d=0,k=0;int8_t*g=mem[b][l];for(int i=0;i<K;i++){int q=g[i];if(q<0){k=i;continue;}int o=orb[p][q];d-=fc(o);W[o]+=2*wt[b];d+=fc(o);}g[k]=p;lane[b][p]=l;int o=lorb[p][l];d-=fl(o);V[o]+=2*wt[b];return d+fl(o);}
static int oldl[64];
static inline int applym(const Mv&m){int l[64],d=0;for(int i=0;i<m.n;i++){oldl[i]=lane[m.b][m.x[i]];l[i]=lane[m.b][m.y[i]];}for(int i=0;i<m.n;i++)d+=leave(m.b,m.x[i]);for(int i=0;i<m.n;i++)d+=enter(m.b,m.x[i],l[i]);return d;}
static inline void undom(const Mv&m){for(int i=0;i<m.n;i++)leave(m.b,m.x[i]);for(int i=0;i<m.n;i++)enter(m.b,m.x[i],oldl[i]);}
// Change of cost from one bowler per moved orbit, weights doubled so that couples inside the moved set count half from each end.
static int ch[80],cw[80],nch;static int vh[8],vw[8],nvh;
static inline int bump(int o,int w){int d=-fc(o);W[o]+=w;ch[nch]=o;cw[nch++]=w;return d+fc(o);}
static inline int bumpv(int o,int w){int d=-fl(o);V[o]+=w;vh[nvh]=o;vw[nvh++]=w;return d+fl(o);}
static inline int tryit(const Mv&m){nch=nvh=0;int d=0,b=m.b;for(int r=0;r<m.nr;r++){int x=m.rx[r],l=lane[b][x],l2=lane[b][m.ry[r]],w=wt[b]*m.rs[r];
  int8_t*g=mem[b][l];for(int i=0;i<K;i++){int z=g[i];if(z!=x)d+=bump(orb[x][z],-(m.in>>z&1?w:2*w));}
  g=mem[b][l2];for(int i=0;i<K;i++){int z=m.inv[g[i]];if(z!=x)d+=bump(orb[x][z],m.in>>z&1?w:2*w);}
  d+=bumpv(lorb[x][l],-2*w);d+=bumpv(lorb[x][l2],2*w);}
 return d;}
static inline void back(){for(int i=0;i<nch;i++)W[ch[i]]-=cw[i];for(int i=0;i<nvh;i++)V[vh[i]]-=vw[i];}
static inline void commit(const Mv&m){int l[64];for(int i=0;i<m.n;i++)l[i]=lane[m.b][m.y[i]];int8_t old[16][8];memcpy(old,mem[m.b],sizeof old);
 for(int l2=0;l2<M;l2++)for(int i=0;i<K;i++)mem[m.b][l2][i]=m.inv[old[l2][i]];for(int i=0;i<m.n;i++)lane[m.b][m.x[i]]=l[i];}
static double lg[65536];
int main(int c,char**v){for(int i=0;i<65536;i++)lg[i]=-log((i+.5)/65536);M=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);LAM=atoi(v[4]);LO=atoi(v[5]);double secs=atof(v[6]),T0=atof(v[7]),T1=atof(v[8]),NN=atof(v[9]);int seed=atoi(v[10]),want=atoi(v[11]);
 N=M*K;lo=B/M;hi=(B+M-1)/M;s[0]=seed*0x9E3779B97F4A7C15ull+1;s[1]=seed^0xD1B54A32D192ED03ull;for(int i=0;i<50;i++)rnd();
 char nm[200];int k;while(scanf(" case %199s %d",nm,&k)==2){vector<El> gen(k);auto rd=[&](vector<uint8_t>&a,int n){a.resize(n);for(int i=0;i<n;i++){int x;if(scanf("%d",&x)!=1)exit(1);a[i]=x;}};
  for(auto&g:gen){rd(g.p,N);rd(g.l,M);rd(g.b,B);}
  El id;for(int i=0;i<N;i++)id.p.push_back(i);for(int i=0;i<M;i++)id.l.push_back(i);for(int i=0;i<B;i++)id.b.push_back(i);
  G={id};map<El,int> seen;seen[id]=1;for(size_t a=0;a<G.size()&&G.size()<500;a++)for(auto&g:gen){El h=G[a];for(auto&x:h.p)x=g.p[x];for(auto&x:h.l)x=g.l[x];for(auto&x:h.b)x=g.b[x];if(!seen[h]){seen[h]=1;G.push_back(h);}}
  int ng=G.size(),no=0,nl=0;memset(orb,-1,sizeof orb);memset(lorb,-1,sizeof lorb);
  for(int a=0;a<N;a++)for(int b=0;b<a;b++)if(orb[a][b]<0){int z=0;for(auto&g:G){int x=g.p[a],y=g.p[b];if(orb[x][y]<0){orb[x][y]=orb[y][x]=no;z++;}}osz[no++]=2*z;}
  for(int a=0;a<N;a++)for(int b=0;b<M;b++)if(lorb[a][b]<0){int z=0;for(auto&g:G){int x=g.p[a],y=g.l[b];if(lorb[x][y]<0){lorb[x][y]=nl;z++;}}lsz[nl++]=2*z;}
  vector<int> rep;vector<vector<int>> st(B);for(int b=0;b<B;b++){vector<char> o(B);int z=0;bool r=true;for(int g=0;g<ng;g++){int x=G[g].b[b];if(x<b)r=false;if(!o[x])o[x]=1,z++;if(x==b)st[b].push_back(g);}wt[b]=z;if(r)rep.push_back(b);}
  vector<Mv> mv;for(int b:rep)for(int p=0;p<N;p++)for(int q=0;q<N;q++)if(p!=q){Mv m;m.b=b;m.n=0;bool in=false,ok=true;for(int g:st[b])if(G[g].p[p]==q)in=true;if(!in&&q<p)continue;
   for(int g:st[b])for(int e=0;e<(in?1:2)&&ok;e++){int x=G[g].p[e?q:p],y=G[g].p[e?p:q];bool dup=false;for(int i=0;i<m.n;i++){if(m.x[i]==x&&m.y[i]==y)dup=true;else if(m.x[i]==x||m.y[i]==y)ok=false;}if(ok&&!dup){m.x[m.n]=x;m.y[m.n]=y;m.n++;}}
   if(ok){for(int i=0;i<64;i++)m.inv[i]=i;m.in=0;for(int i=0;i<m.n;i++){m.inv[m.y[i]]=m.x[i];m.in|=1ull<<m.x[i];}
     m.nr=in?1:2;m.rx[0]=p;m.ry[0]=q;m.rx[1]=q;m.ry[1]=p;for(int r=0;r<m.nr;r++){uint64_t z=0;for(int g:st[b])z|=1ull<<G[g].p[m.rx[r]];m.rs[r]=__builtin_popcountll(z);}mv.push_back(m);}}
  double st0=now();int best0=1<<30,sols=0;long runs=0;bool dead=mv.empty();int it0=0;map<int,int> hist;
  while(!dead&&now()-st0<secs&&sols<want){memset(W,0,sizeof W);memset(V,0,sizeof V);memset(mem,-1,sizeof mem);
   for(int b:rep){bool done=false;for(int t=0;t<3000&&!done;t++){int8_t la[64];int sz[16]={0};memset(la,-1,sizeof la);int o[64];for(int i=0;i<N;i++)o[i]=i;for(int i=N-1;i;i--){int j=rnd()%(i+1);swap(o[i],o[j]);}
     // bowlers with a stabiliser in G_b first
     bool ok=true;for(int pass=0;pass<2&&ok;pass++)for(int i=0;i<N&&ok;i++){int p=o[i];if(la[p]>=0)continue;if(!pass){int f=0;for(int g:st[b])f+=G[g].p[p]==p;if(f==1)continue;}
       int cand[16],nc=0;for(int l=0;l<M;l++){int w[64],t2[16]={0};memset(w,-1,sizeof w);bool good=true;for(int g:st[b]){int x=G[g].p[p],y=G[g].l[l];if(w[x]>=0&&w[x]!=y){good=false;break;}if(w[x]<0){w[x]=y;t2[y]++;}}for(int y=0;y<M;y++)if(sz[y]+t2[y]>K)good=false;if(good)cand[nc++]=l;}
       if(!nc){ok=false;break;}int l=cand[rnd()%nc];for(int g:st[b]){int x=G[g].p[p],y=G[g].l[l];if(la[x]<0){la[x]=y;sz[y]++;}}}
     if(ok){done=true;for(int p=0;p<N;p++)enter(b,p,la[p]);}}
    if(!done){dead=true;break;}}
   if(dead)break;
   int E=0;for(int o=0;o<no;o++)E+=fc(o);for(int o=0;o<nl;o++)E+=fl(o);int best=E;double T=2*T0*ng,al=pow(T1/T0,1000/NN);uint32_t nmv=mv.size();
   for(long it=0;it<(long)NN&&E;it++){if(it%1000==0){T*=al;if(it%1000000==0&&now()-st0>secs)break;}
    const Mv&m=mv[(rnd()>>32)*nmv>>32];if(lane[m.b][m.x[0]]==lane[m.b][m.y[0]])continue;int d=tryit(m);if(d>0&&d>T*lg[rnd()>>48])back();else{commit(m);E+=d;if(E<best)best=E;}}
   if(it0++<3){int F=0;for(int o=0;o<no;o++)F+=fc(o);for(int o=0;o<nl;o++)F+=fl(o);vector<int> w0(W,W+no),v0(V,V+nl);memset(W,0,sizeof W);memset(V,0,sizeof V);auto L2=vector<array<int8_t,64>>(16);for(int b:rep)for(int p=0;p<N;p++)L2[b][p]=lane[b][p];memset(mem,-1,sizeof mem);for(int b:rep)for(int p=0;p<N;p++)enter(b,p,L2[b][p]);for(int o=0;o<no;o++)if(W[o]!=w0[o]){puts("BUG");exit(1);}for(int o=0;o<nl;o++)if(V[o]!=v0[o]){puts("BUG V");exit(1);}if(F!=E){puts("BUG E");exit(1);}}
   runs++;hist[best]++;if(best<best0)best0=best;
   if(!E){sols++;printf("SOL %s",nm);vector<vector<int>> L(B,vector<int>(N));for(int b:rep)for(auto&g:G)for(int p=0;p<N;p++)L[g.b[b]][g.p[p]]=g.l[lane[b][p]];for(int b=0;b<B;b++)for(int p=0;p<N;p++)printf(" %d",L[b][p]);puts("");fflush(stdout);}}
  if(dead)printf("%s group %d no start\n",nm,ng);else{printf("%s group %d runs %ld best %.2f solutions %d hist",nm,ng,runs,(double)best0/(2*ng),sols);int z=0;for(auto&h:hist)if(z++<4)printf(" %.2f:%d",(double)h.first/(2*ng),h.second);puts("");}fflush(stdout);}
}

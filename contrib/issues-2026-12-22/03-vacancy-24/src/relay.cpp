// Re-lay a 24-bowler round (or round 2 of a pair) by annealing: swap lane pairs within a week, swap weeks, rename bowlers in round 2.
// stdin: vac T pinned rename nblk | block id per week (weeks swap only inside one id) | tcls[1..24] (missing seat after round 1, or -1) | T*24 bowlers
// argv: seconds seed ; weights by env.  stdout: "cost stats" line then the T weeks.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <random>
#include <chrono>
#include <algorithm>
using namespace std; typedef unsigned U;
static double E(const char*k,double d){char*e=getenv(k);return e?atof(e):d;}
const int N=24,L=6,K=4; int T,pin,ren,vac,bl[64],tc[25];
double wF,wD,wG,wS,wO,wR,wK,wB,wP,wT; int S0,G0;
struct St{int c[64][L][K]; signed char at[64][N+1];} s,b; 
struct M{int fin,spread,gapw,gap,stay,opp,rep,walk,pat,exc,tr;};
int fixedb; int cutw[65]; // pattern start flags used for excess
double lane(int x,M*m){int t[L]={0},q[L]={0},len=0,fin=0,st=0,wk=0,gw=0,gm=0,ex=0;
 auto fl=[&]{int lo=len/L,hi=(len+L-1)/L;for(int i=0;i<L;i++){ex+=max(0,q[i]-hi)+max(0,lo-q[i]);q[i]=0;}len=0;};
 for(int w=0;w<T;w++){if(fixedb&&w&&bl[w]!=bl[w-1])fl();int l=s.at[w][x];t[l]++;q[l]++;len++;if(w){int p=s.at[w-1][x];st+=p==l;wk+=abs(p-l);}int lo=99,hi=0;for(int i=0;i<L;i++){lo=min(lo,t[i]);hi=max(hi,t[i]);}gm=max(gm,hi-lo);gw+=max(0,hi-lo-G0);}
 if(fixedb)fl();int lo=T/L,hi=(T+L-1)/L;for(int i=0;i<L;i++)fin+=max(0,t[i]-hi)+max(0,lo-t[i]);
 if(m){m->fin+=fin;m->stay+=st;m->gapw+=gw;m->gap=max(m->gap,gm);m->walk+=wk;m->exc+=ex;}
 if(x==vac)return wF*fin; return wF*fin+wS*st+wG*gw+wK*wk+wP*ex;}
double glob(M*m){static short mt[25][25],ls[25][25],lp[25][25];memset(mt,0,sizeof mt);memset(ls,-9,sizeof ls);memset(lp,-1,sizeof lp);
 int h[70]={0},lo=0,hi=0,sp=0,opp=0,pat=1,rep=0,tr=0;int n=vac?23:24;h[0]=n*(n-1)/2;static U ks[64*L];int nk=0;int sw=0;
 for(int w=0;w<T;w++){bool cl=fixedb&&w&&bl[w]!=bl[w-1];for(int l=0;l<L;l++){int*g=s.c[w][l];U k=0;for(int i=0;i<K;i++)if(g[i]!=vac){k|=1u<<g[i];for(int j=i+1;j<K;j++)if(g[j]!=vac){int a=min(g[i],g[j]),d=max(g[i],g[j]);int v=mt[a][d]++;h[v]--;h[v+1]++;hi=max(hi,v+1);if(ls[a][d]==w-1&&w)opp++;if(ls[a][d]>=sw&&ls[a][d]<w)cl=true;ls[a][d]=w;}}ks[nk++]=k;}
  if(cl){pat++;sw=w;}
  while(!h[lo])lo++;sp+=max(0,hi-lo-S0);if(m)m->spread=max(m->spread,hi-lo);}
 sort(ks,ks+nk);for(int i=1;i<nk;i++)rep+=ks[i]==ks[i-1];
 if(pin&&pin<T&&tc[1]>=0)for(int l=0;l<L;l++){int u=0;for(int i=0;i<K;i++)u|=1<<tc[s.c[pin][l][i]];tr+=4-__builtin_popcount(u);}
 if(m){m->opp=opp;m->rep=rep;m->pat=pat;m->tr=tr;}
 return wD*sp+wO*opp+wR*rep+wB*pat+wT*tr;}
int main(int a,char**v){double secs=atof(v[1]);mt19937 g(atoi(v[2]));uniform_real_distribution<double>R(0,1);
 int nb;scanf("%d%d%d%d%d",&vac,&T,&pin,&ren,&nb);fixedb=nb;for(int w=0;w<T;w++)scanf("%d",bl+w);for(int i=1;i<=N;i++)scanf("%d",tc+i);
 for(int w=0;w<T;w++)for(int l=0;l<L;l++)for(int i=0;i<K;i++){int x;scanf("%d",&x);s.c[w][l][i]=x;s.at[w][x]=l;}
 wF=E("WF",40);wD=E("WD",40);wG=E("WG",10);wS=E("WS",6);wO=E("WO",2);wR=E("WR",15);wK=E("WK",.03);wB=E("WB",4);wP=E("WP",0);wT=E("WT",0);S0=E("S0",2);G0=E("G0",2);
 double T0=E("T0",12),T1=E("T1",.25);double f[25],nf[25],gl=glob(0),cur=gl;for(int x=1;x<=N;x++)cur+=f[x]=lane(x,0);double bc=1e18;
 if(getenv("SCR"))for(int w=pin;w<T;w++)for(int i=5;i>0;i--){int j=g()%(i+1);swap(s.c[w][i],s.c[w][j]);}
 auto rec=[&]{for(int w=0;w<T;w++)for(int l=0;l<L;l++)for(int i=0;i<K;i++)s.at[w][s.c[w][l][i]]=l;gl=glob(0);cur=gl;for(int x=1;x<=N;x++)cur+=f[x]=lane(x,0);};rec();
 auto t0=chrono::steady_clock::now();double tm=T0;int F=T-pin;
 for(long it=0;;it++){if(it%512==0){double e=chrono::duration<double>(chrono::steady_clock::now()-t0).count()/secs;if(e>=1)break;tm=T0*pow(T1/T0,e);}
  double r=R(g);
  if(r<.7){int w=pin+g()%F,l=g()%L,m=g()%L;if(l==m)continue;int*A=s.c[w][l],*B=s.c[w][m];double d=0;for(int i=0;i<K;i++)s.at[w][A[i]]=m,s.at[w][B[i]]=l;
   for(int i=0;i<K;i++)for(int x:{A[i],B[i]}){nf[x]=lane(x,0);d+=nf[x]-f[x];}
   if(d<=0||R(g)<exp(-d/tm)){for(int i=0;i<K;i++)for(int x:{A[i],B[i]})f[x]=nf[x];for(int i=0;i<K;i++)swap(A[i],B[i]);cur+=d;}
   else for(int i=0;i<K;i++)s.at[w][A[i]]=l,s.at[w][B[i]]=m;}
  else if(r<.85||!ren){int w=pin+g()%F,u=pin+g()%F;if(w==u||(fixedb&&bl[w]!=bl[u]))continue;auto sw=[&]{swap(s.c[w],s.c[u]);swap(s.at[w],s.at[u]);};
   int typ=g()%3; if(typ==0&&!fixedb){ // move week w to u
     int d0=w<u?1:-1;auto mv=[&](int p,int q){int d=p<q?1:-1;for(int i=p;i!=q;i+=d){swap(s.c[i],s.c[i+d]);swap(s.at[i],s.at[i+d]);}};(void)d0;mv(w,u);double ng=glob(0),d=ng-gl;for(int x=1;x<=N;x++){nf[x]=lane(x,0);d+=nf[x]-f[x];}
     if(d<=0||R(g)<exp(-d/tm)){memcpy(f,nf,sizeof f);gl=ng;cur+=d;}else mv(u,w);}
   else{sw();double ng=glob(0),d=ng-gl;for(int x=1;x<=N;x++){nf[x]=lane(x,0);d+=nf[x]-f[x];}if(d<=0||R(g)<exp(-d/tm)){memcpy(f,nf,sizeof f);gl=ng;cur+=d;}else sw();}}
  else{int x=1+g()%N,y=1+g()%N;if(x==y)continue;auto sw=[&]{for(int w=pin;w<T;w++){for(auto&q:s.c[w])for(int&z:q)z=z==x?y:z==y?x:z;swap(s.at[w][x],s.at[w][y]);}};sw();double ng=glob(0),d=ng-gl;nf[x]=lane(x,0);nf[y]=lane(y,0);d+=nf[x]+nf[y]-f[x]-f[y];if(d<=0||R(g)<exp(-d/tm)){f[x]=nf[x];f[y]=nf[y];gl=ng;cur+=d;}else sw();}
  if(cur<bc-1e-6){bc=cur;b=s;}}
 s=b;rec();M m;memset(&m,0,sizeof m);for(int x=1;x<=N;x++)if(x!=vac)lane(x,&m);{M z;memset(&z,0,sizeof z);if(vac){lane(vac,&z);m.fin+=z.fin;}}glob(&m);
 printf("%.2f fin=%d spread=%d gap=%d gapw=%d stay=%d opp=%d rep=%d walk=%d pat=%d exc=%d tr=%d\n",cur,m.fin,m.spread,m.gap,m.gapw,m.stay,m.opp,m.rep,m.walk,m.pat,m.exc,m.tr);
 for(int w=0;w<T;w++){for(auto&q:s.c[w])for(int z:q)printf("%d ",z);puts("");}}

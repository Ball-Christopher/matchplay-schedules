// Finish draws. argv: M K B maxstays maxquick secs_order seed. stdin lines "SOL name lanes..." (lane of bowler p in block b).
// 1 block order by annealing: stays and quick returns within the caps, then worst and total takeover gap (sharing is fixed by the groups)
// 2 lane order by annealing for walking  3 seats by annealing: follows, sides, positions.
// Output: "DRAW name gapmax gapsum shmax shover seatcost | bowlers block by block, lane by lane, in seat order"
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <chrono>
#include <algorithm>
using namespace std;
static uint64_t s=88172645463325252ull;static uint64_t rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}static double U(){return ((rnd()>>11)+.5)*0x1p-53;}
static double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
static int M,K,B,N,NP;static int L[16][64];static int8_t v[16][16][1280];static int sh[16][16];
int main(int c,char**a){double ST=getenv("ST")?atof(getenv("ST")):20;M=atoi(a[1]);K=atoi(a[2]);B=atoi(a[3]);int ms=atoi(a[4]),mq=atoi(a[5]);double secs=atof(a[6]);s+=atoi(a[7])*7919;for(int i=0;i<20;i++)rnd();N=M*K;NP=N*(N-1)/2;
 static char line[20000],nm[200];while(fgets(line,sizeof line,stdin)){if(strncmp(line,"SOL ",4))continue;int off;sscanf(line,"SOL %199s%n",nm,&off);char*q=line+off;for(int b=0;b<B;b++)for(int p=0;p<N;p++)L[b][p]=strtol(q,&q,10);
  memset(v,0,sizeof v);int shm=0,sho=0;long tot=0;vector<int> U2;for(int x=0,k=0;x<N;x++)for(int y=x+1;y<N;y++,k++){int u=0;for(int i=0;i<B;i++)for(int j=0;j<B;j++)if(i!=j){v[i][j][k]=(L[j][x]==L[i][y])-(L[j][y]==L[i][x]);u+=L[i][x]==L[j][y];}U2.push_back(u);tot+=u;}
  int tg=(tot+NP-1)/NP;for(int u:U2){shm=max(shm,u);sho+=max(0,u-tg);}
  for(int i=0;i<B;i++)for(int j=0;j<B;j++){sh[i][j]=0;for(int p=0;p<N;p++)sh[i][j]+=L[i][p]==L[j][p];}
  auto ev=[&](int*o){int st=0,qr=0;for(int i=1;i<B;i++)st+=sh[o[i-1]][o[i]];for(int i=2;i<B;i++)qr+=sh[o[i-2]][o[i]];int8_t ac[1280]={0};for(int i=0;i<B;i++)for(int j=i+1;j<B;j++){int8_t*z=v[o[i]][o[j]];for(int k=0;k<NP;k++)ac[k]+=z[k];}int m=0,t=0;for(int k=0;k<NP;k++){int e=abs(ac[k]);m=e>m?e:m;t+=e;}
   return (long)(max(0,st-ms)+max(0,qr-mq))*2000000L+m*20000L*1+t;};
  // (gap max dominates: 20000 > any total)
  long be=1L<<60;int bo[16];double t0=now();while(now()-t0<secs){int o[16];for(int i=0;i<B;i++)o[i]=i;for(int i=B-1;i;i--)swap(o[i],o[rnd()%(i+1)]);long e=ev(o);int IT=4000;
   auto en=[&](long x){return (double)(x/2000000)*60+(double)(x%2000000/20000)*60+x%20000;};
   for(int it=0;it<IT;it++){int n[16];memcpy(n,o,sizeof n);int i=rnd()%B,j=rnd()%B;if(i==j)continue;if(rnd()&1)swap(n[i],n[j]);else{int x=n[i];if(i<j)for(int k=i;k<j;k++)n[k]=n[k+1];else for(int k=i;k>j;k--)n[k]=n[k-1];n[j]=x;}long f=ev(n);double T=40*pow(0.05,(double)it/IT);if(en(f)<=en(e)||U()<exp((en(e)-en(f))/T)){e=f;memcpy(o,n,sizeof o);if(e<be){be=e;memcpy(bo,o,sizeof bo);}}}}
  // lanes for walking
  auto wk=[&](int*ps){int w=0,l=0,t=0;for(int p=0;p<N;p++){int z=0;for(int i=1;i<B;i++){int d=abs(ps[L[bo[i]][p]]-ps[L[bo[i-1]][p]]);z+=d;l=max(l,d);}w=max(w,z);t+=z;}return (w+l)*1000000L+w*10000L+t;};
  long bw=1L<<60;int bp[16];for(int r=0;r<60;r++){int ps[16];for(int i=0;i<M;i++)ps[i]=i;for(int i=M-1;i;i--)swap(ps[i],ps[rnd()%(i+1)]);long e=wk(ps);for(int it=0;it<1500;it++){int i=rnd()%M,j=rnd()%M;if(i==j)continue;swap(ps[i],ps[j]);long f=wk(ps);if(f<=e||U()<exp((e-f)/(1e6*(1-it/1500.)+1)))e=f;else swap(ps[i],ps[j]);if(e<bw){bw=e;memcpy(bp,ps,sizeof bp);}}}
  // seats
  static int g[16][16][8];auto fill=[&](){for(int b=0;b<B;b++){int n[16]={0};int o[64];for(int i=0;i<N;i++)o[i]=i;for(int i=N-1;i;i--)swap(o[i],o[rnd()%(i+1)]);for(int i=0;i<N;i++){int p=o[i],l=bp[L[bo[b]][p]];g[b][l][n[l]++]=p;}}};
  int cy[8],nc=0;for(int i=0;i<K;i+=2)cy[nc++]=i;for(int i=1;i<K;i+=2)cy[nc++]=i;
  static int fo[64][64],pc[64][8],lf[64];int plo=B/K,phi=(B+K-1)/K,LT=B*((K+1)/2),slo=LT/K,shi=(LT+K-1)/K;
  auto over=[](int x,int l,int h){return x>h?x-h:x<l?l-x:0;};
  auto cost=[&](){memset(fo,0,sizeof fo);memset(pc,0,sizeof pc);memset(lf,0,sizeof lf);int e=0;for(int b=0;b<B;b++)for(int l=0;l<M;l++)for(int i=0;i<K;i++){int x=g[b][l][cy[i]],y=g[b][l][cy[(i+K-1)%K]];fo[x][y]++;pc[x][cy[i]]++;lf[x]+=!(cy[i]&1);}
   for(int x=0;x<N;x++){for(int y=0;y<N;y++)if(fo[x][y]>1)e+=20*(fo[x][y]-1);for(int y=0;y<x;y++){int u=fo[x][y]+fo[y][x];if(u>1)e+=6*(u-1);if(u>2)e+=8*(u-2);}for(int i=0;i<K;i++)e+=2*over(pc[x][i],plo,phi);e+=2*over(lf[x],slo,shi);}return e;};
  int sbase=max(0,6*(N*B-NP)),bs=1<<30;static int bg[16][16][8];double t1=now();
  while(bs>sbase&&now()-t1<ST){fill();int e=cost();const int IT=1500000;for(int it=0;it<IT&&e>sbase;it++){int b=rnd()%B,l=rnd()%M,i=rnd()%K,j=rnd()%K;if(i==j)continue;int*G=g[b][l];
     static int touch[8];auto part=[&](){int d=0;for(int x=0;x<K;x++){int p=G[x];for(int y=0;y<K;y++)if(x!=y){int r=G[y];if(fo[p][r]>1)d+=20*(fo[p][r]-1);if(y<x){int u=fo[p][r]+fo[r][p];if(u>1)d+=6*(u-1);if(u>2)d+=8*(u-2);}}}
       for(int z:{i,j}){int p=G[z];(void)touch;for(int y=0;y<K;y++)d+=2*over(pc[p][y],plo,phi);d+=2*over(lf[p],slo,shi);}return d;};
     auto ap=[&](int w){for(int x=0;x<K;x++)fo[G[cy[x]]][G[cy[(x+K-1)%K]]]+=w;for(int z:{i,j}){pc[G[z]][z]+=w;lf[G[z]]+=w*!(z&1);}};
     int d=-part();ap(-1);swap(G[i],G[j]);ap(1);d+=part();double T=5*pow(0.12,(double)it/IT);if(d>0&&U()>=exp(-d/T)){ap(-1);swap(G[i],G[j]);ap(1);}else e+=d;}
    e=cost();if(e<bs){bs=e;memcpy(bg,g,sizeof bg);}}
  printf("DRAW %s gap %ld sum %ld share %d over %d capexcess %ld walk %ld seat %d(%d) |",nm,be%2000000/20000,be%20000,shm,sho,be/2000000,bw,bs,sbase);for(int b=0;b<B;b++)for(int l=0;l<M;l++)for(int i=0;i<K;i++)printf(" %d",bg[b][l][i]);puts("");fflush(stdout);}
}

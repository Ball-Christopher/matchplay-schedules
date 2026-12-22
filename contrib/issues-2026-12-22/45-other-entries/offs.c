// Draws where Z_m moves the m lane pairs and K types of m bowlers. Bowler (t,x), lane x+offset mod m.
// A block orbit of size s (s divides m) is a list of entries (t, r mod s, offset) in foursomes/fives (r+offset) mod s.
// Valid iff each difference offset(t)-offset(u) occurs in at most one group (never m/2 within a type), and each type uses
// each offset floor..ceil(B/m) times. argv: m K secs T0 T1 moves seed want s1 s2 ...
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <time.h>
#define E 90
static uint64_t s[2];static inline uint64_t rnd(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static int m,K,B,nb,sz[16],ne,ng,lo,hi;static int off[E],typ[E],lab[E],blk[E],g0[16],quad[64][8],qof[E],slot[E],cnt[1200],cov[8][16],id[8][16][8][16];static double lg[65536];
static inline int cv(int c){return c>hi?c-hi:c<lo?lo-c:0;}
static inline int add(int e){int*q=quad[qof[e]],d=0,*I=NULL;(void)I;for(int i=0;i<K;i++){int f=q[i];if(f<0||f==e)continue;int k=id[typ[e]][off[e]][typ[f]][off[f]];if(k<0)d++;else d+=cnt[k]++>0;}int*c=&cov[typ[e]][off[e]];d-=cv(*c);++*c;return d+cv(*c);}
static inline int rem(int e){int*q=quad[qof[e]],d=0;for(int i=0;i<K;i++){int f=q[i];if(f<0||f==e)continue;int k=id[typ[e]][off[e]][typ[f]][off[f]];if(k<0)d--;else d-=--cnt[k]>0;}int*c=&cov[typ[e]][off[e]];d-=cv(*c);--*c;return d+cv(*c);}
static inline int put(int e,int q,int o){off[e]=o;qof[e]=q;for(int i=0;i<K;i++)if(quad[q][i]<0){quad[q][i]=e;slot[e]=i;break;}return add(e);}
static inline int take(int e){int d=rem(e);quad[qof[e]][slot[e]]=-1;return d;}
int main(int c,char**v){m=atoi(v[1]);K=atoi(v[2]);double secs=atof(v[3]),T0=atof(v[4]),T1=atof(v[5]),NN=atof(v[6]);int seed=atoi(v[7]),want=atoi(v[8]);
 for(int i=9;i<c;i++){sz[nb]=atoi(v[i]);B+=sz[nb];g0[nb]=ng;ng+=sz[nb];for(int t=0;t<K;t++)for(int r=0;r<sz[nb];r++){typ[ne]=t;lab[ne]=r;blk[ne]=nb;ne++;}nb++;}
 lo=B/m;hi=(B+m-1)/m;s[0]=seed*0x9E3779B97F4A7C15ull+1;s[1]=seed^0xD1B54A32D192ED03ull;for(int i=0;i<50;i++)rnd();for(int i=0;i<65536;i++)lg[i]=-log((i+.5)/65536);
 int M=0;memset(id,-1,sizeof id);for(int t=0;t<K;t++)for(int u=t;u<K;u++){for(int a=0;a<m;a++)for(int b=0;b<m;b++){int d=(b-a+m)%m;if(t==u){if(!d||2*d==m)continue;if(2*d>m)d=m-d;id[t][a][t][b]=M+d;}else id[t][a][u][b]=id[u][b][t][a]=M+d;}M+=m;}
 time_t st=time(0);long runs=0,hist[60]={0};int got=0;
 while(got<want&&difftime(time(0),st)<secs){memset(cnt,0,sizeof cnt);memset(cov,0,sizeof cov);memset(quad,-1,sizeof quad);int C=0;for(int t=0;t<K;t++)for(int o=0;o<m;o++)C+=cv(0);
  for(int e=0;e<ne;e++){int o,q,z=sz[blk[e]];do{o=rnd()%m;q=g0[blk[e]]+(lab[e]+o)%z;}while(quad[q][K-1]>=0);C+=put(e,q,o);}
  int best=C;double T=T0,al=pow(T1/T0,1000/NN);
  for(long it=0;it<(long)NN&&C;it++){if(it%1000==0)T*=al;uint64_t r=rnd();int e=((r&0xffff)*ne)>>16,b=blk[e],z=sz[b];double th=T*lg[r>>48];int d;
   if(z<m&&(z==1||(r>>17&1))){int o=off[e],n=(o+z*(1+(int)((r>>20&0xfff)%(m/z-1))))%m,q=qof[e];d=take(e);d+=put(e,q,n);if(d>th){take(e);put(e,q,o);}else C+=d;}
   else{int f=((r>>16&0xffff)*ne)>>16;if(blk[f]!=b||qof[e]==qof[f]){int base=0;(void)base;continue;}int oe=off[e],of=off[f],qe=qof[e],qf=qof[f],k=(qf-qe+z)%z,h=m/z;
    int n1=(oe+k+z*(int)((r>>32&0xff)%h))%m,n2=(of+z-k+z*(int)((r>>40&0xff)%h))%m;
    d=take(e);d+=take(f);d+=put(e,qf,n1);d+=put(f,qe,n2);if(d>th){take(e);take(f);put(e,qe,oe);put(f,qf,of);}else C+=d;}
   if(C<best)best=C;}
  runs++;hist[best<59?best:59]++;
  if(!C){got++;printf("SOL off%d:",m);for(int b=0;b<nb;b++)printf("%s%d",b?"+":"",sz[b]);
   for(int b=0;b<nb;b++)for(int g=0;g<sz[b];g++)for(int t=0;t<K;t++)for(int x=0;x<m;x++)for(int e=0;e<ne;e++)if(blk[e]==b&&typ[e]==t&&lab[e]==((x-g)%sz[b]+sz[b])%sz[b])printf(" %d",(x+off[e])%m);puts("");fflush(stdout);}}
 printf("off%d K%d B%d runs %ld solutions %d time %.0f hist",m,K,B,runs,got,difftime(time(0),st));for(int i=0;i<60;i++)if(hist[i])printf(" %d:%ld",i,hist[i]);puts("");}

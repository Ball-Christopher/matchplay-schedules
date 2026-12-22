// Draws with Z10 symmetry. Bowler (t,x), t<4, x in Z10; lane x+offset. Blocks: F=6-2s fixed by Z10,
// s pairs of blocks fixed by the order-5 part and exchanged by +5, and one orbit of five fixed by +5.
// Everything is a list of 44 (type, offset) entries in 11 foursomes:
//  fixed block: one entry per type;  block pair: entries (t, parity) on foursome (parity+offset)%2;
//  orbit: entries (t, x mod 5) on foursome (x+offset)%5.
// Valid iff every difference offset(t)-offset(u) occurs in at most one foursome (within a type up to sign,
// never 5) and every type uses all ten offsets.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <time.h>
static uint64_t s[2];static inline uint64_t rnd(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static int S;static int off[44],typ[44],lab[44],kind[44],blk[44]; // kind 0 fixed,1 pair,2 orbit
static int quad[11][4],qof[44],slot[44],cnt[160],cov[4][10],id[4][10][4][10];
static inline int add(int e){int*q=quad[qof[e]],d=0;for(int i=0;i<4;i++){int f=q[i];if(f<0||f==e)continue;int k=id[typ[e]][off[e]][typ[f]][off[f]];if(k<0)d++;else d+=cnt[k]++>0;}return d-(cov[typ[e]][off[e]]++==0);}
static inline int rem(int e){int*q=quad[qof[e]],d=0;for(int i=0;i<4;i++){int f=q[i];if(f<0||f==e)continue;int k=id[typ[e]][off[e]][typ[f]][off[f]];if(k<0)d--;else d-=--cnt[k]>0;}return d+(--cov[typ[e]][off[e]]==0);}
static int put(int e,int q,int o){off[e]=o;qof[e]=q;for(int i=0;i<4;i++)if(quad[q][i]<0){quad[q][i]=e;slot[e]=i;break;}return add(e);}
static int take(int e){int d=rem(e);quad[qof[e]][slot[e]]=-1;return d;}
int main(int c,char**v){int seed=atoi(v[1]);S=atoi(v[2]);double secs=atof(v[3]),T0=atof(v[4]),T1=atof(v[5]),NN=atof(v[6]);int want=atoi(v[7]);
 s[0]=seed*0x9E3779B97F4A7C15ull+1;s[1]=seed^0xD1B54A32D192ED03ull;for(int i=0;i<50;i++)rnd();
 int m=0;memset(id,-1,sizeof id);for(int t=0;t<4;t++)for(int u=t;u<4;u++){for(int a=0;a<10;a++)for(int b=0;b<10;b++){int d=(b-a+10)%10;if(t==u){if(d==5||!d)continue;if(d>5)d=10-d;id[t][a][t][b]=m+d;}else id[t][a][u][b]=id[u][b][t][a]=m+d;}m+=10;}
 int F=6-2*S,ne=0;for(int b=0;b<F;b++)for(int t=0;t<4;t++){typ[ne]=t;kind[ne]=0;blk[ne]=b;ne++;}
 for(int b=0;b<S;b++)for(int t=0;t<4;t++)for(int p=0;p<2;p++){typ[ne]=t;kind[ne]=1;lab[ne]=p;blk[ne]=F+2*b;ne++;}
 for(int t=0;t<4;t++)for(int x=0;x<5;x++){typ[ne]=t;kind[ne]=2;lab[ne]=x;blk[ne]=6;ne++;}
 time_t st=time(0);long runs=0,hist[30]={0};int got=0;
 while(got<want&&difftime(time(0),st)<secs){
  memset(cnt,0,sizeof cnt);memset(cov,0,sizeof cov);memset(quad,-1,sizeof quad);int E=40;
  for(int e=0;e<44;e++){int o,q;do{o=rnd()%10;q=kind[e]==0?blk[e]:kind[e]==1?blk[e]+(lab[e]+o)%2:6+(lab[e]+o)%5;}while(quad[q][3]>=0);E+=put(e,q,o);}
  int best=E;double T=T0,al=pow(T1/T0,1000/NN);
  for(long it=0;it<(long)NN&&E;it++){if(it%1000==0)T*=al;uint64_t r=rnd();int e=r%44;double th=-T*log(((rnd()>>11)+.5)*0x1p-53);int d;
   if(kind[e]==0||(r>>20&1)){int o=off[e],n=kind[e]==0?(r>>24)%10:kind[e]==1?(o+2*((r>>24)%4+1))%10:(o+5)%10,q=qof[e];if(n==o)continue;d=take(e);d+=put(e,q,n);if(d>th){take(e);put(e,q,o);}else E+=d;}
   else{int f=(r>>32)%44;if(blk[f]!=blk[e]||qof[e]==qof[f])continue;int oe=off[e],of=off[f],qe=qof[e],qf=qof[f],ne,nf;
    if(kind[e]==1){ne=(oe+1+2*((r>>24)%5))%10;nf=(of+1+2*((r>>28)%5))%10;}
    else{int k=(qf-qe+5)%5;ne=(oe+k+5*(r>>24&1))%10;nf=(of+5-k+5*(r>>25&1))%10;}
    d=take(e);d+=take(f);d+=put(e,qf,ne);d+=put(f,qe,nf);if(d>th){take(e);take(f);put(e,qe,oe);put(f,qf,of);}else E+=d;}
   if(E<best)best=E;}
  runs++;hist[best<29?best:29]++;
  if(!E){got++;printf("TEN %d",S);for(int e=0;e<44;e++)printf(" %d",off[e]);puts("");fflush(stdout);}}
 fprintf(stderr,"s=%d runs %ld solutions %d time %.0f hist",S,runs,got,difftime(time(0),st));for(int i=0;i<30;i++)if(hist[i])fprintf(stderr," %d:%ld",i,hist[i]);fprintf(stderr,"\n");}

// Annealing for a Z5-symmetric 40-bowler draw: bowler 5c+a -> 5c+(a+1), lane (t,j)->(t,j+1),
// blocks = W orbits of five + F fixed blocks. Cost: repeated couple orbits + lanes missed.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <time.h>
#define MW 2
#define MF 6
static uint64_t s[2];
static inline uint64_t rnd(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static int W=2,F=1,idx[40][40],npo,sh[40][5];
static int pt[MW][40];       // pt[w][4*cell+i], cell=5t+j
static int fx[MF][8];        // fixed block: first four in track 0, rest track 1; distinct classes
static int cnt[200],cov[2][40];
static int LW=1;
static inline int addp(int a,int b){return cnt[idx[a][b]]++>0;}
static inline int subp(int a,int b){return --cnt[idx[a][b]]>0;}
static inline int addc(int t,int p){int v=cov[t][p]++;return v==0?-LW:v>=2?LW:0;}
static inline int subc(int t,int p){int v=--cov[t][p];return v==0?LW:v>=2?-LW:0;}
static int full(void){memset(cnt,0,sizeof cnt);memset(cov,0,sizeof cov);int c=80*LW;
 for(int w=0;w<W;w++)for(int k=0;k<10;k++){int*g=pt[w]+4*k;for(int i=0;i<4;i++){c+=addc(k/5,sh[g[i]][(5-k%5)%5]);for(int j=0;j<i;j++)c+=addp(g[i],g[j]);}}
 for(int f=0;f<F;f++)for(int k=0;k<2;k++){int*g=fx[f]+4*k;for(int i=0;i<4;i++){c+=addc(k,g[i]);for(int j=0;j<i;j++)c+=addp(g[i],g[j]);}}
 return c;}
static int swapw(int w,int x,int y){int*g=pt[w],kx=x/4,ky=y/4,p=g[x],q=g[y],d=0;
 int tx=kx/5,ox=(5-kx%5)%5,ty=ky/5,oy=(5-ky%5)%5;
 for(int i=4*kx;i<4*kx+4;i++)if(i!=x)d-=subp(p,g[i]);
 for(int i=4*ky;i<4*ky+4;i++)if(i!=y)d-=subp(q,g[i]);
 d+=subc(tx,sh[p][ox])+subc(ty,sh[q][oy]);
 g[x]=q;g[y]=p;
 for(int i=4*kx;i<4*kx+4;i++)if(i!=x)d+=addp(q,g[i]);
 for(int i=4*ky;i<4*ky+4;i++)if(i!=y)d+=addp(p,g[i]);
 d+=addc(tx,sh[q][ox])+addc(ty,sh[p][oy]);return d;}
// quick estimate of the change (exact unless old and new couples share an orbit)
static inline int est(int w,int x,int y){int*g=pt[w],kx=x/4,ky=y/4,p=g[x],q=g[y],d=0;
 int*G=g+4*kx,*H=g+4*ky;for(int i=0;i<4;i++){if(G[i]!=p)d+=(cnt[idx[q][G[i]]]>0)-(cnt[idx[p][G[i]]]>1);if(H[i]!=q)d+=(cnt[idx[p][H[i]]]>0)-(cnt[idx[q][H[i]]]>1);}
 int tx=kx/5,ox=(5-kx%5)%5,ty=ky/5,oy=(5-ky%5)%5;
 int a=cov[tx][sh[p][ox]],b=cov[ty][sh[q][oy]],e=cov[tx][sh[q][ox]],f=cov[ty][sh[p][oy]];
 return d+LW*((a==1)-(a>2)+(b==1)-(b>2)+(e>=2)-(e==0)+(f>=2)-(f==0));}
static double lg[65536];static long occ[256];
static int setf(int f,int x,int v){int*g=fx[f],k=x/4,p=g[x],d=0;
 for(int i=4*k;i<4*k+4;i++)if(i!=x)d-=subp(p,g[i]);
 d+=subc(k,p);g[x]=v;
 for(int i=4*k;i<4*k+4;i++)if(i!=x)d+=addp(v,g[i]);
 return d+addc(k,v);}
int main(int c,char**v){int seed=atoi(v[1]);double secs=atof(v[2]);double T0=atof(v[3]),T1=atof(v[4]);double N=atof(v[5]);if(c>6)F=atoi(v[6]);if(c>7)W=atoi(v[7]);int fm=c>8?atoi(v[8]):1;
 s[0]=seed*0x9E3779B97F4A7C15ull+1;s[1]=seed^0xD1B54A32D192ED03ull;for(int i=0;i<50;i++)rnd();
 for(int i=0;i<65536;i++)lg[i]=-log((i+.5)/65536);
 int m=0;memset(idx,-1,sizeof idx);
 for(int a=0;a<40;a++)for(int j=0;j<5;j++)sh[a][j]=a/5*5+(a+j)%5;
 for(int a=0;a<40;a++)for(int b=0;b<40;b++)if(a!=b&&idx[a][b]<0){for(int j=0;j<5;j++)idx[sh[a][j]][sh[b][j]]=idx[sh[b][j]][sh[a][j]]=m;m++;}
 fprintf(stderr,"orbits %d\n",m);
 int hist[40]={0};time_t st=time(0);int gb=99;long runs=0;
 while(difftime(time(0),st)<secs){
  for(int w=0;w<W;w++){for(int i=0;i<40;i++)pt[w][i]=i;for(int i=39;i;i--){int j=rnd()%(i+1),t=pt[w][i];pt[w][i]=pt[w][j];pt[w][j]=t;}}
  for(int f=0;f<F;f++){int o[8];for(int i=0;i<8;i++)o[i]=i;for(int i=7;i;i--){int j=rnd()%(i+1),t=o[i];o[i]=o[j];o[j]=t;}for(int i=0;i<8;i++)fx[f][i]=5*o[i]+rnd()%5;}
  int E=full(),best=E;double T=T0,al=pow(T1/T0,1000.0/N);long acc=0;
  for(long it=0;it<(long)N;it++){if(it%1000==0&&it)T*=al;
   uint64_t r=rnd();int d;occ[E<255?E:255]++;double u=0;if((int)(r&15)<fm)u=(rnd()>>11)*0x1p-53;
   if(F&&(int)(r&15)<fm){int f=(r>>4)%F,x=(r>>24)%8;
     if(r>>63){int nv=fx[f][x]/5*5+(r>>16)%5,ov=fx[f][x];if(nv==ov)continue;d=setf(f,x,nv);if(d>0&&u>=exp(-d/T))setf(f,x,ov);else E+=d,acc++;}
     else{int y=(r>>30)%8;if(x/4==y/4)continue;int a=fx[f][x],b=fx[f][y];d=setf(f,x,b);d+=setf(f,y,a);if(d>0&&u>=exp(-d/T)){setf(f,y,b);setf(f,x,a);}else E+=d,acc++;}
   }else{int w=(r>>4)%W,x=(r>>8)%40,y=(r>>20)%40;if(x/4==y/4)continue;double th=T*lg[r>>48];if(est(w,x,y)>th+2)continue;d=swapw(w,x,y);if(d>th)swapw(w,x,y);else E+=d,acc++;}
   if(E<best){best=E;if(!E)break;}
  }
  runs++;hist[best<39?best:39]++;if(best<gb){gb=best;fprintf(stderr,"seed %d run %ld best %d acc %.3f t %.0f\n",seed,runs,best,acc/N,difftime(time(0),st));}
  if(!best){if(full()){puts("BUG");return 1;}
   printf("SOL");for(int w=0;w<W;w++)for(int i=0;i<40;i++)printf(" %d",pt[w][i]);for(int f=0;f<F;f++)for(int i=0;i<8;i++)printf(" %d",fx[f][i]);puts("");fflush(stdout);}
 }
 fprintf(stderr,"runs %ld hist",runs);for(int i=0;i<40;i++)if(hist[i])fprintf(stderr," %d:%d",i,hist[i]);fprintf(stderr,"\nmoves at each cost");for(int i=0;i<16;i++)fprintf(stderr," %ld",occ[i]);fprintf(stderr,"\n");}

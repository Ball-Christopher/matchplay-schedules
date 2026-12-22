/* Copy of ../26-hybrid-lanes/lan.cpp with a starting layout: environment INIT=layout file.
   Fast lane annealing for fixed weeks. Each week's slots are a permutation: slot s sits on lane pair s%G; a double-wrapped
   lane pair uses two slots. Moves swap two lane pairs' contents in a week, or two 2-way matches between lane pairs.
   Penalty per bowler and lane pair: visits below lo or above hi (table pen). Integer scores, Metropolis by table.
   usage: lan season.txt seed restarts moves T0 T1 [B = extra cost per bowler off, in tenths] [F = moves aimed at a bowler who is off, per 1000]   -> prints each new best */
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <ctime>
#include <algorithm>
using namespace std;
static int v,G,R,ng[32],sz[32][40],mem[32][40][4];static int8_t cnt[64][16];static int dev[64];static int8_t sl[32][16][2],bs[32][16][2];
static int at[32][64];static int off[64],opos[64],no;
static int pen[40],D[64];static uint64_t s;static uint32_t FOI=0;static int bE=1<<30;/* cost of the best: fewest off first, then fewest visits out of place */
static inline uint32_t rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s>>32;}static inline uint32_t rn(uint32_t n){return ((uint64_t)rnd()*n)>>32;}
static inline int ev(int w,int g,int a,int b){int d=0;for(int i=0;i<sz[w][g];i++){int p=mem[w][g][i];int8_t*c=cnt[p];int e=pen[c[a]-1]-pen[c[a]]+pen[c[b]+1]-pen[c[b]];d+=D[dev[p]+e]-D[dev[p]];}return d;}
static inline int mv(int w,int g,int a,int b){int d=0;for(int i=0;i<sz[w][g];i++){int p=mem[w][g][i];int8_t*c=cnt[p];int e=pen[c[a]-1]-pen[c[a]]+pen[c[b]+1]-pen[c[b]];c[a]--;c[b]++;int o=dev[p];if(e){d+=D[o+e]-D[o];dev[p]=o+e;if(!o){opos[p]=no;off[no++]=p;}else if(!(o+e)){int z=off[--no];off[opos[p]]=z;opos[z]=opos[p];}}at[w][p]=b;}return d;}
int main(int c,char**a){FILE*f=fopen(a[1],"r");if(fscanf(f,"%d %d %d",&v,&G,&R)!=3)return 1;for(int w=0;w<R;w++){if(fscanf(f,"%d",&ng[w])!=1)return 1;for(int g=0;g<ng[w];g++){if(fscanf(f,"%d",&sz[w][g])!=1)return 1;for(int i=0;i<sz[w][g];i++)if(fscanf(f,"%d",&mem[w][g][i])!=1)return 1;}}
 s=0x9E3779B97F4A7C15ULL*(atoll(a[2])+1);for(int i=0;i<20;i++)rnd();long RS=atol(a[3]),N=atol(a[4]);double T0=atof(a[5]),T1=atof(a[6]);int B=c>7?atoi(a[7]):0;if(c>8)FOI=atoi(a[8]);
 static int8_t in0[32][16][2];const char*ini=getenv("INIT");if(ini){memset(in0,-1,sizeof in0);FILE*h=fopen(ini,"r");int n,x;if(fscanf(h,"%d",&x)!=1)return 1;for(int w=0;w<R;w++)for(int i=0;i<G;i++){if(fscanf(h,"%d",&n)!=1)return 1;for(int q=0;q<n;q++){if(fscanf(h,"%d",&x)!=1)return 1;in0[w][i][q]=x;}}}
 int lo=R/G,hi=(R+G-1)/G;for(int x=0;x<40;x++)pen[x]=(x<lo?lo-x:x>hi?x-hi:0)+(getenv("CAP")&&x>atoi(getenv("CAP"))?6:0);for(int x=0;x<64;x++)D[x]=10*x+(x?B:0);
 int best=99,hist[64]={0};long tot=0,acc=0;clock_t t0=clock();
 for(long r=0;r<RS;r++){memset(cnt,0,sizeof cnt);
  for(int w=0;w<R;w++){for(int i=0;i<G;i++)sl[w][i][0]=sl[w][i][1]=-1;int need=max(0,ng[w]-G),k=0,h=-1;for(int g=0;g<ng[w];g++)if(sz[w][g]>2)sl[w][k++][0]=g;
   for(int g=0;g<ng[w];g++)if(sz[w][g]==2){if(h>=0){sl[w][h][1]=g;h=-1;}else{if(k>=G){puts("does not fit");return 1;}sl[w][k][0]=g;if(need>0){need--;h=k;}k++;}}
   for(int i=G-1;i>0;i--){int j=rn(i+1);swap(sl[w][i][0],sl[w][j][0]);swap(sl[w][i][1],sl[w][j][1]);}
   if(ini)memcpy(sl[w],in0[w],sizeof sl[w]);
   for(int i=0;i<G;i++)for(int q=0;q<2;q++)if(sl[w][i][q]>=0){int g=sl[w][i][q];for(int e=0;e<sz[w][g];e++)cnt[mem[w][g][e]][i]++;}}
  int E=0;for(int p=0;p<v;p++){dev[p]=0;for(int i=0;i<G;i++)dev[p]+=pen[cnt[p][i]];E+=D[dev[p]];}no=0;for(int p=0;p<v;p++)if(dev[p]){opos[p]=no;off[no++]=p;}
  for(int w=0;w<R;w++)for(int i=0;i<G;i++)for(int q=0;q<2;q++)if(sl[w][i][q]>=0){int g=sl[w][i][q];for(int e=0;e<sz[w][g];e++)at[w][mem[w][g][e]]=i;}
  double T=T0;int rb=99;static int lim[4096];
  for(long it=0;it<N;it++){if(!(it&4095)){T=T0*pow(T1/T0,(double)it/N);for(int i=0;i<4096;i++)lim[i]=(int)min(1e6,-10*T*log((i+.5)/4096));}
   int w=rn(R),x,y=rn(G);if(no&&rn(1000)<FOI){int p=off[rn(no)];int L=rn(G);while(!pen[cnt[p][L]])L=L+1==G?0:L+1;if(cnt[p][L]>hi){while(at[w][p]!=L)w=w+1==R?0:w+1;x=L;}else{x=at[w][p];y=L;}}else x=rn(G);if(x==y)continue;int8_t*X=sl[w][x],*Y=sl[w][y];if(X[0]<0&&Y[0]<0)continue;tot++;int d=0;
   if(X[0]>=0&&Y[0]>=0&&sz[w][X[0]]==2&&sz[w][Y[0]]==2&&(X[1]>=0||Y[1]>=0)&&(rnd()&3)){int p=X[1]>=0?rnd()&1:0,q=Y[1]>=0?rnd()&1:0;
     d=ev(w,X[p],x,y)+ev(w,Y[q],y,x);if(d>lim[rnd()&4095])continue;mv(w,X[p],x,y);mv(w,Y[q],y,x);swap(X[p],Y[q]);E+=d;acc++;}
   else{for(int q=0;q<2;q++){if(X[q]>=0)d+=ev(w,X[q],x,y);if(Y[q]>=0)d+=ev(w,Y[q],y,x);}
     if(d>lim[rnd()&4095])continue;for(int q=0;q<2;q++){if(X[q]>=0)mv(w,X[q],x,y);if(Y[q]>=0)mv(w,Y[q],y,x);}swap(X[0],Y[0]);swap(X[1],Y[1]);E+=d;acc++;}
   if(d<0){int o=no;if(o<rb||(o==best&&E<bE)){rb=min(rb,o);if(o<best){best=o;bE=E;memcpy(bs,sl,sizeof sl);if(!o)break;}else if(o==best&&E<bE){bE=E;memcpy(bs,sl,sizeof sl);}}}}
  /* recount check */
  {static int8_t k[64][16];memset(k,0,sizeof k);for(int w=0;w<R;w++)for(int i=0;i<G;i++)for(int q=0;q<2;q++)if(sl[w][i][q]>=0)for(int e=0;e<sz[w][sl[w][i][q]];e++)k[mem[w][sl[w][i][q]][e]][i]++;if(memcmp(k,cnt,sizeof k)){puts("DRIFT");return 1;}}
  hist[rb]++;if(!best)break;}
 fprintf(stderr,"%.1fM/s acc %.2f best %d (visits out %d) hist",tot/((clock()-t0)/1e6)/1e6,(double)acc/tot,best,(bE-B*best)/10);for(int i=0;i<64;i++)if(hist[i])fprintf(stderr," %d:%d",i,hist[i]);fprintf(stderr,"\n");
 printf("%d\n",best);for(int w=0;w<R;w++)for(int i=0;i<G;i++){printf("%d",(bs[w][i][0]>=0)+(bs[w][i][1]>=0));for(int q=0;q<2;q++)if(bs[w][i][q]>=0)printf(" %d",bs[w][i][q]);puts("");}}

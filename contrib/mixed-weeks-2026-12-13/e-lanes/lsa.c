/* Anneal lane pairs for fixed weekly groups of any sizes, with wrapped 2-way matches where a week needs them.
   stdin: v G R, then per week: ng, then ng times: size members...   (1-based)
   usage: lsa seed seconds iters_per_run W
   Output: best number of bowlers off, then per week G slots: "k g1 [g2]" (group indices). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <time.h>
#define MG 24
int v,G,R,ng[24],sz[24][40],mem[24][40][4],sl[24][MG][2],best[24][MG][2],cnt[64][MG],dev[64],lo,hi; double W;
static unsigned long long s; static inline unsigned rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s>>20;}
static inline int pen(int c){return c>hi?c-hi:c<lo?lo-c:0;}
static inline double bp(int d){return d+(d>0?W:0);}
static double mv(int w,int g,int a,int b){double d=0;for(int i=0;i<sz[w][g];i++){int p=mem[w][g][i];int o=dev[p];
  dev[p]-=pen(cnt[p][a])+pen(cnt[p][b]);cnt[p][a]--;cnt[p][b]++;dev[p]+=pen(cnt[p][a])+pen(cnt[p][b]);d+=bp(dev[p])-bp(o);}return d;}
int main(int c,char**a){s=88172645463325252ULL^(atoll(a[1])*2654435761ULL);for(int i=0;i<50;i++)rnd();double T=atof(a[2]);long N=atol(a[3]);W=atof(a[4]);
 if(scanf("%d %d %d",&v,&G,&R)!=3)return 1;for(int w=0;w<R;w++){scanf("%d",&ng[w]);for(int g=0;g<ng[w];g++){scanf("%d",&sz[w][g]);for(int i=0;i<sz[w][g];i++)scanf("%d",&mem[w][g][i]);}}
 lo=R/G;hi=(R+G-1)/G;int bo=99;clock_t t0=clock();long runs=0;
 while(bo>0&&(double)(clock()-t0)/CLOCKS_PER_SEC<T){runs++;
  memset(cnt,0,sizeof cnt);for(int w=0;w<R;w++){for(int i=0;i<G;i++)sl[w][i][0]=sl[w][i][1]=-1;int need=ng[w]-G;if(need<0)need=0;int k=0;
   for(int g=0;g<ng[w];g++)if(sz[w][g]>2)sl[w][k++][0]=g;
   int h=-1,left=need;for(int g=0;g<ng[w];g++)if(sz[w][g]==2){if(h>=0){sl[w][h][1]=g;h=-1;}else{sl[w][k][0]=g;if(left>0){h=k;left--;}k++;}}
   if(k>G){fprintf(stderr,"week %d does not fit\n",w+1);return 1;}
   for(int i=G-1;i>0;i--){int j=rnd()%(i+1);int x=sl[w][i][0],y=sl[w][i][1];sl[w][i][0]=sl[w][j][0];sl[w][i][1]=sl[w][j][1];sl[w][j][0]=x;sl[w][j][1]=y;}
   for(int i=0;i<G;i++)for(int q=0;q<2;q++)if(sl[w][i][q]>=0){int g=sl[w][i][q];for(int e=0;e<sz[w][g];e++)cnt[mem[w][g][e]][i]++;}}
  for(int p=1;p<=v;p++){dev[p]=0;for(int i=0;i<G;i++)dev[p]+=pen(cnt[p][i]);}
  double th=3.0,tl=0.25,t=th,f=pow(tl/th,1.0/(N/1000.0));
  for(long it=0;it<N;it++){if(it%1000==0)t=it?t*f:t;int w=rnd()%R,x=rnd()%G,y=rnd()%G;if(x==y)continue;double d=0;int sp=-1,sq=0,sr=0;
   int g0=sl[w][x][0],g1=sl[w][y][0];if(g0<0&&g1<0)continue;
   if(g0>=0&&g1>=0&&sz[w][g0]==2&&sz[w][g1]==2&&(sl[w][x][1]>=0||sl[w][y][1]>=0)&&(rnd()&1)){sp=1;sq=sl[w][x][1]>=0?rnd()&1:0;sr=sl[w][y][1]>=0?rnd()&1:0;
     d+=mv(w,sl[w][x][sq],x,y);d+=mv(w,sl[w][y][sr],y,x);}
   else for(int q=0;q<2;q++){if(sl[w][x][q]>=0)d+=mv(w,sl[w][x][q],x,y);if(sl[w][y][q]>=0)d+=mv(w,sl[w][y][q],y,x);}
   if(d<=0||(rnd()&0xFFFFFF)/16777216.0<exp(-d/t)){
     if(sp>0){int z=sl[w][x][sq];sl[w][x][sq]=sl[w][y][sr];sl[w][y][sr]=z;}else for(int q=0;q<2;q++){int z=sl[w][x][q];sl[w][x][q]=sl[w][y][q];sl[w][y][q]=z;}
     if(d<0){int o=0;for(int p=1;p<=v;p++)o+=dev[p]>0;if(o<bo){bo=o;memcpy(best,sl,sizeof sl);if(!o)break;}}
   }else{ if(sp>0){mv(w,sl[w][x][sq],y,x);mv(w,sl[w][y][sr],x,y);}
     else for(int q=0;q<2;q++){if(sl[w][x][q]>=0)mv(w,sl[w][x][q],y,x);if(sl[w][y][q]>=0)mv(w,sl[w][y][q],x,y);}}
  }}
 printf("%d\n",bo);for(int w=0;w<R;w++)for(int i=0;i<G;i++){int k=(best[w][i][0]>=0)+(best[w][i][1]>=0);printf("%d",k);for(int q=0;q<2;q++)if(best[w][i][q]>=0)printf(" %d",best[w][i][q]);printf("\n");}
 fprintf(stderr,"runs %ld\n",runs);}

/* Anneal a season whose weeks may have different group sizes until every couple
   shares a group at least once. cost = uncovered couples.
   usage: cover v 4433,4433,4442 seed maxiters [constant temperature]  (stops at cost 0)
   prints one line per week, groups separated by '|', bowlers 1-based. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MV 64
#define MR 32
static int v,R,ng[MR],st[MR][MV],sz[MR][MV],gof[MR][MV],s[MR][MV],m[MV][MV];
static unsigned long long rs;
static inline unsigned rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);}
static inline double ur(void){return (rnd()&0xffffff)/16777216.0;}
int main(int c,char**a){
  v=atoi(a[1]);char*p=strdup(a[2]);
  for(char*t=strtok(p,",");t;t=strtok(0,",")){int x=0;ng[R]=strlen(t);
    for(int g=0;g<ng[R];g++){sz[R][g]=t[g]-'0';st[R][g]=x;for(int k=0;k<sz[R][g];k++)gof[R][x+k]=g;x+=sz[R][g];}
    if(x!=v){fprintf(stderr,"bad week %s\n",t);return 1;}R++;}
  rs=0x9E3779B97F4A7C15ULL^((unsigned long long)atoll(a[3])*2654435761ULL);long long N=atoll(a[4]);double cT=c>5?atof(a[5]):0;for(int i=0;i<20;i++)rnd();
  for(int w=0;w<R;w++){for(int i=0;i<v;i++)s[w][i]=i;
    if(w)for(int i=v-1;i>0;i--){int j=rnd()%(i+1),t=s[w][i];s[w][i]=s[w][j];s[w][j]=t;}
    for(int g=0;g<ng[w];g++)for(int x=0;x<sz[w][g];x++)for(int y=0;y<x;y++){int P=s[w][st[w][g]+x],Q=s[w][st[w][g]+y];m[P][Q]++;m[Q][P]++;}}
  int cost=0;for(int i=0;i<v;i++)for(int j=0;j<i;j++)cost+=!m[i][j];
  int best=cost;double T=.6;
  for(long long it=0;it<N&&cost;it++){
    if(!(it&0xffff)){double f=fmod((double)it/N*8,1);T=cT>0?cT:.6*pow(.1/.6,f);}
    int w=1+rnd()%(R-1),i=rnd()%v,j=rnd()%v,gi=gof[w][i],gj=gof[w][j];if(gi==gj)continue;
    int P=s[w][i],Q=s[w][j],d=0;int*A=s[w]+st[w][gi],*B=s[w]+st[w][gj];
    for(int k=0;k<sz[w][gi];k++){int r=A[k];if(r!=P)d+=(m[P][r]==1)-(m[Q][r]==0);}
    for(int k=0;k<sz[w][gj];k++){int r=B[k];if(r!=Q)d+=(m[Q][r]==1)-(m[P][r]==0);}
    if(d<=0||ur()<exp(-d/T)){
      for(int k=0;k<sz[w][gi];k++){int r=A[k];if(r!=P){m[P][r]--;m[r][P]--;m[Q][r]++;m[r][Q]++;}}
      for(int k=0;k<sz[w][gj];k++){int r=B[k];if(r!=Q){m[Q][r]--;m[r][Q]--;m[P][r]++;m[r][P]++;}}
      s[w][i]=Q;s[w][j]=P;cost+=d;if(cost<best)best=cost;}}
  fprintf(stderr,"%s cost %d best %d\n",a[2],cost,best);if(cost)return 2;
  for(int w=0;w<R;w++)for(int g=0;g<ng[w];g++)for(int k=0;k<sz[w][g];k++)
    printf("%d%s",s[w][st[w][g]+k]+1,k+1<sz[w][g]?" ":g+1<ng[w]?"|":"\n");
  return 0;}

/* Lanes for fixed weekly groups by annealing. Cost = sum over bowler and lane of visits outside 1..2 (0 visits: 1, 3: 1, 4: 3, ...).
   A move swaps what two lane pairs hold in one week (group or empty). stdin: v n R, then per week n lines "k p..". usage: lanesa seed seconds T0 T1 moves(millions) maxsolutions [keep: also print the best state of a run if its cost is at most this] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
static uint64_t s;static inline uint64_t rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static int v,n,R,k[20][16],g[20][16][4],at[20][16];static int8_t c[16][64];
static const int8_t up[16]={-1,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14},dn[16]={0,1,0,-1,-2,-3,-4,-5,-6,-7,-8,-9,-10,-11,-12,-13}; /* change when count c goes up / down */
int main(int ac,char**av){s=atol(av[1])*0x9E3779B97F4A7C15ULL+77;double lim=atof(av[2]),T0=atof(av[3]),T1=atof(av[4]);long N=atof(av[5])*1e6;int want=atoi(av[6]),sols=0;for(int i=0;i<20;i++)rn();
 scanf("%d%d%d",&v,&n,&R);for(int w=0;w<R;w++)for(int l=0;l<n;l++){scanf("%d",&k[w][l]);for(int i=0;i<k[w][l];i++)scanf("%d",&g[w][l][i]);}
 clock_t t0=clock();long mv=0;static int sv[20][16];int keep=ac>7?atoi(av[7]):0;int hist[64]={0},runs=0;double el=0;
 while(sols<want&&(el=(clock()-t0)/(double)CLOCKS_PER_SEC)<lim){memset(c,0,sizeof c);
  for(int w=0;w<R;w++){for(int l=0;l<n;l++)at[w][l]=l;for(int l=n-1;l;l--){int j=rn()%(l+1),t=at[w][l];at[w][l]=at[w][j];at[w][j]=t;}
   for(int l=0;l<n;l++){int b=at[w][l];for(int i=0;i<k[w][b];i++)c[l][g[w][b][i]]++;}}
  int cost=0,best=999;for(int l=0;l<n;l++)for(int p=1;p<=v;p++){int x=c[l][p];cost+=x?x>2?(x-2)*(x-1)/2:0:1;}
  uint32_t thr[64];
  for(long it=0;it<N&&cost;it++){if(!(it&0xffff)){double T=T0*pow(T1/T0,(double)it/N);for(int d=0;d<64;d++)thr[d]=(uint32_t)(4294967295.0*exp(-d/T));}
   uint64_t r=rn();int w=(uint32_t)(r&0xffff)*R>>16,a=(uint32_t)(r>>16&0xffff)*n>>16,b=(uint32_t)(r>>32&0xffff)*(n-1)>>16;if(b>=a)b++;
   int x=at[w][a],y=at[w][b],d=0;int8_t*A=c[a],*B=c[b];int*gx=g[w][x],*gy=g[w][y];
   for(int i=0;i<k[w][x];i++)d+=dn[A[gx[i]]]+up[B[gx[i]]];for(int i=0;i<k[w][y];i++)d+=dn[B[gy[i]]]+up[A[gy[i]]];
   if(d<=0||(uint32_t)(rn()>>32)<thr[d>63?63:d]){cost+=d;at[w][a]=y;at[w][b]=x;for(int i=0;i<k[w][x];i++){A[gx[i]]--;B[gx[i]]++;}for(int i=0;i<k[w][y];i++){B[gy[i]]--;A[gy[i]]++;}if(cost<best){best=cost;memcpy(sv,at,sizeof at);}}mv++;}
  runs++;hist[best<63?best:63]++;
  if(best<=keep){if(!cost)sols++;fprintf(stderr,"best %d\n",best);printf("SOL");for(int w=0;w<R;w++){printf(" |");for(int l=0;l<n;l++)printf(" %d",sv[w][l]);}puts("");fflush(stdout);}
 }
 fprintf(stderr,"runs %d sols %d %.1fM moves/s best-cost hist",runs,sols,mv/1e6/el);for(int i=0;i<64;i++)if(hist[i])fprintf(stderr," %d:%d",i,hist[i]);fprintf(stderr,"\n");}

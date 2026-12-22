/* Bowlers and groups exactly as published, lanes free over the whole season: fewest visits out of place found by annealing.
   usage: lanesonly whole.txt seed runs iterations T0 T1 */
#include "lay.h"
int main(int c,char**a){Round R;R.read(a[1]);rs^=(atoll(a[2])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rnd();Walk w(R);int h[99]={0},best=99;long IT=atol(a[4]);double A=atof(a[5]),B=atof(a[6]);
  for(int r=0;r<atoi(a[3]);r++){w.shuffle();int m=99,off=0;for(long i=0;i<IT;i++){if(i%256==0)w.T=A*pow(B/A,(double)i/IT);if(w.step()&&w.cost<m){m=w.cost;off=0;for(int b=0;b<R.v;b++){bool f=false;for(int x=0;x<R.n;x++)f|=w.pen(w.c[b][x])>0;off+=f;}if(!m)break;}}h[m]++;if(m<best){best=m;printf("visits out %d, bowlers off %d\n",m,off);fflush(stdout);if(!m){for(auto&x:w.l)for(int l:x)printf("%d ",l);printf("\n");}}}
  for(int i=0;i<99;i++)if(h[i])printf("%d:%d ",i,h[i]);printf("\n");}

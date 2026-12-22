// All 11!/2 playing orders of a draw, best (succ_max, succ_sum); then lane-pair order by annealing for walking.
// stdin: 440 bowlers, block by block, lane by lane. stdout: block order, lane order, values.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define B 11
#define NP 784
static int g[B][10][4],lane[B][40];static int8_t v[B][B][NP],acc[B+1][NP];static int o[B],bm=99,bs=1<<30;static long nt;
static int (*ties)[B];static int cap=200000;
static uint64_t s0=88172645463325252ull;static uint64_t rnd(void){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return s0;}
static int strict,sh[B][B]; // strict: no bowler stays on a lane pair or comes straight back
static void rec(int k,int used){if(k==B){if(o[0]>o[B-1])return;int m=0,s=0;for(int i=0;i<NP;i++){int a=abs(acc[B][i]);m=a>m?a:m;s+=a;}
  if(m<bm||(m==bm&&s<bs)){bm=m;bs=s;nt=0;}if(m==bm&&s==bs){if(nt<cap)memcpy(ties[nt],o,sizeof o);nt++;}return;}
 for(int b=0;b<B;b++)if(!(used>>b&1)){if(strict&&((k&&sh[o[k-1]][b])||(k>1&&sh[o[k-2]][b])))continue;o[k]=b;int8_t*x=acc[k],*y=acc[k+1];memcpy(y,x,NP);for(int i=0;i<k;i++){int8_t*z=v[o[i]][b];for(int j=0;j<NP;j++)y[j]+=z[j];}rec(k+1,used|1<<b);}}
static int walk(int*ord,int*pos,int*wm,int*lm,int*tw){*wm=*lm=*tw=0;for(int p=0;p<40;p++){int w=0;for(int i=1;i<B;i++){int d=abs(pos[lane[ord[i]][p]]-pos[lane[ord[i-1]][p]]);w+=d;if(d>*lm)*lm=d;}if(w>*wm)*wm=w;*tw+=w;}
 return (*wm+*lm)*1000000+*wm*10000+*tw;}
int main(int argc,char**argv){strict=argc>1;for(int b=0;b<B;b++)for(int l=0;l<10;l++)for(int i=0;i<4;i++){if(scanf("%d",&g[b][l][i])!=1)return 1;lane[b][g[b][l][i]]=l;}
 ties=malloc(sizeof(int)*B*cap);
 for(int x=0;x<B;x++)for(int y=0;y<B;y++)if(x!=y){int k=0;for(int a=0;a<40;a++)for(int c=a+1;c<40;c++,k++)v[x][y][k]=(lane[y][a]==lane[x][c])-(lane[y][c]==lane[x][a]);}
 for(int x=0;x<B;x++)for(int y=0;y<B;y++)for(int p=0;p<40;p++)sh[x][y]+=lane[x][p]==lane[y][p];
 rec(0,0);if(!nt){puts("none");return 0;}printf("succ_max %d succ_sum %d orders %ld\n",bm,bs,nt);
 int T=nt<cap?nt:cap,best=1<<30,bo[B],bp[10];time_t st=time(0);
 while(time(0)-st<15){int t=rnd()%T,pos[10],a,b,c;for(int i=0;i<10;i++)pos[i]=i;for(int i=9;i;i--){int j=rnd()%(i+1),z=pos[i];pos[i]=pos[j];pos[j]=z;}
  int e=walk(ties[t],pos,&a,&b,&c);for(int it=0;it<3000;it++){int i=rnd()%10,j=rnd()%10,z;if(i==j)continue;z=pos[i];pos[i]=pos[j];pos[j]=z;int f=walk(ties[t],pos,&a,&b,&c);
   if(f<=e||(rnd()%1000)<1000*exp((e-f)/(1e6*(1-it/3000.)+1)))e=f;else{z=pos[i];pos[i]=pos[j];pos[j]=z;}
   if(e<best){best=e;memcpy(bo,ties[t],sizeof bo);memcpy(bp,pos,sizeof bp);}}}
 int a,b,c;walk(bo,bp,&a,&b,&c);printf("walk %d %d %d\norder",a,b,c);for(int i=0;i<B;i++)printf(" %d",bo[i]);printf("\nlanepos");for(int i=0;i<10;i++)printf(" %d",bp[i]);puts("");}

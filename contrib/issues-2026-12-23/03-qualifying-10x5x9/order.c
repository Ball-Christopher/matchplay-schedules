// For each draw: all 9!/2 playing orders, best (worst takeover gap, total takeover gap). Then, if the draw is among the
// ones asked for, all 10! lane-pair orders for each tied playing order, best (worst walk + longest move, worst walk, total walk).
// argv: walk(0/1). stdin: "SOL name" + lane of each bowler, block by block. stdout: "ORD name max sum ties | order | lanepos | w l t"
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define B 9
#define N 50
#define NP 1232           // 1225 couples, padded
static int L[B][N];static int8_t v[B][B][NP] __attribute__((aligned(16))),acc[B+1][NP] __attribute__((aligned(16)));
static int o[B],bm,bs,nt;static int ties[200000][B];
static void rec(int k,int used){if(k==B){if(o[0]>o[B-1])return;int m=0,s=0;for(int i=0;i<NP;i++){int a=abs(acc[B][i]);m=a>m?a:m;s+=a;}
  if(m<bm||(m==bm&&s<bs)){bm=m;bs=s;nt=0;}if(m==bm&&s==bs&&nt<200000)memcpy(ties[nt++],o,sizeof o);return;}
 for(int b=0;b<B;b++)if(!(used>>b&1)){o[k]=b;memcpy(acc[k+1],acc[k],NP);for(int i=0;i<k;i++)for(int j=0;j<NP;j++)acc[k+1][j]+=v[o[i]][b][j];rec(k+1,used|1<<b);}}
// lanes: place lane pairs one at a time is awkward for |difference|, so walk all 10! orders by Heap's algorithm
static uint8_t A[N*(B-1)],C[N*(B-1)];static int pos[10];static int bw,bp[10],bo[B];static int *cur;
static inline void score(void){int w=0,l=0,t=0;uint8_t D[8][64];
 for(int s=0;s<8;s++)for(int p=0;p<N;p++){int d=pos[L[cur[s]][p]]-pos[L[cur[s+1]][p]];D[s][p]=d<0?-d:d;}
 for(int p=0;p<N;p++){int z=0;for(int s=0;s<8;s++){z+=D[s][p];l=D[s][p]>l?D[s][p]:l;}w=z>w?z:w;t+=z;}
 int e=(w+l)*1000000+w*10000+t;if(e<bw){bw=e;memcpy(bp,pos,sizeof bp);memcpy(bo,cur,sizeof bo);}}
static void heap(int k){if(k==1){if(pos[0]<pos[9])score();return;}for(int i=0;i<k;i++){heap(k-1);int j=k%2?0:i,z=pos[j];if(i<k-1){pos[j]=pos[k-1];pos[k-1]=z;}}}
int main(int c,char**a){int dowalk=c>1?atoi(a[1]):0;static char line[20000],nm[200];
 while(fgets(line,sizeof line,stdin)){if(strncmp(line,"SOL ",4))continue;int off;sscanf(line,"SOL %199s%n",nm,&off);char*q=line+off;
  for(int b=0;b<B;b++)for(int p=0;p<N;p++)L[b][p]=strtol(q,&q,10);
  memset(v,0,sizeof v);for(int x=0;x<B;x++)for(int y=0;y<B;y++)if(x!=y){int k=0;for(int p=0;p<N;p++)for(int r=p+1;r<N;r++,k++)v[x][y][k]=(L[y][p]==L[x][r])-(L[y][r]==L[x][p]);}
  bm=99;bs=1<<30;nt=0;rec(0,0);printf("ORD %s %d %d %d",nm,bm,bs,nt);
  if(dowalk){bw=1<<30;for(int t=0;t<nt&&t<dowalk;t++){cur=ties[t];for(int i=0;i<10;i++)pos[i]=i;heap(10);}
   printf(" |");for(int i=0;i<B;i++)printf(" %d",bo[i]);printf(" |");for(int i=0;i<10;i++)printf(" %d",bp[i]);
   int t=bw%10000,w=bw/10000%100,l=bw/1000000-w;printf(" | %d %d %d",w,l,t);}
  puts("");fflush(stdout);}
 return 0;}

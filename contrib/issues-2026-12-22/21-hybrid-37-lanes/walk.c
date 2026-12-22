/* Less walking by renaming lane pairs (and re-ordering weeks with the exact dynamic program, one-round files only). Everything else is unchanged.
   stdin: v n R then R*v lanes (0-based); usage: walk seconds seed reorder(0/1); prints walk, "perm ..." (old lane -> new), "order ..." */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
static uint64_t s;static uint64_t rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static int v,n,R,L[40][64],T[16][16],st[40][40],C[40][40];
static int wk(int*q){int t=0;for(int a=0;a<n;a++)for(int b=0;b<n;b++)t+=T[a][b]*abs(q[a]-q[b]);return t;}
int main(int c,char**a){double lim=atof(a[1]);s=atol(a[2])*0x9E3779B97F4A7C15ULL+1;int re=atoi(a[3]);for(int i=0;i<20;i++)rn();scanf("%d%d%d",&v,&n,&R);for(int w=0;w<R;w++)for(int p=0;p<v;p++)scanf("%d",&L[w][p]);
 for(int x=0;x<R;x++)for(int y=0;y<R;y++)for(int p=0;p<v;p++)st[x][y]+=L[x][p]==L[y][p];
 int*D=re?malloc(sizeof(int)*16<<R):0;signed char*P=re?malloc((size_t)16<<R):0;int best=1<<30;
 while(clock()/(double)CLOCKS_PER_SEC<lim){int q[16],o[40];for(int i=0;i<n;i++)q[i]=i;for(int i=n-1;i;i--){int j=rn()%(i+1),t=q[i];q[i]=q[j];q[j]=t;}for(int i=0;i<R;i++)o[i]=i;
  int last=1<<30;for(;;){
   if(re){for(int x=0;x<R;x++)for(int y=0;y<R;y++){C[x][y]=st[x][y]*100000;for(int p=0;p<v;p++)C[x][y]+=abs(q[L[x][p]]-q[L[y][p]]);}
    for(int i=0;i<16<<R;i++)D[i]=1<<30;for(int w=0;w<R;w++)D[(1<<w)*16+w]=0;
    for(int m=1;m<1<<R;m++)for(int x=0;x<R;x++)if(m>>x&1){int d=D[m*16+x];if(d>=1<<30)continue;for(int y=0;y<R;y++)if(!(m>>y&1)){int j=(m|1<<y)*16+y;if(d+C[x][y]<D[j]){D[j]=d+C[x][y];P[j]=x;}}}
    int m=(1<<R)-1,x=0;for(int y=1;y<R;y++)if(D[m*16+y]<D[m*16+x])x=y;for(int i=R-1;i>=0;i--){o[i]=x;int z=P[m*16+x];m^=1<<x;x=z;}}
   memset(T,0,sizeof T);int stay=0;for(int i=1;i<R;i++)for(int p=0;p<v;p++){T[L[o[i-1]][p]][L[o[i]][p]]++;stay+=L[o[i-1]][p]==L[o[i]][p];}
   int cur=wk(q),g=1;while(g){g=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++){int t=q[i];q[i]=q[j];q[j]=t;int z=wk(q);if(z<cur){cur=z;g=1;}else{t=q[i];q[i]=q[j];q[j]=t;}}}
   int tot=cur+stay*100000;if(tot<best){best=tot;printf("%d stays %d walk | perm",stay,cur);for(int i=0;i<n;i++)printf(" %d",q[i]);printf(" | order");for(int i=0;i<R;i++)printf(" %d",o[i]);puts("");fflush(stdout);}
   if(!re||tot>=last)break;last=tot;}}}

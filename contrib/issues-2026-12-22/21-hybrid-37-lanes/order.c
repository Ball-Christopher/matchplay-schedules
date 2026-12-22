/* Best week order for fixed lanes: fewest bowlers on the same lane pair two weeks running, then least walking (exact dynamic program over sets of weeks).
   stdin: SOL lines from lanesa/relane; argv1 groups file. Prints "stays walk | order" per line. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int c,char**a){int v,n,R;static int k[20][16],g[20][16][4],at[20][16],pos[20][64],C[20][20];FILE*f=fopen(a[1],"r");fscanf(f,"%d%d%d",&v,&n,&R);
 for(int w=0;w<R;w++)for(int l=0;l<n;l++){fscanf(f,"%d",&k[w][l]);for(int i=0;i<k[w][l];i++)fscanf(f,"%d",&g[w][l][i]);}
 char ln[8192];int*D=malloc(sizeof(int)<<R<<4);signed char*P=malloc((size_t)1<<R<<4);
 while(fgets(ln,sizeof ln,stdin)){if(strncmp(ln,"SOL",3))continue;char*p=ln+3;for(int w=0;w<R;w++){p=strchr(p,'|')+1;for(int l=0;l<n;l++){int b=at[w][l]=strtol(p,&p,10);for(int i=0;i<k[w][b];i++)pos[w][g[w][b][i]]=l;}}
  for(int x=0;x<R;x++)for(int y=0;y<R;y++){C[x][y]=0;for(int q=1;q<=v;q++){int d=abs(pos[x][q]-pos[y][q]);C[x][y]+=d?d:100000;}}
  for(int i=0;i<16<<R;i++)D[i]=1<<30;for(int w=0;w<R;w++)D[(1<<w)*16+w]=0;
  for(int m=1;m<1<<R;m++)for(int x=0;x<R;x++)if(m>>x&1){int d=D[m*16+x];if(d>=1<<30)continue;for(int y=0;y<R;y++)if(!(m>>y&1)){int j=(m|1<<y)*16+y;if(d+C[x][y]<D[j]){D[j]=d+C[x][y];P[j]=x;}}}
  int m=(1<<R)-1,x=0;for(int y=1;y<R;y++)if(D[m*16+y]<D[m*16+x])x=y;int b=D[m*16+x],o[20];for(int i=R-1;i>=0;i--){o[i]=x;int q=P[m*16+x];m^=1<<x;x=q;}
  printf("%d %d |",b/100000,b%100000);for(int i=0;i<R;i++)printf(" %d",o[i]);puts("");}}

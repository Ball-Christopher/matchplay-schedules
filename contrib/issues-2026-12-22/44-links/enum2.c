/* Every two-block draw is an M x M 0/1 matrix A (A[p][q]=1: someone goes from pair p to pair q), zero diagonal,
   row and column sums K. Fewest unlinked couples of pairs <=> A or its off-diagonal complement never has both
   A[p][q] and A[q][p]. lambda2 of the meeting graph = K - sigma2(A). This lists every such matrix with the first
   row and column fixed (no loss: pairs can be renamed) and keeps those with the largest lambda2 (3 decimals).
   usage: enum2 M K [every | L]   ("every" also counts, without the filters; L: a value of lambda2 already reached) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 10
static int M,K,c,comp;static int R[MX];static int in[MX],out[MX];static long cnt,evald;static double best=1e9;
static int nofilter;
static int kept;static int keep[2000000][MX];
static double sigm(int*A,int m);
static double sig2(int*A){return sigm(A,M);}
static double sigm(int*A,int m){double G[MX][MX];for(int i=0;i<m;i++)for(int j=0;j<m;j++)G[i][j]=__builtin_popcount(A[i]&A[j])-(double)K*K/M;
  /* Jacobi: largest eigenvalue of the Gram matrix with the all-ones part removed */
  for(int sw=0;sw<30;sw++){double off=0;for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)off+=G[i][j]*G[i][j];if(off<1e-20)break;
    for(int p=0;p<m;p++)for(int q=p+1;q<m;q++){if(fabs(G[p][q])<1e-14)continue;double th=(G[q][q]-G[p][p])/(2*G[p][q]);
      double t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)),cs=1/sqrt(t*t+1),s=t*cs;
      for(int k=0;k<m;k++){double a=G[k][p],b=G[k][q];G[k][p]=cs*a-s*b;G[k][q]=s*a+cs*b;}
      for(int k=0;k<m;k++){double a=G[p][k],b=G[q][k];G[p][k]=cs*a-s*b;G[q][k]=s*a+cs*b;}}}
  double top=0;for(int i=0;i<m;i++)if(G[i][i]>top)top=G[i][i];return sqrt(top);}
static double r3(double x){return floor(x*1000+0.5);}
static void leaf(){cnt++;int A[MX];for(int i=0;i<M;i++)A[i]=comp?(((1<<M)-1)&~R[i]&~(1<<i)):R[i];
  if(!nofilter){long f=0;for(int i=0;i<M;i++)for(int j=0;j<M;j++){int g=__builtin_popcount(A[i]&A[j]);f+=g*g;}
    double lb=((double)f-pow(K,4))/(M*K-K*K);if(sqrt(lb>0?lb:0)>best+0.0011)return;}
  evald++;double s=sig2(A);if(r3(K-s)<r3(K-best))return;if(r3(K-s)>r3(K-best)){kept=0;best=s;}
  if(kept<2000000)memcpy(keep[kept++],A,sizeof A);}
/* pairs 1..c, c+1..2c and the rest can be renamed among themselves: list each group in order of a count
   that such renaming does not change (arcs out to each group) */
static int cls(int v){return v==0?-1:v<=c?0:v<=2*c?1:2;}
static int inv(int v){int a=((1<<c)-1)<<1,b=a<<c,r=((1<<M)-1)&~a&~b&~1;
  return 64*__builtin_popcount(R[v]&a)+8*__builtin_popcount(R[v]&b)+__builtin_popcount(R[v]&r);}
static int sorted(int v){return nofilter||v<2||cls(v)!=cls(v-1)||inv(v-1)>=inv(v);}
/* decide couples (i,j), j>i, row by row: 0 none, 1 i->j, 2 j->i */
static void rec(int i,int j){
  if(j==M){if(out[i]!=c||in[i]!=c)return;if(i==M-2){if(out[M-1]==c&&in[M-1]==c&&sorted(M-2)&&sorted(M-1))leaf();return;}
    if(!sorted(i))return;
    /* rows 0..i are settled: their Gram matrix is a principal submatrix, so its largest eigenvalue bounds sigma2^2 below; the same for columns */
    if(!nofilter&&i>=2){int A[MX];for(int k=0;k<=i;k++)A[k]=comp?(((1<<M)-1)&~R[k]&~(1<<k)):R[k];if(sigm(A,i+1)>best+0.0011)return;
      int C[MX];for(int k=0;k<=i;k++){C[k]=0;for(int j=0;j<M;j++)if(R[j]>>k&1)C[k]|=1<<j;if(comp)C[k]=((1<<M)-1)&~C[k]&~(1<<k);}if(sigm(C,i+1)>best+0.0011)return;}
    rec(i+1,i+2);return;}
  int left=M-j;if(c-out[i]+c-in[i]>left)return;
  if(i==0){ if(j<=c){R[0]|=1<<j;out[0]++;in[j]++;rec(0,j+1);R[0]&=~(1<<j);out[0]--;in[j]--;}
    else if(j<=2*c){R[j]|=1;out[j]++;in[0]++;rec(0,j+1);R[j]&=~1;out[j]--;in[0]--;} else rec(0,j+1);return;}
  if(c-out[i]+c-in[i]<left)rec(i,j+1);
  if(out[i]<c&&in[j]<c){R[i]|=1<<j;out[i]++;in[j]++;rec(i,j+1);R[i]&=~(1<<j);out[i]--;in[j]--;}
  if(in[i]<c&&out[j]<c){R[j]|=1<<i;out[j]++;in[i]++;rec(i,j+1);R[j]&=~(1<<i);out[j]--;in[i]--;}}
int main(int a,char**v){M=atoi(v[1]);K=atoi(v[2]);nofilter=a>3&&!strcmp(v[3],"every");if(a>3&&!nofilter)best=K-atof(v[3]);comp=2*K>M-1;c=comp?M-1-K:K;rec(0,1);
  fprintf(stderr,"M%d K%d: %ld matrices, %ld evaluated, best lambda2 %.6f, %d kept\n",M,K,cnt,evald,K-best,kept);
  for(int i=0;i<kept;i++){for(int j=0;j<M;j++)printf("%d ",keep[i][j]);puts("");}}

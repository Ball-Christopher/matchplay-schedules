/* Shortest walking for two-block draws: over every matrix on stdin (rows as bit masks) and every way to number
   the pairs along the line, minimise (longest move, total walk). Exact: subset DP for the total, then depth-first
   search with a cap on the longest move. usage: label M < matrices ; prints W total | matrix renumbered */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int M,w[10][10],nb[10],cut[1024],dp[1024],ord[10],pos[10],W,bt,bo[10],found;
static void rec(int i,int S,int c){
  if(c+dp[S]>=bt)return; if(i==M){bt=c;memcpy(bo,ord,sizeof bo);found=1;return;}
  int must=-1; if(i-W>=0){int u=ord[i-W];int r=nb[u]&~S;if(r){if(r&(r-1))return;must=__builtin_ctz(r);}}
  if(i-W-1>=0&&(nb[ord[i-W-1]]&~S))return;
  for(int v=0;v<M;v++)if(!(S>>v&1)&&(must<0||must==v)){int T=S|1<<v;ord[i]=v;rec(i+1,T,c+cut[T]);}}
int main(int a,char**av){M=atoi(av[1]);int A[10];int gW=99,gT=1<<30,gA[10],gO[10];
  while(1){for(int i=0;i<M;i++)if(scanf("%d",A+i)!=1)goto end;
    for(int i=0;i<M;i++){nb[i]=0;for(int j=0;j<M;j++){w[i][j]=(A[i]>>j&1)+(A[j]>>i&1);if(w[i][j])nb[i]|=1<<j;}}
    for(int S=0;S<1<<M;S++){cut[S]=0;for(int i=0;i<M;i++)if(S>>i&1)for(int j=0;j<M;j++)if(!(S>>j&1))cut[S]+=w[i][j];}
    dp[(1<<M)-1]=0;for(int S=(1<<M)-2;S>=0;S--){dp[S]=1<<29;for(int v=0;v<M;v++)if(!(S>>v&1)){int T=S|1<<v;int x=cut[T]+dp[T];if(x<dp[S])dp[S]=x;}}
    for(W=1;W<=gW&&W<M;W++){found=0;bt=W<gW?1<<28:gT;rec(0,0,0);if(found){gW=W;gT=bt;memcpy(gA,A,sizeof A);memcpy(gO,bo,sizeof bo);break;}}
  }
  end: printf("%d %d |",gW,gT);int inv[10];for(int i=0;i<M;i++)inv[gO[i]]=i;
  for(int i=0;i<M;i++){int r=0;for(int j=0;j<M;j++)if(gA[gO[i]]>>j&1)r|=1<<inv[j];printf(" %d",r);}puts("");}

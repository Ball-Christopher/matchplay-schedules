/* Exact repair: take a laned season with a few bowlers off, free m lane pairs (all the wrong ones among them), list every season
   (one entry a week, each bowler once or twice) a lane pair could have from what those m hold, and cover the entries with m disjoint ones.
   usage: relane groups.txt m tries seed maxsol < SOL lines from lanesa */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u;typedef unsigned __int128 U;
static int v,n,R,m,k[20][16],at[20][16];static u gm[20][16],M[20][16],av[21],F;static int sz[20][16],mx[21];
static U*col;static long nc,cap,nodes,lim=30000000;static uint64_t s;static uint64_t rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static void rec(int w,u o,u t,U c){nodes++;if(nc>=lim)return;u un=F&~o;if(__builtin_popcountll(un)>mx[w]||(un&~av[w]))return;
 if(w==R){if(nc==cap)col=realloc(col,(cap=cap*2+1000)*sizeof(U));col[nc++]=c;return;}
 for(int i=0;i<m;i++){u g=M[w][i];if(g&t)continue;rec(w+1,o|g,t|(o&g),c|(U)1<<(w*m+i));}}
static U ch[16];static int cov(int d,U u_,U*L,long N){if(d==m)return 1;
 static int cnt[8][128];int*q=cnt[d];memset(q,0,sizeof cnt[0]);for(long i=0;i<N;i++){uint64_t a=L[i],b=L[i]>>64;while(a){q[__builtin_ctzll(a)]++;a&=a-1;}while(b){q[64+__builtin_ctzll(b)]++;b&=b-1;}}
 int bi=-1;for(int i=0;i<R*m;i++)if(!(u_>>i&1)&&(bi<0||q[i]<q[bi]))bi=i;if(!q[bi])return 0;
 U*K=malloc((N+1)*sizeof(U));int r=0;for(long i=0;i<N&&!r;i++)if(L[i]>>bi&1){long x=0;for(long j=0;j<N;j++)if(!(L[j]&L[i]))K[x++]=L[j];ch[d]=L[i];r=cov(d+1,u_|L[i],K,x);}free(K);return r;}
int main(int c,char**a){FILE*f=fopen(a[1],"r");m=atoi(a[2]);int tries=atoi(a[3]);s=atol(a[4])*0x9E3779B97F4A7C15ULL+5;int want=atoi(a[5]);fscanf(f,"%d%d%d",&v,&n,&R);F=((u)1<<v)-1;
 for(int w=0;w<R;w++)for(int l=0;l<n;l++){fscanf(f,"%d",&k[w][l]);for(int i=0;i<k[w][l];i++){int p;fscanf(f,"%d",&p);gm[w][l]|=(u)1<<(p-1);}}
 char ln[8192];while(want>0&&fgets(ln,sizeof ln,stdin)){if(strncmp(ln,"SOL",3))continue;char*p=ln+3;for(int w=0;w<R;w++){p=strchr(p,'|')+1;for(int l=0;l<n;l++)at[w][l]=strtol(p,&p,10);}
  int bad[16],nb=0,ord[16];for(int l=0;l<n;l++){u o=0,t=0,h=0;for(int w=0;w<R;w++){u g=gm[w][at[w][l]];h|=t&g;t|=o&g;o|=g;}if(o!=F||h)bad[nb++]=l;}
  fprintf(stderr,"state: %d wrong lane pairs\n",nb);if(nb>m)continue;
  for(int z=0;z<tries;z++){int x=0;for(int i=0;i<nb;i++)ord[x++]=bad[i];while(x<m){int l=rn()%n,o=1;for(int i=0;i<x;i++)o&=ord[i]!=l;if(o)ord[x++]=l;}
   av[R]=0;mx[R]=0;for(int w=R-1;w>=0;w--){av[w]=av[w+1];mx[w]=0;for(int i=0;i<m;i++){M[w][i]=gm[w][at[w][ord[i]]];av[w]|=M[w][i];int q=__builtin_popcountll(M[w][i]);if(q>mx[w])mx[w]=q;}mx[w]+=mx[w+1];}
   nc=nodes=0;rec(0,0,0,0);int r=nc<lim?cov(0,0,col,nc):-1;fprintf(stderr,"  try %d: %ld nodes %ld lane seasons -> %d\n",z,nodes,nc,r);
   if(r==1){want--;printf("SOL");for(int w=0;w<R;w++){int e[16];for(int l=0;l<n;l++)e[l]=at[w][l];for(int i=0;i<m;i++)for(int j=0;j<m;j++)if(ch[i]>>(w*m+j)&1)e[ord[i]]=at[w][ord[j]];printf(" |");for(int l=0;l<n;l++)printf(" %d",e[l]);}puts("");fflush(stdout);break;}}}}

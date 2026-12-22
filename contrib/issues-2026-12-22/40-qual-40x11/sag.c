// Annealing for a draw invariant under any given group of (bowler, lane, block) permutations.
// stdin: number of generators, then for each: 40 bowler images, 10 lane images, B block images.
// Cost = repeated couple meetings/|orbit weight| (every couple counted) + LW * lanes missed.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <time.h>
#define N 40
#define M 10
#define MB 12
#define MG 64
static uint64_t s[2];
static inline uint64_t rnd(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static int B,ng,G[MG][N],L[MG][M],K[MG][MB];
static int lane[MB][N],mem[MB][M][4],meet[N][N],vis[N][M];
static int fpt(int p){int c=0;for(int g=0;g<ng;g++)c+=G[g][p]==p;return c;}
static inline int leave(int b,int p){int l=lane[b][p],*g=mem[b][l],d=0,k=-1;for(int i=0;i<4;i++){int q=g[i];if(q==p){k=i;continue;}if(q<0)continue;int v=--meet[p][q];meet[q][p]=v;d-=v>0;}g[k]=-1;
 int v=--vis[p][l];return d+(v==0);}
static inline int enter(int b,int p,int l){int*g=mem[b][l],d=0,k=-1;for(int i=0;i<4;i++){int q=g[i];if(q<0){k=i;continue;}int v=meet[p][q]++;meet[q][p]=v+1;d+=v>0;}g[k]=p;lane[b][p]=l;
 int v=vis[p][l]++;return d-(v==0);}
static int cost(void){int c=0;for(int p=0;p<N;p++){for(int q=0;q<p;q++)if(meet[p][q]>1)c+=meet[p][q]-1;for(int l=0;l<M;l++)c+=!vis[p][l];}return c;}
// a move: in block b[i], bowler x[i] takes the lane bowler y[i] had (x -> y is a bijection)
typedef struct{int n;int b[2*MG],x[2*MG],y[2*MG];}Mv;
static Mv*mv;static int nm;static int oldl[2*MG];
static int apply(const Mv*m){int d=0,l[2*MG];
 for(int i=0;i<m->n;i++){oldl[i]=lane[m->b[i]][m->x[i]];l[i]=lane[m->b[i]][m->y[i]];}
 for(int i=0;i<m->n;i++)d+=leave(m->b[i],m->x[i]);
 for(int i=0;i<m->n;i++)d+=enter(m->b[i],m->x[i],l[i]);
 return d;}
static void undo(const Mv*m){int l[2*MG];memcpy(l,oldl,sizeof l);for(int i=0;i<m->n;i++)leave(m->b[i],m->x[i]);for(int i=0;i<m->n;i++)enter(m->b[i],m->x[i],l[i]);}
static int init(void){memset(lane,-1,sizeof lane);memset(mem,-1,sizeof mem);memset(meet,0,sizeof meet);memset(vis,0,sizeof vis);
 for(int b=0;b<B;b++){if(lane[b][0]>=0)continue;
  for(int tries=0;;tries++){if(tries>200000)return 0;int la[N],sz[M]={0};memset(la,-1,sizeof la);int ok=1;int o[N];for(int i=0;i<N;i++)o[i]=i;for(int i=N-1;i;i--){int j=rnd()%(i+1),t=o[i];o[i]=o[j];o[j]=t;}
   // points with a stabiliser inside G_b first
   for(int pass=0;pass<2&&ok;pass++)for(int i=0;i<N&&ok;i++){int p=o[i];if(la[p]>=0||(pass==0&&fpt(p)==1))continue;
     int c[M],nc=0;for(int l=0;l<M;l++){int t[M],w[N];memset(t,0,sizeof t);memset(w,-1,sizeof w);int good=1;
       for(int g=0;g<ng;g++)if(K[g][b]==b){int x=G[g][p],y=L[g][l];if(w[x]>=0&&w[x]!=y){good=0;break;}if(w[x]<0){w[x]=y;t[y]++;}}
       for(int y=0;y<M;y++)if(sz[y]+t[y]>4)good=0;if(good)c[nc++]=l;}
     if(!nc){ok=0;break;}int l=c[rnd()%nc];
     for(int g=0;g<ng;g++)if(K[g][b]==b){int x=G[g][p],y=L[g][l];if(la[x]<0){la[x]=y;sz[y]++;}}}
   if(!ok)continue;
   for(int g=0;g<ng;g++){int bb=K[g][b];if(lane[bb][0]>=0&&bb!=b)continue;}
   for(int g=0;g<ng;g++){int bb=K[g][b];for(int p=0;p<N;p++){int x=G[g][p],y=L[g][la[p]];if(lane[bb][x]<0)enter(bb,x,y);else if(lane[bb][x]!=y){puts("inconsistent");exit(1);}}}
   break;}}
 return 1;}
int main(int c,char**v){int seed=atoi(v[1]);double secs=atof(v[2]),T0=atof(v[3]),T1=atof(v[4]),NN=atof(v[5]);
 s[0]=seed*0x9E3779B97F4A7C15ull+1;s[1]=seed^0xD1B54A32D192ED03ull;for(int i=0;i<50;i++)rnd();
 int k;if(scanf("%d %d",&B,&k)!=2)return 1;int gp[8][N],gl[8][M],gb[8][MB];
 for(int i=0;i<k;i++){for(int j=0;j<N;j++)scanf("%d",&gp[i][j]);for(int j=0;j<M;j++)scanf("%d",&gl[i][j]);for(int j=0;j<B;j++)scanf("%d",&gb[i][j]);}
 for(int j=0;j<N;j++)G[0][j]=j;for(int j=0;j<M;j++)L[0][j]=j;for(int j=0;j<B;j++)K[0][j]=j;ng=1;
 for(int a=0;a<ng;a++)for(int i=0;i<k;i++){int*x=G[ng],*y=L[ng],*z=K[ng];for(int j=0;j<N;j++)x[j]=gp[i][G[a][j]];for(int j=0;j<M;j++)y[j]=gl[i][L[a][j]];for(int j=0;j<B;j++)z[j]=gb[i][K[a][j]];
  int f=0;for(int h=0;h<ng;h++)if(!memcmp(G[h],x,sizeof G[0])&&!memcmp(L[h],y,sizeof L[0])&&!memcmp(K[h],z,sizeof K[0]))f=1;if(!f&&++ng>=MG-1)return 2;}
 // moves: swap p,q in block b with all images; both must have the same stabiliser within G_b, disjoint images
 mv=malloc(sizeof(Mv)*(B*N*N+1));
 for(int b=0;b<B;b++){int rep=1;for(int g=0;g<ng;g++)if(K[g][b]<b)rep=0;if(!rep)continue;
  for(int p=0;p<N;p++)for(int q=0;q<N;q++)if(p!=q){Mv*m=&mv[nm];m->n=0;int ok=1,in=0;
   for(int g=0;g<ng;g++)if(K[g][b]==b&&G[g][p]==q)in=1;
   if(!in&&q<p)continue;
   for(int g=0;g<ng&&ok;g++)for(int e=0;e<(in?1:2)&&ok;e++){int k=K[g][b],x=G[g][e?q:p],y=G[g][e?p:q],dup=0;
    for(int i=0;i<m->n;i++)if(m->b[i]==k){if(m->x[i]==x&&m->y[i]==y)dup=1;else if(m->x[i]==x||m->y[i]==y)ok=0;}
    if(!dup){m->b[m->n]=k;m->x[m->n]=x;m->y[m->n]=y;m->n++;}}
   if(ok)nm++;}}
 int best0=9999;long runs=0;time_t st=time(0);
 fprintf(stderr,"group %d moves %d\n",ng,nm);
 while(difftime(time(0),st)<secs){if(!init()){fprintf(stderr,"no start\n");return 3;}
  int E=cost(),best=E;double T=T0*ng,al=pow(T1/T0,1000.0/NN);
  for(long it=0;it<(long)NN;it++){if(it%1000==0){T*=al;if(it%10000000==0&&difftime(time(0),st)>=secs)break;}
   const Mv*m=&mv[rnd()%nm];if(lane[m->b[0]][m->x[0]]==lane[m->b[0]][m->y[0]])continue;
   int d=apply(m);if(d>0&&(rnd()>>11)*0x1p-53>=exp(-d/T))undo(m);else{E+=d;if(E<best){best=E;if(!E)break;}}}
  runs++;if(getenv("V"))fprintf(stderr,"run %ld best %d (/%d = %.2f) t %.0f\n",runs,best,ng,(double)best/ng,difftime(time(0),st));if(best<best0)best0=best;
  if(!E){if(cost()){puts("BUG");return 1;}printf("SOL");for(int b=0;b<B;b++)for(int l=0;l<M;l++)for(int i=0;i<4;i++)printf(" %d",mem[b][l][i]);puts("");fflush(stdout);return 0;}}
 fprintf(stderr,"runs %ld best %.2f\n",runs,(double)best0/ng);
}

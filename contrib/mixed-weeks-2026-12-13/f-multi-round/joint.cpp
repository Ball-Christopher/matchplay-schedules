/* Anneal L rounds at once: every couple once in each round, the season mix a2/a3/a4 equal for all bowlers
   (the rounds themselves may be unfair). usage: joint seed maxsec < config ; env T0 T1 IT WF
   config: v L / a2 a3 a4 / per round: w, then per week: k sizes..   Prints weeks (1-based) on success. */
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <ctime>
#include <cstdint>
static uint64_t rs; static inline unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);} static inline double ur(){return (rnd()&0xffffff)/16777216.0;}
int v,L,A[5],W,rd[64],K[64],sz[64][32],st[64][32],gof[64][64],sl[64][64],meet[4][64][64],fmt[64][5];
static double WF=1.5;
static inline int fd(int p,int s,int d){int x=fmt[p][s]-A[s];return (x+d)*(x+d)-x*x;}
int dC,dF; /* deltas */
void sw(int w,int a,int b){int (*M)[64]=meet[rd[w]];int ga=gof[w][a],gb=gof[w][b],p=sl[w][a],q=sl[w][b];dC=dF=0;
  for(int i=st[w][ga];i<st[w][ga]+sz[w][ga];i++){int x=sl[w][i];if(i==a)continue;dC+=-2*M[p][x]+3;M[p][x]--;M[x][p]--;dC+=2*M[q][x]-1;M[q][x]++;M[x][q]++;}
  for(int i=st[w][gb];i<st[w][gb]+sz[w][gb];i++){int x=sl[w][i];if(i==b)continue;dC+=-2*M[q][x]+3;M[q][x]--;M[x][q]--;dC+=2*M[p][x]-1;M[p][x]++;M[x][p]++;}
  sl[w][a]=q;sl[w][b]=p;int s=sz[w][ga],t=sz[w][gb];if(s!=t){dF+=fd(p,s,-1);fmt[p][s]--;dF+=fd(p,t,1);fmt[p][t]++;dF+=fd(q,t,-1);fmt[q][t]--;dF+=fd(q,s,1);fmt[q][s]++;}}
int main(int ac,char**av){rs=88172645463325252ULL^(strtoull(av[1],0,10)*0x9E3779B97F4A7C15ULL);for(int i=0;i<20;i++)rnd();double ms=atof(av[2]);
  double T0=getenv("T0")?atof(getenv("T0")):1.0,T1=getenv("T1")?atof(getenv("T1")):0.25;long IT=getenv("IT")?atol(getenv("IT")):20000000;if(getenv("WF"))WF=atof(getenv("WF"));
  if(scanf("%d %d %d %d %d",&v,&L,&A[2],&A[3],&A[4])!=5)return 1;for(int r=0;r<L;r++){int w;scanf("%d",&w);while(w--){scanf("%d",&K[W]);int s=0;for(int g=0;g<K[W];g++){scanf("%d",&sz[W][g]);st[W][g]=s;for(int i=0;i<sz[W][g];i++)gof[W][s++]=g;}rd[W++]=r;}}
  clock_t t0=clock();double best=1e9;
  while((double)(clock()-t0)/CLOCKS_PER_SEC<ms){
    memset(meet,0,sizeof meet);memset(fmt,0,sizeof fmt);
    for(int w=0;w<W;w++){for(int i=0;i<v;i++)sl[w][i]=i;for(int i=v-1;i>0;i--){int j=rnd()%(i+1),t=sl[w][i];sl[w][i]=sl[w][j];sl[w][j]=t;}
      for(int i=0;i<v;i++){fmt[sl[w][i]][sz[w][gof[w][i]]]++;for(int j=0;j<v;j++)if(i!=j&&gof[w][i]==gof[w][j])meet[rd[w]][sl[w][i]][sl[w][j]]++;}}
    int C=0,F=0;for(int r=0;r<L;r++)for(int i=0;i<v;i++)for(int j=0;j<i;j++){int d=meet[r][i][j]-1;C+=d*d;}for(int i=0;i<v;i++)for(int s=2;s<5;s++){int d=fmt[i][s]-A[s];F+=d*d;}
    double lb=1e9;double T=T0,f=pow(T1/T0,1.0/(IT/1000));
    for(long it=0;it<IT;it++){if(it%1000==0)T*=f;int w=rnd()%W,a=rnd()%v,b=rnd()%v;if(gof[w][a]==gof[w][b])continue;sw(w,a,b);double d=dC+WF*dF;if(d<=0||ur()<exp(-d/T)){C+=dC;F+=dF;if(C+F<lb)lb=C+F;if(C+F==0)break;}else sw(w,a,b);}
    if(lb<best)best=lb;
    if(C+F==0){for(int w=0;w<W;w++){printf("%d",rd[w]);for(int g=0;g<K[w];g++){printf(" |");for(int i=0;i<sz[w][g];i++)printf(" %d",sl[w][st[w][g]+i]+1);}printf("\n");}fprintf(stderr,"FOUND\n");return 0;}
  }
  fprintf(stderr,"best %g\n",best);return 2;}

// For each grouping: EVERY balanced lane assignment and EVERY block order (up to reversal), best on
// (succ_max, share_max, succ_sum, share_over), then walking (all 6 lane orders). usage: exhaust groupings.txt
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define B 10
static int G[B][3][4]; static const int P6[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
static unsigned long long s_; static inline unsigned long long rn(){s_^=s_<<13;s_^=s_>>7;s_^=s_<<17;return s_;}
static double u01(){return (rn()>>11)*(1.0/9007199254740992.0);}
static int v[12][3],as[B]; static int (*sol)[B]; static int ns; static int smin,meet[12][12];
#define MAXS 200000
static int shmax(int*over){int m=0;*over=0;for(int a=0;a<12;a++)for(int b=0;b<a;b++){int u=-meet[a][b];for(int p=0;p<3;p++)u+=v[a][p]*v[b][p];if(u>m)m=u;if(u>31)*over+=u-31;}return m;}
static void rec(int t){
  if(ns>=MAXS)return;
  if(t==B){int o,m=shmax(&o);smin=m;memcpy(sol[ns++],as,sizeof as);return;}
  for(int k=0;k<(t?6:1);k++){int ok=1;
    for(int g=0;g<3;g++)for(int i=0;i<4;i++){int x=G[t][g][i],p=P6[k][g];v[x][p]++;}
    for(int x=0;x<12&&ok;x++){int f=0,need=0;for(int p=0;p<3;p++){if(v[x][p]>4)ok=0;if(v[x][p]==4)f++;if(v[x][p]<3)need+=3-v[x][p];}if(f>1||need>B-1-t)ok=0;}
    if(ok){as[t]=k;rec(t+1);}
    for(int g=0;g<3;g++)for(int i=0;i<4;i++)v[G[t][g][i]][P6[k][g]]--;}
}
static int loc[B][12]; // lane of bowler in grouping-block t under current assignment
static void setloc(int*a){for(int t=0;t<B;t++)for(int g=0;g<3;g++)for(int i=0;i<4;i++)loc[t][G[t][g][i]]=P6[a[t]][g];}
static signed char C[B][B][80];static int ord[B],used,shm,sho,cur;static long best[7]={99,99,9999,99,99,99,999};static int lb[11]; static long leaves;
static void leaf(signed char*g){leaves++;int mx=0;for(int e=0;e<80;e++){int a=abs(g[e]);mx=a>mx?a:mx;}if(mx>best[0])return;int su=0;for(int e=0;e<66;e++)su+=abs(g[e]);
  long k[7]={mx,shm,su,sho};int z=0;while(z<4&&k[z]==best[z])z++;if(z<4&&k[z]>best[z])return;
  for(int q=0;q<6;q++){int ww=0,lm=0,tw=0;for(int x=0;x<12;x++){int s=0;for(int t=1;t<B;t++){int d=abs(P6[q][loc[ord[t]][x]]-P6[q][loc[ord[t-1]][x]]);s+=d;if(d>lm)lm=d;}tw+=s;if(s>ww)ww=s;}
    k[4]=ww+lm;k[5]=ww;k[6]=tw;z=0;while(z<7&&k[z]==best[z])z++;if(z==7||k[z]>best[z])continue;memcpy(best,k,sizeof k);
    printf("KEY %ld %ld %ld %ld | %ld %ld %ld | assignment %d | ",k[0],k[1],k[2],k[3],k[4],k[5],k[6],cur);
    for(int t=0;t<B;t++)for(int p=0;p<3;p++)for(int g=0;g<3;g++)if(P6[q][P6[sol[cur][ord[t]]][g]]==p)for(int i=0;i<4;i++)printf("%d ",G[ord[t]][g][i]);puts("");fflush(stdout);}}
static void dfs(int n,signed char*g){if(n==B){leaf(g);return;}
  for(int u=0;u<B;u++)if(!(used>>u&1)){if(u==1&&!(used&1))continue; // block 0 before block 1: reversal removed
    signed char h[80];memcpy(h,g,80);for(int i=0;i<n;i++)for(int e=0;e<80;e++)h[e]+=C[ord[i]][u][e];ord[n]=u;used|=1<<u;dfs(n+1,h);used&=~(1<<u);}}
int main(int c,char**v_){FILE*f=fopen(v_[1],"r");sol=malloc(sizeof(int)*B*MAXS);int x,gi=0;for(;;){int n=0;
  for(int t=0;t<B;t++)for(int g=0;g<3;g++)for(int i=0;i<4;i++)n+=fscanf(f,"%d",&x)==1?(G[t][g][i]=x,1):0;if(n<120)break;
  memset(meet,0,sizeof meet);for(int t=0;t<B;t++)for(int g=0;g<3;g++)for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j)meet[G[t][g][i]][G[t][g][j]]++;
  memset(v,0,sizeof v);ns=0;rec(0);printf("grouping %d: %d balanced lane assignments\n",gi++,ns);
  for(cur=0;cur<ns;cur++){setloc(sol[cur]);memset(v,0,sizeof v);for(int t=0;t<B;t++)for(int y=0;y<12;y++)v[y][loc[t][y]]++;shm=shmax(&sho);
    memset(C,0,sizeof C);for(int t=0;t<B;t++)for(int u=0;u<B;u++){int e=0;for(int a=0;a<12;a++)for(int b=0;b<a;b++,e++)C[t][u][e]=(loc[u][a]==loc[t][b])-(loc[u][b]==loc[t][a]);}
    signed char g[80]={0};used=0;leaves=0;long b0=best[0];(void)b0;dfs(0,g);}
  printf("  best so far %ld %ld %ld %ld | %ld %ld %ld, %ld orders per assignment\n",best[0],best[1],best[2],best[3],best[4],best[5],best[6],leaves);fflush(stdout);}
}

// Week order of a round (runs 11 11 11 2 kept; weeks move inside runs, long runs swap): fewest same-lane moves + consecutive-week
// meetings with meeting spread <= 2 after every week and running lane gap <= 3. Annealing with restarts, over all input seasons.
// usage: order36 WS WO MOVES RESTARTS < seasons (1260 numbers a line)   out: cost stay opp spread2weeks sumspread gap | 1260 numbers, best per season
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <algorithm>
#include <random>
using namespace std;const int V=36,L=9,N=35;int W[N][36],at[N][37],cs[N][N],co[N][N];int pr[N][54];int id[37][37];mt19937 r(1);int WS,WO;int st,op,s2,ss,gp;
double cost(const int*o,double cut){st=op=0;for(int i=1;i<N;i++)st+=cs[o[i-1]][o[i]],op+=co[o[i-1]][o[i]];double c=WS*st+WO*op;if(c>=cut)return c;signed char m[630]={0};int cnt[4]={630,0,0,0};s2=ss=0;for(int i=0;i<N;i++){for(int p:pr[o[i]]){cnt[(int)m[p]]--;cnt[(int)++m[p]]++;}int lo=0,hi=3;while(!cnt[lo])lo++;while(!cnt[hi])hi--;ss+=hi-lo;s2+=hi-lo==2;if(hi-lo>2)c+=30;}
 gp=0;for(int p=1;p<=V;p++){int t[9]={0};for(int i=0;i<N;i++){t[at[o[i]][p]]++;int a=99,b=0;for(int x:t){a=min(a,x);b=max(b,x);}gp=max(gp,b-a);if(b-a>3)c+=3;}}return c+0.02*s2;}
int main(int a,char**v){WS=atoi(v[1]);WO=atoi(v[2]);long M=atol(v[3]);int R=atoi(v[4]);int n=0;for(int i=1;i<=V;i++)for(int j=i+1;j<=V;j++)id[i][j]=id[j][i]=n++;uniform_real_distribution<double>u(0,1);
 while(1){for(auto&w:W)for(int&x:w)if(scanf("%d",&x)!=1)return 0;for(int i=0;i<N;i++){int k=0;for(int j=0;j<V;j++){at[i][W[i][j]]=j/4;for(int q=j/4*4;q<j;q++)pr[i][k++]=id[W[i][q]][W[i][j]];}}
  for(int i=0;i<N;i++)for(int j=0;j<N;j++){cs[i][j]=co[i][j]=0;for(int p=1;p<=V;p++)cs[i][j]+=at[i][p]==at[j][p];for(int x:pr[i])for(int y:pr[j])co[i][j]+=x==y;}
  double B=1e9;int bo[N];for(int q=0;q<R;q++){int o[N];for(int i=0;i<N;i++)o[i]=i;for(int k=0;k<3;k++)shuffle(o+11*k,o+11*k+11,r);double c=cost(o,1e9);for(long m=0;m<M;m++){double T=6*pow(0.05,(double)m/M);int s[N];memcpy(s,o,sizeof o);int k=r()%3*11,i=k+r()%11,j=k+r()%11,t=r()%20;if(t==0)swap_ranges(o+k,o+k+11,o+(k+11)%33);else if(t==1)swap(o[33],o[34]);else if(i==j)continue;else if(t<8)swap(o[i],o[j]);else if(t<14)reverse(o+min(i,j),o+max(i,j)+1);else if(i<j)rotate(o+i,o+i+1,o+j+1);else rotate(o+j,o+i,o+i+1);
    double lim=c-T*log(u(r)+1e-12),d=cost(o,lim);if(d<=lim){c=d;if(c<B){B=c;memcpy(bo,o,sizeof o);}}else memcpy(o,s,sizeof o);}}
  cost(bo,1e9);printf("%.2f %d %d %d %d %d",B,st,op,s2,ss,gp);for(int i:bo)for(int x:W[i])printf(" %d",x);puts("");fflush(stdout);}}

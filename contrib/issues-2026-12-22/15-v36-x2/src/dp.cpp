// Best week order of a season (runs 11 11 11 2 | 2 11 11 11), exactly: weeks move inside runs, long runs swap places inside
// their round. Cost = WS*same-lane moves + WO*couples meeting in consecutive weeks. Reads many seasons (70 lines each) from stdin,
// prints cost stay opp per season; seasons with cost <= LIM are written to PREFIX<n>.txt.  usage: [ROUND=1] dp WS WO LIM PREFIX < seasons   (ROUND=1: single rounds of 35; WS2, WO2: other weights in round 2)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;
int W[70][36],at[70][37],gp[70][37];int c[70][70],cs[70][70],co[70][70];
int st[8]={0,11,22,33,35,37,48,59},len[8]={11,11,11,2,2,11,11,11};
int P[8][11][11];vector<int> path[8][11][11];
static int D[2048][11];static signed char pr[2048][11];
void hk(int r){int n=len[r],o=st[r];for(int s=0;s<n;s++){memset(D,63,sizeof D);D[1<<s][s]=0;
  for(int m=1;m<1<<n;m++)if(m>>s&1)for(int e=0;e<n;e++)if(D[m][e]<1e6)for(int j=0;j<n;j++)if(!(m>>j&1)){int v=D[m][e]+c[o+e][o+j];if(v<D[m|1<<j][j]){D[m|1<<j][j]=v;pr[m|1<<j][j]=e;}}
  for(int e=0;e<n;e++){P[r][s][e]=D[(1<<n)-1][e];path[r][s][e].clear();if(P[r][s][e]>=1000000)continue;int m=(1<<n)-1,x=e;auto&v=path[r][s][e];while(1){v.push_back(o+x);if(m==1<<s)break;int y=pr[m][x];m^=1<<x;x=y;}reverse(v.begin(),v.end());}}}
int main(int a,char**v){int N=getenv("ROUND")?35:70,Q=N==35?4:8;int ws=atoi(v[1]),wo=atoi(v[2]),lim=atoi(v[3]);int k=0,out=0;
 while(1){for(int i=0;i<N;i++)for(int&x:W[i])if(scanf("%d",&x)!=1)return 0;
  for(int i=0;i<N;i++)for(int j=0;j<36;j++)at[i][W[i][j]]=j/4;
  for(int i=0;i<N;i++)for(int j=0;j<N;j++){int s=0,o=0;for(int p=1;p<37;p++)s+=at[i][p]==at[j][p];for(int g=0;g<9;g++)for(int x=0;x<4;x++)for(int y=0;y<x;y++)o+=at[j][W[i][4*g+x]]==at[j][W[i][4*g+y]];cs[i][j]=s;co[i][j]=o;c[i][j]=i>=35&&j>=35&&getenv("WS2")?atoi(getenv("WS2"))*s+atoi(getenv("WO2"))*o:ws*s+wo*o;}
  for(int r=0;r<Q;r++)hk(r);
  int best=1e9;vector<int> bo;int p1[3]={0,1,2};do{int p2[3]={5,6,7};do{int R[8]={p1[0],p1[1],p1[2],3,4,p2[0],p2[1],p2[2]};
    int F[8][11],bs[8][11],bp[8][11];for(int q=0;q<Q;q++)for(int e=0;e<len[R[q]];e++){F[q][e]=1e8;for(int s=0;s<len[R[q]];s++){if(P[R[q]][s][e]>=1000000)continue;int b=0,z=0;if(q){b=1e8;for(int f=0;f<len[R[q-1]];f++){int x=F[q-1][f]+c[st[R[q-1]]+f][st[R[q]]+s];if(x<b)b=x,z=f;}}
        int x=b+P[R[q]][s][e];if(x<F[q][e])F[q][e]=x,bs[q][e]=s,bp[q][e]=z;}}
    int e=min_element(F[Q-1],F[Q-1]+len[R[Q-1]])-F[Q-1];if(F[Q-1][e]<best){best=F[Q-1][e];vector<vector<int>> pa(Q);for(int q=Q-1;q>=0;q--){pa[q]=path[R[q]][bs[q][e]][e];e=bp[q][e];}bo.clear();for(auto&x:pa)bo.insert(bo.end(),x.begin(),x.end());}
  }while(Q==8&&next_permutation(p2,p2+3));}while(next_permutation(p1,p1+3));
  int s=0,o=0;for(int i=1;i<N;i++)s+=cs[bo[i-1]][bo[i]],o+=co[bo[i-1]][bo[i]];
  printf("%d %d stay %d opp %d\n",k++,best,s,o);fflush(stdout);
  if(best<=lim){FILE*f=fopen((string(v[4])+to_string(out++)+".txt").c_str(),"w");for(int i:bo){for(int x:W[i])fprintf(f,"%d ",x);fprintf(f,"\n");}fclose(f);}
 }}

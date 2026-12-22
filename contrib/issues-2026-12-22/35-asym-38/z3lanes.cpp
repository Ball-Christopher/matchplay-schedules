/* Exact lanes on ten lane pairs that follow an order-three symmetry g: lanes move as (0 1 2)(3 4 5)(6 7 8)(9). The fixed week's nine
   fours form three orbits and its double sits on lane 9; renaming lanes makes that placement unique. The other twelve weeks are
   four orbits: anneal the lanes of one week of each, images follow. Every exact result gets its best week order by a DP over subsets.
   usage: z3lanes seconds seed out Msteps T0 T1 < input ; out in the format of lanes.cpp */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <ctime>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;typedef uint64_t u64;static u64 s0,s1;static inline u64 rn(){u64 a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
int g1[3][38],wo[13];struct C{int k,p[4];};typedef vector<C> Wk;Wk B[5],F[13];int sl[5][10][2],c[38][10];const int pi_[3][10]={{0,1,2,3,4,5,6,7,8,9},{1,2,0,4,5,3,7,8,6,9},{2,0,1,5,3,4,8,6,7,9}};
static inline int pen(int x){return x<1?1:x>2?x-2:0;}
static inline int mv(int o,int i,int l,int d){if(i<0)return 0;int e=0;const C&x=B[o][i];for(int h=0;h<3;h++)for(int k=0;k<x.k;k++){int&q=c[g1[h][x.p[k]]][pi_[h][l]];e-=pen(q);q+=d;e+=pen(q);}return e;}
u64 mask(const C&x,int h){u64 m=0;for(int k=0;k<x.k;k++)m|=1ULL<<g1[h][x.p[k]];return m;}
Wk rd(){int n;if(scanf("%d",&n)!=1)exit(2);Wk w(n);for(auto&x:w){scanf("%d",&x.k);for(int i=0;i<x.k;i++)scanf("%d",&x.p[i]);}return w;}
int main(int a,char**v){double lim=atof(v[1]);s0=atol(v[2])*7919+3;s1=s0^88172645463325252ULL;for(int i=0;i<20;i++)rn();long N=atof(v[4])*1e6;double T0=atof(v[5]),T1=atof(v[6]);
  for(int i=0;i<38;i++){g1[0][i]=i;scanf("%d",&g1[1][i]);}for(int i=0;i<38;i++)g1[2][i]=g1[1][g1[1][i]];for(int&x:wo)scanf("%d",&x);for(auto&b:B)b=rd();for(auto&f:F)f=rd();
  int fix[38][10]={0};u64 fm[10];{int l=0;vector<char> dn(10,0);for(size_t i=0;i<B[0].size();i++)if(B[0][i].k==2)fm[9]=mask(B[0][i],0),dn[i]=1;else if(!dn[i]){for(int h=0;h<3;h++){u64 m=mask(B[0][i],h);fm[pi_[h][l]]=m;for(size_t j=0;j<B[0].size();j++)if(mask(B[0][j],0)==m)dn[j]=1;}l+=3;}if(l!=9)return 4;}
  for(int l=0;l<10;l++)for(int p=0;p<38;p++)if(fm[l]>>p&1)fix[p][l]=1;
  clock_t t0=clock();int runs=0,found=0,best=999,hist[60]={0},hs[60]={0};
  while((double)(clock()-t0)/CLOCKS_PER_SEC<lim&&best){runs++;memcpy(c,fix,sizeof c);memset(sl,-1,sizeof sl);int E=0;for(auto&r:c)for(int x:r)E+=pen(x);
    for(int o=1;o<5;o++){vector<int> f,d;for(size_t i=0;i<B[o].size();i++)(B[o][i].k==4?f:d).push_back(i);int l=0;for(int i:f)sl[o][l++][0]=i;for(size_t i=0;i<d.size();i++){if(i==1)sl[o][l-1][1]=d[i];else sl[o][l++][0]=d[i];}if(l!=10)return 5;
      for(int q=9;q>0;q--){int r=rn()%(q+1);swap(sl[o][q][0],sl[o][r][0]);swap(sl[o][q][1],sl[o][r][1]);}for(int q=0;q<10;q++)for(int h=0;h<2;h++)E+=mv(o,sl[o][q][h],q,1);}
    double T=T0,al=pow(T1/T0,1000./N);int rb=E;for(long it=0;it<N&&E;it++){if(it%1000==0)T*=al;int o=1+rn()%4,l=rn()%10,k=rn()%10;if(l==k)continue;int*A=sl[o][l],*D=sl[o][k];int x[2]={D[0],D[1]},y[2]={A[0],A[1]},a0=A[0],a1=A[1],d0=D[0],d1=D[1];
      if((rn()&3)==0){if(B[o][a0].k==4||B[o][d0].k==4||(a1<0&&d1<0))continue;x[0]=a0;x[1]=a1;y[0]=d0;y[1]=d1;swap(x[rn()&1],y[rn()&1]);if(x[0]<0)swap(x[0],x[1]);if(y[0]<0)swap(y[0],y[1]);if(x[0]<0||y[0]<0)continue;}
      int e=mv(o,a0,l,-1)+mv(o,a1,l,-1)+mv(o,d0,k,-1)+mv(o,d1,k,-1)+mv(o,x[0],l,1)+mv(o,x[1],l,1)+mv(o,y[0],k,1)+mv(o,y[1],k,1);
      if(e<=0||(rn()>>11)*0x1p-53<exp(-e/T)){E+=e;A[0]=x[0];A[1]=x[1];D[0]=y[0];D[1]=y[1];rb=min(rb,E);}
      else{mv(o,x[0],l,-1);mv(o,x[1],l,-1);mv(o,y[0],k,-1);mv(o,y[1],k,-1);mv(o,a0,l,1);mv(o,a1,l,1);mv(o,d0,k,1);mv(o,d1,k,1);}}
    hist[min(rb,59)]++;if(E)continue;found++;
    u64 m[13][10];memset(m,0,sizeof m);for(int l=0;l<10;l++)m[wo[0]][l]=fm[l];for(int o=1;o<5;o++)for(int h=0;h<3;h++)for(int l=0;l<10;l++)for(int j=0;j<2;j++)if(sl[o][l][j]>=0)m[wo[1+3*(o-1)+h]][pi_[h][l]]|=mask(B[o][sl[o][l][j]],h);
    int s[13][13];for(int i=0;i<13;i++)for(int j=0;j<13;j++){s[i][j]=0;for(int l=0;l<10;l++)s[i][j]+=__builtin_popcountll(m[i][l]&m[j][l]);}
    static int f[8192][13];static signed char pr[8192][13];memset(f,63,sizeof f);for(int w=0;w<13;w++)f[1<<w][w]=0;for(int q=1;q<8192;q++)for(int w=0;w<13;w++)if(f[q][w]<1000)for(int u=0;u<13;u++)if(!(q>>u&1)){int z=f[q][w]+s[w][u];if(z<f[q|1<<u][u]){f[q|1<<u][u]=z;pr[q|1<<u][u]=w;}}
    int w=0;for(int u=0;u<13;u++)if(f[8191][u]<f[8191][w])w=u;hs[min(f[8191][w],59)]++;if(getenv("ALL")||f[8191][w]<best){bool nb=f[8191][w]<best;best=min(best,f[8191][w]);if(nb)printf("run %d exact lanes %d, same lane twice running %d\n",runs,found,best);fflush(stdout);int o[13],q=8191;for(int t=12;t>=0;t--){o[t]=w;int p=pr[q][w];q&=~(1<<w);w=p;}
      FILE*fo=fopen(v[3],getenv("ALL")?"a":"w");if(getenv("ALL"))fprintf(fo,"# %d\n",f[8191][o[12]]);for(int t=0;t<13;t++){fprintf(fo,"%d",o[t]);for(auto&x:F[o[t]])for(int l=0;l<10;l++)if((m[o[t]][l]&mask(x,0))==mask(x,0))fprintf(fo," %d",l);fprintf(fo,"\n");}fclose(fo);}}
  printf("runs %d exact %d best same lane %d; visits out:",runs,found,best);for(int i=0;i<60;i++)if(hist[i])printf(" %d:%d",i,hist[i]);printf(" | same-lane counts of the exact ones:");for(int i=0;i<60;i++)if(hs[i])printf(" %d:%d",i,hs[i]);puts("");return best>900;}

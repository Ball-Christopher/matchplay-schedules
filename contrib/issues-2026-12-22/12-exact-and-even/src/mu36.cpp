// Base weeks P1 on 4 layers x G such that P1, mu P1, mu^2 P1 and a given 8-week pattern P4 meet every couple class 3 times:
// classes outside P4 once each, and of every mu-cycle of classes inside P4 exactly two. Then all PERFECT lane rules
// (in each layer the nine offsets lane-bowler all differ). Annealing on groups, exact search on lanes.
// usage: mu36 z33|z9 I|U seed seconds T moves < list of P4 masks (decimal, 128 bit as two u64: hi lo), one per line
// out: index  lane[36]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <chrono>
#include <cstring>
#include <vector>
#include <set>
#include <string>
#include <algorithm>
using namespace std; typedef unsigned long long u64;
int Z9; int A(int x,int y){return Z9?(x+y)%9:(x%3+y%3)%3+3*((x/3+y/3)%3);} int N(int x){return Z9?(9-x)%9:(3-x%3)%3+3*((3-x/3)%3);}
int id[36][36]; u64 s[2]; inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
int off[36][9]; int g[9][4]; u64 gm[9][9]; long perf; int ln[9]; int depthmax; int IDX;
void lanes(int k,u64 u,unsigned ul){depthmax=max(depthmax,k); if(k==9){perf++;int L[36];for(int q=0;q<9;q++)for(int j=0;j<4;j++)L[g[q][j]]=ln[q];printf("%d",IDX);for(int i=0;i<36;i++)printf(" %d",L[i]);puts("");fflush(stdout);return;}
 for(int l=0;l<(k?9:1);l++)if(!(ul>>l&1)&&gm[k][l]&&!(gm[k][l]&u)){ln[k]=l;lanes(k+1,u|gm[k][l],ul|1u<<l);}}
int main(int c,char**v){Z9=v[1][1]=='9';bool U=v[2][0]=='U'; mt19937_64 r(atol(v[3])); s[0]=r();s[1]=r(); double sec=atof(v[4]),T=atof(v[5]); long M=atol(v[6]); int C3=c>7?atoi(v[7]):0;
 vector<pair<u64,u64>> P; u64 hi,lo; while(scanf("%llu %llu",&hi,&lo)==2)P.push_back({hi,lo});
 int pu[9],pn=0;for(int x=1;x<9;x++)if(x<N(x))pu[x]=pu[N(x)]=pn++; int mi[4][4],mn=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)mi[i][j]=mn++;
 int rp[70][2];
 for(int p=0;p<36;p++)for(int q=0;q<36;q++)if(p!=q){int x=p,y=q;if(x/9>y/9)swap(x,y); int o=id[p][q]=x/9==y/9?4*(x/9)+pu[A(y%9,N(x%9))]:16+9*mi[x/9][y/9]+A(y%9,N(x%9));rp[o][0]=p;rp[o][1]=q;}
 for(int p=0;p<36;p++)for(int l=0;l<9;l++)off[p][l]=9*(p/9)+A(l,N(p%9));
 auto mu=[&](int p){int x=p%9;if(U)x=Z9?4*x%9:(x%3+x/3)%3+3*(x/3);int pi[4]={1,2,0,3};if(p>=27)x=A(x,C3);return 9*pi[p/9]+x;}; int mo[70];for(int o=0;o<70;o++)mo[o]=id[mu(rp[o][0])][mu(rp[o][1])];
 auto t0=chrono::steady_clock::now(); long runs=0,hits=0,mv=0; float ex[64];for(int i=0;i<64;i++)ex[i]=exp(-i/T); vector<long> ph(P.size(),0); vector<set<string>> dis(P.size()); int hist[10]={0}; double Ebest=0;
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){IDX=runs++%P.size(); u64 H=P[IDX].first,Lo=P[IDX].second; int cy[70],nc=0;memset(cy,-1,sizeof cy);for(int o=0;o<70;o++)if((o>=64?H>>(o-64):Lo>>o)&1){if(cy[o]<0){int x=o;do{cy[x]=nc;x=mo[x];}while(x!=o);nc++;}}
  int n[70]={0},t[24]={0}; int pm[36];for(int i=0;i<36;i++)pm[i]=i;for(int i=35;i;i--)swap(pm[i],pm[rn()%(i+1)]);for(int i=0;i<36;i++)g[i/4][i%4]=pm[i];
  int E=0; auto ad=[&](int o){int d=n[o]++;if(d){return d;} if(cy[o]>=0&&++t[cy[o]]==3)return 1;return 0;}; auto rm=[&](int o){int d=--n[o];if(d)return -d;if(cy[o]>=0&&t[cy[o]]--==3)return -1;return 0;};
  for(int k=0;k<9;k++)for(int a=0;a<4;a++)for(int b=0;b<a;b++)E+=ad(id[g[k][a]][g[k][b]]);
  long m=0; int mb=E; for(;m<M&&E;m++){
   u64 z=rn();int k=(z&0xffff)*9>>16,l=((z>>16)&0xffff)*8>>16;if(l>=k)l++;int a=z>>32&3,b=z>>34&3;int p=g[k][a],q=g[l][b]; int d=0; int o[6],w=0,u[6],y=0;
   for(int i=0;i<4;i++){if(i!=a)d+=rm(o[w++]=id[p][g[k][i]]);if(i!=b)d+=rm(o[w++]=id[q][g[l][i]]);}
   for(int i=0;i<4;i++){if(i!=a)d+=ad(u[y++]=id[q][g[k][i]]);if(i!=b)d+=ad(u[y++]=id[p][g[l][i]]);}
   if(d<=0||(z>>40)*(1.0f/16777216)<ex[d<63?d:63]){E+=d;g[k][a]=q;g[l][b]=p;if(E<mb)mb=E;}else{for(int i=0;i<6;i++){rm(u[i]);ad(o[i]);}}}
  mv+=m;Ebest+=mb; if(!E){hits++;ph[IDX]++; 
   // canonical under the nine translations for a distinct count
   string best;for(int h=0;h<9;h++){int w[36],nm[9],q=0;for(int k=0;k<9;k++)for(int j=0;j<4;j++)w[g[k][j]/9*9+A(g[k][j]%9,h)]=k;memset(nm,-1,sizeof nm);string st;for(int i=0;i<36;i++){if(nm[w[i]]<0)nm[w[i]]=q++;st+=char('a'+nm[w[i]]);}if(best.empty()||st<best)best=st;}
   if(!dis[IDX].insert(best).second)continue;
   for(int k=0;k<9;k++)for(int l=0;l<9;l++){u64 x=0;for(int j=0;j<4;j++)x|=1ull<<off[g[k][j]][l];gm[k][l]=__builtin_popcountll(x)==4?x:0;} depthmax=0;lanes(0,0,0);hist[depthmax]++;}}
 long D=0;for(auto&x:dis)D+=x.size(); fprintf(stderr,"%s %s runs %ld hits %ld distinct %ld moves %.2e mean best %.2f perfect %ld depth:",v[1],v[2],runs,hits,D,(double)mv,Ebest/runs,perf);for(int i=0;i<10;i++)fprintf(stderr," %d",hist[i]);fprintf(stderr,"\nper P4:");for(long x:ph)fprintf(stderr," %ld",x);fprintf(stderr,"\n");}

// For triples from match36: choose lane shifts t2,t3 of patterns 2,3 and the 8 transversal weeks
// (shifts s_i(m), lane offset lam(m)) so that season lanes are exact, with least excess in the short pattern.
// Prints: total excess, short units, t2 t3, 8 rows' shifts s1 s2 s3 lam, then the 108 lanes.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <map>
#include <algorithm>
using namespace std;
int add_(int x,int y){return (x%3+y%3)%3+3*((x/3+y/3)%3);} int neg(int x){return (3-x%3)%3+3*((3-x/3)%3);} int sub_(int x,int y){return add_(x,neg(y));}
int S[9][9]; vector<array<array<int,8>,3>> des; array<array<int,8>,3> cur; int ua[3],ud[3];
void gen(int m){ if(m==8){des.push_back(cur);return;} int a=m+1; for(int b=1;b<9;b++)if(!(ua[1]>>b&1)&&b!=a){int d=S[b][a];if(ud[0]>>d&1)continue; for(int c=1;c<9;c++)if(!(ua[2]>>c&1)&&c!=a&&c!=b){int e=S[c][a],f=S[c][b];if((ud[1]>>e&1)||(ud[2]>>f&1))continue; cur[0][m]=a;cur[1][m]=b;cur[2][m]=c;ua[1]|=1<<b;ua[2]|=1<<c;ud[0]|=1<<d;ud[1]|=1<<e;ud[2]|=1<<f;gen(m+1);ua[1]^=1<<b;ua[2]^=1<<c;ud[0]^=1<<d;ud[1]^=1<<e;ud[2]^=1<<f;}}}
int cap[4][9],tr[4][9]; int bestu; int lam[8],blam[8];
void rec(const array<array<int,8>,3>&D,int m,int u){ if(u>=bestu)return; if(m==8){bestu=u;for(int i=0;i<8;i++)blam[i]=lam[i];return;} for(int l=0;l<9;l++){int o[4]={l,S[l][D[0][m]],S[l][D[1][m]],S[l][D[2][m]]};bool ok=true;for(int i=0;i<4;i++)ok&=tr[i][o[i]]<cap[i][o[i]];if(!ok)continue;int v=u;for(int i=0;i<4;i++)v+=tr[i][o[i]]++>0;lam[m]=l;rec(D,m+1,v);for(int i=0;i<4;i++)tr[i][o[i]]--;}}
int main(int argc,char**argv){int maxu=atoi(argv[1]);for(int a=0;a<9;a++)for(int b=0;b<9;b++)S[a][b]=sub_(a,b);gen(0);fprintf(stderr,"transversal 8-week designs: %zu\n",des.size());
 int oct;map<int,int>H;long n=0;while(scanf("%d",&oct)==1){int P[3][36];for(auto&r:P)for(int&x:r)if(scanf("%d",&x)!=1)return 1;n++;int V[3][4][9]={};for(int p=0;p<3;p++)for(int i=0;i<4;i++)for(int x=0;x<9;x++)V[p][i][S[P[p][9*i+x]][x]]++;
  int tb=99;int rt[2];array<array<int,8>,3> rd;int rl[8]; int lim=maxu+1;
  for(int t2=0;t2<9;t2++)for(int t3=0;t3<9;t3++){bool ok=true;int lb=0;for(int i=0;i<4;i++){int z=0;for(int o=0;o<9;o++){int T=V[0][i][o]+V[1][i][S[o][t2]]+V[2][i][S[o][t3]];cap[i][o]=4-T;tr[i][o]=0;if(T>4||T<1)ok=false;z+=max(0,T-3);}lb+=max(0,z-1);} if(!ok||lb>=lim)continue;
   for(auto&D:des){bestu=lim;rec(D,0,0);if(bestu<lim){lim=bestu;tb=bestu;rt[0]=t2;rt[1]=t3;rd=D;for(int m=0;m<8;m++)rl[m]=blam[m];}}}
  int tot=tb==99?999:18*oct+9*tb;H[tot]++;if(tb<99){printf("%d %d %d %d ",tot,tb,rt[0],rt[1]);for(int m=0;m<8;m++)printf(" %d %d %d %d",rd[0][m],rd[1][m],rd[2][m],rl[m]);for(auto&r:P)for(int x:r)printf(" %d",x);puts("");fflush(stdout);}}
 fprintf(stderr,"triples %ld;",n);for(auto&h:H)fprintf(stderr," %d:%d",h.first,h.second);fputs("\n",stderr);}

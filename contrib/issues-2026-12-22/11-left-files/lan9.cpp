/* For each set of groups from z9u: every lane layout with the symmetry of order 9 in which three of the four cycles (27 bowlers) are exact, complete.
   Every base week (slides of the nine fours) is tried. usage: lan9 group z9u.txt out.txt [exact cycles wanted, default 3] */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std;typedef uint64_t U;static int AD[9][9],SU[9][9],P[47],lan[12];static inline int sg(int x,int k){return x/9*9+AD[x%9][k];}static U rm[12][9];static long nodes,wks,sol;static int want=3;static FILE*O;static int GR;
static U keep;static bool rot(int k,int*g,int n,U u,int used){nodes++;if(k==n)return true;int i=g[k];for(int l=0;l<9;l++){if(i<9&&used>>l&1)continue;U m=rm[i][l]&keep;if(m&u)continue;lan[i]=l;if(rot(k+1,g,n,u|m,i<9?used|1<<l:used))return true;}return false;}
static bool lanes(){wks++;bool any=false;for(int i=0;i<12;i++){int a=i<11?4*i:44,b=i<11?a+4:47;for(int l=0;l<9;l++){U m=0;for(int j=a;j<b;j++)m|=1ULL<<(P[j]/9*9+SU[l][P[j]%9]);rm[i][l]=m;}}
 for(int X=0;X<16;X++)if(__builtin_popcount(X)==want){keep=0;for(int o=0;o<4;o++)if(X>>o&1)keep|=511ULL<<(9*o);
  for(int M=0;M<512;M++){int nm=__builtin_popcount(M);if(nm>3)continue;int k[4]={0},t[3],n=0;for(int i=0;i<9;i++)if(M>>i&1){t[n++]=i;for(int j=0;j<4;j++)k[P[4*i+j]/9]++;}bool ok=true;for(int o=0;o<4;o++)if(X>>o&1&&k[o]!=(o<3?3:2))ok=false;if(!ok)continue;
   int pr[3]={0,1,2};do{if(nm<3&&pr[0]>pr[2]&&nm==0)continue;int r[4]={0};for(int i=0;i<nm;i++)for(int j=0;j<4;j++){int x=P[4*t[i]+j];r[x/9]|=1<<((pr[i]-x%3+3)%3);}
     for(int c0=0;c0<3;c0++){bool g2=true;for(int o=0;o<4&&g2;o++)if(X>>o&1)g2=(o<3?r[o]:r[o]|(1<<c0))==7&&(o<3||!(r[o]>>c0&1));if(!g2)continue;int g[12],m=0;for(int i=0;i<9;i++)if(!(M>>i&1))g[m++]=i;for(int i=9;i<12;i++)g[m++]=i;
       if(rot(1,g,m,rm[g[0]][0]&keep,1)){lan[g[0]]=0;for(int i=0;i<nm;i++)lan[t[i]]=9+pr[i];sol++;any=true;fprintf(O,"%d %d %d",X,c0,GR);for(int i=0;i<47;i++)fprintf(O," %d",P[i]);for(int i=0;i<12;i++)fprintf(O," %d",lan[i]);fputs("\n",O);fflush(O);}}
   }while(next_permutation(pr,pr+3));}}return any;}
int main(int c,char**v){GR=atoi(v[1]);for(int i=0;i<9;i++)for(int j=0;j<9;j++){int k=GR?(i/3+j/3)%3*3+(i+j)%3:(i+j)%9;AD[i][j]=k;SU[k][j]=i;}FILE*f=fopen(v[2],"r");O=fopen(v[3],"w");if(c>4)want=atoi(v[4]);int x;long n=0;
 while(fscanf(f,"%d %d",&x,&x)==2){for(int&p:P)if(fscanf(f,"%d",&p)!=1)return 1;for(int i=0;i<12;i++)if(fscanf(f,"%d",&x)!=1)return 1;n++;long w0=wks,s0=sol;int P0[36];memcpy(P0,P,sizeof P0);auto rec=[&](auto&&self,int i,U u)->void{if(i==9){lanes();return;}for(int k=0;k<(i?9:1);k++){U m=0;for(int j=4*i;j<4*i+4;j++)m|=1ULL<<(P[j]=sg(P0[j],k));if(!(m&u))self(self,i+1,u|m);}};rec(rec,0,0);printf("groups %ld: base weeks %ld, layouts with %d cycles exact %ld, nodes %ld\n",n,wks-w0,want,sol-s0,nodes);fflush(stdout);}}

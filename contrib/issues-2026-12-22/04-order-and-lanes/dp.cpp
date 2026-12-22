// Week order alone (no lanes): exact minimum over ALL orders by a dynamic program over sets of weeks. ./dp in.txt  (W <= 23, blocks ignored)
// Prints: fewest weeks at the worst spread (worst spread itself minimised first), with the fewest consecutive meetings given that; and the fewest consecutive meetings with worst spread <= the file's.
#include <cstdio>
#include <vector>
#include <cstring>
#include <algorithm>
#include <cstdlib>
using namespace std; typedef unsigned char u8; typedef unsigned short u16;
int v,k,W,vac,nb,x_,rf[10],wk[40][44],NC; u8 inc[40][800]; vector<u8> sp; u8 cn[40][800]; int K[40][40];
void rec(int i,int d,unsigned S){ if(i==W){int a=0,b=255;for(int c=0;c<NC;c++){a=max(a,(int)cn[d][c]);b=min(b,(int)cn[d][c]);}sp[S]=a-b;return;}
 rec(i+1,d,S); for(int c=0;c<NC;c++)cn[d+1][c]=cn[d][c]+inc[i][c]; rec(i+1,d+1,S|1u<<i);}
int run(int cap,int unit){ // cost = unit * (weeks at spread == cap) + consecutive meetings, spreads above cap forbidden
 vector<u16> f((size_t)W<<W,65535); int best=65535;
 for(int i=0;i<W;i++)if(sp[1u<<i]<=cap)f[((size_t)1<<i)*W+i]=unit*(sp[1u<<i]==cap);
 for(unsigned S=1;S<1u<<W;S++){u16*g=&f[(size_t)S*W];if(S==(1u<<W)-1){for(int i=0;i<W;i++)best=min(best,(int)g[i]);break;}
  int mn=65535;for(int i=0;i<W;i++)mn=min(mn,(int)g[i]);if(mn==65535)continue;
  for(int j=0;j<W;j++)if(!(S>>j&1)){unsigned T=S|1u<<j;if(sp[T]>cap)continue;int b=65535;for(int i=0;i<W;i++)if(g[i]<65535)b=min(b,g[i]+K[i][j]);b+=unit*(sp[T]==cap);u16&h=f[(size_t)T*W+j];if(b<h)h=b;}}
 return best;}
int main(int c,char**a){FILE*F=fopen(a[1],"r");if(fscanf(F,"%d%d%d%d%d",&v,&k,&W,&vac,&nb)!=5)return 1;for(int i=0;i<nb;i++)if(fscanf(F,"%d",&x_)!=1)return 1;for(int i=0;i<10;i++)if(fscanf(F,"%d",rf+i)!=1)return 1;
 for(int w=0;w<W;w++)for(int i=0;i<v;i++)if(fscanf(F,"%d",&wk[w][i])!=1)return 1; if(W>23)return 1; int nr=v-vac; vector<vector<int>> id(v,vector<int>(v));for(int i=0;i<nr;i++)for(int j=i+1;j<nr;j++)id[i][j]=id[j][i]=NC++;
 for(int w=0;w<W;w++)for(int i=0;i<v;i+=k)for(int q=0;q<k;q++)for(int r=q+1;r<k;r++)if(wk[w][i+q]<nr&&wk[w][i+r]<nr)inc[w][id[wk[w][i+q]][wk[w][i+r]]]=1;
 for(int i=0;i<W;i++)for(int j=0;j<W;j++)for(int q=0;q<NC;q++)K[i][j]+=inc[i][q]&inc[j][q];
 sp.assign((size_t)1<<W,0);rec(0,0,0);
 for(int cap=1;cap<=rf[0];cap++){int b=run(cap,1000);if(b<65535){printf("%s: worst spread %d, weeks at it %d, consecutive meetings then %d (file %d %d %d)",a[1],cap,b/1000,b%1000,rf[0],rf[1],rf[5]);int e=run(rf[0],0);printf("; fewest consecutive at spread <= %d: %d\n",rf[0],e);break;}}}

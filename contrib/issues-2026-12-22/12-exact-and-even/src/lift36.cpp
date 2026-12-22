// Reads base weeks (group index of each of the 36 points). For each, all ways to add two transversal weeks T1,T2 so
// that the couples left have two at every bowler, and all PERFECT lane rules for the 11 weeks:
// per layer the 11 offsets lane-bowler hit all nine values, none more than twice.
// out: T1[4] T2[4] lane_of_point[36] e1 e2 mask(offsets visited twice, 9 bits per layer)   usage: lift36 z33|z9 < bases
#include <cstdio>
#include <cstring>
#include <cstdlib>
using namespace std; typedef unsigned long long u64;
int Z9; int A(int x,int y){return Z9?(x+y)%9:(x%3+y%3)%3+3*((x/3+y/3)%3);} int N(int x){return Z9?(9-x)%9:(3-x%3)%3+3*((3-x/3)%3);}
int sb[9][9],mi[4][4]; int g[36],G[9][4]; int T1[4],T2[4]; int cnt[4][9],ln[9]; unsigned usedl; long nl,nT,nb,nu;
u64 tm_(int*T){u64 m=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)m|=1ull<<(9*mi[i][j]+sb[T[j]][T[i]]);return m;}
void lanes(int k){ if(k==9){ unsigned mz[4],mt[4];for(int i=0;i<4;i++){mz[i]=mt[i]=0;for(int r=0;r<9;r++){if(!cnt[i][r])mz[i]|=1u<<r;if(cnt[i][r]==2)mt[i]|=1u<<r;}}
  for(int e1=0;e1<9;e1++){unsigned z[4],d[4];bool ok=1;for(int i=0;i<4&&ok;i++){int o=sb[e1][T1[i]];if(mt[i]>>o&1){ok=0;break;}z[i]=mz[i]&~(1u<<o);d[i]=mt[i]|(mz[i]>>o&1?0:1u<<o);if(__builtin_popcount(z[i])>1)ok=0;}
   if(ok)for(int e2=0;e2<9;e2++){u64 mask=0;bool q=1;for(int i=0;i<4;i++){int o=sb[e2][T2[i]];if((d[i]>>o&1)||(z[i]&~(1u<<o))){q=0;break;}mask|=(u64)(d[i]|(z[i]>>o&1?0:1u<<o))<<(9*i);}
    if(q){nl++;for(int i=0;i<4;i++)printf("%d ",T1[i]);for(int i=0;i<4;i++)printf("%d ",T2[i]);for(int p=0;p<36;p++)printf("%d ",ln[g[p]]);printf("%d %d %llu\n",e1,e2,mask);}}} return;}
 for(int l=0;l<(k?9:1);l++)if(!(usedl>>l&1)){int j=0;bool ok=1;for(;j<4;j++){int p=G[k][j];int&c=cnt[p/9][sb[l][p%9]];if(c==2){ok=0;break;}c++;}
  if(ok)for(int i=0;i<4&&ok;i++){int d=0;for(int r=0;r<9;r++)d+=cnt[i][r]==2;if(d>2)ok=0;}
  if(ok){usedl|=1u<<l;ln[k]=l;lanes(k+1);usedl&=~(1u<<l);} while(j-->0){int p=G[k][j];cnt[p/9][sb[l][p%9]]--;}}}
int main(int c,char**v){Z9=v[1][1]=='9';for(int x=0;x<9;x++)for(int y=0;y<9;y++)sb[x][y]=A(x,N(y));int mn=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)mi[i][j]=mi[j][i]=mn++;
 for(;;){for(int i=0;i<36;i++)if(scanf("%d",g+i)!=1)goto end; nb++;{int n[9]={0};for(int p=0;p<36;p++)G[g[p]][n[g[p]]++]=p;}
  u64 left=(1ull<<54)-1;for(int k=0;k<9;k++)for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){int p=G[k][a],q=G[k][b];if(p/9!=q/9)left&=~(1ull<<(9*mi[p/9][q/9]+sb[q%9][p%9]));}
  static int T[729][4];static u64 M[729];int m=0; for(int a=0;a<9;a++)for(int b=0;b<9;b++)for(int d=0;d<9;d++){int t[4]={0,a,b,d};u64 x=tm_(t);if(!(x&~left)){memcpy(T[m],t,16);M[m++]=x;}}
  bool any=0; for(int x=0;x<m;x++)for(int y=x+1;y<m;y++)if(!(M[x]&M[y])){u64 r=left&~(M[x]|M[y]);bool ok=1;int deg[4]={0};for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){int w=__builtin_popcountll(r>>(9*mi[i][j])&511);deg[i]+=w;deg[j]+=w;}for(int i=0;i<4;i++)if(deg[i]!=2)ok=0;
   if(!ok)continue; any=1; if(c>2){for(int i=0;i<36;i++)fprintf(stderr,"%d ",g[i]);fprintf(stderr,"\n");}nT++;memcpy(T1,T[x],16);memcpy(T2,T[y],16);memset(cnt,0,sizeof cnt);usedl=0;lanes(0);} nu+=any;}
 end: fprintf(stderr,"%s bases %ld with transversals %ld (%ld ways), perfect lane rules %ld\n",v[1],nb,nu,nT,nl);}

// Season-exact lanes built from good within-pattern lanes. For every pattern keep a pool of low-excess
// lanes; anneal over: which pool entry, lane-pair relabelling of a whole pattern (free inside the
// pattern), and single-week swaps. Works for any size of fours file.
// usage: joint in seed restarts moves WS T0 T1 pool out [slack]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <algorithm>
#include <map>
using namespace std; typedef unsigned long long u64; static u64 s[2]; static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;} static inline double ru(){return (rn()>>11)*0x1.0p-53;} static inline int rk(int n){return (int)(((rn()>>32)*(u64)n)>>32);}
int n,W,nb,L;int B[8],st[9],bo[64];typedef signed char C;struct Lay{C g[10][12][4];int ex;}; vector<Lay> pool[8]; 
static inline int pen(int x,int b){int lo=b/L,hi=(b+L-1)/L;return max(0,x-hi)+max(0,lo-x);}
int main(int c,char**v){FILE*f=v[1][0]=='-'?stdin:fopen(v[1],"r");s[0]=atol(v[2])*0x9E3779B97F4A7C15ull+1;s[1]=5;for(int i=0;i<30;i++)rn();int gb=1e9;int inst=0;while(fscanf(f,"%d %d %d",&n,&W,&nb)==3){for(auto&p:pool)p.clear();L=n/4;for(int i=0;i<nb;i++){if(fscanf(f,"%d",&B[i])!=1)return 1;st[i+1]=st[i]+B[i];for(int w=st[i];w<st[i+1];w++)bo[w]=i;}static C g0[64][12][4];for(int w=0;w<W;w++)for(int l=0;l<L;l++)for(int a=0;a<4;a++){int x;if(fscanf(f,"%d",&x)!=1)return 1;g0[w][l][a]=x-1;}
 long RS=atol(v[3]),M=atol(v[4]);int WS=atoi(v[5]);double T0=atof(v[6]),T1=atof(v[7]);int K=atoi(v[8]);long LMV=c>11?atol(v[11]):1500000;int slack=c>10?atoi(v[10]):0;
 double TL[1000],TT[1000];for(int i=0;i<1000;i++){TL[i]=1.5*pow(.2/1.5,i/999.);TT[i]=T0*pow(T1/T0,i/999.);}
 for(int b=0;b<nb;b++){int mn=1e9;for(int k=0;k<K;k++){Lay y,z;memcpy(y.g,g0[st[b]],sizeof(C)*B[b]*48);static int cb[48][12];memset(cb,0,sizeof cb);
   for(int h=0;h<B[b];h++){for(int i=L-1;i;i--){int j=rk(i+1);if(i!=j)for(int a=0;a<4;a++)swap(y.g[h][i][a],y.g[h][j][a]);}for(int l=0;l<L;l++)for(int a=0;a<4;a++)cb[y.g[h][l][a]][l]++;}
   int co=0;for(int x=0;x<n;x++)for(int l=0;l<L;l++)co+=pen(cb[x][l],B[b]);int best=co;z=y;long LM=LMV;int F[16];for(int i=0;i<16;i++)F[i]=pen(i,B[b]);
   for(long it=0;it<LM;it++){int h=rk(B[b]),l=rk(L),m=rk(L-1);if(m>=l)m++;int d=0;for(int a=0;a<4;a++){int*x=cb[y.g[h][l][a]],*q=cb[y.g[h][m][a]];d+=F[x[l]-1]-F[x[l]]+F[x[m]+1]-F[x[m]]+F[q[m]-1]-F[q[m]]+F[q[l]+1]-F[q[l]];}
    if(d<=0||ru()<exp(-d/TL[it*1000/LM])){co+=d;for(int a=0;a<4;a++){int*x=cb[y.g[h][l][a]],*q=cb[y.g[h][m][a]];x[l]--;x[m]++;q[m]--;q[l]++;swap(y.g[h][l][a],y.g[h][m][a]);}if(co<best){best=co;z=y;if(!best)break;}}}
   z.ex=best;mn=min(mn,best);pool[b].push_back(z);} vector<Lay>q;for(auto&y:pool[b])if(y.ex<=mn+slack)q.push_back(y);pool[b]=q;if(v[1][0]!='-')fprintf(stderr,"pattern %d min %d pool %zu; ",b,mn,q.size());}
 int ib=1e9;map<int,int>H;map<int,int>HS;
 for(long r=0;r<RS;r++){static C g[64][12][4];static C cs[48][12],cb[8][48][12];memset(cs,0,sizeof cs);memset(cb,0,sizeof cb);for(int b=0;b<nb;b++){auto&y=pool[b][rk(pool[b].size())];int p[12];for(int i=0;i<L;i++)p[i]=i;for(int i=L-1;i;i--)swap(p[i],p[rk(i+1)]);for(int h=0;h<B[b];h++)for(int l=0;l<L;l++)memcpy(g[st[b]+h][p[l]],y.g[h][l],4);}
  int fs[40],fb[8][40];for(int i=0;i<40;i++){fs[i]=WS*pen(i,W);for(int b=0;b<nb;b++)fb[b][i]=pen(i,B[b]);}
  for(int w=0;w<W;w++)for(int l=0;l<L;l++)for(int a=0;a<4;a++){cs[g[w][l][a]][l]++;cb[bo[w]][g[w][l][a]][l]++;}
  int se=0,ex=0;for(int x=0;x<n;x++)for(int l=0;l<L;l++){se+=fs[cs[x][l]];for(int b=0;b<nb;b++)ex+=fb[b][cb[b][x][l]];}
  int best=1e9;int lse=1e9;
  for(long it=0;it<M;it++){double T=TT[it*1000/M];int l=rk(L),m=rk(L-1);if(m>=l)m++;
   if((rn()&15)==0){int b=rk(nb);int d=0;for(int x=0;x<n;x++){int e=cb[b][x][l]-cb[b][x][m];if(e)d+=fs[cs[x][l]-e]-fs[cs[x][l]]+fs[cs[x][m]+e]-fs[cs[x][m]];}
     if(d<=0||ru()<exp(-d/T)){se+=d;for(int x=0;x<n;x++){int e=cb[b][x][l]-cb[b][x][m];cs[x][l]-=e;cs[x][m]+=e;swap(cb[b][x][l],cb[b][x][m]);}for(int w=st[b];w<st[b+1];w++)for(int a=0;a<4;a++)swap(g[w][l][a],g[w][m][a]);}else continue;}
   else{int w=rk(W),b=bo[w];int ds=0,de=0;const int*F=fb[b];for(int a=0;a<4;a++){int x=g[w][l][a],y=g[w][m][a];const C*p=cb[b][x],*q=cb[b][y],*t=cs[x],*u=cs[y];
      de+=F[p[l]-1]-F[p[l]]+F[p[m]+1]-F[p[m]]+F[q[m]-1]-F[q[m]]+F[q[l]+1]-F[q[l]];ds+=fs[t[l]-1]-fs[t[l]]+fs[t[m]+1]-fs[t[m]]+fs[u[m]-1]-fs[u[m]]+fs[u[l]+1]-fs[u[l]];}
     if(ds+de<=0||ru()<exp(-(ds+de)/T)){se+=ds;ex+=de;for(int a=0;a<4;a++){int x=g[w][l][a],y=g[w][m][a];cb[b][x][l]--;cb[b][x][m]++;cb[b][y][m]--;cb[b][y][l]++;cs[x][l]--;cs[x][m]++;cs[y][m]--;cs[y][l]++;swap(g[w][l][a],g[w][m][a]);}}else continue;}
   lse=min(lse,se);
   if(!se&&ex<best){best=ex;ib=min(ib,ex);if(ex<gb){gb=ex;FILE*o=fopen(v[9],"w");fprintf(o,"%d %d %d",n,W,nb);for(int i=0;i<nb;i++)fprintf(o," %d",B[i]);fputs("\n",o);for(int w=0;w<W;w++){for(int l=0;l<L;l++)for(int a=0;a<4;a++)fprintf(o,"%d ",g[w][l][a]+1);fputs("\n",o);}fclose(o);}}}
  H[best>999999?-1:best]++;HS[(se/WS)*1000+ex]++;}
 printf("%d best exact %d (all %d);",inst++,ib>999999?-1:ib,gb);printf(" exact totals:");for(auto&h:H)printf(" %d:%d",h.first,h.second);printf(" ; final season/excess:");int k=0;for(auto&h:HS)if(k++<8)printf(" %d/%d:%d",h.first/1000,h.first%1000,h.second);puts("");fflush(stdout);}}

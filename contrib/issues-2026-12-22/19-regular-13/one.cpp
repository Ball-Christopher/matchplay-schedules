/* Anneal single one-meeting rounds of 13. usage: one seed restarts IT T0 T1 < "w; per week: pairs trios fours"
   Prints for each solution: sorted count of fours per bowler | weeks. */
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <algorithm>
static uint64_t rs;static inline uint32_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs>>16;}
int main(int c,char**a){rs=88172645463325252ULL^(strtoull(a[1],0,10)*0x9E3779B97F4A7C15ULL);for(int i=0;i<20;i++)rnd();
 int RE=atoi(a[2]);long IT=atol(a[3]);double T0=atof(a[4]),T1=atof(a[5]);int w;scanf("%d",&w);
 static int gof[10][13],who[10][13],M[13][13];static uint16_t mem[10][8];int sz[10][8],K[10];
 for(int t=0;t<w;t++){int n[3];scanf("%d %d %d",n,n+1,n+2);K[t]=0;int s=0;for(int k=2;k>=0;k--)while(n[k]--){for(int i=0;i<k+2;i++)gof[t][s++]=K[t];sz[t][K[t]++]=k+2;}}
 int best=999,f=0;
 for(int r=0;r<RE;r++){memset(M,0,sizeof M);memset(mem,0,sizeof mem);
  for(int t=0;t<w;t++){for(int i=0;i<13;i++)who[t][i]=i;for(int i=12;i;i--)std::swap(who[t][i],who[t][rnd()%(i+1)]);
   for(int i=0;i<13;i++){mem[t][gof[t][i]]|=1<<who[t][i];for(int j=0;j<13;j++)if(i!=j&&gof[t][i]==gof[t][j])M[who[t][i]][who[t][j]]++;}}
  int C=0;for(int i=0;i<13;i++)for(int j=0;j<i;j++)C+=(M[i][j]-1)*(M[i][j]-1);
  double T=T0,q=pow(T1/T0,1.0/(IT/256));uint32_t th[64];
  for(long it=0;it<IT&&C;it++){if(it%256==0){T*=q;for(int d=0;d<64;d++)th[d]=(uint32_t)(exp(-d/T)*4294967295.0);}
   int t=rnd()%w,i=rnd()%13,j=rnd()%13,g=gof[t][i],h=gof[t][j];if(g==h)continue;int p=who[t][i],o=who[t][j];
   int A=mem[t][g]&~(1<<p),B=mem[t][h]&~(1<<o),d=0;
   for(int m=A;m;m&=m-1){int x=__builtin_ctz(m);d+=2*(M[o][x]-M[p][x])+2;}
   for(int m=B;m;m&=m-1){int x=__builtin_ctz(m);d+=2*(M[p][x]-M[o][x])+2;}
   if(d>0&&(d>63||rnd()>th[d]))continue;
   for(int m=A;m;m&=m-1){int x=__builtin_ctz(m);M[o][x]++;M[x][o]++;M[p][x]--;M[x][p]--;}
   for(int m=B;m;m&=m-1){int x=__builtin_ctz(m);M[p][x]++;M[x][p]++;M[o][x]--;M[x][o]--;}
   mem[t][g]=A|1<<o;mem[t][h]=B|1<<p;who[t][i]=o;who[t][j]=p;C+=d;if(C<best)best=C;}
  if(!C){f++;int n[13]={0};for(int t=0;t<w;t++)for(int i=0;i<13;i++)n[who[t][i]]+=sz[t][gof[t][i]]==4;int s[13];memcpy(s,n,sizeof n);std::sort(s,s+13);
   for(int i=0;i<13;i++)printf("%d",s[i]);for(int t=0;t<w;t++){printf(" /");for(int g=0;g<K[t];g++){printf(" ");for(int m=mem[t][g];m;m&=m-1)printf("%c",'A'+__builtin_ctz(m));}}puts("");}}
 fprintf(stderr,"found %d of %d, best %d\n",f,RE,best);}

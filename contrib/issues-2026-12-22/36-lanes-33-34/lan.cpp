// anneal lanes of fixed weekly groups. usage: lan in seed secs T0 T1 Mmoves ; prints best cost and layout
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <ctime>
static uint64_t s[2];static inline uint64_t rn(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline int ri(int n){return (rn()>>32)*(uint64_t)n>>32;}
int V,L,R,k[20],g[20][16][5],at[20][16],b_at[20][16];int8_t c[40][16];int pen[24];
int main(int a,char**v){FILE*f=fopen(v[1],"r");s[0]=atoi(v[2])*0x9E3779B97F4A7C15ULL+1;s[1]=77+atoi(v[2]);for(int i=0;i<50;i++)rn();double lim=atof(v[3]),T0=atof(v[4]),T1=atof(v[5]);long N=atof(v[6])*1e6;
 fscanf(f,"%d%d%d",&V,&L,&R);if(getenv("L"))L=atoi(getenv("L"));for(int w=0;w<R;w++){fscanf(f,"%d",k+w);for(int i=0;i<k[w];i++){fscanf(f,"%d",g[w][i]);for(int j=1;j<=g[w][i][0];j++)fscanf(f,"%d",g[w][i]+j);}}
 int lo=R/L,hi=(R+L-1)/L;for(int x=0;x<24;x++){int d=x<lo?lo-x:x>hi?x-hi:0;pen[x]=d*(d+1)/2;}
 time_t t0=time(0);int best=1e9,h[99]={0};float lg[4096];for(int i=0;i<4096;i++)lg[i]=-log((i+.5)/4096);
 while(time(0)-t0<lim&&best){memset(c,0,sizeof c);for(int w=0;w<R;w++){for(int i=0;i<L;i++)at[w][i]=i;for(int i=L-1;i;i--){int j=ri(i+1),t=at[w][i];at[w][i]=at[w][j];at[w][j]=t;}for(int l=0;l<L;l++)for(int j=1;j<=g[w][at[w][l]][0];j++)c[g[w][at[w][l]][j]][l]++;}
  int C=0,rb=1e9;for(int p=1;p<=V;p++)for(int l=0;l<L;l++)C+=pen[c[p][l]];double T=T0,al=pow(T1/T0,1024./N);
  for(long it=0;it<N;it++){if(!(it&1023))T*=al;int w=ri(R),x=ri(L),y=ri(L-1);y+=y>=x;int*A=g[w][at[w][x]],*B=g[w][at[w][y]];int d=0;
   for(int j=1;j<=A[0];j++){int8_t*q=c[A[j]];d+=pen[q[x]-1]-pen[q[x]]+pen[q[y]+1]-pen[q[y]];}
   for(int j=1;j<=B[0];j++){int8_t*q=c[B[j]];d+=pen[q[y]-1]-pen[q[y]]+pen[q[x]+1]-pen[q[x]];}
   if(d<=0||d<T*lg[rn()&4095]){for(int j=1;j<=A[0];j++){int8_t*q=c[A[j]];q[x]--;q[y]++;}for(int j=1;j<=B[0];j++){int8_t*q=c[B[j]];q[y]--;q[x]++;}int t=at[w][x];at[w][x]=at[w][y];at[w][y]=t;C+=d;if(C<rb){rb=C;if(C<best){best=C;memcpy(b_at,at,sizeof at);if(!C)break;}}}}
  h[rb<98?rb:98]++;}
 printf("%s best %d hist",v[1],best);for(int i=0;i<99;i++)if(h[i])printf(" %d:%d",i,h[i]);puts("");if(best<=atoi(a>7?v[7]:"0"))for(int w=0;w<R;w++){for(int l=0;l<L;l++)printf("%d ",b_at[w][l]<k[w]?b_at[w][l]:-1);puts("");}}

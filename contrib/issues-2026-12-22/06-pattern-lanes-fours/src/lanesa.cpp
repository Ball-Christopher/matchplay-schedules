// Anneal the lane pair of every group (groups and weeks fixed). Cost = WS*season visits out of
// range + visits out of range inside patterns. in: v W nb blocks.. then W rows of v bowlers (4 per lane pair).
// usage: lanesa in seed moves T0 T1 WS out
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef unsigned long long u64; static u64 s[2]; static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;} static inline double ru(){return (rn()>>11)*0x1.0p-53;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");int n,W,nb;if(fscanf(f,"%d %d %d",&n,&W,&nb)!=3)return 1;vector<int>B(nb);for(int&x:B)if(fscanf(f,"%d",&x)!=1)return 1;int L=n/4;static int g[64][12][4];for(int w=0;w<W;w++)for(int l=0;l<L;l++)for(int a=0;a<4;a++){if(fscanf(f,"%d",&g[w][l][a])!=1)return 1;g[w][l][a]--;}
 s[0]=atol(v[2])*0x9E3779B97F4A7C15ull+1;s[1]=99;for(int i=0;i<30;i++)rn(); double M=atof(v[3]),T0=atof(v[4]),T1=atof(v[5]);int WS=atoi(v[6]);
 vector<int> bo; for(int b=0;b<nb;b++)for(int i=0;i<B[b];i++)bo.push_back(b);
 static int cs[48][12],cb[8][48][12]; static int fs[80],fb[8][80]; auto pen=[&](int x,int b){int lo=b/L,hi=(b+L-1)/L;return max(0,x-hi)+max(0,lo-x);};
 for(int x=0;x<40;x++){fs[x]=WS*pen(x,W);for(int b=0;b<nb;b++)fb[b][x]=pen(x,B[b]);}
 for(int w=0;w<W;w++)for(int l=0;l<L;l++)for(int a=0;a<4;a++){int x=g[w][l][a];cs[x][l]++;cb[bo[w]][x][l]++;}
 long cost=0;for(int x=0;x<n;x++)for(int l=0;l<L;l++){cost+=fs[cs[x][l]];for(int b=0;b<nb;b++)cost+=fb[b][cb[b][x][l]];}
 long st=cost,best=1<<30;double T=T0,al=pow(T1/T0,1000.0/M);
 for(double it=0;it<M;it+=1){if((long)it%1000==0)T*=al; int w=rn()%W,l=rn()%L,m=rn()%(L-1);if(m>=l)m++;int b=bo[w];int d=0;
  auto mv=[&](int x,int p,int q){int&a=cs[x][p],&e=cs[x][q],&h=cb[b][x][p],&k=cb[b][x][q];d-=fs[a]+fs[e]+fb[b][h]+fb[b][k];a--;e++;h--;k++;d+=fs[a]+fs[e]+fb[b][h]+fb[b][k];};
  for(int a=0;a<4;a++){mv(g[w][l][a],l,m);mv(g[w][m][a],m,l);} 
  if(d<=0||ru()<exp(-d/T)){cost+=d;for(int a=0;a<4;a++)swap(g[w][l][a],g[w][m][a]);
   if(cost<best&&T<T0*0.7){best=cost;if(c>7){FILE*o=fopen(v[7],"w");fprintf(o,"%d %d %d",n,W,nb);for(int x:B)fprintf(o," %d",x);fputs("\n",o);for(int w=0;w<W;w++){for(int l=0;l<L;l++)for(int a=0;a<4;a++)fprintf(o,"%d ",g[w][l][a]+1);fputs("\n",o);}fclose(o);}}}
  else{int z=0;(void)z;for(int a=0;a<4;a++){mv(g[w][l][a],m,l);mv(g[w][m][a],l,m);}}}
 int se=0;vector<int>be(nb);for(int x=0;x<n;x++)for(int l=0;l<L;l++){se+=pen(cs[x][l],W);for(int b=0;b<nb;b++)be[b]+=fb[b][cb[b][x][l]];}
 printf("start %ld best %ld final %ld season %d patterns",st,best,cost,se);for(int x:be)printf(" %d",x);puts("");}

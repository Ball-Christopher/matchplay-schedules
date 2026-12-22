// Anneal base weeks on 4 layers x G (z33|z9): 9 foursomes, all 16 same-layer classes once, no mixed class twice.
// Prints each hit: 36 numbers = group index of every point. usage: base36 z33|z9 seed seconds T0 T1 moves [t]
// with a 7th argument two transversal weeks (0,0,0,0) and a random (0,a,b,c) are kept free as well
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <chrono>
#include <cstring>
using namespace std; typedef unsigned long long u64;
int Z9; int A(int x,int y){return Z9?(x+y)%9:(x%3+y%3)%3+3*((x/3+y/3)%3);} int N(int x){return Z9?(9-x)%9:(3-x%3)%3+3*((3-x/3)%3);}
int id[36][36]; u64 s[2]; inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
int main(int c,char**v){Z9=v[1][1]=='9'; mt19937_64 r(atol(v[2])); s[0]=r();s[1]=r(); double sec=atof(v[3]),T0=atof(v[4]),T1=atof(v[5]); long M=atol(v[6]); bool FT=c>7;
 int pu[9],pn=0;for(int x=1;x<9;x++)if(x<N(x))pu[x]=pu[N(x)]=pn++; int mi[4][4],mn=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)mi[i][j]=mn++;
 for(int p=0;p<36;p++)for(int q=0;q<36;q++)if(p!=q){int x=p,y=q;if(x/9>y/9)swap(x,y); id[p][q]=x/9==y/9?4*(x/9)+pu[A(y%9,N(x%9))]:16+9*mi[x/9][y/9]+A(y%9,N(x%9));}
 auto t0=chrono::steady_clock::now(); long runs=0,hits=0; int f[8];
 // cost of an orbit count: mixed 0,0,1,3,.. ; pure 1,0,1,3
 int cm[2][40];for(int k=0;k<40;k++){cm[1][k]=k*(k-1)/2;cm[0][k]=k?k*(k-1)/2:1;} float ex[64];
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){runs++; int g[9][4],n[70]={0}; if(FT){int t[4];bool ok;do{t[0]=0;ok=1;for(int i=1;i<4;i++){t[i]=rn()%9;for(int j=0;j<i;j++)ok&=t[i]!=t[j];}}while(!ok);for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){n[16+9*mi[i][j]]++;n[16+9*mi[i][j]+A(t[j],N(t[i]))]++;}} int pm[36];for(int i=0;i<36;i++)pm[i]=i;for(int i=35;i;i--)swap(pm[i],pm[rn()%(i+1)]);for(int i=0;i<36;i++)g[i/4][i%4]=pm[i];
  for(int k=0;k<9;k++)for(int a=0;a<4;a++)for(int b=0;b<a;b++)n[id[g[k][a]][g[k][b]]]++; int E=0;for(int o=0;o<70;o++)E+=cm[o>=16][n[o]];
  for(long m=0;m<M&&E;m++){ if(!(m&1023)){double T=T0*pow(T1/T0,(double)m/M);for(int i=0;i<64;i++)ex[i]=exp(-i/T);}
   u64 z=rn();int k=(z&0xffff)*9>>16,l=((z>>16)&0xffff)*8>>16;if(l>=k)l++;int a=z>>32&3,b=z>>34&3;int p=g[k][a],q=g[l][b]; int d=0; int o[12],w=0;
   for(int i=0;i<4;i++){if(i!=a){int x=id[p][g[k][i]];d-=cm[x>=16][n[x]];n[x]--;d+=cm[x>=16][n[x]];o[w++]=x;}if(i!=b){int x=id[q][g[l][i]];d-=cm[x>=16][n[x]];n[x]--;d+=cm[x>=16][n[x]];o[w++]=x;}}
   int u[6],t=0;for(int i=0;i<4;i++){if(i!=a){int x=id[q][g[k][i]];d-=cm[x>=16][n[x]];n[x]++;d+=cm[x>=16][n[x]];u[t++]=x;}if(i!=b){int x=id[p][g[l][i]];d-=cm[x>=16][n[x]];n[x]++;d+=cm[x>=16][n[x]];u[t++]=x;}}
   if(d<=0||(z>>40)*(1.0f/16777216)<ex[d<63?d:63]){E+=d;g[k][a]=q;g[l][b]=p;}else{for(int i=0;i<6;i++){n[o[i]]++;n[u[i]]--;}}}
  if(!E){hits++;int L[36];for(int k=0;k<9;k++)for(int a=0;a<4;a++)L[g[k][a]]=k;for(int i=0;i<36;i++)printf("%d ",L[i]);puts("");}}
 fprintf(stderr,"%s T %.2f-%.2f M %ld runs %ld hits %ld\n",v[1],T0,T1,M,runs,hits);}

// Anneal PERFECT base weeks on 4 layers x G (z33|z9), group k on lane k: no couple class twice, and in each layer the nine
// offsets lane-bowler all differ. Same-layer classes may be missing. Transversal solutions are only counted.
// usage: perf36 z33|z9 seed seconds T moves W(weight of an offset repeat) [B: penalty target, keep same-layer classes used >= B]
// out: lane[36]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <chrono>
using namespace std; typedef unsigned long long u64;
int Z9; int A(int x,int y){return Z9?(x+y)%9:(x%3+y%3)%3+3*((x/3+y/3)%3);} int N(int x){return Z9?(9-x)%9:(3-x%3)%3+3*((3-x/3)%3);}
int id[36][36],of[36][9]; u64 s[2]; inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
int main(int c,char**v){Z9=v[1][1]=='9'; mt19937_64 r(atol(v[2])); s[0]=r();s[1]=r(); double sec=atof(v[3]),T=atof(v[4]);long M=atol(v[5]);int W=atoi(v[6]);int Bm=c>7?atoi(v[7]):0;
 int pu[9],pn=0;for(int x=1;x<9;x++)if(x<N(x))pu[x]=pu[N(x)]=pn++; int mi[4][4],mn=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)mi[i][j]=mn++;
 for(int p=0;p<36;p++){for(int l=0;l<9;l++)of[p][l]=9*(p/9)+A(l,N(p%9));for(int q=0;q<36;q++)if(p!=q){int x=p,y=q;if(x/9>y/9)swap(x,y); id[p][q]=x/9==y/9?4*(x/9)+pu[A(y%9,N(x%9))]:16+9*mi[x/9][y/9]+A(y%9,N(x%9));}}
 auto t0=chrono::steady_clock::now(); long runs=0,hits=0,tr=0,mv=0;double Eb=0; float ex[64];for(int i=0;i<64;i++)ex[i]=exp(-i/T);
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){runs++; int g[9][4],n[70]={0},f[36]={0},pc=0; int pm[36];for(int i=0;i<36;i++)pm[i]=i;for(int i=35;i;i--)swap(pm[i],pm[rn()%(i+1)]);for(int i=0;i<36;i++)g[i/4][i%4]=pm[i];
  int E=Bm; auto ad=[&](int o){int d=n[o]++;if(!d&&o<16)return pc++<Bm?-1:0;return d;};auto rm=[&](int o){int d=--n[o];if(!d&&o<16)return --pc<Bm?1:0;return -d;};
  for(int k=0;k<9;k++)for(int a=0;a<4;a++){for(int b=0;b<a;b++)E+=ad(id[g[k][a]][g[k][b]]);E+=W*f[of[g[k][a]][k]]++;}
  long m=0;int mb=E; for(;m<M&&E;m++){u64 z=rn();int k=(z&0xffff)*9>>16,l=((z>>16)&0xffff)*8>>16;if(l>=k)l++;int a=z>>32&3,b=z>>34&3;int p=g[k][a],q=g[l][b]; int d=0; int o[6],w=0,u[6],y=0;
   d-=W*--f[of[p][k]];d-=W*--f[of[q][l]];d+=W*f[of[q][k]]++;d+=W*f[of[p][l]]++;
   for(int i=0;i<4;i++){if(i!=a)d+=rm(o[w++]=id[p][g[k][i]]);if(i!=b)d+=rm(o[w++]=id[q][g[l][i]]);}
   for(int i=0;i<4;i++){if(i!=a)d+=ad(u[y++]=id[q][g[k][i]]);if(i!=b)d+=ad(u[y++]=id[p][g[l][i]]);}
   if(d<=0||(d<64&&(z>>40)*(1.0f/16777216)<ex[d])){E+=d;g[k][a]=q;g[l][b]=p;if(E<mb)mb=E;}else{for(int i=0;i<6;i++){rm(u[i]);ad(o[i]);}f[of[q][k]]--;f[of[p][l]]--;f[of[p][k]]++;f[of[q][l]]++;}}
  mv+=m;Eb+=mb;if(!E){if(!pc)tr++;else{hits++;int L[36];for(int k=0;k<9;k++)for(int a=0;a<4;a++)L[g[k][a]]=k;for(int i=0;i<36;i++)printf("%d ",L[i]);printf(" %d\n",pc);fflush(stdout);}}}
 fprintf(stderr,"%s T %.2f W %d B %d runs %ld moves %.2e mean best %.2f transversal %ld other %ld\n",v[1],T,W,Bm,runs,(double)mv,Eb/runs,tr,hits);}

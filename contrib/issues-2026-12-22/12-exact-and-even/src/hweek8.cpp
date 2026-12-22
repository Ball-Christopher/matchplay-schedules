// PERFECT 8-week patterns on 4 layers x Z3^2: two week-orbits kept by subgroups H0, H1 of order 3 (three base foursomes each)
// and two transversal weeks. No couple class twice, offsets lane-bowler all differ in each layer.
// usage: hweek8 seed seconds T moves W    out: hi lo of the 48 classes | h0 h1 | 8 x (lane p p p p) (cells 0-2, 3-5 = week-orbits; 6, 7 transversal)
#include "pool.hpp"
#include <cmath>
#include <random>
#include <chrono>
u64 s[2]; inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
int HH[4][3]={{0,1,2},{0,3,6},{0,4,8},{0,5,7}};
int main(int c,char**v){init(); mt19937_64 r(atol(v[1]));s[0]=r();s[1]=r();double sec=atof(v[2]),T=atof(v[3]);long M=atol(v[4]);int W=atoi(v[5]);int C3=0;
 vector<u128> P;if(c>99){FILE*f=fopen(v[7],"r");u64 a,b;while(fscanf(f,"%llu %llu",&a,&b)==2)P.push_back(((u128)a<<64)|b);} 
 auto mu=[&](int p){int x=p%9;x=(x%3+x/3)%3+3*(x/3);if(p>=27)x=A(x,C3);int pi[4]={1,2,0,3};return 9*pi[p/9]+x;};int mo[70];for(int o=0;o<70;o++)mo[o]=idp[mu(rp[o][0])][mu(rp[o][1])];
 int rep[4][3];for(int h=0;h<4;h++){int k=0;bool seen[9]={0};for(int x=0;x<9;x++)if(!seen[x]){rep[h][k++]=x;for(int t:HH[h])seen[A(x,t)]=1;}}
 int of[36][9];for(int p=0;p<36;p++)for(int l=0;l<9;l++)of[p][l]=9*(p/9)+S(l,p%9);
 float ex[64];for(int i=0;i<64;i++)ex[i]=exp(-i/T); auto t0=chrono::steady_clock::now(); long runs=0,hits=0,mv=0;double Eb=0; int mh[30]={0};
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){int I=P.size()?runs%P.size():0;runs++;int cy[70];memset(cy,-1,sizeof cy);if(P.size()){int nc=0;for(int o=0;o<70;o++)if(P[I]>>o&1&&cy[o]<0){int x=o;do{cy[x]=nc;x=mo[x];}while(x!=o);nc++;}}
  int h[3];for(int&x:h)x=rn()%4;h[2]=0; int g[9][4],ln[9];int n[70]={0},t[24]={0},f[36]={0},E=0;
  for(int k=6;k<8;k++){ln[k]=0;for(int a=0;a<4;a++)g[k][a]=9*a+rn()%9;} for(int j=0;j<2;j++){int q[12];for(int i=0;i<12;i++)q[i]=9*(i/3)+A(rep[h[j]][i%3],HH[h[j]][rn()%3]);for(int i=11;i;i--)swap(q[i],q[rn()%(i+1)]);for(int i=0;i<12;i++)g[3*j+i/4][i%4]=q[i];for(int a=0;a<3;a++)ln[3*j+a]=rep[h[j]][a];}
  // same coset pairs inside one foursome cannot occur (each coset once per week-orbit)
  auto ad=[&](int o){int d=n[o]++;if(d)return d;if(cy[o]>=0&&++t[cy[o]]==3)return 1;return 0;};auto rm=[&](int o){int d=--n[o];if(d)return -d;if(cy[o]>=0&&t[cy[o]]--==3)return -1;return 0;};
  auto rem=[&](int k,int a){int p=g[k][a];int d=-W*--f[of[p][ln[k]]];for(int i=0;i<4;i++)if(i!=a)d+=rm(idp[p][g[k][i]]);return d;};
  auto ins=[&](int k,int a,int p){g[k][a]=p;int d=W*f[of[p][ln[k]]]++;for(int i=0;i<4;i++)if(i!=a)d+=ad(idp[p][g[k][i]]);return d;};
  for(int k=0;k<8;k++)for(int a=0;a<4;a++){E+=W*f[of[g[k][a]][ln[k]]]++;for(int b=0;b<a;b++)E+=ad(idp[g[k][a]][g[k][b]]);}
  long m=0;int mb=E;for(;m<M&&E;m++){u64 z=rn();int k=z&7,j=k/3,a=z>>3&3;z>>=32; if(k>5){int p=g[k][a],q=9*a+((z&0xff)*9>>8);if(q==p)continue;int d=rem(k,a)+ins(k,a,q);if(d<=0||(d<64&&(z>>8)*(1.0f/16777216)<ex[d]))E+=d;else{rem(k,a);ins(k,a,p);}if(E<mb)mb=E;continue;}
   if(z&1){int p=g[k][a];int q=p/9*9+A(p%9,HH[h[j]][1+(z>>1&1)]);int d=rem(k,a)+ins(k,a,q);if(d<=0||(d<64&&(z>>8)*(1.0f/16777216)<ex[d])){E+=d;}else{rem(k,a);ins(k,a,p);}}
   else{int l=3*j+(z>>1&3)%3,b=z>>3&3;if(l==k)continue;int p=g[k][a],q=g[l][b];int d=rem(k,a)+rem(l,b);d+=ins(k,a,q)+ins(l,b,p);if(d<=0||(d<64&&(z>>8)*(1.0f/16777216)<ex[d]))E+=d;else{rem(k,a);rem(l,b);ins(k,a,p);ins(l,b,q);}}
   if(E<mb)mb=E;}
  mv+=m;Eb+=mb;mh[min(mb,29)]++;if(!E){hits++;u128 C=0;for(int o=0;o<70;o++)if(n[o])C|=bit(o);printf("%llu %llu %d %d",(u64)(C>>64),(u64)C,h[0],h[1]);for(int k=0;k<8;k++){printf(" %d",ln[k]);for(int a=0;a<4;a++)printf(" %d",g[k][a]);}puts("");fflush(stdout);}}
 fprintf(stderr,"T %.2f W %d runs %ld moves %.2e mean best %.2f hits %ld | best hist",T,W,runs,(double)mv,Eb/runs,hits);for(int i=0;i<8;i++)fprintf(stderr," %d",mh[i]);fprintf(stderr,"\n");}

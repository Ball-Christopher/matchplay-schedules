// Names for round 2 of a two-round file: bowlers renamed by sg, lane pairs by pi, so that both rounds together are exact and at most `rep` groups come back.
// stdin: v k W2 lo hi rep, then round 1 weeks (r x v), round 2 weeks (r x v), 0-based. args: seed restarts moves T0 . Prints "cost off rep stays couples | sg | pi" for exact results.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <cstring>
using namespace std; typedef unsigned long long u64;u64 s_[2];inline u64 rn(){u64 a=s_[0],b=s_[1];s_[0]=b;a^=a<<23;s_[1]=a^b^(a>>17)^(b>>26);return s_[1]+b;}inline int R(int n){return (rn()>>32)*n>>32;}
int v,k,r,lo,hi,rep,A[40][44],B[40][44],ca[44][16],cb[44][16],lastl[44],firstl[44],sg[44],pi_[16],L;bool G1[44][44][44],same1[44][44];
int off,rp,st,co; // full evaluation is cheap enough (about 1 us)
double cost(){off=rp=st=co=0;for(int p=0;p<v;p++){int q=sg[p];for(int l=0;l<L;l++){int s=ca[q][pi_[l]]+cb[p][l];off+=max(0,lo-s)+max(0,s-hi);}st+=pi_[firstl[p]]==lastl[q];}
 for(int w=0;w<r;w++)for(int i=0;i<v;i+=k)rp+=G1[sg[B[w][i]]][sg[B[w][i+1]]][sg[B[w][i+2]]];
 for(int i=0;i<v;i+=k)for(int a=0;a<k;a++)for(int b=a+1;b<k;b++)co+=same1[sg[B[0][i+a]]][sg[B[0][i+b]]];
 return 3*off+6*max(0,rp-rep)+1.*st+1.5*co;}
int main(int c,char**a){if(scanf("%d%d%d%d%d%d",&v,&k,&r,&lo,&hi,&rep)!=6)return 1;L=v/k;for(int w=0;w<r;w++)for(int i=0;i<v;i++)if(scanf("%d",&A[w][i])!=1)return 1;for(int w=0;w<r;w++)for(int i=0;i<v;i++)if(scanf("%d",&B[w][i])!=1)return 1;
 s_[0]=atoi(a[1])*0x9E3779B97F4A7C15ull+1;s_[1]=77;for(int i=0;i<20;i++)rn();
 for(int w=0;w<r;w++)for(int i=0;i<v;i++){ca[A[w][i]][i/k]++;cb[B[w][i]][i/k]++;if(w==r-1)lastl[A[w][i]]=i/k;if(!w)firstl[B[w][i]]=i/k;}
 for(int w=0;w<r;w++)for(int i=0;i<v;i+=k){int*g=A[w]+i;int q[3]={0,1,2};do G1[g[q[0]]][g[q[1]]][g[q[2]]]=1;while(next_permutation(q,q+3));}
 for(int i=0;i<v;i+=k)for(int x=0;x<k;x++)for(int y=0;y<k;y++)same1[A[r-1][i+x]][A[r-1][i+y]]=1;
 int rs=atoi(a[2]);double N=atof(a[3]),T0=atof(a[4]);
 for(int z=0;z<rs;z++){for(int i=0;i<v;i++)sg[i]=i;for(int i=0;i<L;i++)pi_[i]=i;for(int i=v-1;i>0;i--)swap(sg[i],sg[R(i+1)]);double e=cost();
  for(double it=0;it<N;it++){double T=T0*pow(.15/T0,it/N);bool ln=R(8)==0;int*q=ln?pi_:sg;int n=ln?L:v;int i=R(n),j=R(n-1);if(j>=i)j++;swap(q[i],q[j]);double f=cost();if(f<=e||(rn()>>11)*0x1p-53<exp((e-f)/T))e=f;else swap(q[i],q[j]);}
  e=cost();fprintf(stderr,"%d %d %d %d\n",off,rp,st,co);if(!off&&rp<=rep){printf("%.1f |",e);for(int i=0;i<v;i++)printf(" %d",sg[i]);printf(" |");for(int i=0;i<L;i++)printf(" %d",pi_[i]);puts("");fflush(stdout);}}}

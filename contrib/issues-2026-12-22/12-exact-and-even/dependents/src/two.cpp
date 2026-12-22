// Round 2 = round 1 with weeks reversed (or not), bowlers renamed by any permutation and lane pairs renamed.
// Inside round 2 same-lane weeks, couples in consecutive weeks, spreads and visits off per pattern are then those of round 1.
// Annealing on the two renamings for the rest: see the cost list. usage: two V TAIL HEAD REV SEED MOVES < weeks-with-seats
// TAIL/HEAD: weeks of round 1 / round 2 that share a pattern at the join (0 0: none; then only weeks T,T+1 are compared).
// out: cost parts, then round 2 in lane order
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <random>
#include <algorithm>
#include <unordered_set>
using namespace std;typedef unsigned long long u64;
int V,L,T,TA,HE,W1[40][40],W2[40][40],pi_[40],sg[9],miss[41],cnt1[41][9],s1[41];signed char at1[40][41];bool tail[41][41];unordered_set<u64> F;
u64 key(int*g){u64 k=0;for(int i=0;i<4;i++)k|=1ull<<g[i];return k;}
enum{SEAS,CLASH,LANE,POS,REP,GAP4,GAP3,WALK,N};double wt[N]={30,20,20,20,20,30,.5,.1};
void eval(int*o){memset(o,0,N*sizeof(int));static signed char at[40][41];
 for(int w=0;w<T;w++)for(int l=0;l<L;l++){int g[4];for(int q=0;q<4;q++){g[q]=pi_[W2[w][4*l+q]];at[w][g[q]]=sg[l];}
   if(F.count(key(g)))o[REP]++;
   if(w<HE)for(int a=0;a<4;a++)for(int b=0;b<a;b++)o[CLASH]+=tail[g[a]][g[b]];
   if(!w){int m=0;for(int q=0;q<4;q++)m|=1<<miss[g[q]];o[POS]+=4-__builtin_popcount(m);}}
 for(int p=1;p<=V;p++){int c[9];memcpy(c,cnt1[p],sizeof c);int pr=at1[T-1][p];
  for(int w=0;w<HE;w++)for(int k=T-TA;k<T;k++)o[LANE]+=at1[k][p]==at[w][p];
  for(int w=0;w<T;w++){int x=at[w][p];c[x]++;o[WALK]+=abs(x-pr);pr=x;int lo=99,hi=0;for(int l=0;l<L;l++)lo=min(lo,c[l]),hi=max(hi,c[l]);o[GAP4]+=hi-lo>3;o[GAP3]+=hi-lo>2;}
  int lo=99,hi=0;for(int l=0;l<L;l++)lo=min(lo,c[l]),hi=max(hi,c[l]);o[SEAS]+=hi-lo>1;}}
int main(int c,char**v){V=atoi(v[1]);L=V/4;T=V-1;TA=max(1,atoi(v[2]));HE=max(1,atoi(v[3]));int rev=atoi(v[4]);mt19937_64 r(atoi(v[5]));long M=atol(v[6]);
 int seat[41]={0};for(int w=0;w<T;w++)for(int i=0;i<V;i++){if(scanf("%d",&W1[w][i])!=1)return 1;int p=W1[w][i];at1[w][p]=i/4;cnt1[p][i/4]++;if(w>=T/4*4)seat[p]|=1<<(i%4);}
 for(int p=1;p<=V;p++){if(__builtin_popcount(seat[p])!=3)return 2;miss[p]=__builtin_ctz(15&~seat[p]);}
 for(int w=0;w<T;w++)for(int l=0;l<L;l++){F.insert(key(W1[w]+4*l));if(w>=T-TA)for(int a=0;a<4;a++)for(int b=0;b<4;b++)tail[W1[w][4*l+a]][W1[w][4*l+b]]=1;}
 for(int w=0;w<T;w++)memcpy(W2[w],W1[rev?T-1-w:w],sizeof W2[w]);
 for(int i=1;i<=V;i++)pi_[i]=i;shuffle(pi_+1,pi_+V+1,r);for(int i=0;i<L;i++)sg[i]=i;shuffle(sg,sg+L,r);
 int o[N],n[N],b[N],bp[40],bs[9];auto C=[&](int*o){double s=0;for(int i=0;i<N;i++)s+=wt[i]*o[i];return s;};eval(o);double cur=C(o),best=1e9;uniform_real_distribution<double>U(0,1);
 for(long i=0;i<M;i++){double t=20*pow(.05/20,double(i)/M);bool s=r()%12==0;int*A=s?sg:pi_+1;int m=s?L:V,x=r()%m,y=r()%m;if(x==y)continue;swap(A[x],A[y]);eval(n);double d=C(n);
  if(d<=cur||U(r)<exp((cur-d)/t)){cur=d;memcpy(o,n,sizeof o);if(d<best){best=d;memcpy(b,n,sizeof b);memcpy(bp,pi_,sizeof bp);memcpy(bs,sg,sizeof bs);}}else swap(A[x],A[y]);}
 for(int i=0;i<N;i++)printf("%d ",b[i]);int iv[9];for(int l=0;l<L;l++)iv[bs[l]]=l;for(int w=0;w<T;w++)for(int l=0;l<L;l++)for(int q=0;q<4;q++)printf(" %d",bp[W2[w][4*iv[l]+q]]);puts("");}

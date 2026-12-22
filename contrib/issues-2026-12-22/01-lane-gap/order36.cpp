// Anneal the order of 35 fixed weeks (groups and lanes fixed). Cost = bowler-weeks at lane gap >= 3 + couples-weeks breaking spread 2
// (a couple on 3 while another is on 0). stdin: rounds of 35 weeks x 36 seats (0-based). args: seed moves(millions) T0 T1 restarts
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <vector>
using namespace std; typedef uint64_t u; const int B=35; struct Wk{u v[9],m[10];}; const u A=(1ull<<36)-1;
int eval(const Wk*W,const int*o,int cut){ u c[6][9]={},m[3][10]={}; int cost=0; u full[10];for(int i=0;i<10;i++)full[i]=i<9?~0ull:(1ull<<54)-1;
  for(int t=0;t<B-1;t++){const Wk&w=W[o[t]];
    for(int l=0;l<9;l++){u q=w.v[l];for(int h=0;h<6&&q;h++){u n=c[h][l]&q;c[h][l]|=q;q=n;}}
    u z[4],b[6];for(int h=0;h<4;h++){z[h]=0;for(int l=0;l<9;l++)z[h]|=~c[h][l];z[h]&=A;} for(int h=2;h<6;h++){b[h]=0;for(int l=0;l<9;l++)b[h]|=c[h][l];}
    cost+=__builtin_popcountll(b[2]&z[0]|b[3]&z[1]|b[4]&z[2]|b[5]&z[3]);
    int n3=0,n0=0;for(int i=0;i<10;i++){u q=w.m[i];m[2][i]|=m[1][i]&q;m[1][i]|=m[0][i]&q;m[0][i]|=q;n3+=__builtin_popcountll(m[2][i]);n0+=__builtin_popcountll(full[i]&~m[0][i]);}
    cost+=min(n3,n0); if(cost>cut)return cost;}
  return cost;}
int main(int c,char**v){mt19937_64 r(atoll(v[1]));long M=atof(v[2])*1e6;double T0=atof(v[3]),T1=atof(v[4]);int R=atoi(v[5]);
  vector<vector<Wk>> D;int id[36][36],n=0;for(int i=0;i<36;i++)for(int j=i+1;j<36;j++)id[i][j]=n++;
  for(;;){vector<Wk> d(B);memset(d.data(),0,sizeof(Wk)*B);bool ok=true;for(int t=0;t<B&&ok;t++)for(int l=0;l<9&&ok;l++){int g[4];for(int q=0;q<4;q++)if(scanf("%d",g+q)!=1){ok=false;break;}if(!ok)break;for(int q=0;q<4;q++){d[t].v[l]|=1ull<<g[q];for(int k=0;k<q;k++){int e=id[min(g[q],g[k])][max(g[q],g[k])];d[t].m[e/64]|=1ull<<(e%64);}}}if(!ok)break;D.push_back(d);}
  uniform_real_distribution<double> U(0,1);
  for(int rr=0;rr<R;rr++){int di=rr%D.size();const Wk*W=D[di].data();int o[B],q[B];for(int i=0;i<B;i++)o[i]=i;if(rr>=(int)D.size())shuffle(o,o+B,r);
    int C=eval(W,o,1e9),s=C,best=C,bo[B];memcpy(bo,o,sizeof o);
    for(long m=0;m<M&&C;m++){double T=T0*pow(T1/T0,(double)m/M);memcpy(q,o,sizeof o);int a=r()%B,b=r()%B;if(a==b)continue;int k=r()%4;
      if(k<2)swap(q[a],q[b]);else if(k==2){int x=q[a];if(a<b)memmove(q+a,q+a+1,(b-a)*4);else memmove(q+b+1,q+b,(a-b)*4);q[b]=x;}else reverse(q+min(a,b),q+max(a,b)+1);
      int cut=C-(int)floor(T*log(U(r)+1e-300));int N=eval(W,q,cut);if(N<=cut){memcpy(o,q,sizeof o);C=N;if(C<best){best=C;memcpy(bo,o,sizeof o);}}}
    printf("%s design %d start %d best %d order",best?"run":"ZERO",di,s,best);for(int i=0;i<B;i++)printf(" %d",bo[i]);puts("");fflush(stdout);}}

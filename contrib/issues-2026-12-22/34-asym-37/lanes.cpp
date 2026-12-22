/* Lanes and week order for fixed weekly groups of doubles and fours. Anneals visits outside floor/ceil of W/L (heavy) plus
   bowlers on the same lane pair two weeks running; moves: swap two cells in a week, move or swap doubles between cells
   (at most two doubles a cell), swap two weeks. Then the exact best week order for the final lanes by a DP over subsets of weeks.
   usage: lanes L maxwraps seconds seed out Msteps T0 T1 weight < weeks   (W, then per week: count, then "k p.."); prints order and cell of each group */
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <ctime>
#include <cstdint>
#include <vector>
#include <algorithm>
typedef uint64_t u64;using namespace std;static u64 s0,s1;static u64 rn(){u64 a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
int W,L,V,lo,hi,c[41][16],sl[16][16][2],ord_[16];struct Gp{int k,p[4];};vector<Gp> g[16];u64 m[16][16];
static int pen(int x){return x<lo?lo-x:x>hi?x-hi:0;}
static int mv(int w,int i,int l,int d){if(i<0)return 0;int e=0;for(int k=0;k<g[w][i].k;k++){int&q=c[g[w][i].p[k]][l];e-=pen(q);q+=d;e+=pen(q);}return e;}
static u64 ms(int w,int l){u64 z=0;for(int h=0;h<2;h++){int i=sl[w][l][h];if(i>=0)for(int k=0;k<g[w][i].k;k++)z|=1ULL<<g[w][i].p[k];}return z;}
static int st(int a,int b){int s=0;for(int l=0;l<L;l++)s+=__builtin_popcountll(m[a][l]&m[b][l]);return s;}
int main(int a,char**v){L=atoi(v[1]);int K=atoi(v[2]);double lim=atof(v[3]);s0=atol(v[4])*7919+3;s1=s0^88172645463325252ULL;for(int i=0;i<20;i++)rn();
  if(scanf("%d",&W)!=1)return 2;for(int w=0;w<W;w++){int n;scanf("%d",&n);g[w].resize(n);for(auto&x:g[w]){scanf("%d",&x.k);for(int i=0;i<x.k;i++){scanf("%d",&x.p[i]);V=max(V,x.p[i]);}}}
  lo=W/L;hi=(W+L-1)/L;int bestc=1<<30,runs=0;clock_t t0=clock();long N=atof(v[6])*1e6;const double TA=atof(v[7]),TB=atof(v[8]),XW=atof(v[9]);
  while((double)(clock()-t0)/CLOCKS_PER_SEC<lim&&bestc>0){runs++;memset(c,0,sizeof c);memset(sl,-1,sizeof sl);int wr=0;
    for(int w=0;w<W;w++){ord_[w]=w;int l=0,ex=max(0,(int)g[w].size()-L);wr+=ex;for(int i=0;i<(int)g[w].size();i++)if(g[w][i].k>2)sl[w][l++][0]=i;int h=-1;for(int i=0;i<(int)g[w].size();i++)if(g[w][i].k==2){if(h>=0){sl[w][h][1]=i;h=-1;continue;}sl[w][l][0]=i;if(ex){ex--;h=l;}l++;}if(l>L||h>=0||ex)return 3;}
    if(wr>K)return 3;int E=0,S=0;for(int p=1;p<=V;p++)E+=L*pen(0);for(int w=0;w<W;w++)for(int l=0;l<L;l++){for(int h=0;h<2;h++)E+=mv(w,sl[w][l][h],l,1);m[w][l]=ms(w,l);}
    for(int t=1;t<W;t++)S+=st(t-1,t);double T=TA,al=pow(TB/TA,1000./N);const double X=XW;
    for(long it=0;it<N&&(E||S);it++){if(it%1000==0)T*=al;
      if(rn()%50==0){int x=rn()%W,y=rn()%W;if(x==y)continue;swap(ord_[x],ord_[y]);int s=0;for(int t=1;t<W;t++)s+=st(ord_[t-1],ord_[t]);if(s<=S||(rn()>>11)*0x1p-53<exp((S-s)/T))S=s;else swap(ord_[x],ord_[y]);continue;}
      int t=rn()%W,w=ord_[t],l=rn()%L,k=rn()%L;if(l==k)continue;int A[2]={sl[w][l][0],sl[w][l][1]},B[2]={sl[w][k][0],sl[w][k][1]},x[2]={B[0],B[1]},y[2]={A[0],A[1]},dw=0;
      if(rn()&1){if((A[0]>=0&&g[w][A[0]].k>2)||(B[0]>=0&&g[w][B[0]].k>2))continue;x[0]=A[0];x[1]=A[1];y[0]=B[0];y[1]=B[1];swap(x[rn()&1],y[rn()&1]);if(x[0]<0)swap(x[0],x[1]);if(y[0]<0)swap(y[0],y[1]);dw=(x[1]>=0)+(y[1]>=0)-(A[1]>=0)-(B[1]>=0);if(wr+dw>K)continue;}
      int e=0,s=0;u64 ml=m[w][l],mk=m[w][k];for(int h=0;h<2;h++)e+=mv(w,A[h],l,-1)+mv(w,B[h],k,-1);for(int h=0;h<2;h++)e+=mv(w,x[h],l,1)+mv(w,y[h],k,1);
      sl[w][l][0]=x[0];sl[w][l][1]=x[1];sl[w][k][0]=y[0];sl[w][k][1]=y[1];u64 nl=ms(w,l),nk=ms(w,k);
      for(int d=-1;d<2;d+=2)if(t+d>=0&&t+d<W){int u=ord_[t+d];s+=__builtin_popcountll(nl&m[u][l])+__builtin_popcountll(nk&m[u][k])-__builtin_popcountll(ml&m[u][l])-__builtin_popcountll(mk&m[u][k]);}
      double D=X*e+s;if(D<=0||(rn()>>11)*0x1p-53<exp(-D/T)){E+=e;S+=s;wr+=dw;m[w][l]=nl;m[w][k]=nk;}
      else{for(int h=0;h<2;h++){mv(w,x[h],l,-1);mv(w,y[h],k,-1);}for(int h=0;h<2;h++){mv(w,A[h],l,1);mv(w,B[h],k,1);}sl[w][l][0]=A[0];sl[w][l][1]=A[1];sl[w][k][0]=B[0];sl[w][k][1]=B[1];}}
    /* exact week order for these lanes */
    vector<int> f(W<<W,1<<29),pr(W<<W,-1);for(int w=0;w<W;w++)f[(1<<w)*W+w]=0;for(int q=1;q<1<<W;q++)for(int w=0;w<W;w++)if(f[q*W+w]<1<<29)for(int u=0;u<W;u++)if(!(q>>u&1)){int z=f[q*W+w]+st(w,u);int&r=f[(q|1<<u)*W+u];if(z<r){r=z;pr[(q|1<<u)*W+u]=w;}}
    int q=(1<<W)-1,w=0;for(int u=0;u<W;u++)if(f[q*W+u]<f[q*W+w])w=u;int S2=f[q*W+w];int o[16];for(int t=W-1;t>=0;t--){o[t]=w;int pw=pr[q*W+w];q&=~(1<<w);w=pw;}
    fprintf(stderr,"run %d: visits out %d, same lane %d, after exact order %d, wraps %d\n",runs,E,S,S2,wr);
    if(E*1000+S2<bestc){bestc=E*1000+S2;FILE*fo=fopen(v[5],"w");for(int t=0;t<W;t++){fprintf(fo,"%d",o[t]);for(int i=0;i<(int)g[o[t]].size();i++)for(int l=0;l<L;l++)if(sl[o[t]][l][0]==i||sl[o[t]][l][1]==i)fprintf(fo," %d",l);fprintf(fo,"\n");}fclose(fo);}
  }
  return bestc>=1000;}

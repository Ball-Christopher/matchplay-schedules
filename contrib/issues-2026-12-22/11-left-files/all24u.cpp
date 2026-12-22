/* 24 in 8 weeks (0/1/7, uniform weeks) on 8 lane pairs: every lane layout that gives at least K bowlers exact lanes (each lane pair once),
   for one of the three possible sets of groups. A set T of K bowlers up to symmetry; for each lane pair every way to show each of T once;
   then disjoint choices for the 8 lane pairs using every four that holds one of T. Fours with none of T go to any free lane pair of their week.
   For each layout: bowlers off, visits out, most visits, and the fewest same-lane moves over all orders of the weeks (dynamic programme).
   stdin: 7 weeks of 6 fours, 8 trios (numbers 1-24), number of symmetries, symmetries as lists 0-23.   usage: all24u K [outfile] */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <map>
#include <array>
#include <cstring>
#include <algorithm>
using namespace std;typedef uint64_t U;typedef uint32_t W;
static W q[7][6],tr[8];static vector<array<int,24>> S;static int K;static W T;static vector<U> C[8];static U need;static long sols=0,cols=0,lay=0;
static int lane[8][24];static map<array<int,4>,long> H;static map<array<int,4>,array<int,58>> ex;static map<array<int,4>,array<int,8>> eo;
static void col(int l,int w,W cov,U m){if((cov&T)==T){C[l].push_back(m);/* later weeks could add only fours missing T, handled as free */return;}if(w==7)return;col(l,w+1,cov,m);for(int g=0;g<6;g++){W h=q[w][g]&T;if(h&&!(h&cov))col(l,w+1,cov|h,m|1ULL<<(w*6+g));}}
static int at[42];
static void score(){lay++;static int L[8][24];for(int l=0;l<8;l++)for(int p=0;p<24;p++)if(tr[l]>>p&1)L[7][p]=l;for(int w=0;w<7;w++)for(int g=0;g<6;g++)for(W b=q[w][g];b;b&=b-1)L[w][__builtin_ctz(b)]=at[w*6+g];
 int off=0,out=0,mx=0;for(int p=0;p<24;p++){int c[8]={0};for(int w=0;w<8;w++)c[L[w][p]]++;int e=0;for(int x:c){e+=abs(x-1);mx=max(mx,x);}off+=e>0;out+=e;}
 int sm[8][8];for(int a=0;a<8;a++)for(int b=0;b<8;b++){sm[a][b]=0;for(int p=0;p<24;p++)sm[a][b]+=L[a][p]==L[b][p];}
 static int f[256][8],pr[256][8];memset(f,63,sizeof f);for(int i=0;i<8;i++)f[1<<i][i]=0;for(int m=1;m<256;m++)for(int i=0;i<8;i++)if(m>>i&1&&f[m][i]<999)for(int j=0;j<8;j++)if(!(m>>j&1)&&f[m][i]+sm[i][j]<f[m|1<<j][j])f[m|1<<j][j]=f[m][i]+sm[i][j],pr[m|1<<j][j]=i;
 int b=0;for(int i=1;i<8;i++)if(f[255][i]<f[255][b])b=i;array<int,4> k={off,out,f[255][b],mx};if(!H[k]++){array<int,58> e{};for(int i=0;i<42;i++)e[i]=at[i];ex[k]=e;array<int,8> o;int m=255,x=b;for(int i=7;i>=0;i--){o[i]=x;int y=pr[m][x];m^=1<<x;x=y;}eo[k]=o;}}
static vector<int> fr;static void freeq(size_t i,int used[7]){if(i==fr.size()){score();return;}int w=fr[i]/6;for(int l=0;l<8;l++)if(!(used[w]>>l&1)){used[w]|=1<<l;at[fr[i]]=l;freeq(i+1,used);used[w]^=1<<l;}}
static void dfs(int left,U u,vector<U>*A,int av){if(!left){if(u!=need)return;sols++;int used[7]={0};for(int i=0;i<42;i++)if(need>>i&1)used[i/6]|=1<<at[i];freeq(0,used);return;}
 int b=-1;for(int i=0;i<8;i++)if(av>>i&1&&(b<0||A[i].size()<A[b].size()))b=i;for(U m:A[b]){vector<U> N[8];U can=u|m;bool ok=true;for(int i=0;i<8&&ok;i++)if(av>>i&1&&i!=b){for(U x:A[i])if(!(x&m)){N[i].push_back(x);can|=x;}ok=!N[i].empty();}if(!ok||can!=need)continue;for(U x=m;x;x&=x-1)at[__builtin_ctzll(x)]=b;dfs(left-1,u|m,N,av^(1<<b));}}
int main(int c,char**v){K=atoi(v[1]);auto rd=[&](int n){W m=0;int x;while(n--){if(scanf("%d",&x)!=1)exit(1);m|=1u<<(x-1);}return m;};for(auto&w:q)for(W&g:w)g=rd(4);for(W&t:tr)t=rd(3);int n;if(scanf("%d",&n)!=1)return 1;S.resize(n);for(auto&a:S)for(int&x:a)if(scanf("%d",&x)!=1)return 1;
 vector<uint8_t> P(1<<24);for(int l=0;l<8;l++){auto rec=[&](auto&&self,int w,W o,W t)->void{if(__builtin_popcount(t)>24-K)return;if(w==7){W e=o&~t;if(__builtin_popcount(e)>=K)P[e]|=1<<l;return;}self(self,w+1,o,t);for(int g=0;g<6;g++)self(self,w+1,o|q[w][g],t|(o&q[w][g]));};rec(rec,0,tr[l],0);}
 for(int b=0;b<24;b++)for(W m=0;m<(1u<<24);m++)if(!(m>>b&1))P[m]|=P[m|1u<<b];
 long tg=0,orb=0,good=0;for(T=0;T<(1u<<24);T++){if(P[T]!=255||__builtin_popcount(T)!=K)continue;tg++;bool least=true;for(auto&a:S){W im=0;for(W b=T;b;b&=b-1)im|=1u<<a[__builtin_ctz(b)];if(im<T){least=false;break;}}if(!least)continue;orb++;
  need=0;fr.clear();for(int i=0;i<42;i++)if(q[i/6][i%6]&T)need|=1ULL<<i;else fr.push_back(i);for(int l=0;l<8;l++){C[l].clear();col(l,0,tr[l]&T,0);cols+=C[l].size();}long s0=sols;dfs(8,0,C,255);good+=sols>s0;}
 printf("K %d: sets %ld, up to symmetry %ld, with a layout %ld; lane choices %ld; covers %ld; layouts %ld\n",K,tg,orb,good,cols,sols,lay);
 FILE*h=c>2?fopen(v[2],"w"):0;for(auto&[k,x]:H){bool dom=false;for(auto&[j,y]:H)if(j!=k&&j[0]<=k[0]&&j[1]<=k[1]&&j[2]<=k[2]&&j[3]<=k[3])dom=true;if(!dom||H.size()<12)printf("  off %d out %d same-lane %d most %d: %ld layouts%s\n",k[0],k[1],k[2],k[3],x,dom?"":"  *");if(!dom&&h){fprintf(h,"%d %d %d %d ",k[0],k[1],k[2],k[3]);for(int i=0;i<42;i++)fprintf(h," %d",ex[k][i]);for(int i:eo[k])fprintf(h," %d",i);fputs("\n",h);}}}

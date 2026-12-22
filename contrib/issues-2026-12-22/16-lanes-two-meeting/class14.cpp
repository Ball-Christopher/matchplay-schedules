/* All one-meeting rounds for 14 bowlers with given nights in 2s/3s/4s: nB bowlers of class B (slots 0..nB-1), the rest class A. Complete search.
   Weeks are filled one at a time; the lowest free bowler picks a group among bowlers still unmet (14-bit masks). First weeks are taken once per
   isomorphism type, pairs of weeks once per canonical intersection matrix, and equal later weeks in increasing order.
   usage: class14 weeks nB  B2 B3 B4  A2 A3 A4 [solutions.txt]  -> every week-shape set, nodes, rounds found, and rounds where two B share a 2 */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <set>
#include <algorithm>
#include <ctime>
#include <cstdint>
using namespace std; typedef uint16_t M;
int W,nB,mb[5],ma[5];struct Sh{int c[5];};vector<Sh> sh;M un[14];int8_t need[14][5];M grp[6][7];int ng[6];int shp[6];long nodes;long sols,share;set<vector<int>> seen2;int lvl;FILE*fo;
static vector<vector<M>> *out;int depthStop;
void week(int w,int*cnt,M fr,int k);
void done(int w);
static inline void put(M g,int s,int d){M r=g;while(r){int b=__builtin_ctz(r);r&=r-1;un[b]^=g&~(1<<b);need[b][s]+=d;}}
void grow(int w,int*cnt,M fr,int k,M g,M cand,int left,int s){if(!left){nodes++;put(g,s,-1);cnt[s]--;grp[w][k]=g;week(w,cnt,fr&~g,k+1);cnt[s]++;put(g,s,1);return;}
  if(__builtin_popcount(cand)<left)return;for(M r=cand;r;r&=r-1){int b=__builtin_ctz(r);M hi=cand&~((2<<b)-1);grow(w,cnt,fr,k,g|1<<b,hi&un[b],left-1,s);}}
void week(int w,int*cnt,M fr,int k){if(!fr){ng[w]=k;done(w);return;}int b=__builtin_ctz(fr);for(int s=4;s>=2;s--)if(cnt[s]&&need[b][s]){M c=0,r=fr&un[b];while(r){int x=__builtin_ctz(r);r&=r-1;if(need[x][s])c|=1<<x;}grow(w,cnt,fr,k,1<<b,c,s-1,s);}}
static int col(M g){return __builtin_popcount(g&((1<<nB)-1));}
vector<int> canon2(){ /* weeks 0 and 1: matrix of intersections, minimum over row orders, columns sorted */
  int K=ng[0],L=ng[1];vector<int> r(K);for(int i=0;i<K;i++)r[i]=i;auto kr=[&](int i){return __builtin_popcount(grp[0][i])*20+col(grp[0][i]);};sort(r.begin(),r.end(),[&](int a,int b){return kr(a)<kr(b)||(kr(a)==kr(b)&&a<b);});vector<int> best;
  vector<int> base;for(int i:r)base.push_back(kr(i));sort(r.begin(),r.end(),[&](int a,int b){return kr(a)*100+a<kr(b)*100+b;});
  auto next=[&]{ /* next permutation within equal keys */int e=K;while(e>0){int b=e-1;while(b>0&&base[b-1]==base[e-1])b--;if(next_permutation(r.begin()+b,r.begin()+e))return true;e=b;}return false;};
  do{vector<int> c;for(int j=0;j<L;j++){int x=__builtin_popcount(grp[1][j]);for(int i=0;i<K;i++){M z=grp[0][r[i]]&grp[1][j];x=x*3+(z?1+col(z):0);}c.push_back(x);}sort(c.begin(),c.end());if(best.empty()||c<best)best=c;}while(next());
  best.insert(best.end(),base.begin(),base.end());return best;}
bool same(int a,int b){return shp[a]==shp[b];}
void done(int w){
  if(w==0){vector<int> k={-1};for(int i=0;i<ng[0];i++)k.push_back(__builtin_popcount(grp[0][i])*20+col(grp[0][i]));sort(k.begin()+1,k.end());if(!seen2.insert(k).second)return;}
  else if(w==1){if(!seen2.insert(canon2()).second)return;}
  else if(w>2&&same(w,w-1)){for(int i=0;;i++){if(i==ng[w])return;if(grp[w][i]!=grp[w-1][i]){if(grp[w][i]<grp[w-1][i])return;break;}}}
  if(w+1==W){sols++;bool b=false;for(int x=0;x<W;x++)for(int i=0;i<ng[x];i++)b|=__builtin_popcount(grp[x][i])==2&&col(grp[x][i])==2;share+=b;if(fo&&sols<=400){for(int x=0;x<W;x++){for(int i=0;i<ng[x];i++){for(int p=0;p<14;p++)if(grp[x][i]>>p&1)fprintf(fo,"%d ",p+1);fprintf(fo,",");}fprintf(fo,";");}fprintf(fo,"\n");}return;}
  int c[5];memcpy(c,sh[shp[w+1]].c,sizeof c);week(w+1,c,(1<<14)-1,0);}
int main(int ac,char**av){W=atoi(av[1]);nB=atoi(av[2]);for(int s=2;s<5;s++)mb[s]=atoi(av[1+s]),ma[s]=atoi(av[4+s]);fo=ac>9?fopen(av[9],"w"):0;int T[5];for(int s=2;s<5;s++){T[s]=nB*mb[s]+(14-nB)*ma[s];if(T[s]%s){printf("sizes do not divide\n");return 0;}T[s]/=s;}
  for(int d=3;d>=0;d--)for(int c=4;c>=0;c--){int a=14-4*d-3*c;if(a<0||a%2)continue;if(d+c+(a/2+1)/2>4)continue;sh.push_back({{0,0,a/2,c,d}});}
  printf("totals 2s %d 3s %d 4s %d\n",T[2],T[3],T[4]);vector<vector<int>> X;vector<int> c;struct R{static void go(int i,int*T,vector<int>&c,vector<vector<int>>&X){if((int)c.size()==W){if(!T[2]&&!T[3]&&!T[4])X.push_back(c);return;}for(;i<(int)sh.size();i++){bool ok=true;for(int s=2;s<5;s++)ok&=T[s]>=sh[i].c[s];if(!ok)continue;for(int s=2;s<5;s++)T[s]-=sh[i].c[s];c.push_back(i);go(i,T,c,X);c.pop_back();for(int s=2;s<5;s++)T[s]+=sh[i].c[s];}}};R::go(0,T,c,X);
  long all=0;for(auto&x:X){for(int w=0;w<W;w++)shp[w]=x[w];for(int b=0;b<14;b++){un[b]=((1<<14)-1)&~(1<<b);for(int s=2;s<5;s++)need[b][s]=b<nB?mb[s]:ma[s];}nodes=sols=share=0;seen2.clear();clock_t t=clock();int k[5];memcpy(k,sh[shp[0]].c,sizeof k);week(0,k,(1<<14)-1,0);
    for(int w=0;w<W;w++)printf("%d%d%d ",sh[x[w]].c[2],sh[x[w]].c[3],sh[x[w]].c[4]);printf(": pairs of weeks %zu, nodes %ld, rounds %ld, two B share a 2 in %ld, %.1fs\n",seen2.size(),nodes,sols,share,(clock()-t)/1e6);fflush(stdout);all+=sols;}
  printf("week-shape sets %zu, rounds %ld\n",X.size(),all);}

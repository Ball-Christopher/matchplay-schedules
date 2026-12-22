/* Season of R copies of a 13-week round with exact lanes (each bowler has three lane pairs twice, the rest once, on ten).
   The season is exact when nobody has the same lane pair as a double visit in two rounds. Anneal the bowler names and lane names of
   rounds 2.. until that holds, reject repeated groups, then an exact week order: for every round the cheapest path through its 13 weeks
   between each first and last week (DP over subsets), joined exactly. Cost: same-lane moves, then distance walked.
   usage: join R seconds seed weeks.txt pool.txt out     weeks.txt: 13, then per week: count, then "k p.." ; pool.txt from z3lanes with ALL=1
   out: one line per season week: round, week, lane pair of each group; then a line of names per round */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <ctime>
#include <cstdint>
#include <vector>
#include <set>
#include <algorithm>
using namespace std;typedef uint64_t u64;static u64 s0,s1;static u64 rn(){u64 a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
const int V=38,L=10,W=13,BIG=100000;struct G{int k,p[4];};vector<G> g[W];struct Lay{int l[W][16];int at[W][V];int D[V];int stay;};vector<Lay> pool;
static int f[8192][W];static signed char pr[8192][W];
void paths(int c[W][W],int best[W][W],vector<int>*route){ /* route[i*W+j]: weeks from i to j */
  for(int i=0;i<W;i++){memset(f,63,sizeof f);f[1<<i][i]=0;for(int q=1<<i;q<8192;q++)if(q>>i&1)for(int w=0;w<W;w++){int z=f[q][w];if(z>=1<<28)continue;for(int m=8191&~q;m;m&=m-1){int u=__builtin_ctz(m);int y=z+c[w][u];if(y<f[q|1<<u][u]){f[q|1<<u][u]=y;pr[q|1<<u][u]=w;}}}
    for(int j=0;j<W;j++){best[i][j]=f[8191][j];auto&r=route[i*W+j];r.clear();if(j==i){best[i][j]=1<<28;continue;}int w=j,q=8191;while(1){r.push_back(w);if(w==i&&q==1<<i)break;int p=pr[q][w];q&=~(1<<w);w=p;}reverse(r.begin(),r.end());}}}
int main(int a,char**v){int R=atoi(v[1]);double lim=atof(v[2]);s0=atol(v[3])*7919+3;s1=s0^88172645463325252ULL;for(int i=0;i<20;i++)rn();
  FILE*h=fopen(v[4],"r");int x;fscanf(h,"%d",&x);for(int w=0;w<W;w++){int n;fscanf(h,"%d",&n);g[w].resize(n);for(auto&q:g[w]){fscanf(h,"%d",&q.k);for(int i=0;i<q.k;i++){fscanf(h,"%d",&q.p[i]);q.p[i]--;}}}
  h=fopen(v[5],"r");char ln[999];while(fgets(ln,999,h)){Lay y;memset(&y,0,sizeof y);if(sscanf(ln,"# %d",&y.stay)!=1)return 2;bool ok=true;for(int t=0;t<W;t++){if(!fgets(ln,999,h)){ok=false;break;}char*p=ln;int w=strtol(p,&p,10);for(size_t i=0;i<g[w].size();i++){int l=strtol(p,&p,10);y.l[w][i]=l;for(int k=0;k<g[w][i].k;k++)y.at[w][g[w][i].p[k]]=l;}}if(!ok)break;
    for(int b=0;b<V;b++){int c[L]={0};for(int w=0;w<W;w++)c[y.at[w][b]]++;for(int l=0;l<L;l++){if(c[l]<1||c[l]>2)return 3;if(c[l]==2)y.D[b]|=1<<l;}}pool.push_back(y);}
  int ms=99;for(auto&y:pool)ms=min(ms,y.stay);vector<Lay> q;for(auto&y:pool)if(y.stay==ms)q.push_back(y);pool=q;fprintf(stderr,"%zu layouts with %d same-lane\n",pool.size(),ms);
  clock_t t0=clock();long tries=0,even=0,rep=0;long best=1L<<60;static vector<int> rt[3][W*W];
  while((double)(clock()-t0)/CLOCKS_PER_SEC<lim){tries++;const Lay*y[3];int pi[3][L],sg[3][V],in[3][V];/* sg: slot -> bowler */
    for(int r=0;r<R;r++){y[r]=&pool[rn()%pool.size()];for(int i=0;i<L;i++)pi[r][i]=i;for(int i=0;i<V;i++)sg[r][i]=i;if(r){for(int i=L-1;i;i--)swap(pi[r][i],pi[r][rn()%(i+1)]);for(int i=V-1;i;i--)swap(sg[r][i],sg[r][rn()%(i+1)]);}}
    auto pm=[&](int r,int m){int z=0;for(;m;m&=m-1)z|=1<<pi[r][__builtin_ctz(m)];return z;};
    int M[3][V];auto fill=[&](int r){for(int i=0;i<V;i++)M[r][sg[r][i]]=pm(r,y[r]->D[i]);};for(int r=0;r<R;r++)fill(r);
    auto ov=[&](int b){int u=0,n=0;for(int r=0;r<R;r++){n+=3;u|=M[r][b];}return n-__builtin_popcount(u);};int E=0;for(int b=0;b<V;b++)E+=ov(b);double T=1;const long N=400000;const double al=pow(.12,1000./N);
    for(long it=0;it<N&&E;it++){if(it%1000==0)T*=al;int r=1+rn()%(R-1);if(rn()%40==0){int i=rn()%L,j=rn()%L;if(i==j)continue;swap(pi[r][i],pi[r][j]);fill(r);int e=0;for(int b=0;b<V;b++)e+=ov(b);if(e<=E||(rn()>>11)*0x1p-53<exp((E-e)/T))E=e;else{swap(pi[r][i],pi[r][j]);fill(r);}continue;}
      int i=rn()%V,j=rn()%V;if(i==j)continue;int A=sg[r][i],B=sg[r][j],e=-ov(A)-ov(B);swap(M[r][A],M[r][B]);e+=ov(A)+ov(B);if(e<=0||(rn()>>11)*0x1p-53<exp(-e/T)){E+=e;swap(sg[r][i],sg[r][j]);}else swap(M[r][A],M[r][B]);}
    if(E)continue;even++;
    set<u64> S;bool bad=false;for(int r=0;r<R&&!bad;r++)for(int w=0;w<W;w++)for(auto&z:g[w]){u64 m=0;for(int k=0;k<z.k;k++)m|=1ULL<<sg[r][z.p[k]];if(!S.insert(m).second)bad=true;}if(bad){rep++;continue;}
    static int pc[3][W][W],bb[3][W][W],at[3][W][V];for(int r=0;r<R;r++){for(int w=0;w<W;w++)for(int i=0;i<V;i++)at[r][w][sg[r][i]]=pi[r][y[r]->at[w][i]];for(int w=0;w<W;w++)for(int u=0;u<W;u++){int c=0;for(int b=0;b<V;b++)c+=at[r][w][b]==at[r][u][b]?BIG:abs(at[r][w][b]-at[r][u][b]);pc[r][w][u]=c;}paths(pc[r],bb[r],rt[r]);}
    auto J=[&](int r,int w,int u){int c=0;for(int b=0;b<V;b++)c+=at[r][w][b]==at[r+1][u][b]?BIG:abs(at[r][w][b]-at[r+1][u][b]);return c;};
    long d[3][W];int fr[3][W],st[3][W];for(int j=0;j<W;j++){d[0][j]=1L<<50;for(int i=0;i<W;i++)if(bb[0][i][j]<d[0][j]){d[0][j]=bb[0][i][j];st[0][j]=i;}}
    for(int r=1;r<R;r++){long e[W];int ef[W];for(int i=0;i<W;i++){e[i]=1L<<50;for(int k=0;k<W;k++){long c=d[r-1][k]+J(r-1,k,i);if(c<e[i]){e[i]=c;ef[i]=k;}}}for(int j=0;j<W;j++){d[r][j]=1L<<50;for(int i=0;i<W;i++)if(e[i]+bb[r][i][j]<d[r][j]){d[r][j]=e[i]+bb[r][i][j];st[r][j]=i;fr[r][j]=ef[i];}}}
    int j=0;for(int i=0;i<W;i++)if(d[R-1][i]<d[R-1][j])j=i;if(d[R-1][j]>=best)continue;best=d[R-1][j];printf("try %ld same lane %ld walk %.3f\n",tries,best/BIG,(best%BIG)/(38.*(13*R-1)));fflush(stdout);
    vector<int> o[3];for(int r=R-1,k=j;r>=0;r--){o[r]=rt[r][st[r][k]*W+k];k=fr[r][k];}
    FILE*fo=fopen(v[6],"w");for(int r=0;r<R;r++)for(int w:o[r]){fprintf(fo,"%d %d",r,w);for(size_t i=0;i<g[w].size();i++)fprintf(fo," %d",pi[r][y[r]->l[w][i]]);fprintf(fo,"\n");}for(int r=0;r<R;r++){for(int i=0;i<V;i++)fprintf(fo,"%d ",sg[r][i]+1);fprintf(fo,"\n");}fclose(fo);}
  printf("tries %ld even %ld with repeated groups %ld best %ld\n",tries,even,rep,best);}

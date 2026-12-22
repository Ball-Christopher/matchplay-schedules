/* Season-exact lanes in two stages. 1: a pool of near-exact lane layouts for every round on its own. 2: pick one per round and rename
   bowlers (within classes) and lane pairs of whole rounds by annealing until the season counts are exact.
   usage: match3 seed seconds pool slack solutions < in   (in: as lanes3.cpp)   output lines as lanes3.cpp
   env WO>0: charge WO per bowler off and look for fewest off instead (then MT = visits out that the lane totals force) */
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <ctime>
using namespace std;
static uint64_t rs;static inline unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);}static inline double ur(){return (rnd()&0xffffff)/16777216.0;}
struct G{int s,p[4];};int v,n,L,W,RW[4],st[5],cls[4][64],slo,shi;vector<G> g[64];vector<int> l0[64];
static inline int ex(int x,int a,int b){return x<a?a-x:x>b?x-b:0;}
struct Lay{int cost,lev;vector<vector<int>> l;int c[64][12];};
void cnt(int r,Lay&y){memset(y.c,0,sizeof y.c);for(int w=0;w<RW[r];w++)for(size_t i=0;i<y.l[w].size();i++)for(int j=0;j<g[st[r]+w][i].s;j++)y.c[g[st[r]+w][i].p[j]][y.l[w][i]]++;}
int cost(int r,Lay&y){int lo=RW[r]/n,hi=(RW[r]+n-1)/n,e=0;for(int b=0;b<v;b++)for(int x=0;x<n;x++)e+=ex(y.c[b][x],lo,hi);return e;}
int level(int r,Lay&y){int m=0,e=0;for(auto&q:g[st[r]])m+=q.s;m*=RW[r];for(int x=0;x<n;x++){int t=0;for(int b=0;b<v;b++)t+=y.c[b][x];e+=ex(t,m/n,(m+n-1)/n);}return e;}
/* cost of a layout: visits outside floor/ceil, plus, for half the layouts, 1 per visit by which a lane pair's total misses floor/ceil (so three totals can add up) */
Lay stage1(int r,long IT,double T0,double T1){Lay y,B;int LV=rnd()%2;for(int w=0;w<RW[r];w++)y.l.push_back(l0[st[r]+w]);for(auto&w:y.l){vector<int>p(n);for(int i=0;i<n;i++)p[i]=i;for(int i=n-1;i;i--)swap(p[i],p[rnd()%(i+1)]);for(int&x:w)x=p[x];}
  cnt(r,y);int lo=RW[r]/n,hi=(RW[r]+n-1)/n,C;int m=v*RW[r],tl=m/n,th=(m+n-1)/n;int tt[12]={0};for(int b=0;b<v;b++)for(int x=0;x<n;x++)tt[x]+=y.c[b][x];int V=0;for(int x=0;x<n;x++)V+=ex(tt[x],tl,th);C=cost(r,y)+LV*V;B=y;B.cost=C;
  auto mv=[&](const G&q,int a,int b){int d=0;for(int i=0;i<q.s;i++){int*c=y.c[q.p[i]];d-=ex(c[a],lo,hi)+ex(c[b],lo,hi);c[a]--;c[b]++;d+=ex(c[a],lo,hi)+ex(c[b],lo,hi);}if(LV){d-=ex(tt[a],tl,th)+ex(tt[b],tl,th);tt[a]-=q.s;tt[b]+=q.s;d+=ex(tt[a],tl,th)+ex(tt[b],tl,th);}return d;};
  for(long it=0;it<IT&&B.cost;it++){double T=T0*pow(T1/T0,(double)it/IT);int w=rnd()%RW[r];auto&l=y.l[w];auto&q=g[st[r]+w];vector<int>&o=l;
    if(ur()<.8){int a=rnd()%n,b=rnd()%n;if(a==b)continue;auto f=[&]{int d=0;for(size_t i=0;i<l.size();i++){if(l[i]==a){d+=mv(q[i],a,b);l[i]=b;}else if(l[i]==b){d+=mv(q[i],b,a);l[i]=a;}}return d;};int d=f();if(d<=0||ur()<exp(-d/T))C+=d;else f();}
    else{int i=rnd()%l.size(),j=rnd()%l.size();if(q[i].s!=2||q[j].s!=2||l[i]==l[j])continue;auto f=[&]{int a=l[i],b=l[j];int d=mv(q[i],a,b)+mv(q[j],b,a);l[i]=b;l[j]=a;return d;};int d=f();if(d<=0||ur()<exp(-d/T))C+=d;else f();}
    if(C<B.cost){B=y;B.cost=C;}}
  B.lev=level(r,B);B.cost=cost(r,B);return B;}
int main(int ac,char**a){rs=88172645463325252ULL^((strtoull(a[1],0,10)+1)*0x9E3779B97F4A7C15ULL);for(int i=0;i<20;i++)rnd();double sec=atof(a[2]);int P=atoi(a[3]),slack=atoi(a[4]),want=atoi(a[5]);
  long I1=getenv("I1")?atol(getenv("I1")):2000000,I2=getenv("I2")?atol(getenv("I2")):2000000;double M0=getenv("M0")?atof(getenv("M0")):1.5,M1=getenv("M1")?atof(getenv("M1")):.2;
  if(scanf("%d %d %d",&v,&n,&L)!=3)return 1;for(int r=0;r<L;r++){scanf("%d",RW+r);st[r+1]=st[r]+RW[r];}W=st[L];slo=W/n;shi=(W+n-1)/n;
  for(int w=0;w<W;w++){int K;scanf("%d",&K);while(K--){int x;G q;scanf("%d %d",&x,&q.s);for(int i=0;i<q.s;i++)scanf("%d",q.p+i);g[w].push_back(q);l0[w].push_back(x);}}for(int r=0;r<L;r++)for(int i=0;i<v;i++)scanf("%d",&cls[r][i]);
  vector<Lay> pool[4];for(int r=0;r<L;r++){Lay y;for(int w=0;w<RW[r];w++)y.l.push_back(l0[st[r]+w]);cnt(r,y);y.lev=level(r,y);y.cost=cost(r,y);pool[r].push_back(y);if(const char*pf=getenv("POOLS")){char nm[300];snprintf(nm,300,"%s%d.lay",pf,r+1);FILE*h=fopen(nm,"r");char tag[9];while(h&&fscanf(h,"%8s",tag)==1){Lay z=y;for(auto&w:z.l)for(int&x:w)if(fscanf(h,"%d",&x)!=1)goto done;cnt(r,z);z.lev=level(r,z);z.cost=cost(r,z);pool[r].push_back(z);}done:if(h)fclose(h);}for(int k=0;k<P;k++)pool[r].push_back(stage1(r,I1,1.2,.15));sort(pool[r].begin(),pool[r].end(),[](const Lay&x,const Lay&y){return x.cost<y.cost;});
    fprintf(stderr,"round %d visits out (start %d):",r+1,y.cost);fprintf(stderr," %zu layouts",pool[r].size());if(pool[r].size()<40)for(auto&x:pool[r])fprintf(stderr," %d%s",x.cost,x.lev?"*":"");fprintf(stderr,"\n");while(pool[r].back().cost>pool[r][0].cost+slack)pool[r].pop_back();}
  int MT=getenv("MT")?atoi(getenv("MT")):0;double WO=getenv("WO")?atof(getenv("WO")):0;int offbest=99;long skipped=0;int all=1<<20,got=0,tries=0;int hist[64]={0};clock_t t0=clock();
  while((double)(clock()-t0)/CLOCKS_PER_SEC<sec&&got<want){tries++;Lay*y[4];int pm[4][64],lp[4][12],S[64][12];memset(S,0,sizeof S);
    for(int r=0;r<L;r++){y[r]=&pool[r][rnd()%pool[r].size()];for(int b=0;b<v;b++)pm[r][b]=b;for(int x=0;x<n;x++)lp[r][x]=x;
      for(int k=0;k<20*v;k++){int p=rnd()%v,q=rnd()%v;if(r&&cls[r][pm[r][p]]==cls[r][pm[r][q]])swap(pm[r][p],pm[r][q]);}}
    /* pm[r][name]=slot */ for(int r=0;r<L;r++)for(int b=0;b<v;b++)for(int x=0;x<n;x++)S[b][x]+=y[r]->c[pm[r][b]][x];
    int tt[4][12];memset(tt,0,sizeof tt);for(int r=0;r<L;r++)for(int x=0;x<n;x++)for(int b=0;b<v;b++)tt[r][x]+=y[r]->c[b][x];
    /* lane pairs first: rename them in rounds 2.. until the season totals can be exact; drop the choice of layouts if they can't */
    auto miss=[&]{int e=0,q[12]={0};for(int r=0;r<L;r++)for(int x=0;x<n;x++)q[lp[r][x]]+=tt[r][x];for(int x=0;x<n;x++)e+=ex(q[x],v*slo,v*shi);return e;};
    int M=miss();for(int k=0;k<4000&&M;k++){int r=1+rnd()%(L-1),i=rnd()%n,j=rnd()%n;swap(lp[r][i],lp[r][j]);int m=miss();if(m<=M||ur()<.02)M=m;else swap(lp[r][i],lp[r][j]);}
    if(M>MT){skipped++;continue;}memset(S,0,sizeof S);for(int r=0;r<L;r++)for(int b=0;b<v;b++)for(int x=0;x<n;x++)S[b][lp[r][x]]+=y[r]->c[pm[r][b]][x];
    int C=0;for(int b=0;b<v;b++)for(int x=0;x<n;x++)C+=ex(S[b][x],slo,shi);int B=C;
    if(WO>0){auto f=[&](int*q){int e=0;for(int x=0;x<n;x++)e+=ex(q[x],slo,shi);return e?e+WO:0.;};double c=0;for(int b=0;b<v;b++)c+=f(S[b]);
      auto put=[&]{int o=0,e=0;for(int b=0;b<v;b++){int z=0;for(int x=0;x<n;x++)z+=ex(S[b][x],slo,shi);o+=z>0;e+=z;}hist[min(o,63)]++;if(o<offbest){offbest=o;int ro=0;for(int r=0;r<L;r++)ro+=y[r]->cost;
        printf("BEST %d %d %d %d 0 0 |",o,e,o,ro);for(int t=0;t<W;t++)printf(" %d",t);printf(" |");for(int r=0;r<L;r++)for(auto&w:y[r]->l)for(int x:w)printf(" %d",lp[r][x]);printf(" |");for(int r=0;r<L;r++){int inv[64];for(int b=0;b<v;b++)inv[pm[r][b]]=b;for(int s=0;s<v;s++)printf(" %d",inv[s]);}printf("\n");fflush(stdout);}};
      for(long it=0;it<I2;it++){double T=M0*pow(M1/M0,(double)it/I2);int r=rnd()%L;
        if(it%64){int p=rnd()%v,q=rnd()%v,s=pm[r][p],t=pm[r][q];if(p==q||cls[r][s]!=cls[r][t])continue;int*cs=y[r]->c[s],*ct=y[r]->c[t];double d=-f(S[p])-f(S[q]);auto go=[&](int g){for(int x=0;x<n;x++){int e=g*(ct[x]-cs[x]),u=lp[r][x];S[p][u]+=e;S[q][u]-=e;}};go(1);d+=f(S[p])+f(S[q]);if(d<=0||ur()<exp(-d/T)){c+=d;pm[r][p]=t;pm[r][q]=s;}else go(-1);}
        else{int i=rnd()%n,j=rnd()%n;if(i==j)continue;double d=0;for(int b=0;b<v;b++)d-=f(S[b]);auto go=[&]{int u=lp[r][i],w=lp[r][j];swap(lp[r][i],lp[r][j]);for(int b=0;b<v;b++){int*c=y[r]->c[pm[r][b]],e=c[j]-c[i];S[b][u]+=e;S[b][w]-=e;}};go();for(int b=0;b<v;b++)d+=f(S[b]);if(d<=0||ur()<exp(-d/T))c+=d;else go();}}
      put();continue;}
    for(long it=0;it<I2;it++){double T=M0*pow(M1/M0,(double)it/I2);int r=rnd()%L;
      if(it%64){int p=rnd()%v,q=rnd()%v;if(it&1)for(int k=0;k<3;k++){int e=0;for(int x=0;x<n;x++)e|=S[p][x]<slo||S[p][x]>shi;if(e)break;p=rnd()%v;}int s=pm[r][p],t=pm[r][q];if(p==q||cls[r][s]!=cls[r][t])continue;int d=0;int*cs=y[r]->c[s],*ct=y[r]->c[t];
        for(int x=0;x<n;x++){int e=ct[x]-cs[x];if(!e)continue;int u=lp[r][x];d+=ex(S[p][u]+e,slo,shi)-ex(S[p][u],slo,shi)+ex(S[q][u]-e,slo,shi)-ex(S[q][u],slo,shi);}
        if(d<=0||ur()<exp(-d/T)){C+=d;pm[r][p]=t;pm[r][q]=s;for(int x=0;x<n;x++){int e=ct[x]-cs[x],u=lp[r][x];S[p][u]+=e;S[q][u]-=e;}}}
      else{int i=rnd()%n,j=rnd()%n;if(i==j)continue;int u=lp[r][i],w=lp[r][j],d=0;for(int b=0;b<v;b++){int*c=y[r]->c[pm[r][b]],e=c[j]-c[i];d+=ex(S[b][u]+e,slo,shi)-ex(S[b][u],slo,shi)+ex(S[b][w]-e,slo,shi)-ex(S[b][w],slo,shi);}
        if(d<=0||ur()<exp(-d/T)){C+=d;swap(lp[r][i],lp[r][j]);for(int b=0;b<v;b++){int*c=y[r]->c[pm[r][b]],e=c[j]-c[i];S[b][u]+=e;S[b][w]-=e;}}}
      if(C<B)B=C;if(!C)break;}
    hist[min(B,63)]++;if(!C||B<all){ if(B<all)all=B; if(!C){got++;int ro=0,of=0;for(int r=0;r<L;r++)ro+=y[r]->cost;
      printf("BEST 0 0 0 %d 0 0 |",ro);for(int t=0;t<W;t++)printf(" %d",t);printf(" |");for(int r=0;r<L;r++)for(auto&w:y[r]->l)for(int x:w)printf(" %d",lp[r][x]);printf(" |");for(int r=0;r<L;r++){int inv[64];for(int b=0;b<v;b++)inv[pm[r][b]]=b;for(int s=0;s<v;s++)printf(" %d",inv[s]);}printf("\n");fflush(stdout);}}
  }
  fprintf(stderr,"layout sets skipped on totals %ld, matchings tried %d, exact %d, least visits out %d; histogram",skipped,tries-(int)skipped,got,all);for(int i=0;i<64;i++)if(hist[i])fprintf(stderr," %d:%d",i,hist[i]);fprintf(stderr,"\n");
}

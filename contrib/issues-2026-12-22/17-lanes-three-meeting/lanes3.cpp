/* Exact lanes for a season of several rounds: groups fixed (up to renaming bowlers within a round), lanes and week order free.
   usage: lanes3 seed iterations restarts < in      (in: written by run3.py)
   in: v n L ; weeks per round ; per week K then K lines "lane size p.." (0-based) ; per round a class per bowler
   moves: swap two lane pairs in a week, the same in all weeks of a round, swap two separate 2-way matches, swap two weeks of a
   round, and with RELABEL=1 rename two bowlers of one class of that round.
   cost = WS*season visits out + WO*bowlers off + WR*visits out within the rounds + WM*same-lane moves + WG*repeated groups (2s: WG/3)
   prints every new best: "BEST cost season_out off round_out same_lane repeats | order | lanes | names per round" */
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;
static uint64_t rs;static inline unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);}static inline double ur(){return (rnd()&0xffffff)/16777216.0;}
static double ev(const char*k,double d){const char*s=getenv(k);return s?atof(s):d;}
struct G{int s,p[4];};
int v,n,L,W,RW[4],st[5],rd[64];vector<G> g[64];vector<int> l[64],bl[64],bo;int pm[4][64],bpm[4][64],cls[4][64];int ord[64];/* time -> week */
int at[64][64];/* time, bowler */int cs[64][12],cr[4][64][12];int slo,shi,rlo[4],rhi[4];double WS,WO,WR,WM,WG;
int so,ro,sm,rp;int dv[64];/* season dev per bowler */int nof;
static inline int ex(int x,int a,int b){return x<a?a-x:x>b?x-b:0;}
static inline void add(int r,int b,int x,int d){int&s=cs[b][x];int e=-ex(s,slo,shi);s+=d;e+=ex(s,slo,shi);nof-=dv[b]>0;dv[b]+=e;so+=e;nof+=dv[b]>0;int&c=cr[r][b][x];ro-=ex(c,rlo[r],rhi[r]);c+=d;ro+=ex(c,rlo[r],rhi[r]);}
static inline int nb(int t,int b){int x=at[t][b];return (t&&at[t-1][b]==x)+(t+1<W&&at[t+1][b]==x);}
static inline void setl(int t,int b,int x){int r=rd[t];sm-=nb(t,b);add(r,b,at[t][b],-1);at[t][b]=x;add(r,b,x,1);sm+=nb(t,b);}
double WGc;int reps(){static vector<uint64_t> A;A.clear();for(int w=0;w<W;w++)for(auto&x:g[w]){uint64_t m=0;for(int i=0;i<x.s;i++)m|=1ULL<<pm[rd[w]][x.p[i]];A.push_back(m);}sort(A.begin(),A.end());int c=0;for(size_t i=1;i<A.size();i++)if(A[i]==A[i-1])c+=__builtin_popcountll(A[i])>2?3:1;return c;}
double tot(){return WS*so+WO*nof+WR*ro+WM*sm+WG*rp/3.0;}
void swl(int t,int a,int b){int w=ord[t];int*q=pm[rd[t]];for(size_t i=0;i<g[w].size();i++){int&x=l[w][i];if(x!=a&&x!=b)continue;x=x==a?b:a;for(int j=0;j<g[w][i].s;j++)setl(t,q[g[w][i].p[j]],x);}}
void swg(int t,int i,int j){int w=ord[t];int*q=pm[rd[t]];swap(l[w][i],l[w][j]);for(int k:{i,j})for(int m=0;m<g[w][k].s;m++)setl(t,q[g[w][k].p[m]],l[w][k]);}
void sww(int a,int b){swap(ord[a],ord[b]);for(int p=0;p<v;p++){int x=at[a][p],y=at[b][p];if(x!=y){setl(a,p,y);setl(b,p,x);}}}
void ren(int r,int a,int b){int x=0;while(pm[r][x]!=a)x++;int y=0;while(pm[r][y]!=b)y++;swap(pm[r][x],pm[r][y]);for(int t=st[r];t<st[r+1];t++){int p=at[t][a],q=at[t][b];if(p!=q){setl(t,a,q);setl(t,b,p);}}}
void init(){memset(cs,0,sizeof cs);memset(cr,0,sizeof cr);so=ro=sm=nof=0;for(int t=0;t<W;t++){int w=ord[t],r=rd[t];for(size_t i=0;i<g[w].size();i++)for(int j=0;j<g[w][i].s;j++){int b=pm[r][g[w][i].p[j]];at[t][b]=l[w][i];cs[b][l[w][i]]++;cr[r][b][l[w][i]]++;}}
  for(int b=0;b<v;b++){dv[b]=0;for(int x=0;x<n;x++){dv[b]+=ex(cs[b][x],slo,shi);for(int r=0;r<L;r++)ro+=ex(cr[r][b][x],rlo[r],rhi[r]);}so+=dv[b];nof+=dv[b]>0;}for(int t=1;t<W;t++)for(int b=0;b<v;b++)sm+=at[t][b]==at[t-1][b];rp=reps();}
int main(int c,char**a){rs=88172645463325252ULL^((strtoull(a[1],0,10)+1)*0x9E3779B97F4A7C15ULL);for(int i=0;i<20;i++)rnd();long IT=atol(a[2]);int RS=atoi(a[3]);
  WS=ev("WS",8);WO=ev("WO",0);WR=ev("WR",1);WM=ev("WM",.5);WG=ev("WG",12);double T0=ev("T0",4),T1=ev("T1",.25);bool rel=ev("RELABEL",0)>0,dummy=0;double PL=ev("PL",rel?.3:.8);
  if(scanf("%d %d %d",&v,&n,&L)!=3)return 1;for(int r=0;r<L;r++){scanf("%d",RW+r);st[r+1]=st[r]+RW[r];for(int t=st[r];t<st[r+1];t++)rd[t]=r;rlo[r]=RW[r]/n;rhi[r]=(RW[r]+n-1)/n;}W=st[L];slo=W/n;shi=(W+n-1)/n;
  for(int w=0;w<W;w++){int K;scanf("%d",&K);while(K--){int x;G q;scanf("%d %d",&x,&q.s);for(int i=0;i<q.s;i++)scanf("%d",q.p+i);g[w].push_back(q);l[w].push_back(x);}}for(int r=0;r<L;r++)for(int i=0;i<v;i++)scanf("%d",&cls[r][i]);
  vector<int> L0[64];for(int w=0;w<W;w++)L0[w]=l[w];double all=1e18;
  auto out=[&](double B){printf("BEST %g %d %d %d %d %d |",B,so,nof,ro,sm,rp);for(int t=0;t<W;t++)printf(" %d",ord[t]);printf(" |");for(int w=0;w<W;w++)for(int x:l[w])printf(" %d",x);printf(" |");for(int r=0;r<L;r++)for(int i=0;i<v;i++)printf(" %d",pm[r][i]);printf("\n");fflush(stdout);};
  for(int z=0;z<RS;z++){for(int w=0;w<W;w++)l[w]=L0[w];for(int t=0;t<W;t++)ord[t]=t;for(int r=0;r<L;r++)for(int i=0;i<v;i++)pm[r][i]=i;init();
    if(z==0){printf("START %d %d %d %d %d\n",so,nof,ro,sm,rp);}
    double C=tot(),B=1e18;int bi[6]={0};
    for(long it=0;it<IT;it++){double T=T0*pow(T1/T0,(double)it/IT);double u=ur();double N;
      if(u<PL){int t=rnd()%W,x=rnd()%n,y=rnd()%n;if(x==y)continue;swl(t,x,y);N=tot();if(N<=C||ur()<exp((C-N)/T))C=N;else swl(t,x,y);}
      else if(u<PL+.06){int t=rnd()%W,w=ord[t],K=g[w].size(),i=rnd()%K,j=rnd()%K;if(i==j||g[w][i].s!=g[w][j].s||l[w][i]==l[w][j]||g[w][i].s!=2)continue;swg(t,i,j);N=tot();if(N<=C||ur()<exp((C-N)/T))C=N;else swg(t,i,j);}
      else if(u<PL+.10){int r=rnd()%L,x=st[r]+rnd()%RW[r],y=st[r]+rnd()%RW[r];if(x==y)continue;sww(x,y);N=tot();if(N<=C||ur()<exp((C-N)/T))C=N;else sww(x,y);}
      else if(u<PL+.12){int r=rnd()%L,x=rnd()%n,y=rnd()%n;if(x==y)continue;for(int t=st[r];t<st[r+1];t++)swl(t,x,y);N=tot();if(N<=C||ur()<exp((C-N)/T))C=N;else for(int t=st[r];t<st[r+1];t++)swl(t,x,y);}
      else if(rel){int r=rnd()%L,x=rnd()%v,y=rnd()%v;if(x==y||cls[r][x]!=cls[r][y])continue;ren(r,x,y);double N0=tot()-WG*rp/3.0;if(N0>C+12*T){ren(r,x,y);continue;}int o=rp;rp=reps();N=tot();if(N<=C||ur()<exp((C-N)/T))C=N;else{ren(r,x,y);rp=o;}}
      if(C<B-1e-9&&it>IT/2){B=C;if(B<all-1e-9){all=B;out(B);}else if(B<1e-9)out(B);bi[0]=so;bi[1]=nof;bi[2]=ro;bi[3]=sm;bi[4]=rp;if(B<1e-9)break;}}
    fprintf(stderr,"run %d best %g season_out %d off %d round_out %d same_lane %d repeats %d\n",z,B,bi[0],bi[1],bi[2],bi[3],bi[4]);}
  }

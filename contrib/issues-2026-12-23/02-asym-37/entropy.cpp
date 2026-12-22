// How many draws should there be? Same moves as symwalk.cpp, but measuring the mean cost at each temperature and
// integrating it, which gives the log of the number of states (up to renaming) near each cost.
// entropy seed moves(millions a step) Tmin [job]
// Annealing inside one job: every week keeps its shape, the swapped couples (and which mate sits on which side) move.
// A cell is one thing that must happen exactly once: two couples facing each way, a fixed bowler meeting a couple, a couple's
// own match, its night of 1, its night of 2. Cost = sum of (count-1)^2; 0 is a draw; 2 is the least a near miss can have.
// symwalk JOBINDEX(-1: a random job each run) seed T0 T1 moves runs [out]   (moves in units of a million)
#include "routes37.h"
#include <random>
Job J;struct Seat{u8 p,w;};vector<Seat>S;vector<int>nbs[1024];vector<int>nbx[1024];int ws[16],we[16];int occ[1024];u8 cnt[4096];int s,cost,nc;
static u64 rs[2];static inline u64 rnd(){u64 a=rs[0],b=rs[1];rs[0]=b;a^=a<<23;rs[1]=a^b^(a>>17)^(b>>26);return rs[1]+b;}
static inline double uni(){return (rnd()>>11)*0x1p-53;}
int pairid[20][20];
static inline void bump(int c,int d){int x=cnt[c];cost+=d>0?2*x-1:-2*x+3;cnt[c]=x+d;}
static inline void edge(int m1,int m2,int x,int d){int i=m1>>1,j=m2>>1;if(i==j){int c=nc-3*s+3*i;bump(c,d);bump(c,d);return;}int c=pairid[i][j];if(x==2){bump(c,d);bump(c+1,d);}else bump(c+((m1^m2)&1),d);}
int stc[1024][8],sn[1024]; // state cells of a seat, relative to the couple
static inline void seat(int a,int m,int d,int skip){const auto&n=nbs[a];const auto&x=nbx[a];for(size_t i=0;i<n.size();i++)if(n[i]!=skip)edge(m,occ[n[i]],x[i],d);int c=m>>1;for(int i=0;i<sn[a];i++){int k=stc[a][i];bump(k<J.f?s*(s-1)+k*s+c:nc-3*s+3*c+(k-J.f),d);}}
void build(){s=J.s;S.clear();for(int w=0;w<J.nw;w++){ws[w]=S.size();for(size_t p=0;p<J.P.size();p++)if(J.P[p].w==w)for(int k=0;k<J.P[p].cap;k++)S.push_back({(u8)p,(u8)w});we[w]=S.size();}
  for(size_t a=0;a<S.size();a++){nbs[a].clear();nbx[a].clear();for(size_t b=0;b<S.size();b++)if(a!=b&&S[a].w==S[b].w&&J.X[S[a].p][S[b].p]){nbs[a].push_back(b);nbx[a].push_back(J.X[S[a].p][S[b].p]);}sn[a]=0;for(int k=0;k<J.f+3;k++)if(J.P[S[a].p].st>>k&1)stc[a][sn[a]++]=k;}
  int c=0;for(int i=0;i<s;i++)for(int j=0;j<i;j++){pairid[i][j]=pairid[j][i]=c;c+=2;}nc=s*(s-1)+J.f*s+3*s;}
void start(){memset(cnt,0,sizeof cnt);cost=nc;for(int w=0;w<J.nw;w++){int n=we[w]-ws[w];vector<int>v;for(int i=0;i<n;i++)v.push_back(J.fix[w]?2*i+(rnd()&1):i);for(int i=n-1;i>0;i--)swap(v[i],v[rnd()%(i+1)]);for(int i=0;i<n;i++)occ[ws[w]+i]=v[i];}
  for(size_t a=0;a<S.size();a++){for(size_t i=0;i<nbs[a].size();i++)if(nbs[a][i]<(int)a)edge(occ[a],occ[nbs[a][i]],nbx[a][i],1);int c=occ[a]>>1;for(int i=0;i<sn[a];i++){int k=stc[a][i];bump(k<J.f?s*(s-1)+k*s+c:nc-3*s+3*c+(k-J.f),1);}}}
// lnweight: log of how many labelled states stand for one draw (couples renamed, seats of a place, equal blocks and weeks, the
// choice of a swapped week or block or its image, and the unused side of kept places)
double lgam(int n){return lgamma(n+1.0);}
int main(int c,char**v){J.read(stdin);if(c>4)for(int i=0;i<atoi(v[4]);i++)J.read(stdin);rs[0]=atoi(v[1])*0x9E3779B97F4A7C15ull+1;rs[1]=rs[0]^0xD1B54A32D192ED03ull;for(int i=0;i<50;i++)rnd();double M=atof(v[2])*1e6;double Tmin=atof(v[3]);build();start();
  double lnW=0,lnS=0;for(int w=0;w<J.nw;w++){int n=we[w]-ws[w];lnW+=lgam(n)+(J.fix[w]?n*log(2.):0);}
  lnS=lgam(s)+s*log(2.);for(auto&p:J.P)lnS+=lgam(p.cap)+(p.inv?p.cap*log(2.):0);for(int w=0;w<J.nw;w++){if(!J.fix[w])lnS+=log(2.);vector<char>d(J.b0.size(),0);for(int b=J.wb0[w];b<J.wb1[w];b++){if(J.fix[w]&&!J.P[J.b0[b]].inv)lnS+=log(2.);if(d[b])continue;int m=0;for(int e=b;e<J.wb1[w];e++)if(J.sameb(b,e)){m++;d[e]=1;}lnS+=lgam(m);}}
  {vector<char>d(J.nw,0);for(int w=0;w<J.nw;w++)if(!d[w]){int m=0;for(int e=w;e<J.nw;e++)if(J.samew(w,e)){m++;d[e]=1;}lnS+=lgam(m);}}
  double lnZ=lnW,pb=0,pe=-1;printf("job %s cells %d ln(states) %.1f ln(copies of a draw) %.1f\n",J.id,nc,lnW,lnS);
  for(double b=0;b<=1/Tmin+1e-9;b+=(b<0.5?0.02:0.05)){double T=b>0?1/b:1e9,sum=0;double ex[256];for(int i=0;i<256;i++)ex[i]=exp(-i/T);u64 n=0,tot=(u64)(M*1.3),acc=0;
    for(u64 t=0;t<tot;t++){int a=rnd()%S.size(),w=S[a].w;int old=cost;if(J.fix[w]&&(rnd()&3)==0){seat(a,occ[a],-1,-1);occ[a]^=1;seat(a,occ[a],1,-1);int d=cost-old;if(d>0&&(d>=256||uni()>=ex[d])){seat(a,occ[a],-1,-1);occ[a]^=1;seat(a,occ[a],1,-1);}else acc++;}
      else{int b=ws[w]+rnd()%(we[w]-ws[w]);if(a!=b){int ma=occ[a],mb=occ[b];seat(a,ma,-1,-1);seat(b,mb,-1,a);occ[a]=mb;occ[b]=ma;seat(a,mb,1,-1);seat(b,ma,1,a);int d=cost-old;if(d>0&&(d>=256||uni()>=ex[d])){seat(a,mb,-1,-1);seat(b,ma,-1,a);occ[a]=ma;occ[b]=mb;seat(a,ma,1,-1);seat(b,mb,1,a);}else acc++;}}
      if(t>=tot-(u64)M){sum+=cost;n++;}}
    double e=sum/n;if(pe>=0)lnZ-=(b-pb)*(e+pe)/2;pb=b;pe=e;if(b<0.001||fabs(b*5-round(b*5))<1e-6)printf("  1/T %.2f mean cost %.1f entropy %.1f accepted %.4f\n",b,e,lnZ+b*e-lnS,acc/(double)tot);fflush(stdout);}}

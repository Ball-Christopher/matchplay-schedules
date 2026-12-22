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
int main(int c,char**v){int want=atoi(v[1]);rs[0]=atoi(v[2])*0x9E3779B97F4A7C15ull+1;rs[1]=rs[0]^0xD1B54A32D192ED03ull;for(int i=0;i<50;i++)rnd();double T0=atof(v[3]),T1=atof(v[4]);u64 mv=atof(v[5])*1e6;int runs=atoi(v[6]);vector<Job>all;{Job*j=new Job;while(j->read(stdin))all.push_back(*j);}
  int hist[64]={0},best=1<<30;double t0=clock();for(int r=0;r<runs;r++){int ji=want<0?rnd()%all.size():want;J=all[ji];build();start();int lo=cost;double T=T0,q=pow(T1/T0,1.0/(mv/65536+1));double ex[64];u64 acc=0;
    for(u64 t=0;t<mv;t++){if((t&65535)==0){if(t)T*=q;for(int i=0;i<64;i++)ex[i]=exp(-i/T);if(getenv("V")&&(t&((1<<24)-1))==0)fprintf(stderr,"  %.0fM T %.3f cost %d low %d acc %.3f\n",t/1e6,T,cost,lo,acc/(double)(1<<24)),acc=0;}
      int a=rnd()%S.size(),w=S[a].w;int old=cost;if(J.fix[w]&&(rnd()&3)==0){ // change sides
        if(J.P[S[a].p].inv&&J.X[S[a].p][S[a].p]!=1&&J.P[S[a].p].st)continue;seat(a,occ[a],-1,-1);occ[a]^=1;seat(a,occ[a],1,-1);int d=cost-old;if(d>0&&(d>=64||uni()>=ex[d])){seat(a,occ[a],-1,-1);occ[a]^=1;seat(a,occ[a],1,-1);}else acc++;}
      else{int b=ws[w]+rnd()%(we[w]-ws[w]);if(a==b||S[a].p==S[b].p)continue;int ma=occ[a],mb=occ[b];seat(a,ma,-1,-1);seat(b,mb,-1,a);occ[a]=mb;occ[b]=ma;seat(a,mb,1,-1);seat(b,ma,1,a);int d=cost-old;if(d>0&&(d>=64||uni()>=ex[d])){seat(a,mb,-1,-1);seat(b,ma,-1,a);occ[a]=ma;occ[b]=mb;seat(a,ma,1,-1);seat(b,mb,1,a);}else acc++;}
      if(cost<lo){lo=cost;if(lo==0)break;}}
    hist[min(63,lo)]++;if(lo<best){best=lo;printf("run %d job %d %s best %d sec %.0f\n",r,ji,J.id,lo,(clock()-t0)/CLOCKS_PER_SEC);fflush(stdout);}
    if(lo==0){printf("DRAW job %d %s",ji,J.id);for(size_t a=0;a<S.size();a++)printf(" %d:%d",S[a].p,occ[a]);puts("");fflush(stdout);if(c>7)break;}}
  printf("best costs:");for(int i=0;i<64;i++)if(hist[i])printf(" %d x%d",i,hist[i]);printf(" sec %.0f moves/s %.3g\n",(clock()-t0)/CLOCKS_PER_SEC,runs*(double)mv/((clock()-t0)/CLOCKS_PER_SEC));}

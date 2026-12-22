// Anneal physical nine-week groups (2,3,4x5) on 25 invariant under an involution
// with f fixed bowlers and F fixed weeks. Cost = couples that never share a group.
// f=25,F=9 is the search without symmetry.
// phys f F seconds seed T0 T1 steps keep [forced type string]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <map>
#include <ctime>
#include <algorithm>
using namespace std; typedef unsigned long long u64;
static u64 s[2]; static inline u64 rnd(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline int R(int n){return (unsigned)(((rnd()>>32)*(u64)n)>>32);} static inline double U(){return (rnd()>>11)*0x1p-53;}
int f,F,O,m; int sg[25]; int id[25][25],w1[25][25]; int wt[400],cnt[400],nor;
static int cost;
static inline void add1(int o,int k){ if(cnt[o]==0&&k>0)cost-=wt[o]; cnt[o]+=k; if(cnt[o]==0&&k<0)cost+=wt[o]; }
struct Wk{ bool fix; int t; // fixed week: slots of fixed bowlers and couple slots
  int seat[25]; int g0[7],gs[7]; // group ranges
  // fixed: kinds of seats
  vector<int> fs; vector<array<int,2>> cs; }; // fs: seats of fixed; cs: seat pairs of a swapped couple
Wk W[9]; int gof[25],sz[7]={2,3,4,4,4,4,4},st[7];
static inline void addg(Wk&w,int g,int k){ int a=st[g],b=a+sz[g];
  for(int i=a;i<b;i++)for(int j=i+1;j<b;j++){int u=w.seat[i],v=w.seat[j];int o=id[u][v];
    if(w.fix){ if(w1[u][v])add1(o,k);} else add1(o,wt[o]==1?2*k:k);} }
string tname;
bool setup(Wk&w,bool fix){ w.fix=fix; w.fs.clear(); w.cs.clear();
  int p[25];
  if(!fix){ for(int i=0;i<25;i++)p[i]=i; for(int i=24;i>0;i--)swap(p[i],p[R(i+1)]); memcpy(w.seat,p,sizeof p); return true;}
  // choose type
  int a=R(2),b=R(2); int rf=f,rc=m; vector<int> fs; vector<array<int,2>> cs;
  if(a){rf-=2;fs.push_back(0);fs.push_back(1);}else{rc--;cs.push_back({0,1});}
  if(b){rf-=3;for(int i=2;i<5;i++)fs.push_back(i);}else{rf--;rc--;fs.push_back(2);cs.push_back({3,4});}
  if(rf<0||rc<0)return false;
  int nm=R(3); int kinds[5],k=0; for(int i=0;i<2*nm;i++)kinds[k++]=-1; rc-=4*nm; if(rc<0)return false;
  int left=5-2*nm; // choose fixed-pairs per foursome
  int n4=0,n2=0; for(;k<5;k++){int z=R(3);kinds[k]=z;if(z==2)n4++;if(z==1)n2++; rf-=2*z;rc-=2-z;}
  if(rf||rc)return false; sort(kinds,kinds+5);
  for(int g=0;g<5;g++){int q=5+4*g; if(kinds[g]==-1){ if(g%2==0)for(int i=0;i<4;i++)cs.push_back({q+i,q+4+i}); }
    else{int z=kinds[g];for(int i=0;i<2*z;i++)fs.push_back(q+i);for(int i=2*z;i<4;i+=2)cs.push_back({q+i,q+i+1});}}
  char bf[64];sprintf(bf,"[%s %s ffff%d ffs%d ss%d x%d]",a?"ff":"s",b?"fff":"fs",n4,n2,5-2*nm-n4-n2,nm);tname+=bf;
  vector<int> pf(f),pc(m);for(int i=0;i<f;i++)pf[i]=i;for(int i=0;i<m;i++)pc[i]=i;
  for(int i=f-1;i>0;i--)swap(pf[i],pf[R(i+1)]);for(int i=m-1;i>0;i--)swap(pc[i],pc[R(i+1)]);
  for(int i=0;i<f;i++)w.seat[fs[i]]=pf[i];
  for(int i=0;i<m;i++){int u=f+2*pc[i],q=R(2);w.seat[cs[i][0]]=u+q;w.seat[cs[i][1]]=u+1-q;}
  w.fs=fs;w.cs=cs;return true;}
int main(int c,char**v){ f=atoi(v[1]);F=atoi(v[2]);double secs=atof(v[3]);s[0]=atoi(v[4])*0x9E3779B97F4A7C15ull+1;s[1]=88172645463325252ull;for(int i=0;i<20;i++)rnd();
  double T0=atof(v[5]),T1=atof(v[6]);double steps=atof(v[7]);int keep=atoi(v[8]); string want=c>9?v[9]:"";
  m=(25-f)/2;O=(9-F)/2; for(int i=0,q=0;i<7;i++){st[i]=q;for(int j=0;j<sz[i];j++)gof[q++]=i;}
  for(int i=0;i<25;i++)sg[i]=i<f?i:f+((i-f)^1);
  nor=0;for(int a=0;a<25;a++)for(int b=a+1;b<25;b++){int x=min(sg[a],sg[b]),y=max(sg[a],sg[b]);
     if(make_pair(x,y)<make_pair(a,b)){id[a][b]=id[b][a]=id[x][y];w1[a][b]=w1[b][a]=0;wt[id[x][y]]=2;}
     else{id[a][b]=id[b][a]=nor;w1[a][b]=w1[b][a]=1;wt[nor++]=1;}}
  int NW=F+O; map<string,map<int,int>> H; double t0=clock();u64 mv=0,acc=0;int best=999;
  while((clock()-t0)/CLOCKS_PER_SEC<secs){
    tname="";for(int i=0;i<F;i++){string sv=tname;while(!setup(W[i],true))tname=sv;} for(int i=F;i<NW;i++)setup(W[i],false);
    if(want!=""&&want!=tname)continue;
    memset(cnt,0,sizeof cnt);cost=300;for(int i=0;i<NW;i++)for(int g=0;g<7;g++)addg(W[i],g,1);
    int rb=cost;double T=T0,al=pow(T1/T0,4096.0/steps);
    for(u64 it=0;it<(u64)steps;it++){ if((it&4095)==0){T*=al; if((it&0xfffff)==0&&(clock()-t0)/CLOCKS_PER_SEC>secs)break;}
      int wi=F==9?R(9):R(NW); Wk&w=W[wi]; int q[4],nq=0,kind=0,a=0,b=0; int old=cost; int pos[4];
      auto touch=[&](int k){for(int i=0;i<nq;i++)addg(w,q[i],k);};
      auto ag=[&](int g){for(int i=0;i<nq;i++)if(q[i]==g)return;q[nq++]=g;};
      if(!w.fix){a=R(25);b=R(25);if(gof[a]==gof[b])continue;ag(gof[a]);ag(gof[b]);touch(-1);swap(w.seat[a],w.seat[b]);touch(1);}
      else { int nf=w.fs.size(),nc=w.cs.size(); int r=R(nf+nc);
        if(r<nf){ if(nf<2)continue; a=w.fs[r];b=w.fs[R(nf)];if(gof[a]==gof[b])continue;ag(gof[a]);ag(gof[b]);touch(-1);swap(w.seat[a],w.seat[b]);touch(1);}
        else { r-=nf;int r2=R(nc);auto&x=w.cs[r];auto&y=w.cs[r2]; int fl=R(2);
          if(r==r2){ if(gof[x[0]]==gof[x[1]])continue; kind=2;a=r;ag(gof[x[0]]);ag(gof[x[1]]);touch(-1);swap(w.seat[x[0]],w.seat[x[1]]);touch(1);}
          else { if(gof[x[0]]==gof[y[0]]&&gof[x[1]]==gof[y[1]]&&!fl)continue; kind=3;a=r;b=r2;ag(gof[x[0]]);ag(gof[x[1]]);ag(gof[y[0]]);ag(gof[y[1]]);touch(-1);
             pos[0]=w.seat[x[0]];pos[1]=w.seat[x[1]];pos[2]=w.seat[y[0]];pos[3]=w.seat[y[1]];
             w.seat[x[0]]=pos[2+fl];w.seat[x[1]]=pos[3-fl];w.seat[y[0]]=pos[0];w.seat[y[1]]=pos[1];touch(1);} } }
      mv++; int d=cost-old;
      if(d<=0||U()<exp(-d/T)){acc++;if(cost<rb)rb=cost; if(cost<best||cost==0||(cost<=keep&&d<0)){best=min(best,cost);
           printf("SOL %d %s",cost,tname.c_str());for(int i=0;i<NW;i++){printf(" |%c",W[i].fix?'F':'M');for(int j=0;j<25;j++)printf(" %d",W[i].seat[j]);}puts("");fflush(stdout); if(cost==0)break;}}
      else { touch(-1); if(kind==0)swap(w.seat[a],w.seat[b]); else if(kind==2){auto&x=w.cs[a];swap(w.seat[x[0]],w.seat[x[1]]);}
             else{auto&x=w.cs[a];auto&y=w.cs[b];w.seat[x[0]]=pos[0];w.seat[x[1]]=pos[1];w.seat[y[0]]=pos[2];w.seat[y[1]]=pos[3];} touch(1);} }
    H[tname][rb]++; }
  for(auto&h:H){printf("TYPE %s",h.first.c_str());for(auto&q:h.second)printf(" %d:%d",q.first,q.second);puts("");}
  printf("moves %.3g acc %.3g best %d\n",(double)mv,(double)acc/mv,best);}

/* Anneal one round's lane layout so that L copies of it, relabelled by f^r on bowlers and s^r on lane pairs (f, s of
   order L), are lane-exact together. usage: symsa seed sec WM < in ; in: v n L R, f cycles (v ints), s (n ints), per week: K, K lines "lane size p.."
   Prints cost, f cycles, then per week the lane of each group. WM = weight on exactness inside round 1.
   The season count of bowler b on lane l is the sum of c over the orbit of (b,l) under (f,s); S holds it per orbit. */
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <ctime>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;
static uint64_t rs; static inline unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);} static inline double ur(){return (rnd()&0xffffff)/16777216.0;}
int v,n,L,R,o[64],at[64],sg[16],ps[4][16],c[64][16],S[64][16],lo,hi,l1o,l1h,full; double WM,C; struct G{int lane,s,p[4];}; vector<vector<G>> W;
uint64_t Z[64]; vector<uint64_t> base;
static inline double pS(int t){int d=t<lo?lo-t:t>hi?t-hi:0;return d*d;} static inline double pc(int t){int d=t<l1o?l1o-t:t>l1h?t-l1h:0;return WM*d;}
static inline void addS(int b,int l,int x){int i=at[b];if(i<full){int&y=S[i/L][ps[i%L][l]];C-=pS(y);y+=x;C+=pS(y);}else for(int r=0;r<L;r++){int&y=S[full/L+i-full][ps[r][l]];C-=pS(y)/L;y+=x;C+=pS(y)/L;}}
static inline void add(int b,int l,int x){C-=pc(c[b][l]);c[b][l]+=x;C+=pc(c[b][l]);addS(b,l,x);}
static inline void mv(G&g,int l){for(int i=0;i<g.s;i++){add(g.p[i],g.lane,-1);add(g.p[i],l,1);}g.lane=l;}
void sw(int i,int j){int a=o[i],b=o[j];for(int l=0;l<n;l++){addS(a,l,-c[a][l]);addS(b,l,-c[b][l]);}swap(o[i],o[j]);at[a]=j;at[b]=i;for(int l=0;l<n;l++){addS(a,l,c[a][l]);addS(b,l,c[b][l]);}}
int reps(){int f[64],h[64];for(int i=0;i<v;i++)f[o[i]]=i<full?o[i-i%L+(i+1)%L]:o[i];int x=0;for(int i=0;i<v;i++)h[i]=i;
  for(int r=1;r<=L/2;r++){for(int i=0;i<v;i++)h[i]=f[h[i]];for(auto&w:W)for(auto&g:w){uint64_t q=0;for(int i=0;i<g.s;i++)q^=Z[h[g.p[i]]];if(binary_search(base.begin(),base.end(),q))x+=g.s==2?1:3;}}return x;}
int main(int ac,char**av){rs=88172645463325252ULL^(strtoull(av[1],0,10)*0x9E3779B97F4A7C15ULL);for(int i=0;i<20;i++)rnd();double sec=atof(av[2]);WM=atof(av[3]);for(auto&z:Z)z=((uint64_t)rnd()<<33)^((uint64_t)rnd()<<11)^rnd();
  if(scanf("%d %d %d %d",&v,&n,&L,&R)!=4)return 1;full=v-v%L;for(int i=0;i<v;i++){scanf("%d",o+i);at[o[i]]=i;}for(int i=0;i<n;i++)scanf("%d",sg+i);
  for(int l=0;l<n;l++)ps[0][l]=l;for(int r=1;r<L;r++)for(int l=0;l<n;l++)ps[r][sg[l]]=ps[r-1][l]; /* ps[r]=s^-r */
  lo=L*R/n;hi=(L*R+n-1)/n;l1o=R/n;l1h=(R+n-1)/n;W.resize(R);C=0;for(int k=0;k<full/L+v-full;k++)for(int l=0;l<n;l++)C+=pS(0)/(k<full/L?1:L);C+=v*n*pc(0);
  for(auto&w:W){int K;scanf("%d",&K);w.resize(K);for(auto&g:w){scanf("%d %d",&g.lane,&g.s);uint64_t q=0;for(int i=0;i<g.s;i++){scanf("%d",&g.p[i]);add(g.p[i],g.lane,1);q^=Z[g.p[i]];}base.push_back(q);}}sort(base.begin(),base.end());
  int rp=reps();double best=1e9;auto BW=W;int bo[64];clock_t t0=clock();double TH=getenv("TH")?atof(getenv("TH")):0.9,TE=getenv("TE")?atof(getenv("TE")):0.15;long IT=getenv("IT")?atol(getenv("IT")):30000000,n_it=0;
  while(best>1e-6&&(double)(clock()-t0)/CLOCKS_PER_SEC<sec){double T=TH;for(long it=0;it<IT&&best>1e-6;it++,n_it++){if(it%1024==0)T=TH*pow(TE/TH,(double)it/IT);double u=ur(),C0=C;
    if(u<0.04){int i=rnd()%v,j=rnd()%v;if(i==j||(i<full&&j<full&&i/L==j/L))continue;sw(i,j);double d=C-C0;int r2;if((d<=0||ur()<exp(-d/T))&&(r2=reps())<=rp)rp=r2;else{sw(i,j);continue;}}
    else{auto&w=W[rnd()%R];if(u<0.75){int a=rnd()%n,b=rnd()%n;if(a==b)continue;auto s2=[&](){for(auto&g:w)if(g.lane==a)mv(g,b);else if(g.lane==b)mv(g,a);};s2();double d=C-C0;if(d>0&&ur()>=exp(-d/T)){s2();continue;}}
      else{G&x=w[rnd()%w.size()],&y=w[rnd()%w.size()];if(x.s!=2||y.s!=2||x.lane==y.lane)continue;int a=x.lane,b=y.lane;mv(x,b);mv(y,a);double d=C-C0;if(d>0&&ur()>=exp(-d/T)){mv(x,a);mv(y,b);continue;}}}
    if(C<best-1e-6){best=C;BW=W;memcpy(bo,o,sizeof o);}}
  }
  fprintf(stderr,"cpu %.1f, %.1fM moves, best %g\n",(double)(clock()-t0)/CLOCKS_PER_SEC,n_it/1e6,best);
  printf("%g %d\n",best<1e-6?0:best,rp);for(int i=0;i<v;i++)printf("%d ",bo[i]);printf("\n");for(auto&w:BW){for(auto&g:w)printf("%d ",g.lane);printf("\n");}}

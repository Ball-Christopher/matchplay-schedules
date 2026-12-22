/* Closest trial: 37 in 13, mix 1/1/11, no symmetry. Start = the 38-bowler draw (35-asym-38) without one bowler, or random (p=-1).
   Moves: swap two bowlers within a week, or change which couples of a group score. cost = sum over couples (times scored-1)^2 + W * mix error.
   Keeps the best state with every mix exact. usage: near seed seconds T0 T1 Msteps out startfile */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <ctime>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;typedef uint64_t u64;static u64 s[2];static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline int ri(int n){return (int)((rn()>>32)*(u64)n>>32);}static inline double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
struct Gp{int n,m;int b[4];};static vector<Gp> W[13],B0[13],BB[13];static bool log4;static long hits;static vector<u64> sig;static int num[37][37],cnt[37][4],cost,dev;const int tg[4]={0,1,1,11};int WT=2;
static const int A[6]={1,2,2,3,3,3},Z[6]={0,0,1,0,1,2};
static inline void app(const Gp&g,int d){int dg[4]={0};int E=g.n*(g.n-1)/2;for(int e=0;e<E;e++)if(g.m>>e&1){int x=g.b[A[e]],y=g.b[Z[e]];dg[A[e]]++;dg[Z[e]]++;int&c=num[max(x,y)][min(x,y)];cost+=2*d*(c-1)+1;c+=d;}
  for(int i=0;i<g.n;i++){int&c=cnt[g.b[i]][dg[i]];int t=tg[dg[i]];int o=abs(c-t);c+=d;int z=abs(c-t)-o;dev+=z;cost+=WT*z;}}
int main(int c,char**v){log4=getenv("LOG4");int seed=atoi(v[1]);double lim=atof(v[2]),T0=atof(v[3]),T1=atof(v[4]);long NS=atof(v[5])*1e6;s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed*0xD1B54A32D192ED03ULL+7;for(int i=0;i<50;i++)rn();if(getenv("WT"))WT=atoi(getenv("WT"));
  FILE*f=fopen(v[7],"r");char ln[8192];int w=0;while(fgets(ln,8192,f)&&w<13){for(char*t=strtok(ln,"|");t;t=strtok(0,"|")){Gp g;g.n=0;int x,u;while(sscanf(t,"%d%n",&x,&u)==1){g.b[g.n++]=x;t+=u;}if(!g.n)continue;if(sscanf(t," / %d",&g.m)!=1)g.m=(1<<g.n*(g.n-1)/2)-1;B0[w].push_back(g);}w++;}fclose(f);
  clock_t t0=clock();int best=9999;long tot=0;int runs=0;vector<int> h(200,0);
  while((double)(clock()-t0)/CLOCKS_PER_SEC<lim){runs++;for(int i=0;i<13;i++)W[i]=B0[i];memset(num,0,sizeof num);memset(cnt,0,sizeof cnt);cost=666+WT*13*37;dev=13*37;for(auto&w:W)for(auto&g:w)app(g,1);
    double T=T0,al=pow(T1/T0,1.0/(NS/1000));int rb=9999;
    for(long it=0;it<NS;it++){if(it%1000==0){T*=al;if(it%1000000==0&&(double)(clock()-t0)/CLOCKS_PER_SEC>lim)break;}tot++;auto&w=W[ri(13)];Gp&g=w[ri(w.size())];int old=cost,od=dev;
      if(ri(12)==0){int E=g.n*(g.n-1)/2,m=ri(3)?g.m^1<<ri(E):ri(2)?(1<<E)-1:1+ri((1<<E)-1);if(!m||m==g.m)continue;Gp q=g;app(g,-1);g.m=m;app(g,1);
        if(cost>old&&rd()>=exp((old-cost)/T)){app(g,-1);g=q;app(g,1);continue;}}
      else{Gp&q=w[ri(w.size())];int i=ri(g.n),j=ri(q.n);if(&g==&q){if(i==j||g.m==(1<<g.n*(g.n-1)/2)-1)continue;app(g,-1);swap(g.b[i],g.b[j]);app(g,1);if(cost>old&&rd()>=exp((old-cost)/T)){app(g,-1);swap(g.b[i],g.b[j]);app(g,1);continue;}}
        else{app(g,-1);app(q,-1);swap(g.b[i],q.b[j]);app(g,1);app(q,1);if(cost>old&&rd()>=exp((old-cost)/T)){app(g,-1);app(q,-1);swap(g.b[i],q.b[j]);app(g,1);app(q,1);continue;}}}
      if(!dev&&cost==4&&log4){u64 k=0;for(int i=0;i<37;i++)for(int j=0;j<i;j++)if(num[i][j]!=1)k=k*2741+(i*37+j)*2+(num[i][j]>1);hits++;if(find(sig.begin(),sig.end(),k)==sig.end())sig.push_back(k);}
      if(!dev&&cost<rb){rb=cost;if(cost<best){best=cost;for(int i=0;i<13;i++)BB[i]=W[i];}if(!cost)break;}}
    h[min(rb,199)]++;if(!best)break;}
  if(best<9999){int miss=0;memset(num,0,sizeof num);for(auto&w:BB)for(auto&g:w)app(g,1);for(int i=0;i<37;i++)for(int j=0;j<i;j++)miss+=!num[i][j];FILE*o=fopen(v[6],"w");for(auto&w:BB){for(auto&g:w){for(int i=0;i<g.n;i++)fprintf(o,"%d ",g.b[i]);fprintf(o,"/ %d | ",g.m);}fprintf(o,"\n");}fclose(o);printf("%s best cost %d missing %d of 666 ",v[7],best,miss);}
  printf("%s runs %d moves %.0fM hist",v[7],runs,tot/1e6);for(int i=0;i<200;i++)if(h[i])printf(" %d:%d",i,h[i]);if(log4)printf(" steps at 664 %ld, different sets of missing and repeated couples %zu",hits,sig.size());puts("");}

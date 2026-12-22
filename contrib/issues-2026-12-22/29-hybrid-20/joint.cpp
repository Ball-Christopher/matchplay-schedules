/* Anneal the groups AND the lane pairs of a one-meeting 20-bowler hybrid (8 weeks, mix 1/3/4, 7 lane pairs, no wraps) together,
   under a cyclic symmetry of prime order P acting on bowlers, weeks and lane pairs at once (P=1: none).
   usage: joint P fb fw fl seed seconds steps(M) T0 T1 LW MW outprefix [stopAfter]
   fb fw fl = fixed bowlers, weeks, lane pairs (-1 = random each run). LW = lane weight (0 = groups only), MW = mix weight.
   State: at[w][p] = lane. Every move is applied to the whole orbit, so the symmetry is always kept.
   Output line per zero: 8 weeks separated by '|', each 20 lane digits. */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <ctime>
#include <cstdint>
#include <map>
#include <string>
using namespace std;
enum{V=20,R=8,N=7};
static uint64_t s0,s1;
static inline uint64_t rn(){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
static inline int ri(int n){return (int)((rn()>>32)*(uint64_t)n>>32);}
static inline double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
static int P,LW,MW,gb[5][V],gw[5][R],gl[5][N];
static int at[R][V],sz[R][N],met[V][V],vis[V][N],fm[V][5],cost;static uint32_t mk[R][N];
static const int want[5]={0,0,1,3,4};
static inline int lc(int v){return v<1?1-v:v>2?v-2:0;}
static inline void meet(int a,int b,int g){int c=met[a][b];met[a][b]=met[b][a]=c+g;cost+=g>0?2*c-1:3-2*c;}
static inline void lanev(int p,int L,int g){int c=vis[p][L];cost+=LW*(lc(c+g)-lc(c));vis[p][L]=c+g;}
static inline void fmt(int p,int k,int g){int c=fm[p][k];cost+=MW*(abs(c+g-want[k])-abs(c-want[k]));fm[p][k]=c+g;}
static inline void sw(int w,int x,int y){int a=at[w][x],b=at[w][y];uint32_t A=mk[w][a]&~(1u<<x),B=mk[w][b]&~(1u<<y);
  for(uint32_t m=A;m;m&=m-1){int q=__builtin_ctz(m);meet(x,q,-1);meet(y,q,1);}
  for(uint32_t m=B;m;m&=m-1){int q=__builtin_ctz(m);meet(y,q,-1);meet(x,q,1);}
  mk[w][a]=A|1u<<y;mk[w][b]=B|1u<<x;at[w][x]=b;at[w][y]=a;
  lanev(x,a,-1);lanev(x,b,1);lanev(y,b,-1);lanev(y,a,1);
  int ka=sz[w][a],kb=sz[w][b];if(ka!=kb){fmt(x,ka,-1);fmt(x,kb,1);fmt(y,kb,-1);fmt(y,ka,1);}}
static inline void swl(int w,int a,int b){uint32_t A=mk[w][a],B=mk[w][b];for(uint32_t m=A;m;m&=m-1){int p=__builtin_ctz(m);lanev(p,a,-1);lanev(p,b,1);at[w][p]=b;}
  for(uint32_t m=B;m;m&=m-1){int p=__builtin_ctz(m);lanev(p,b,-1);lanev(p,a,1);at[w][p]=a;}mk[w][a]=B;mk[w][b]=A;int t=sz[w][a];sz[w][a]=sz[w][b];sz[w][b]=t;}
static void perm(int n,int f,int o[5][20]){for(int k=0;k<P;k++)for(int i=0;i<n;i++)o[k][i]=i<n-f?i/P*P+(i%P+k)%P:i;}
static bool init(){/* random invariant start with sizes 0,2,3,4, 50 groups, 10 doubles, 20 trios */
  memset(at,-1,sizeof at);int cd=0,ct=0,cf=0;
  for(int w=0;w<R;w++){if(at[w][0]>=0)continue;bool fx=gw[P>1?1:0][w]==w&&P>1;int tr=0;
    for(;;){if(++tr>20000)return false;int a[V],c[N]={0};memset(a,-1,sizeof a);bool ok=true;
      for(int x=0;x<V&&ok;x++)if(a[x]<0){int L=ri(N);if(fx){bool bf=gb[1][x]==x;if(bf&&gl[1][L]!=L){int t=0;while(gl[1][L]!=L&&++t<50)L=ri(N);if(gl[1][L]!=L)return false;}
          for(int k=0;k<P;k++)if(a[gb[k][x]]<0){a[gb[k][x]]=gl[k][L];if(++c[gl[k][L]]>4)ok=false;}}
        else{a[x]=L;if(++c[L]>4)ok=false;}}
      if(!ok)continue;for(int L=0;L<N;L++)if(c[L]==1)ok=false;if(!ok)continue;
      int m=fx?1:P;for(int L=0;L<N;L++){cd+=m*(c[L]==2);ct+=m*(c[L]==3);cf+=m*(c[L]==4);}
      if(cd>10||ct>20||cf>20)return false;
      for(int k=0;k<P;k++)for(int x=0;x<V;x++)at[gw[k][w]][gb[k][x]]=gl[k][a[x]];break;}}
  return cd==10&&ct==20&&cf==20;}
static void setup(){memset(met,0,sizeof met);memset(vis,0,sizeof vis);memset(fm,0,sizeof fm);memset(mk,0,sizeof mk);memset(sz,0,sizeof sz);
  for(int w=0;w<R;w++)for(int p=0;p<V;p++){mk[w][at[w][p]]|=1u<<p;sz[w][at[w][p]]++;}
  for(int w=0;w<R;w++)for(int p=0;p<V;p++){vis[p][at[w][p]]++;fm[p][sz[w][at[w][p]]]++;for(int q=0;q<p;q++)if(at[w][p]==at[w][q]){met[p][q]++;met[q][p]++;}}
  cost=0;for(int p=0;p<V;p++){for(int q=0;q<p;q++)cost+=(met[p][q]-1)*(met[p][q]-1);for(int L=0;L<N;L++)cost+=LW*lc(vis[p][L]);for(int k=2;k<5;k++)cost+=MW*abs(fm[p][k]-want[k]);}}
int main(int c,char**v){P=atoi(v[1]);int fb0=atoi(v[2]),fw0=atoi(v[3]),fl0=atoi(v[4]);long seed=atol(v[5]);double lim=atof(v[6]);long S=atof(v[7])*1e6;double T0=atof(v[8]),T1=atof(v[9]);LW=atoi(v[10]);MW=atoi(v[11]);long stop=c>13?atol(v[13]):1;
  s0=seed*0x9E3779B97F4A7C15ULL+1;s1=seed*0xD1B54A32D192ED03ULL+7;for(int i=0;i<50;i++)rn();
  time_t t0=time(0);map<string,map<int,int>> H;long runs=0,moves=0,found=0;clock_t ck=clock();int o[5][20];
  while(time(0)-t0<lim&&found<stop){int fb,fw,fl;for(;;){fb=fb0>=0?fb0:V%P+P*ri(P==2?4:2);fw=fw0>=0?fw0:R%P+P*ri(R/P+1);fl=fl0>=0?fl0:N%P+P*ri(N/P+1);if(fb<=V&&fw<=R&&fl<=N)break;}
    if(P==1)fb=fw=fl=0;
    perm(V,fb,o);for(int k=0;k<P;k++)for(int i=0;i<V;i++)gb[k][i]=o[k][i];perm(R,fw,o);for(int k=0;k<P;k++)for(int i=0;i<R;i++)gw[k][i]=o[k][i];perm(N,fl,o);for(int k=0;k<P;k++)for(int i=0;i<N;i++)gl[k][i]=o[k][i];
    int t=0;while(!init()&&++t<3000);if(t>=3000)continue;setup();
    double T=T0,al=pow(T1/T0,1.0/(S/1024));int best=cost;long it=0;
    for(;it<S;it++){if(!(it&1023))T*=al;int old=cost,w=ri(R),n=0,X[5],Y[5],Wk[5];bool lm=LW&&!(rn()&7);
      int x,y;if(lm){x=ri(N);y=ri(N);if(x==y||!(mk[w][x]|mk[w][y]))continue;}else{x=ri(V);y=ri(V);if(at[w][x]==at[w][y])continue;}
      bool ok=true;for(int k=0;k<P&&ok;k++){int a=lm?gl[k][x]:gb[k][x],b=lm?gl[k][y]:gb[k][y],u=gw[k][w];bool dup=false;
        for(int i=0;i<n;i++)if(Wk[i]==u){if((X[i]==a&&Y[i]==b)||(X[i]==b&&Y[i]==a))dup=true;else if(X[i]==a||X[i]==b||Y[i]==a||Y[i]==b)ok=false;}
        if(!dup){X[n]=a;Y[n]=b;Wk[n++]=u;}}
      if(!ok)continue;
      for(int i=0;i<n;i++)lm?swl(Wk[i],X[i],Y[i]):sw(Wk[i],X[i],Y[i]);
      if(cost>old&&rd()>=exp((old-cost)/T)){for(int i=n-1;i>=0;i--)lm?swl(Wk[i],X[i],Y[i]):sw(Wk[i],X[i],Y[i]);continue;}
      if(cost<best){best=cost;if(!cost)break;}}
    runs++;moves+=it;char nm[40];sprintf(nm,"fb%d fw%d fl%d",fb,fw,LW?fl:0);H[nm][best]++;
    if(!best){int z=cost;setup();if(cost||z){puts("BUG");return 2;}found++;char fn[300];snprintf(fn,300,"%s.txt",v[12]);FILE*f=fopen(fn,"a");for(int w=0;w<R;w++){for(int p=0;p<V;p++)fputc('0'+at[w][p],f);fputc(w<R-1?'|':'\n',f);}fclose(f);}}
  printf("P%d runs %ld moves %.2e rate %.1fM/s found %ld\n",P,runs,(double)moves,moves/1e6/((clock()-ck)/(double)CLOCKS_PER_SEC),found);
  for(auto&h:H){printf("%s:",h.first.c_str());int k=0;for(auto&e:h.second)if(k++<6)printf(" %d:%d",e.first,e.second);puts("");}}

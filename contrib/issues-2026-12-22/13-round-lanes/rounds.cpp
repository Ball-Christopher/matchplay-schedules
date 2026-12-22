/* Even lanes within every round of a season of 1 to 4 one-meeting rounds, by annealing. Any season file (prep.py writes the input).
   Kept: each round's groups up to a renaming of its bowlers inside classes of equal round mix, so every couple count and season mix.
   Free: the lane pair of every group, the order of weeks inside a round, the bowlers' names in rounds 2 and later.
   Restart: (1) each round alone from random lanes until its own counts are as even as wanted; (2) names and whole-round lane renamings of the
   later rounds until the season is even (the "matching"); (3) everything together, with same-lane moves. Every score is incremental and is
   checked against a full recount after every restart.
   usage: rounds in.txt seed restarts itA itB itC [from=0|1]   (from=1: start from the file as it is; SOL=file: from that file's last solution)
     weights and temperatures from the environment (defaults below)
   Prints a line "SOL O S X2 X3 Q M maxstay wraps | order | lanes | names" for each new best. */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <cstdint>
#include <vector>
#include <map>
#include <algorithm>
#include <ctime>
using namespace std;
static uint64_t rs=88172645463325252ULL;static inline uint32_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs>>16;}static inline int rn(int n){return (uint64_t)rnd()*n>>32;}
static float lg[65536];static inline float nl(){return lg[rnd()&65535];}static double env(const char*k,double d){char*e=getenv(k);return e?atof(e):d;}
enum{B=48,N=16,T=64,RM=4,GM=24};
struct Grp{int s,p[4];};
static int v,n,L,W,len[RM],off[RM+1],rd[T],K[T],lim2,lim3,limw;static Grp g[T][GM];static vector<pair<int,int>> of[RM][B];static int cls[RM][B];static vector<int> mem[RM][B];
static int8_t ps[T],pr[RM][T];                              /* visits outside floor..ceil, by count */
struct St{int8_t l[T][GM];int8_t ord[T],pos[T];int8_t pm[RM][B];};
static St s,start;static int8_t at[T+2][B];                 /* at[position+1][bowler] = lane pair */
static int8_t c[RM][B][N],tt[B][N];static int sb[B];static int O,S,Q[RM],Qs,X2,X3,M,wr;static uint8_t use2[T][N],usebig[T][N]; /* 2-ways / bigger groups on a lane pair */
static uint8_t c2[B*B],ch[1<<18];static uint64_t Z[B];
static double WO,WS,WR,WX,WM;
static inline double cost(){return WO*O+WS*S+WR*Qs+WX*(max(0,X2-lim2)+3*max(0,X3-lim3))+WM*M;}
static inline void cnt(int r,int b,int a,int d){          /* bowler b, round r: one visit moves from lane pair a to d */
  int8_t*q=c[r][b],*z=tt[b];int e=pr[r][q[a]-1]+pr[r][q[d]+1]-pr[r][q[a]]-pr[r][q[d]];Q[r]+=e;Qs+=e;int f=ps[z[a]-1]+ps[z[d]+1]-ps[z[a]]-ps[z[d]];
  q[a]--;q[d]++;z[a]--;z[d]++;if(f){O-=sb[b]>0;sb[b]+=f;S+=f;O+=sb[b]>0;}}
static inline void movg(int w,int i,int x){int r=rd[w],a=s.l[w][i],t=s.pos[w];const Grp&G=g[w][i];for(int j=0;j<G.s;j++){int b=s.pm[r][G.p[j]];cnt(r,b,a,x);M+=(at[t][b]==x)+(at[t+2][b]==x)-(at[t][b]==a)-(at[t+2][b]==a);at[t+1][b]=x;}
  uint8_t*u=G.s==2?use2[w]:usebig[w];wr-=use2[w][a]==2;if(a!=x)wr-=use2[w][x]==2;u[a]--;u[x]++;wr+=use2[w][a]==2;if(a!=x)wr+=use2[w][x]==2;s.l[w][i]=x;}
static inline void swlane(int w,int a,int b){for(int i=0;i<K[w];i++){int x=s.l[w][i];if(x==a)movg(w,i,b);else if(x==b)movg(w,i,a);}}
static inline void grp(int w,int i,int d){const Grp&G=g[w][i];int r=rd[w];if(G.s==2){int a=s.pm[r][G.p[0]],b=s.pm[r][G.p[1]];if(a>b)swap(a,b);uint8_t&z=c2[a*B+b];if(d>0)X2+=z++>0;else X2-=--z>0;}
  else{uint64_t h=0;for(int j=0;j<G.s;j++)h+=Z[s.pm[r][G.p[j]]];uint8_t&z=ch[h>>46];if(d>0)X3+=z++>0;else X3-=--z>0;}}
static void full(){memset(c,0,sizeof c);memset(tt,0,sizeof tt);memset(at,-1,sizeof at);memset(at[W+1],-2,B);memset(use2,0,sizeof use2);memset(usebig,0,sizeof usebig);memset(c2,0,sizeof c2);memset(ch,0,sizeof ch);O=S=Qs=X2=X3=M=wr=0;memset(Q,0,sizeof Q);
  for(int w=0;w<W;w++){for(int i=0;i<K[w];i++){int r=rd[w],l=s.l[w][i];for(int j=0;j<g[w][i].s;j++){int b=s.pm[r][g[w][i].p[j]];c[r][b][l]++;tt[b][l]++;at[s.pos[w]+1][b]=l;}(g[w][i].s==2?use2:usebig)[w][l]++;grp(w,i,1);}for(int l=0;l<n;l++)wr+=use2[w][l]==2;}
  for(int b=0;b<v;b++){sb[b]=0;for(int l=0;l<n;l++){sb[b]+=ps[tt[b][l]];for(int r=0;r<L;r++)Q[r]+=pr[r][c[r][b][l]];}S+=sb[b];O+=sb[b]>0;for(int t=1;t<W;t++)M+=at[t][b]==at[t+1][b];}for(int r=0;r<L;r++)Qs+=Q[r];}
static void wkswap(int a,int b){if(a>b)swap(a,b);auto pr=[&](int t){int m=0;for(int x=0;x<v;x++)m+=at[t][x]==at[t+1][x];return m;};int ts[4]={a,a+1,b,b+1};for(int i=0;i<4;i++)if(i!=2||b!=a+1)M-=pr(ts[i]);int8_t t[B];memcpy(t,at[a+1],B);memcpy(at[a+1],at[b+1],B);memcpy(at[b+1],t,B);for(int i=0;i<4;i++)if(i!=2||b!=a+1)M+=pr(ts[i]);swap(s.ord[a],s.ord[b]);s.pos[s.ord[a]]=a;s.pos[s.ord[b]]=b;}
static inline bool has(int w,int i,int x){for(int j=0;j<g[w][i].s;j++)if(g[w][i].p[j]==x)return true;return false;}
static void names(int r,int x,int y){int a=s.pm[r][x],b=s.pm[r][y];for(auto&z:of[r][x])grp(z.first,z.second,-1);for(auto&z:of[r][y])if(!has(z.first,z.second,x))grp(z.first,z.second,-1);
  swap(s.pm[r][x],s.pm[r][y]);for(auto&z:of[r][x])grp(z.first,z.second,1);for(auto&z:of[r][y])if(!has(z.first,z.second,x))grp(z.first,z.second,1);
  O-=(sb[a]>0)+(sb[b]>0);S-=sb[a]+sb[b];int sa=0,sc=0;for(int l=0;l<n;l++){int d=c[r][b][l]-c[r][a][l];c[r][a][l]+=d;c[r][b][l]-=d;tt[a][l]+=d;tt[b][l]-=d;sa+=ps[tt[a][l]];sc+=ps[tt[b][l]];}sb[a]=sa;sb[b]=sc;O+=(sa>0)+(sc>0);S+=sa+sc;
  int p=off[r],q=off[r+1];auto e=[&](int t){return (at[t][a]==at[t+1][a])+(at[t][b]==at[t+1][b]);};M-=e(p)+e(q);for(int t=p+1;t<=q;t++)swap(at[t][a],at[t][b]);M+=e(p)+e(q);}
static void perm(int r,int a,int b){for(int w=off[r];w<off[r+1];w++)swlane(w,a,b);}   /* two lane pairs change places in a whole round */
static int maxstay(){int m=0;for(int b=0;b<v;b++){int k=0;for(int t=1;t<W;t++)k+=at[t][b]==at[t+1][b];m=max(m,k);}return m;}
static long moves,acc;
/* mode 1: lanes of round R only, stop at Q[R]<=stop. mode 2: names and whole-round lane swaps, stop when the season is even. mode 3: all */
static double key(){return 1e8*O+1e6*S+1e5*(max(0,X2-lim2)+max(0,X3-lim3))+1e3*Qs+M;}
static St bs;static double bk;
static void anneal(int mode,int R,long it,double T0,double T1,int stop){double C=cost(),Te=T0;double fac=pow(T1/T0,512./it);if(mode==3){bk=key();bs=s;}
  for(long i=0;i<it;i++){if(!(i&511)&&i)Te*=fac;moves++;double th=C+Te*nl();uint32_t u=rnd()&1023;double e;
    if(mode==2||(mode==3&&u<230)){if(L<2)continue;int r=1+rn(L-1);if((mode==2&&u<100)||(mode==3&&u<8)){int a=rn(n),b=rn(n-1);b+=b>=a;perm(r,a,b);e=cost();if(e<=th)C=e,acc++;else perm(r,a,b);}
      else{int x=rn(v);auto&m=mem[r][cls[r][x]];if(m.size()<2)continue;int y=m[rn(m.size())];if(x==y)continue;names(r,x,y);e=cost();if(e<=th)C=e,acc++;else names(r,x,y);}
      if(mode==2&&!S&&X2<=lim2&&X3<=lim3)return;}
    else if(mode==3&&u<320){int r=rn(L);if(len[r]<2)continue;int a=rn(len[r]),b=rn(len[r]-1);b+=b>=a;a+=off[r];b+=off[r];wkswap(a,b);e=cost();if(e<=th)C=e,acc++;else wkswap(a,b);}
    else{int w=mode==1?off[R]+rn(len[R]):rn(W);
      if(u<850){int a=rn(n),b=rn(n-1);b+=b>=a;swlane(w,a,b);e=cost();if(e<=th)C=e,acc++;else swlane(w,a,b);}
      else if(u<960){int x=rn(K[w]),y=rn(K[w]);int a=s.l[w][x],b=s.l[w][y];if(a==b||g[w][x].s!=2||g[w][y].s!=2)continue;movg(w,x,b);movg(w,y,a);e=cost();if(e<=th)C=e,acc++;else{movg(w,x,a);movg(w,y,b);}}
      else{int x=rn(K[w]),a=s.l[w][x],b=rn(n);if(a==b||g[w][x].s!=2||usebig[w][b]||use2[w][b]>1)continue;movg(w,x,b);e=cost();if(wr<=limw&&e<=th)C=e,acc++;else movg(w,x,a);}
      if(mode==1&&Q[R]<=stop)return;}
    if(mode==3&&C<1e6){double k=key();if(k<bk){bk=k;bs=s;if(!k)return;}}}}
int main(int ac,char**av){if(ac<7)return 1;FILE*f=fopen(av[1],"r");if(!f||fscanf(f,"%d %d %d",&v,&n,&L)!=3)return 1;for(int r=0;r<L;r++){if(fscanf(f,"%d",len+r)!=1)return 1;off[r+1]=off[r]+len[r];for(int w=off[r];w<off[r+1];w++)rd[w]=r;}W=off[L];
  if(fscanf(f,"%d %d %d",&lim2,&lim3,&limw)!=3)return 1;for(int w=0;w<W;w++){if(fscanf(f,"%d",K+w)!=1)return 1;for(int i=0;i<K[w];i++){int l;if(fscanf(f,"%d %d",&l,&g[w][i].s)!=2)return 1;s.l[w][i]=l;for(int j=0;j<g[w][i].s;j++){if(fscanf(f,"%d",g[w][i].p+j)!=1)return 1;of[rd[w]][g[w][i].p[j]].push_back({w,i});}}}
  for(int r=0;r<L;r++)for(int b=0;b<v;b++){if(fscanf(f,"%d",&cls[r][b])!=1)return 1;mem[r][cls[r][b]].push_back(b);}
  for(int i=0;i<65536;i++)lg[i]=-log((i+.5)/65536);rs^=(atoll(av[2])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<50;i++)rnd();for(auto&z:Z)z=((uint64_t)rnd()<<32)^rnd()^((uint64_t)rnd()<<47);
  auto pn=[&](int Ln,int x){int lo=Ln/n,hi=(Ln+n-1)/n;return x<lo?lo-x:x>hi?x-hi:0;};for(int x=0;x<T;x++){ps[x]=pn(W,x);for(int r=0;r<L;r++)pr[r][x]=pn(len[r],x);}
  int RS=atoi(av[3]);long iA=atol(av[4]),iB=atol(av[5]),iC=atol(av[6]);int from=ac>7?atoi(av[7]):0;WO=env("WO",0);WS=env("WS",3);WR=env("WR",3);WX=env("WX",3);WM=env("WM",1);double T0=env("T0",1),T1=env("T1",.2),A0=env("A0",1),A1=env("A1",.25);int stop=env("STOP",0);
  for(int w=0;w<W;w++)s.ord[w]=s.pos[w]=w;for(int r=0;r<L;r++)for(int b=0;b<v;b++)s.pm[r][b]=b;start=s;if(char*e=getenv("SOL")){FILE*h=fopen(e,"r");static char q[1<<16];char ls[1<<16]="";while(h&&fgets(q,sizeof q,h))if(!strncmp(q,"SOL",3))strcpy(ls,q);char*p=strchr(ls,'|');auto nx=[&]{while(*p=='|'||*p==' ')p++;return (int)strtol(p,&p,10);};if(!p)return 2;
    for(int t=0;t<W;t++){s.ord[t]=nx();s.pos[s.ord[t]]=t;}for(int w=0;w<W;w++)for(int i=0;i<K[w];i++)s.l[w][i]=nx();for(int r=0;r<L;r++)for(int b=0;b<v;b++)s.pm[r][b]=nx();start=s;from=1;}
  full();fprintf(stderr,"file: off %d out %d X %d %d rounds %d same %d wraps %d\n",O,S,X2,X3,Qs,M,wr);
  /* pool: NA restarts of each round alone, and the file's own layout; layouts within DQ of that round's best are kept and drawn at random as starts */
  int NA=env("NA",0),DQ=env("DQ",0),NB=env("NB",1);struct PL{int q,t[N];int8_t l[T][GM];};static vector<PL> pool[RM];if(NA&&!from){double ws=WS,wo=WO,wx=WX,wm=WM,wrr=WR;WO=WS=WX=WM=0;WR=1;for(int r=0;r<L;r++){int mn=999;int h[200]={0};for(int z=0;z<=NA;z++){s=start;full();if(z)for(int w=off[r];w<off[r+1];w++)for(int i=n-1;i;i--){int j=rn(i+1);if(j!=i)swlane(w,i,j);}if(z)anneal(1,r,iA,A0,A1,stop);h[min(Q[r],199)]++;if(Q[r]<=mn+DQ){mn=min(mn,Q[r]);PL x;x.q=Q[r];memcpy(x.l,s.l,sizeof x.l);memset(x.t,0,sizeof x.t);for(int w=off[r];w<off[r+1];w++)for(int i=0;i<K[w];i++)x.t[s.l[w][i]]+=g[w][i].s;pool[r].push_back(x);}}
      vector<PL> k;for(auto&x:pool[r])if(x.q<=mn+DQ)k.push_back(x);pool[r]=k;fprintf(stderr,"pool %d: %zu layouts;",r+1,k.size());int c=0;for(int i=0;i<200&&c<8;i++)if(h[i])fprintf(stderr," %d:%d",i,h[i]),c++;fprintf(stderr,"; lane totals");map<vector<int>,int> tm;for(auto&x:k){vector<int> y(x.t,x.t+n);sort(y.begin(),y.end());tm[y]++;}c=0;for(auto&y:tm)if(c++<4){fprintf(stderr," (");for(int t:y.first)fprintf(stderr,"%d ",t);fprintf(stderr,")x%d",y.second);}fprintf(stderr,"\n");}WS=ws;WO=wo;WX=wx;WM=wm;WR=wrr;}
  vector<vector<int>> lays;if(char*e=getenv("LAYS")){FILE*h=fopen(e,"r");static char q[1<<16];while(h&&fgets(q,sizeof q,h)){vector<int> a;char*p=q,*t;for(;;){long y=strtol(p,&t,10);if(t==p)break;a.push_back(y);p=t;}lays.push_back(a);}} /* joint starts: the lane pairs of all groups, one season a line, then if given the names of round 2 */
  double best=1e18;int hq[RM][200]={{0}},hs[200]={0},hk[200]={0};double wo=WO,ws=WS,wrr=WR,wx=WX,wm=WM;clock_t t0=clock();
  for(int z=0;z<RS;z++){s=start;full();
    bool named=false;if(!from){if(!lays.empty()){auto&a=lays[rn(lays.size())];int k=0;for(int w=0;w<W;w++)for(int i=0;i<K[w];i++)s.l[w][i]=a[k++];named=k<(int)a.size();if(named)for(int q=0;q<v;q++)s.pm[1][q]=a[k++];full();}else{WO=WS=WX=WM=0;WR=1;int pk[RM],pp[RM][N];if(NA){/* draw layouts and lane renamings whose lane totals can add up to an even season */
        int bd=1<<30,pq[RM];for(int r=0;r<L;r++){pq[r]=1<<20;for(auto&x:pool[r])pq[r]=min(pq[r],x.q);}for(int y=0;y<20000&&bd>0;y++){int k[RM],q[RM][N],t[N]={0};for(int r=0;r<L;r++){k[r]=rn(pool[r].size());for(int l=0;l<n;l++)q[r][l]=l;if(r)for(int l=n-1;l;l--)swap(q[r][l],q[r][rn(l+1)]);for(int l=0;l<n;l++)t[q[r][l]]+=pool[r][k[r]].t[l];}int d=0;for(int l=0;l<n;l++)d+=100*max(0,max(v*(W/n)-t[l],t[l]-v*((W+n-1)/n)));for(int r=0;r<L;r++)d+=pool[r][k[r]].q-pq[r];if(d<bd)bd=d,memcpy(pk,k,sizeof k),memcpy(pp,q,sizeof q);}}
      for(int r=0;r<L;r++){if(NA){auto&x=pool[r][pk[r]];for(int w=off[r];w<off[r+1];w++)for(int i=0;i<K[w];i++)s.l[w][i]=pp[r][x.l[w][i]];full();}else{for(int w=off[r];w<off[r+1];w++)for(int i=n-1;i;i--){int j=rn(i+1);if(j!=i)swlane(w,i,j);}anneal(1,r,iA,A0,A1,stop);}hq[r][min(Q[r],199)]++;}}
      WO=wo;WS=1;WX=1;WR=WM=0;if(!named)for(int r=1;r<L;r++)for(auto&m:mem[r])for(int i=(int)m.size()-1;i>0;i--){int j=rn(i+1);if(j!=i)names(r,m[i],m[j]);}WX=max(1.,wx/3);if(iB&&!named){St b2=s;double k2=1e18;for(int y=0;y<NB;y++){anneal(2,0,iB,.8,.15,0);double k=cost();if(k<k2)k2=k,b2=s;if(k<=0)break;}s=b2;full();}hs[min(S,199)]++;}
    WO=wo;WS=ws;WR=wrr;WX=wx;WM=wm;if(!iC){bk=key();bs=s;}else anneal(3,0,iC,T0,T1,0);
    int a[8]={O,S,Qs,X2,X3,M,wr,Q[0]};full();int b[8]={O,S,Qs,X2,X3,M,wr,Q[0]};if(memcmp(a,b,sizeof a)){printf("DRIFT");for(int i=0;i<8;i++)printf(" %d/%d",a[i],b[i]);printf("\n");return 1;}
    s=bs;full();hk[min(Qs,199)]++;double k=key()+.01*maxstay();if(k<best-1e-9){best=k;printf("SOL %d %d %d %d %d %d %d %d |",O,S,X2,X3,Qs,M,maxstay(),wr);for(int t=0;t<W;t++)printf(" %d",s.ord[t]);printf(" |");for(int w=0;w<W;w++)for(int i=0;i<K[w];i++)printf(" %d",s.l[w][i]);printf(" |");for(int r=0;r<L;r++)for(int q=0;q<v;q++)printf(" %d",s.pm[r][q]);printf("\n");fflush(stdout);}}
  double se=(clock()-t0)/1e6;fprintf(stderr,"%.2f M moves/s, accepted %.1f%%, %.0f cpu s; key %.2f\n",moves/se/1e6,100.*acc/moves,se,best);auto H=[&](const char*nm,int*h){fprintf(stderr,"%s",nm);int k=0;for(int i=0;i<200&&k<12;i++)if(h[i])fprintf(stderr," %d:%d",i,h[i]),k++;fprintf(stderr,"\n");};
  if(!from){for(int r=0;r<L;r++)H("round alone",hq[r]);H("season after names",hs);}H("rounds, final",hk);}

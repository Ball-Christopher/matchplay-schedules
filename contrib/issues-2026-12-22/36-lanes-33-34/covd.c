/* Generic annealer for a hybrid season with a prescribed symmetry group acting on bowlers AND weeks.
   Input (layout.py): the group as permutations of the bowlers, the couple orbits, and one representative of each orbit of
   weeks with its stabiliser S. A week is a set of "slots"; a slot has a stabiliser T<=S and holds a T-invariant group of
   bowlers, and stands for its |S:T| images. Moves carry whole S-orbits of bowlers equivariantly, so the season is
   symmetric at every step and group sizes are free. cost = sum over couple orbits (meetings-1)^2 + W * mix error.
   usage: gan cfg seed seconds T0 T1 Msteps out [maxruns] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>
typedef long long ll;
static uint64_t s[2];
static inline uint64_t rn(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline int ri(int n){return (int)((rn()>>32)*(uint64_t)n>>32);}
static inline double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
#define MS 1600
static int tgt0;int N,G,P[24][40],nK,pid[40][40],gk[800],nO,oid[40],gp[40],tgt[5];
int nw,nS[24],Sel[24][24],ns[24],sl[24][160];           /* weeks: stabiliser, slots */
int wk[MS],T[MS],Tn[MS],Tel[MS][24],B[MS][4],sz[MS],nslot;
int stab[40];                                          /* bitmask of elements fixing p */
int L,num[800],cntO[40][5];ll cost;int W=2;
static int kinc[MS][800],oinc[MS][40]; /* weight of a couple / bowler in slot a, scaled by the group order */
static int NG=9,WG=1,gc_[24],gw_[MS],DC,CP; /* groups in a week, its limit; doubles cap, small-group cap */
static inline ll hb(int o){int*c=cntO[o];int a=c[2]-L*DC,b=c[2]+c[3]-L*CP;return (ll)W*L*(5*c[1]+(a>0?2*a:0)+(b>0?b:0));}
static inline ll wkc(int w){int e=gc_[w]-NG;return e>0?(ll)WG*L*L*e:0;}
static inline void app(int a,int sg){int n=sz[a],*q=B[a],*ki=kinc[a],*oi=oinc[a];
  if(n){int w=wk[a];cost-=wkc(w);gc_[w]+=sg*gw_[a];cost+=wkc(w);}
  for(int i=0;i<n;i++){int p=q[i],o=oid[p];cost-=hb(o);cntO[o][n]+=sg*oi[p];cost+=hb(o);
    for(int j=0;j<i;j++){int k=pid[p][q[j]],e=sg*ki[k];int c0=L-num[k],c1=c0-e;cost+=(ll)L*((c1>0?c1:0)-(c0>0?c0:0));num[k]+=e;}}}
/* a bowler with no doubles night needs a one-opponent night: a trio with a repeated couple, or a four where he has two (necessary, not sufficient) */
static int LD=1;static inline ll defi(void){if(!LD||!DC)return 0;uint64_t ok=0;for(int a=0;a<nslot;a++){int n=sz[a];if(n<3)continue;const int*q=B[a];int r[4]={0};for(int i=1;i<n;i++)for(int j=0;j<i;j++)if(num[pid[q[i]][q[j]]]>=2*L){r[i]++;r[j]++;}for(int i=0;i<n;i++)if(r[i]>=n-2)ok|=1ull<<oid[q[i]];}
  int d=0;for(int o=0;o<nO;o++)if(!cntO[o][2]&&!(ok>>o&1))d++;return (ll)LD*L*L*d;}
static inline void rem(int a,int w,int x){for(int i=0;i<sz[a];){int in=0;for(int k=0;k<nS[w];k++)if(P[Sel[w][k]][x]==B[a][i]){in=1;break;}
    if(in)B[a][i]=B[a][--sz[a]];else i++;}}
static inline int add(int a,int z){ /* add T-orbit of z; 0 if too big */
  int n0=sz[a];for(int k=0;k<Tn[a];k++){int p=P[Tel[a][k]][z],in=0;for(int i=0;i<sz[a];i++)if(B[a][i]==p){in=1;break;}
    if(!in){if(sz[a]==4){sz[a]=n0;return 0;}B[a][sz[a]++]=p;}}return 1;}
static inline int fits(int z,int a,int w){int m=0;for(int k=0;k<nS[w];k++)m|=1<<Sel[w][k];return !((stab[z]&m)&~T[a]);}
int main(int c,char**v){FILE*f=fopen(v[1],"r");int seed=atoi(v[2]);double lim=atof(v[3]),T0=atof(v[4]),T1=atof(v[5]);ll NS=atof(v[6])*1e6;int mr=c>8?atoi(v[8]):1<<30;
  s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed*0xD1B54A32D192ED03ULL+7;for(int i=0;i<50;i++)rn();
#define R(x) if(fscanf(f,"%d",&x)!=1)return 9
  R(N);R(G);for(int i=1;i<5;i++)R(tgt[i]);for(int g=0;g<G;g++)for(int i=0;i<N;i++){R(P[g][i]);if(P[g][i]==i)stab[i]|=1<<g;}
  L=G;for(int i=0;i<N;i++)gp[i]=__builtin_popcount(stab[i]);
  memset(pid,-1,sizeof pid);memset(oid,-1,sizeof oid);
  for(int a=0;a<N;a++){if(oid[a]<0){for(int g=0;g<G;g++)oid[P[g][a]]=nO;nO++;}
    for(int b=0;b<a;b++)if(pid[a][b]<0){int st=0;for(int g=0;g<G;g++){int x=P[g][a],y=P[g][b];pid[x][y]=pid[y][x]=nK;st+=(x==a&&y==b)||(x==b&&y==a);}gk[nK++]=st;}}
  R(nw);for(int w=0;w<nw;w++){R(nS[w]);for(int k=0;k<nS[w];k++)R(Sel[w][k]);int nt;R(nt);
    for(int t=0;t<nt;t++){int m,tn,el[24];R(m);R(tn);int mask=0;for(int k=0;k<tn;k++){R(el[k]);mask|=1<<el[k];}
      for(int i=0;i<m;i++){int a=nslot++;wk[a]=w;T[a]=mask;Tn[a]=tn;memcpy(Tel[a],el,sizeof el);sl[w][ns[w]++]=a;}}}
  DC=tgt[2];CP=tgt[3];if(getenv("LD"))LD=atoi(getenv("LD"));if(getenv("W"))W=atoi(getenv("W"));if(getenv("WG"))WG=atoi(getenv("WG"));if(getenv("NG"))NG=atoi(getenv("NG"));for(int a=0;a<nslot;a++)gw_[a]=nS[wk[a]]/Tn[a];
  for(int a=0;a<nslot;a++){for(int k=0;k<nK;k++)kinc[a][k]=L*gk[k]/Tn[a];for(int p=0;p<N;p++)oinc[a][p]=L*gp[p]/Tn[a];}
  static int BB[MS][4],bz[MS];int thr=getenv("DUMP")?atoi(getenv("DUMP")):-1; /* DUMP=c: append states of cost<=c to <out>.near */
  int cum[24],tot=0;for(int w=0;w<nw;w++){tot+=N/nS[w]+2;cum[w]=tot;}
  static short I[2000][24][20][5];int nI=0; /* INIT=file: start each run from one of its states */
  if(getenv("INIT")){FILE*g=fopen(getenv("INIT"),"r");static char ln[4096];while(nI<2000&&fgets(ln,4096,g)){if(ln[0]!='#')return 7;memset(I[nI],0,sizeof I[0]);for(int w=0;w<nw;w++){if(!fgets(ln,4096,g))return 7;int j=0;for(char*t=strtok(ln,"|");t;t=strtok(0,"|")){int x,u,n=0;while(sscanf(t,"%d%n",&x,&u)==1){I[nI][w][j][++n]=x;t+=u;}if(n){I[nI][w][j][0]=n;j++;}}}nI++;}fclose(g);printf("%d starts\n",nI);}
  time_t t0=time(0);int best=9999,hist[64]={0},runs=0;double sum=0;
  while(time(0)-t0<lim&&runs<mr){
    memset(sz,0,sizeof sz);memset(num,0,sizeof num);memset(cntO,0,sizeof cntO);
    if(nI){int z=ri(nI);for(int w=0;w<nw;w++)for(int j=0;j<20&&I[z][w][j][0];j++){int n=I[z][w][j][0],ok=0;short*q=I[z][w][j]+1;
        for(int k=0;k<nS[w]&&!ok;k++){int im[4],m=0;for(int i=0;i<n;i++)im[i]=P[Sel[w][k]][q[i]];
          for(int e=0;e<nS[w];e++){int all=1;for(int i=0;i<n;i++){int y=P[Sel[w][e]][im[i]],in=0;for(int h=0;h<n;h++)in|=im[h]==y;all&=in;}if(all)m|=1<<Sel[w][e];}
          for(int h=0;h<ns[w];h++){int a=sl[w][h];if(!sz[a]&&T[a]==m){sz[a]=n;memcpy(B[a],im,sizeof(int)*n);ok=1;break;}}}
        if(!ok){puts("start does not fit");return 8;}}}
    else for(int w=0;w<nw;w++){int dn[40]={0},pr[40];for(int i=0;i<N;i++)pr[i]=i;for(int i=N-1;i>0;i--){int j=ri(i+1),t=pr[i];pr[i]=pr[j];pr[j]=t;}
      /* most constrained bowlers first */
      for(int pass=24;pass>=1;pass--)for(int i=0;i<N;i++){int x=pr[i];if(dn[x])continue;int m=0;for(int k=0;k<nS[w];k++)m+=P[Sel[w][k]][x]==x;if(m!=pass)continue;
        int ok=0;for(int t=0;t<20000&&!ok;t++){int a=sl[w][ri(ns[w])];if(t<200&&sz[a]>=3)continue;int z=P[Sel[w][ri(nS[w])]][x];if(!fits(z,a,w))continue;ok=add(a,z);}
        if(!ok){puts("no start");return 2;}
        for(int k=0;k<nS[w];k++)dn[P[Sel[w][k]][x]]=1;}}
    memset(gc_,0,sizeof gc_);cost=(ll)L*L*nK;
    for(int a=0;a<nslot;a++)app(a,1);
    double Tm=T0*L*L,al=pow(T1/T0,1.0/(NS/1000));ll D=defi(),rb=cost+D;if(rb<=(ll)thr*L*L){memcpy(BB,B,sizeof B);memcpy(bz,sz,sizeof sz);}
    for(ll it=0;it<NS;it++){if(it%1000==0)Tm*=al;
      int r=ri(tot),w=0;while(r>=cum[w])w++;
      int a=sl[w][ri(ns[w])];if(!sz[a])continue;int b=sl[w][ri(ns[w])];
      int x=B[a][ri(sz[a])],z=P[Sel[w][ri(nS[w])]][x],y=-1,u=0;
      if(!fits(z,b,w))continue;
      if(a==b){if(z==x)continue;}
      else if(sz[b]&&(ri(8)||sz[b]==4)){y=B[b][ri(sz[b])];u=P[Sel[w][ri(nS[w])]][y];if(!fits(u,a,w))continue;}
      int A0[4],B0[4],na=sz[a],nb=sz[b];memcpy(A0,B[a],16);memcpy(B0,B[b],16);ll old=cost;
      app(a,-1);if(b!=a)app(b,-1);
      rem(a,w,x);if(y>=0)rem(b,w,y);
      int ok=add(b,z);if(ok&&y>=0)ok=add(a,u);
      if(ok){app(a,1);if(b!=a)app(b,1);
        double th=old+D-Tm*log(rd()+1e-300);ll Dn;if(cost<=th&&cost+(Dn=defi())<=th){D=Dn;if(cost+D<rb){rb=cost+D;if(rb<=(ll)thr*L*L){memcpy(BB,B,sizeof B);memcpy(bz,sz,sizeof sz);}if(!rb)break;}continue;}
        app(a,-1);if(b!=a)app(b,-1);}
      sz[b]=nb;memcpy(B[b],B0,16);sz[a]=na;memcpy(B[a],A0,16);app(a,1);if(b!=a)app(b,1);}
    runs++;int q=(int)((rb+L*L-1)/(L*L));sum+=q;hist[q<63?q:63]++;if(q<best)best=q;
    if(q<=thr){char nm[300];snprintf(nm,300,"%s.near",v[7]);f=fopen(nm,"a");fprintf(f,"# %d\n",q);for(int w=0;w<nw;w++){for(int k=0;k<ns[w];k++){int a=sl[w][k];if(bz[a]){for(int i=0;i<bz[a];i++)fprintf(f,"%d ",BB[a][i]);fprintf(f,"| ");}}fprintf(f,"\n");}fclose(f);}
    if(!cost&&!D){f=fopen(v[7],getenv("ALL")?"a":"w");for(int w=0;w<nw;w++){for(int k=0;k<ns[w];k++){int a=sl[w][k];if(sz[a]){for(int i=0;i<sz[a];i++)fprintf(f,"%d ",B[a][i]);fprintf(f,"| ");}}fprintf(f,"\n");}fclose(f);printf("FOUND %s seed %d run %d %lds\n",v[1],seed,runs,(long)(time(0)-t0));fflush(stdout);if(!getenv("ALL"))return 0;}
    if(runs%20==0&&mr>20){printf("%s seed %d runs %d best %d hist",v[1],seed,runs,best);for(int i=0;i<64;i++)if(hist[i])printf(" %d:%d",i,hist[i]);printf("  %lds\n",(long)(time(0)-t0));fflush(stdout);}
  }
  printf("%s seed %d K %d runs %d best %d mean %.1f hist",v[1],seed,nK,runs,best,sum/runs);for(int i=0;i<64;i++)if(hist[i])printf(" %d:%d",i,hist[i]);printf("  %lds\n",(long)(time(0)-t0));
  return 1;}

/* Join one-meeting rounds into a season: relabel bowlers in rounds 2.., reassign lane pairs within weeks.
   usage: season seed maxsec [wrep2 wrep34 freeze] < in    (written by build_season.py)
   in: v n L ; cls[v] per round (bowlers may only swap labels within a class, per round) ;
       per round: R ; per week: K then K lines "lane size p.."  (0-based; two 2s may share a lane)
   cost: lane counts outside floor/ceil, cumulative after every round, + repeated whole groups. */
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <ctime>
#include <cstdint>
using namespace std;
static uint64_t rs; static inline unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);} static inline double ur(){return (rnd()&0xffffff)/16777216.0;}
int v,n,L; int cls[6][64]; struct G{int lane,s,p[4];}; 
vector<vector<vector<G>>> S; /* round, week, groups (slot labels) */
int pm[6][64]; int RR[6],cumw[6]; int cnt[6][64][16]; /* cumulative counts after round c */
int lo[6],hi[6]; double WL[6]; double w2=1,w34=3; uint64_t Z[64]; static int H[1<<20]; double wsz[5];
vector<int> at[6][64]; /* at[r][slot]: week*64+group */
static inline double pen(int c,int x){int d= x<lo[c]?lo[c]-x: x>hi[c]?x-hi[c]:0; return WL[c]*d*(d+1)/2.0;}
double addl(int r,int b,int l,int d){double e=0;for(int c=r;c<L;c++){int&x=cnt[c][b][l];e-=pen(c,x);x+=d;e+=pen(c,x);}return e;}
double addg(int r,const G&g,int d){uint64_t h=0;for(int i=0;i<g.s;i++)h^=Z[pm[r][g.p[i]]];int&c=H[h&((1<<20)-1)];double e=-(c>1?c-1:0);c+=d;e+=(c>1?c-1:0);return e*wsz[g.s];}
double mvg(int r,G&g,int l){double e=0;for(int i=0;i<g.s;i++){int b=pm[r][g.p[i]];e+=addl(r,b,g.lane,-1)+addl(r,b,l,1);}g.lane=l;return e;}
double swaplab(int r,int a,int b){double e=0; /* slots a,b */
  for(int s:{a,b})for(int t:at[r][s]){G&g=S[r][t/64][t%64];bool both=false;if(s==b)for(int i=0;i<g.s;i++)both|=g.p[i]==a;if(both)continue;e+=addg(r,g,-1);}
  for(int s:{a,b})for(int t:at[r][s])e+=addl(r,pm[r][s],S[r][t/64][t%64].lane,-1);
  swap(pm[r][a],pm[r][b]);
  for(int s:{a,b})for(int t:at[r][s])e+=addl(r,pm[r][s],S[r][t/64][t%64].lane,1);
  for(int s:{a,b})for(int t:at[r][s]){G&g=S[r][t/64][t%64];bool both=false;if(s==b)for(int i=0;i<g.s;i++)both|=g.p[i]==a;if(both)continue;e+=addg(r,g,1);}
  return e;}
int main(int ac,char**av){rs=88172645463325252ULL^(strtoull(av[1],0,10)*0x9E3779B97F4A7C15ULL);for(int i=0;i<20;i++)rnd();double maxs=atof(av[2]);if(ac>3)w2=atof(av[3]);if(ac>4)w34=atof(av[4]);int freeze=ac>5?atoi(av[5]):0;
  double TH=getenv("TH")?atof(getenv("TH")):1.2; double TE=getenv("TE")?atof(getenv("TE")):0.08; long IT=getenv("IT")?atol(getenv("IT")):6000000;
  wsz[2]=w2;wsz[3]=w34;wsz[4]=w34; for(auto&z:Z)z=((uint64_t)rnd()<<32)^rnd();
  if(scanf("%d %d %d",&v,&n,&L)!=3)return 1; S.resize(L);
  for(int r=0;r<L;r++){for(int i=0;i<v;i++)scanf("%d",&cls[r][i]);scanf("%d",&RR[r]);S[r].resize(RR[r]);cumw[r]=(r?cumw[r-1]:0)+RR[r];lo[r]=cumw[r]/n;hi[r]=(cumw[r]+n-1)/n;WL[r]=r==L-1?2:(getenv("WM")?atof(getenv("WM")):1);
    for(int w=0;w<RR[r];w++){int K;scanf("%d",&K);S[r][w].resize(K);for(int k=0;k<K;k++){G&g=S[r][w][k];scanf("%d %d",&g.lane,&g.s);for(int i=0;i<g.s;i++){scanf("%d",&g.p[i]);at[r][g.p[i]].push_back(w*64+k);}}}
    for(int i=0;i<v;i++)pm[r][i]=i;
    if(r)for(int k=0;k<20*v;k++){int a=rnd()%v,b=rnd()%v;if(cls[r][a]==cls[r][b])swap(pm[r][a],pm[r][b]);}}
  for(int r=0;r<L;r++)for(int b=0;b<v;b++)for(int l=0;l<n;l++)cnt[r][b][l]=0;
  double C=0; for(int c=0;c<L;c++)C+=v*n*pen(c,0);
  for(int r=0;r<L;r++)for(auto&w:S[r])for(auto&g:w){C+=addg(r,g,1);for(int i=0;i<g.s;i++)C+=addl(r,pm[r][g.p[i]],g.lane,1);}
  double best=1e18; auto Bs=S; int Bp[6][64]; clock_t t0=clock(); 
  while(best>1e-9 && (double)(clock()-t0)/CLOCKS_PER_SEC<maxs){
    for(long it=0;it<IT&&best>1e-9;it++){ double T=TH*pow(TE,(double)it/IT); double u=ur();
      if(L>1&&u<0.3){int r=1+rnd()%(L-1),a=rnd()%v,b=rnd()%v;if(a==b||cls[r][a]!=cls[r][b])continue;double d=swaplab(r,a,b);if(d<=0||ur()<exp(-d/T))C+=d;else swaplab(r,a,b);}
      else{int r=freeze+(L>freeze?rnd()%(L-freeze):0);if(r>=L)continue;int w=rnd()%RR[r];auto&W=S[r][w];
        if(u<0.75){int l1=rnd()%n,l2=rnd()%n;if(l1==l2)continue;double d=0;for(auto&g:W){if(g.lane==l1)d+=mvg(r,g,l2);else if(g.lane==l2)d+=mvg(r,g,l1);}if(d<=0||ur()<exp(-d/T))C+=d;else for(auto&g:W){if(g.lane==l1)mvg(r,g,l2);else if(g.lane==l2)mvg(r,g,l1);}}
        else{G&x=W[rnd()%W.size()],&y=W[rnd()%W.size()];if(x.s!=2||y.s!=2||x.lane==y.lane)continue;int lx=x.lane,ly=y.lane;double d=mvg(r,x,ly)+mvg(r,y,lx);if(d<=0||ur()<exp(-d/T))C+=d;else{mvg(r,x,lx);mvg(r,y,ly);}}}
      if(C<best-1e-9){best=C;Bs=S;memcpy(Bp,pm,sizeof pm);if(best<1e-9)break;}}
    fprintf(stderr,"best %.1f\n",best);
  }
  printf("%g\n",best);for(int r=0;r<L;r++)for(auto&w:Bs[r]){printf("%d",(int)w.size());for(auto&g:w){printf(" %d %d",g.lane,g.s);for(int i=0;i<g.s;i++)printf(" %d",Bp[r][g.p[i]]);}printf("\n");}
}

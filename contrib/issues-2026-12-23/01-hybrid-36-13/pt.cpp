/* Parallel tempering for the lane models of model.py. A counter should end at 1 or 2; cost: 0 -> 1, 3 -> 1, 4 -> 3, 5 -> 6.
   A move swaps two pieces of one component (each with a new turn when it has turns). A share `foc` of the moves starts from a wrong counter and tries to repair it.
   usage: pt model seed cpu_seconds Tlow Thigh K solutions_wanted keep foc [density]     density=1: a ladder up to infinite temperature, prints ln(number of lanings) by cost (foc must be 0) */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <ctime>
#include <vector>
using namespace std;static uint64_t s;static inline uint64_t rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}static inline int rd(int n){return ((rn()>>32)*n)>>32;}
struct Pl{int k;int16_t c[12];};struct Co{int n,t,off;double lnw;};static vector<Pl> pl;static vector<Co> co;static int NC,CC,QC;struct Hit{int16_t c,p,s,r;};static vector<vector<Hit>> hit;
static const int MC=420;static const int pn[24]={1,0,0,1,3,6,10,15,21,28,36,45,55,66,78,91,105,120,136,153,171,190,210,231};
struct S{int8_t c[MC];int16_t pos[MC],bad[MC];int nb,cost,low;int8_t at[16][24],sl[16][24],tr[16][24];};static S r[40];
static inline void fix(S&q,int k){int x=q.c[k];bool b=x==0||x>2;int a=q.pos[k];if(b&&a<0){q.pos[k]=q.nb;q.bad[q.nb++]=k;}else if(!b&&a>=0){int o=q.bad[--q.nb];q.bad[a]=o;q.pos[o]=a;q.pos[k]=-1;}}
static inline Pl&P(int c,int p,int sl,int t){return pl[co[c].off+(p*co[c].n+sl)*co[c].t+t];}
static inline int add(S&q,const Pl&z,int d){int e=0;for(int i=0;i<z.k;i++){int8_t&x=q.c[z.c[i]];e-=pn[x];x+=d;e+=pn[x];}return e;}
static void out(S&q){printf("SOL %d",q.cost);for(int c=0;c<CC;c++){printf(" |");for(int p=0;p<co[c].n;p++)printf(" %d:%d",q.sl[c][p],q.tr[c][p]);}puts("");fflush(stdout);}
int main(int ac,char**a){FILE*f=fopen(a[1],"r");if(fscanf(f,"%d%d%d",&NC,&CC,&QC)!=3||NC>MC||CC>16)return 1;hit.resize(NC);double lnS=0;
 for(int c=0;c<CC;c++){Co z;if(fscanf(f,"%d%d",&z.n,&z.t)!=2)return 1;z.off=pl.size();for(int p=0;p<z.n;p++)for(int l=0;l<z.n;l++)for(int t=0;t<z.t;t++){Pl x;if(fscanf(f,"%d",&x.k)!=1)return 1;for(int i=0;i<x.k;i++){int y;if(fscanf(f,"%d",&y)!=1)return 1;x.c[i]=y;}for(int i=0;i<x.k;i++){bool dup=false;for(int j=0;j<i;j++)dup|=x.c[j]==x.c[i];if(!dup)hit[x.c[i]].push_back({(int16_t)c,(int16_t)p,(int16_t)l,(int16_t)t});}pl.push_back(x);}co.push_back(z);lnS+=lgamma(z.n+1)+z.n*log(z.t);}
 s=(atoll(a[2])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<30;i++)rn();double lim=atof(a[3]),T0=atof(a[4]),T1=atof(a[5]);int K=atoi(a[6]),want=atoi(a[7]),keep=atoi(a[8]);double fo=atof(a[9]);bool den=ac>10&&atoi(a[10]);uint32_t foc=(uint32_t)(fo*65536);
 vector<double> T(K);static uint32_t th[40][64];static long H[40][4000];vector<long> sw(K,0);vector<int> id(K);long vis[10]={0};for(int z=0;z<K;z++){id[z]=z;double be=den?(1/T0)*pow((double)(K-1-z)/(K-1),1.0):1/(T0*pow(T1/T0,(double)z/(K-1)));T[z]=be>0?1/be:1e18;for(int d=0;d<64;d++)th[z][d]=(uint32_t)(4294967295.0*exp(-d/T[z]));
  S&q=r[z];memset(&q,0,sizeof q);memset(q.pos,-1,sizeof q.pos);for(int c=0;c<CC;c++){for(int i=0;i<co[c].n;i++)q.at[c][i]=i;for(int i=co[c].n-1;i>0;i--)swap(q.at[c][i],q.at[c][rd(i+1)]);for(int i=0;i<co[c].n;i++){q.sl[c][q.at[c][i]]=i;q.tr[c][i]=rd(co[c].t);}}q.cost=NC;for(int c=0;c<CC;c++)for(int p=0;p<co[c].n;p++)q.cost+=add(q,P(c,p,q.sl[c][p],q.tr[c][p]),1);for(int k=0;k<NC;k++)fix(q,k);q.low=99;}
 vector<int> pick;for(int c=0;c<CC;c++)for(int i=0;i<(co[c].n>1||co[c].t>1?co[c].n:0);i++)pick.push_back(c);
 clock_t t0=clock();long round=0;int sols=0;const int M=20000;double el=0;
 for(;;round++){if(!(round&63)){el=(clock()-t0)/(double)CLOCKS_PER_SEC;if(el>lim)break;}
  for(int z=0;z<K;z++){S&q=r[id[z]];int cost=q.cost;uint32_t*t=th[z];
   for(int it=0;it<M;it++){int c,p,nl,nt,o,ot;if(den&&!(it&15))H[z][cost<3999?cost:3999]++;/* before the move, so that refused moves count too */
    if(q.nb&&(uint32_t)(rn()>>48)<foc){int k=q.bad[rd(q.nb)];auto&h=hit[k];const Hit&x=h[rd(h.size())];c=x.c;p=x.p;bool on=q.sl[c][p]==x.s&&q.tr[c][p]==x.r;if(!q.c[k]){nl=x.s;nt=x.r;}else{if(!on)continue;nl=rd(co[c].n);nt=co[c].t>1?rd(co[c].t):0;}}
    else{c=pick[rd(pick.size())];p=rd(co[c].n);nl=rd(co[c].n);nt=co[c].t>1?rd(co[c].t):0;}
    int l=q.sl[c][p],tt=q.tr[c][p];if(l==nl&&tt==nt)continue;o=q.at[c][nl];int oo=q.tr[c][o];const Pl&A=P(c,p,l,tt),&B=P(c,p,nl,nt);int d=add(q,A,-1);
    if(o==p){d+=add(q,B,1);if(d<=0||(uint32_t)(rn()>>32)<t[d>63?63:d]){q.tr[c][p]=nt;cost+=d;for(int i=0;i<A.k;i++)fix(q,A.c[i]);for(int i=0;i<B.k;i++)fix(q,B.c[i]);}else{add(q,B,-1);add(q,A,1);continue;}}
    else{ot=co[c].t>1?rd(co[c].t):0;const Pl&C=P(c,o,nl,oo),&D=P(c,o,l,ot);d+=add(q,C,-1)+add(q,B,1)+add(q,D,1);
     if(d<=0||(uint32_t)(rn()>>32)<t[d>63?63:d]){cost+=d;q.sl[c][p]=nl;q.tr[c][p]=nt;q.sl[c][o]=l;q.tr[c][o]=ot;q.at[c][nl]=p;q.at[c][l]=o;for(const Pl*y:{&A,&B,&C,&D})for(int i=0;i<y->k;i++)fix(q,y->c[i]);}else{add(q,D,-1);add(q,B,-1);add(q,C,1);add(q,A,1);continue;}}
    if(cost<q.low){q.low=cost;if(cost<10)vis[cost]++;if(cost<=keep){q.cost=cost;out(q);if(!cost&&++sols>=want){el=(clock()-t0)/(double)CLOCKS_PER_SEC;goto end;}}}}
   if(!den)H[z][cost<3999?cost:3999]++;q.cost=cost;if(cost>=q.low+8)q.low=99;}
  for(int z=round&1;z+1<K;z+=2){double x=(1/T[z]-1/T[z+1])*(r[id[z]].cost-r[id[z+1]].cost);if(x>=0||(rn()>>32)<4294967296.0*exp(x)){swap(id[z],id[z+1]);sw[z]++;}}}
end:{/* recount */for(int z=0;z<K;z++){S&q=r[z];int8_t c2[MC];memset(c2,0,sizeof c2);for(int c=0;c<CC;c++)for(int p=0;p<co[c].n;p++){Pl&x=P(c,p,q.sl[c][p],q.tr[c][p]);for(int i=0;i<x.k;i++)c2[x.c[i]]++;}int e=0;for(int k=0;k<NC;k++)e+=pn[c2[k]];if(memcmp(c2,q.c,NC)||(e!=q.cost&&!sols)){fprintf(stderr,"DRIFT %d %d\n",e,q.cost);return 1;}}}
 fprintf(stderr,"%s seed %s: %.1fG moves, %.0f cpu s, %d exact; visits to cost 0..9:",a[1],a[2],round*(double)M*K/1e9,el,sols);for(int i=0;i<10;i++)fprintf(stderr," %ld",vis[i]);fprintf(stderr,"\n");
 if(getenv("V")||den){fprintf(stderr,"T:swap:mean");for(int z=0;z<K;z++){double m=0,n=0;for(int i=0;i<4000;i++)m+=i*(double)H[z][i],n+=H[z][i];fprintf(stderr," %.3f:%.2f:%.1f",T[z],2.0*sw[z]/(round+1),m/n);}fprintf(stderr,"\n");}
 if(den){/* multi-histogram: g(E)=sum_z H_z(E)/sum_z n_z exp(F_z - E/T_z) */vector<double> F(K,0),g(4000,-1e300),n(K,0);for(int z=0;z<K;z++)for(int i=0;i<4000;i++)n[z]+=H[z][i];
  for(int it=0;it<3000;it++){for(int e=0;e<4000;e++){double h=0;for(int z=0;z<K;z++)h+=H[z][e];if(h==0){g[e]=-1e300;continue;}double mx=-1e300;for(int z=0;z<K;z++)mx=max(mx,log(n[z])+F[z]-e/T[z]);double q=0;for(int z=0;z<K;z++)q+=exp(log(n[z])+F[z]-e/T[z]-mx);g[e]=log(h)-mx-log(q);}
   for(int z=0;z<K;z++){double mx=-1e300;for(int e=0;e<4000;e++)if(g[e]>-1e299)mx=max(mx,g[e]-e/T[z]);double q=0;for(int e=0;e<4000;e++)if(g[e]>-1e299)q+=exp(g[e]-e/T[z]-mx);F[z]=-mx-log(q);}}
  double sh=lnS+F[K-1];printf("ln states %.2f; ln number by cost:",lnS);for(int e=0;e<30;e++)if(g[e]>-1e299)printf(" %d:%.2f",e,g[e]+sh);puts("");}
}

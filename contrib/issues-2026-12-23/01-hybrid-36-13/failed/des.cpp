/* Groups for 36 bowlers by parallel tempering, with a symmetry of order q (1, 3 or 6) acting on bowlers in cycles of q: x -> x/q*q + (x+1)%q. Weeks come in orbits of q
   (one base week each, written "fours trios") plus one kept week of 18 doubles (q=6: the doubles are {x,x+3}, the only choice). q=1: every week is written out, the doubles week is free.
   Cost: sum over orbits of couples (meetings-1)^2 + 1.5*(trios of a cycle - its share)^2.
   usage: des q seed cpu_seconds Tlow Thigh K wanted lanes out_prefix f t [f t ...]      density: K<0 (|K| copies up to infinite temperature) ; prints ln(number of labelled seasons) by cost.
   KEEP=c in the environment also saves states of cost <= c (near-seasons, for lane tests). */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <ctime>
#include <vector>
using namespace std;typedef uint64_t U;static U s;static inline U rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}static inline int rd(int n){return ((rn()>>32)*n)>>32;}
static const int V=36;static int q,B,NO,id[V][V],need;struct Wk{int f,t,n;int a[36],b[36];};static vector<Wk> wk;/* slot -> its group's slots a..b ; last week = doubles */
struct S{int8_t p[14][36],c[700],tr[36];double cost,low;};static S r[40];
static inline int c2(int x){return (x-1)*(x-1);}
static inline int part(S&S_,const Wk&w,int8_t*p,int i,int x,int d){int e=0;for(int j=w.a[i];j<w.b[i];j++)if(j!=i){int8_t&c=S_.c[id[x][p[j]]];e-=c2(c);c+=d;e+=c2(c);}return e;}
static double full(S&z){memset(z.c,0,sizeof z.c);memset(z.tr,0,sizeof z.tr);for(size_t w=0;w<wk.size();w++)for(int i=0;i<wk[w].n;i++){if(wk[w].b[i]-wk[w].a[i]==3)z.tr[z.p[w][i]/q]++;for(int j=wk[w].a[i];j<i;j++)z.c[id[z.p[w][i]][z.p[w][j]]]++;}double e=0;for(int o=0;o<NO;o++)e+=c2(z.c[o]);for(int c=0;c<V/q;c++)e+=1.5*(z.tr[c]-need)*(z.tr[c]-need);return e;}
static int G;static void save(S&z,const char*pre,long seed,int k){char nm[200];snprintf(nm,200,"%s_%ld_%d.txt",pre,seed,k);FILE*f=fopen(nm,"w");fprintf(f,"36 %d 13\n",G);auto im=[&](int x,int k){return x/q*q+(x%q+k)%q;};
 for(int w=0;w<B;w++)for(int k=0;k<q;k++){fprintf(f,"%d",wk[w].f+wk[w].t);for(int i=0;i<wk[w].n;i=wk[w].b[i]){fprintf(f,"  %d",wk[w].b[i]-i);for(int j=i;j<wk[w].b[i];j++)fprintf(f," %d",im(z.p[w][j],k));}fputs("\n",f);}
 fprintf(f,"18");if(q==6){for(int x=0;x<V;x++)if(x%6<3)fprintf(f,"  2 %d %d",x,x+3);}else{auto&w=wk[B];for(int i=0;i<w.n;i+=2)for(int k=0;k<q;k++)fprintf(f,"  2 %d %d",im(z.p[B][i],k),im(z.p[B][i+1],k));}fputs("\n",f);fclose(f);}
int main(int ac,char**a){if(ac<12)return 1;q=atoi(a[1]);long seed=atol(a[2]);s=(seed+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<30;i++)rn();double lim=atof(a[3]),T0=atof(a[4]),T1=atof(a[5]);int K=atoi(a[6]),want=atoi(a[7]);G=atoi(a[8]);bool den=K<0;if(den)K=-K;double keep=getenv("KEEP")?atof(getenv("KEEP")):0;
 auto mk=[&](vector<int> z,int f,int t){Wk w;w.f=f;w.t=t;w.n=0;for(int k:z){for(int i=0;i<k;i++){w.a[w.n+i]=w.n;w.b[w.n+i]=w.n+k;}w.n+=k;}wk.push_back(w);};int tt=0;
 for(int i=10;i+1<ac;i+=2){vector<int> z(atoi(a[i]),4);z.insert(z.end(),atoi(a[i+1]),3);tt+=3*atoi(a[i+1]);mk(z,atoi(a[i]),atoi(a[i+1]));}B=wk.size();if(q!=6)mk(vector<int>(q==1?18:18/q,2),0,0);need=tt*q/V;
 memset(id,-1,sizeof id);NO=0;for(int x=0;x<V;x++)for(int y=0;y<x;y++)if(id[x][y]<0){if(q==6&&x/6==y/6&&(x-y)==3)continue;for(int k=0;k<q;k++){int u=x/q*q+(x+k)%q,v=y/q*q+(y+k)%q;/* x%q+k */u=x/q*q+(x%q+k)%q;v=y/q*q+(y%q+k)%q;id[u][v]=id[v][u]=NO;}NO++;}
 int spare=0;if(q==6)for(int x=0;x<V;x++)for(int y=0;y<V;y++)if(x!=y&&id[x][y]<0)id[x][y]=NO+(spare=1)-1;/* {x,x+3}: already used; its counter starts at 1 */
 int tot=0;for(auto&w:wk)for(int i=0;i<w.n;i++)tot+=i-w.a[i];printf("couple orbits %d, couples placed %d\n",NO,tot);if(tot!=NO){puts("counts do not match");return 1;}
 auto ful=[&](S&z){double e=full(z);if(spare)e+=z.c[NO]*z.c[NO]*1.0;return e;};if(spare){/* give the spare orbit cost (c)^2 through c2 by starting its counter at 1 */}
 vector<double> T(K);vector<int> ix(K);vector<long> sw(K,0);static long H[40][4000];static uint32_t th[40][128];double lnS=0;for(auto&w:wk){lnS+=lgamma(w.n+1);}if(q!=6&&q>1)lnS+=12*log(q);
 auto shuf=[&](S&z){for(size_t w=0;w<wk.size();w++){int n=wk[w].n;for(int i=0;i<n;i++)z.p[w][i]=n==36?i:i*q+rd(q);for(int i=n-1;i>0;i--)swap(z.p[w][i],z.p[w][rd(i+1)]);}z.cost=ful(z);if(spare)z.c[NO]+=1;z.low=1e9;};
 for(int z=0;z<K;z++){ix[z]=z;double be=den?(1/T0)*(K-1-z)/(K-1):1/(T0*pow(T1/T0,(double)z/(K-1)));T[z]=be>0?1/be:1e18;for(int d=0;d<128;d++)th[z][d]=(uint32_t)(4294967295.0*exp(-d*.5/T[z]));shuf(r[z]);}
 vector<int> pk;for(size_t w=0;w<wk.size();w++)for(int i=0;i<wk[w].n;i++)pk.push_back(w);long round=0,hits=0,vis[10]={0};clock_t t0=clock();const int M=20000;double el=0;
 for(;;round++){if(!(round&31)){el=(clock()-t0)/(double)CLOCKS_PER_SEC;if(el>lim)break;}
  for(int z=0;z<K;z++){S&S_=r[ix[z]];double cost=S_.cost;uint32_t*t=th[z];
   for(int it=0;it<M;it++){int w=pk[rd(pk.size())];const Wk&W=wk[w];int8_t*p=S_.p[w];int i=rd(W.n);
    if(W.n==12&&q>1&&rd(3)==0){int x=p[i],y=x/q*q+(x%q+1+rd(q-1))%q;int d=part(S_,W,p,i,x,-1);d+=part(S_,W,p,i,y,1);if(d<=0||(uint32_t)(rn()>>32)<t[d*2>127?127:d*2]){p[i]=y;cost+=d;}else{part(S_,W,p,i,y,-1);part(S_,W,p,i,x,1);}continue;}
    int j=rd(W.n);if(W.a[i]==W.a[j])continue;int x=p[i],y=p[j];double d=0;bool ff=(W.b[i]-W.a[i]==3)!=(W.b[j]-W.a[j]==3);int cx=x/q,cy=y/q,sg=W.b[i]-W.a[i]==3?1:-1;if(ff&&cx!=cy){int A=S_.tr[cx]-need,C=S_.tr[cy]-need;d+=1.5*((A-sg)*(A-sg)-A*A+(C+sg)*(C+sg)-C*C);}else ff=false;
    int e=part(S_,W,p,i,x,-1)+part(S_,W,p,j,y,-1)+part(S_,W,p,i,y,1)+part(S_,W,p,j,x,1);d+=e;int h=(int)(2*d);
    if(h<=0||(uint32_t)(rn()>>32)<t[h>127?127:h]){p[i]=y;p[j]=x;cost+=d;if(ff){S_.tr[cx]-=sg;S_.tr[cy]+=sg;}
     if(cost<S_.low){S_.low=cost;if(cost<10)vis[(int)cost]++;if(cost<=keep){S_.cost=cost;hits++;save(S_,a[9],seed,hits);printf("season %ld cost %.1f at T %.3f, %.0f s, %.2fG moves\n",hits,cost,T[z],(clock()-t0)/1e6,round*(double)M*K/1e9);fflush(stdout);if(hits>=want)goto end;shuf(S_);cost=S_.cost;}}}
    else{part(S_,W,p,j,x,-1);part(S_,W,p,i,y,-1);part(S_,W,p,j,y,1);part(S_,W,p,i,x,1);}
    if(den&&!(it&31))H[z][cost*2<3999?(int)(2*cost):3999]++;}
   S_.cost=cost;if(cost>=S_.low+14)S_.low=1e9;if(!den)H[z][cost*2<3999?(int)(2*cost):3999]++;}
  for(int z=round&1;z+1<K;z+=2){double x=(1/T[z]-1/T[z+1])*(r[ix[z]].cost-r[ix[z+1]].cost);if(x>=0||(rn()>>32)<4294967296.0*exp(x)){swap(ix[z],ix[z+1]);sw[z]++;}}}
end:for(int z=0;z<K;z++){S y=r[z];double e=ful(y);if(fabs(e-y.cost)>1e-6){printf("DRIFT %f %f\n",e,y.cost);return 1;}}
 printf("q %d seed %ld: %.1fG moves, %.0f cpu s, %ld seasons; visits to cost 0..9:",q,seed,round*(double)M*K/1e9,el,hits);for(int i=0;i<10;i++)printf(" %ld",vis[i]);printf("\nT:swap:mean");for(int z=0;z<K;z++){double m=0,n=0;for(int i=0;i<4000;i++)m+=.5*i*(double)H[z][i],n+=H[z][i];printf(" %.3f:%.2f:%.1f",T[z],2.0*sw[z]/(round+1),m/n);}puts("");
 if(den){vector<double> F(K,0),g(4000,-1e300),n(K,0);for(int z=0;z<K;z++)for(int i=0;i<4000;i++)n[z]+=H[z][i];
  for(int it=0;it<3000;it++){for(int e=0;e<4000;e++){double h=0;for(int z=0;z<K;z++)h+=H[z][e];if(h==0){g[e]=-1e300;continue;}double mx=-1e300;for(int z=0;z<K;z++)mx=max(mx,log(n[z])+F[z]-e*.5/T[z]);double q=0;for(int z=0;z<K;z++)q+=exp(log(n[z])+F[z]-e*.5/T[z]-mx);g[e]=log(h)-mx-log(q);}
   for(int z=0;z<K;z++){double mx=-1e300;for(int e=0;e<4000;e++)if(g[e]>-1e299)mx=max(mx,g[e]-e*.5/T[z]);double q=0;for(int e=0;e<4000;e++)if(g[e]>-1e299)q+=exp(g[e]-e*.5/T[z]-mx);F[z]=-mx-log(q);}}
  double sh=lnS+F[K-1];/* remove orders within groups and of equal groups */double ov=0;for(size_t w=0;w<wk.size();w++){if((int)w<B)ov+=wk[w].f*log(24)+lgamma(wk[w].f+1)+wk[w].t*log(6)+lgamma(wk[w].t+1);else ov+=wk[w].n/2*log(2)+lgamma(wk[w].n/2+1)+(q>1?wk[w].n/2*log(q):0);}
  printf("ln labelled seasons by cost:");for(int e=0;e<60;e++)if(g[e]>-1e299)printf(" %.1f:%.2f",e*.5,g[e]+sh-ov);puts("");}
}

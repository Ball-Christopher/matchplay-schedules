/* Anneal base weeks under a cyclic automorphism g of order m (see orbit_anneal.py, which writes the input).
   A week cycle of length L has stabiliser H = <g^L> of order q = m/L. Each group has a stabiliser of order e in H and
   is made of cells; a cell holding bowler x contributes the images of x under that stabiliser (j bowlers).
   input: v m nc cyc[nc], then a2 a3 a4 for every cycle, nw ; per week: L nb ; per group: e ncells
   argv: seconds seed moves_per_run Tstart Tend [1 = print the best even if its cost is not 0] [extra weight on repeats within 3s and 4s]
   cost = sum over couple orbits |covered/size - 1| + sum over bowler cycles |nights - target|, in units of m */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>
static uint64_t s; static inline uint64_t rn(){s^=s<<13;s^=s>>7;s^=s<<17;return (s*0x2545F4914F6CDD1DULL)>>20;}
static inline double ru(){return (rn()&((1ull<<40)-1))/(double)(1ull<<40);}
#define MC 900
int v,m,nc,cyc[64],cst[64],A[64][5],nw,of[64]; int pid[64][64],psz[4096],wt[4096],np,cov[4096],night[64][5];
int nb,bw[MC],be[MC],bcell[MC][4],bn[MC],bsz[MC],bimg[MC]; int ncell,cb[MC],cj[MC],cc[MC],cw[MC],X[MC],BX[MC]; int WL[64];
int cls[MC][MC],cln[MC],ccl[MC],ncl; /* classes of interchangeable cells: same week, same H-cycle length */
static inline int gp(int x,int i){int o=of[x];int c=cyc[o];return cst[o]+(x-cst[o]+i)%c;}
int gcd(int a,int b){return b?gcd(b,a%b):a;}
static inline int pts(int b,int*P){int n=0,L=WL[bw[b]],st=L*bimg[b];for(int k=0;k<bn[b];k++){int c=bcell[b][k];int x=X[c];for(int t=0;t<cj[c];t++){P[n++]=x;x=gp(x,st);}}return n;}
long cost; int lam=1,mu=0;static int cov2[4096];
static inline void app(int b,int sg){int P[8];int n=pts(b,P);int w=WL[bw[b]]*bimg[b]*sg;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if(P[i]==P[j]){cost+=sg*4*m;continue;}int p=pid[P[i]][P[j]];int o=cov[p],u=o+w;cost+=(long)wt[p]*(abs(u-psz[p])-abs(o-psz[p]));cov[p]=u;if(mu&&n>2){o=cov2[p];u=o+w;cost+=(long)mu*wt[p]*((u>psz[p]?u-psz[p]:0)-(o>psz[p]?o-psz[p]:0));cov2[p]=u;}}
 int k=n;for(int i=0;i<bn[b];i++){int c=bcell[b][i];int o=of[X[c]];int d=cc[c]*WL[bw[b]]*sg,t=A[o][k]*cyc[o];int a=night[o][k];cost+=lam*(abs(a+d-t)-abs(a-t));night[o][k]=a+d;}}
int main(int ac,char**av){double secs=atof(av[1]);s=atoi(av[2])*0x9E3779B97F4A7C15ULL+12345;double N=atof(av[3]),Ta=atof(av[4]),Tb=atof(av[5]);if(ac>7)mu=atoi(av[7]);
 scanf("%d%d%d",&v,&m,&nc);int x=0;for(int i=0;i<nc;i++){scanf("%d",&cyc[i]);cst[i]=x;for(int k=0;k<cyc[i];k++)of[x++]=i;}for(int i=0;i<nc;i++)scanf("%d%d%d",A[i]+2,A[i]+3,A[i]+4);scanf("%d",&nw);
 for(int w=0;w<nw;w++){int n;scanf("%d%d",&WL[w],&n);int q=m/WL[w];while(n--){int e,k;scanf("%d%d",&e,&k);int b=nb++;bw[b]=w;be[b]=e;bn[b]=k;bimg[b]=q/e;for(int i=0;i<k;i++){int j;scanf("%d",&j);int c=ncell++;bcell[b][i]=c;cb[c]=b;cj[c]=j;cc[c]=j*q/e;cw[c]=w;bsz[b]+=j;}}}
 memset(pid,-1,sizeof pid);for(int a=0;a<v;a++)for(int b=0;b<v;b++)if(a!=b&&pid[a][b]<0){int n=0;for(int i=0;i<m;i++){int c=gp(a,i),d=gp(b,i);if(pid[c][d]<0){pid[c][d]=pid[d][c]=np;n++;}}psz[np]=n;wt[np]=m/n;np++;}
 for(int c=0;c<ncell;c++){int f=-1;for(int k=0;k<ncl;k++){int d=cls[k][0];if(cw[d]==cw[c]&&cc[d]==cc[c])f=k;}if(f<0)f=ncl++;cls[f][cln[f]++]=c;ccl[c]=f;}
 /* initial fill */
 for(int w=0;w<nw;w++){int used[64]={0};for(int c=0;c<ncell;c++)if(cw[c]==w){int ok=0;for(int y=0;y<v&&!ok;y++)if(!used[y]){int C=cyc[of[y]];int h=C/gcd(C,WL[w]);if(h==cc[c]){X[c]=y;ok=1;for(int t=0,z=y;t<h;t++,z=gp(z,WL[w]))used[z]=1;}}if(!ok){printf("BAD\n");return 2;}}}
 long best=1e9;clock_t t0=clock();long runs=0;
 long base=0;for(int p=0;p<np;p++)base+=(long)wt[p]*psz[p];for(int o=0;o<nc;o++)for(int k=2;k<5;k++)base+=lam*A[o][k]*cyc[o];
 cost=base;for(int b=0;b<nb;b++)app(b,1);
 while((clock()-t0)/(double)CLOCKS_PER_SEC<secs&&best>0&&!(getenv("ONE")&&runs)){runs++;
  for(double it=0;it<N&&cost>0;){double T=m*Ta*pow(Tb/Ta,it/N);
   for(int z=0;z<20000&&cost>0;z++){it++;int a=rn()%ncell,k=ccl[a],b=cls[k][rn()%cln[k]];int q=m/WL[cw[a]];int xa=X[a],xb=X[b];int L=WL[cw[a]];
    int na=gp(xb,L*(rn()%q)),nb_=gp(xa,L*(rn()%q));if(a==b&&na==xa)continue;int B1=cb[a],B2=cb[b];long c0=cost;
    app(B1,-1);if(B2!=B1)app(B2,-1);X[a]=na;if(a!=b)X[b]=nb_;app(B1,1);if(B2!=B1)app(B2,1);
    long d=cost-c0;if(d>0&&ru()>=exp(-d/T)){app(B1,-1);if(B2!=B1)app(B2,-1);X[a]=xa;X[b]=xb;app(B1,1);if(B2!=B1)app(B2,1);}
    if(cost<best){best=cost;memcpy(BX,X,sizeof X);}}
   if((clock()-t0)/(double)CLOCKS_PER_SEC>secs)break;}}
 printf("%ld %.2f %ld\n",best,best/(double)m,runs);
 if(!best||ac>6)for(int b=0;b<nb;b++){memcpy(X,BX,sizeof X);int P[8];int n=pts(b,P);printf("%d %d",bw[b],n);for(int i=0;i<n;i++)printf(" %d",P[i]);printf("\n");}}

/* Six blocks, K=4: 4M histories (words of six pairs), every couple's cost from one table, optional symmetry.
   usage: six M cap seed seconds sweepmoves T0 T1 groupfile wm wc wz
   groupfile: h lines "rev p0 p1 .. p(M-1)" (first line the identity), or - for none.
   cost: meetings above the limit (1, or 2 for M<7) x wm + takeover excess ((|D|-cap+1)/2) + |cell-4| x wc + repeats above the library's x wz
   prints a line for each new best and the words at cost 0 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
static int M,n,h=1,cap,G[64][10],rv[64],no,rlim,mlim;
static unsigned long long s0;static inline unsigned rnd(unsigned m){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (unsigned)((s0>>20)%m);}
static inline double ru(){return (rnd(1<<30)+0.5)/(1<<30);}
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
typedef signed char W[6];
static W w[40];static int cnt[6][10];static double wm,wc,wz;static long rep;static double cst,wq;static int sl=99,ql=99;
static double mvE(){if(wq==0)return 0;int s=0,q=0;for(int x=0;x<n;x++)for(int t=1;t<6;t++){s+=w[x][t]==w[x][t-1];if(t>1)q+=w[x][t]==w[x][t-2];}return wq*((s>sl?s-sl:0)+(q>ql?q-ql:0));}
static float tab[13][8];static float (*big)[1080];static unsigned char (*bigm)[1080];static short rk[1<<12];static float *t7;static unsigned char*t7m;static signed char inv[40][10];static short id[40];
static void raw(const signed char*a,const signed char*b,int*m,int*g){*m=*g=0;for(int t=0;t<6;t++)for(int u=0;u<6;u++)if(a[t]==b[u]){if(t==u)++*m;else *g+=t>u?1:-1;}}
static float val(int m,int g){g=abs(g);float c=0;if(m>mlim)c+=wm*(m-mlim);if(g>cap)c+=(g-cap+1)/2;return c;}
static int enc(const signed char*a){int c=0;for(int t=0;t<6;t++)c=c*4+a[t];return c;}
static int e6(const signed char*a){int c=0;for(int t=0;t<5;t++)c=c*6+a[t];return c;}
static short rk6[7776];
static inline int code(int x,const signed char*b){const signed char*i=inv[x];return ((((i[b[0]]*7+i[b[1]])*7+i[b[2]])*7+i[b[3]])*7+i[b[4]])*7+i[b[5]];}
static void setw(int x,const signed char*a){memcpy(w[x],a,6);if(M>6){memset(inv[x],6,10);for(int t=0;t<6;t++)inv[x][a[t]]=t;}else id[x]=M==6?rk6[e6(a)]:rk[enc(a)];}
/* sum of couple costs of x with every z not in skip range; also meetings above 1 */
static float row(int x,int lo,int hi,long*r){float c=0;long q=0;
  if(M>6)for(int z=0;z<n;z++){if(z>=lo&&z<hi)continue;int k=code(x,w[z]);c+=t7[k];}
  else for(int z=0;z<n;z++){if(z>=lo&&z<hi)continue;c+=big[id[x]][id[z]];q+=bigm[id[x]][id[z]];}
  *r=q;return c;}
static double orbE(int o,long*r){long r1,r2=0;double c=h*row(o*h,o*h,o*h+h,&r1);*r=r1*h;double c2=0;
  if(h>1){long q=0;for(int j=1;j<h;j++){int m,g;raw(w[o*h],w[o*h+j],&m,&g);c2+=val(m,g);q+=m>1?m-1:0;}c+=c2*h/2;r2=q*h/2;}*r+=r2;return c;}
static double cellE(){int c=0;for(int t=0;t<6;t++)for(int p=0;p<M;p++)c+=abs(cnt[t][p]-4);return wc*c;}
static void put(int o,const signed char*a){for(int j=0;j<h;j++){W q;for(int t=0;t<6;t++)q[t]=G[j][a[rv[j]?5-t:t]];if(M>=0)setw(o*h+j,q);}}
static void cel(int o,int s){for(int j=0;j<h;j++)for(int t=0;t<6;t++)cnt[t][w[o*h+j][t]]+=s;}
static int valid(const signed char*a){int f[10]={0};for(int t=0;t<6;t++)f[a[t]]++;for(int p=0;p<M;p++)if(f[p]>(M<6?2:1)||(M<6&&f[p]<1))return 0;return 1;}
static void rw(signed char*a){for(;;){int f[10],m=0;if(M>=6){for(int i=0;i<M;i++)f[i]=i;m=M;for(int t=0;t<6;t++){int j=t+rnd(m-t),z=f[t];f[t]=f[j];f[j]=z;a[t]=f[t];}return;}
  for(int t=0;t<6;t++)a[t]=rnd(M);if(valid(a))return;}}
int main(int c,char**v){M=atoi(v[1]);cap=atoi(v[2]);s0=atoll(v[3])*2654435761ULL+88172645463325252ULL;double TT=atof(v[4]);long mv=atol(v[5]);double T0=atof(v[6]),T1=atof(v[7]);
  wm=atof(v[9]);wc=atof(v[10]);wz=atof(v[11]);if(c>14){wq=atof(v[12]);sl=atoi(v[13]);ql=atoi(v[14]);}n=4*M;for(int i=0;i<30;i++)rnd(2);mlim=M<7?2:1;rlim=M==4?29:M==5?6:M==6?17:0;
  for(int i=0;i<M;i++)G[0][i]=i;
  if(strcmp(v[8],"-")){FILE*f=fopen(v[8],"r");h=0;while(fscanf(f,"%d",&rv[h])==1){for(int i=0;i<M;i++)if(fscanf(f,"%d",&G[h][i])!=1)return 1;h++;}fclose(f);}
  no=n/h;if(no*h!=n)return 2;
  if(M>6){t7=malloc(sizeof(float)*117649);for(int k=0;k<117649;k++){int i[6],z=k;for(int t=5;t>=0;t--){i[t]=z%7;z/=7;}int m=0,g=0;for(int t=0;t<6;t++)if(i[t]<6){if(i[t]==t)m++;else g+=i[t]>t?1:-1;}t7[k]=val(m,g);}}
  else{big=malloc(sizeof(float)*1080*1080);bigm=malloc(1080*1080);static W all[1080];int q=0;W a;int lim=1;for(int t=0;t<6;t++)lim*=M;
    for(int k=0;k<lim;k++){int z=k;for(int t=5;t>=0;t--){a[t]=z%M;z/=M;}if(!valid(a))continue;if(q>=1080)return 3;memcpy(all[q],a,6);if(M==6)rk6[e6(a)]=q;else rk[enc(a)]=q;q++;}
    for(int i=0;i<q;i++)for(int j=0;j<q;j++){int m,g;raw(all[i],all[j],&m,&g);big[i][j]=val(m,g);bigm[i][j]=m>1?m-1:0;}}
  double t0=now(),best=1e9;long tot=0,runs=0,zero=0;
  while(now()-t0<TT){
    memset(cnt,0,sizeof cnt);W a;
    if(h==1){for(int i=0;i<n;i++)for(int t=0;t<6;t++)w[i][t]=(i%M+t)%M;for(int i=0;i<n;i++){memcpy(a,w[i],6);if(M<6){}setw(i,a);}}
    else for(int o=0;o<no;o++){rw(a);put(o,a);}
    for(int o=0;o<no;o++)cel(o,1);
    cst=0;rep=0;{double s=0;long rr=0;for(int x=0;x<n;x++)for(int z=0;z<x;z++){int m,g;raw(w[x],w[z],&m,&g);s+=val(m,g);rr+=m>1?m-1:0;}cst=s;rep=M<7?rr:0;}
    #define TOT(c_,r_,l_) ((c_)+wz*((r_)>rlim?(r_)-rlim:0)+(l_)+mvE())
    double cl=cellE(),cur=TOT(cst,rep,cl),rb=1e9;
    for(long it=0;it<mv;it++){double T=T0*pow(T1/T0,(double)it/mv);
      if(h==1||rnd(4)==0){ /* two orbits exchange a pair in one block (keeps cells when h=1) */
        int o=rnd(no),o2=rnd(no),t=rnd(6);if(o==o2)continue;W q,q2,k1,k2;memcpy(k1,w[o*h],6);memcpy(k2,w[o2*h],6);int j=rnd(h);/* image j of o2 */
        if(k1[t]==w[o2*h+j][t])continue;memcpy(q,k1,6);memcpy(q2,w[o2*h+j],6);signed char z=q[t];q[t]=q2[t];q2[t]=z;
        if(!valid(q)||!valid(q2)){ /* repair both by a second exchange inside each word: swap the clash */
          int ok=1;for(int s=0;s<2;s++){signed char*y=s?q2:q;(void)y;}if(M<=6){int u=-1;for(int s=0;s<6;s++)if(s!=t&&q[s]==q[t])u=s;if(u<0)ok=0;else{z=q[u];q[u]=q2[u];q2[u]=z;for(int s=0;s<4&&!(valid(q)&&valid(q2));s++){int l=u;u=-1;for(int r=0;r<6;r++)if(r!=l&&q[r]==q[l]&&r!=t)u=r;if(u<0)break;z=q[u];q[u]=q2[u];q2[u]=z;}ok=valid(q)&&valid(q2);}}else ok=0;if(!ok)continue;}
        W b2;if(h>1){/* bring image j back to the base: apply inverse */int gi[10];for(int i=0;i<M;i++)gi[G[j][i]]=i;for(int s=0;s<6;s++)b2[s]=gi[q2[rv[j]?5-s:s]];}else memcpy(b2,q2,6);
        long r1,r2,r3,r4;double e1=orbE(o,&r1);if(h>1){cel(o,-1);cel(o2,-1);}put(o,q);double e2=orbE(o,&r2);double e3=orbE(o2,&r3);put(o2,b2);double e4=orbE(o2,&r4);if(h>1){cel(o,1);cel(o2,1);}
        double nc=cst+e2-e1+e4-e3;long nr=rep+(M<7?r2-r1+r4-r3:0);double nl=h>1?cellE():cl,ne=TOT(nc,nr,nl);
        if(ne<=cur||ru()<exp((cur-ne)/T)){cst=nc;rep=nr;cl=nl;cur=ne;}else{if(h>1){cel(o,-1);cel(o2,-1);}put(o,k1);put(o2,k2);if(h>1){cel(o,1);cel(o2,1);}}
      }else{int o=rnd(no),t=rnd(6);W q,k1;memcpy(k1,w[o*h],6);memcpy(q,k1,6);if(M>6&&rnd(2)){q[t]=rnd(M);if(!valid(q))continue;}else{int u=rnd(6);if(q[u]==q[t]){if(M<6){q[t]=rnd(M);if(!valid(q))continue;}else continue;}signed char z=q[u];q[u]=q[t];q[t]=z;}
        long r1,r2;double e1=orbE(o,&r1);cel(o,-1);put(o,q);cel(o,1);double e2=orbE(o,&r2),nc=cst+e2-e1;long nr=rep+(M<7?r2-r1:0);double nl=cellE(),ne=TOT(nc,nr,nl);
        if(ne<=cur||ru()<exp((cur-ne)/T)){cst=nc;rep=nr;cl=nl;cur=ne;}else{cel(o,-1);put(o,k1);cel(o,1);}}
      if(cur<rb){rb=cur;if(cur<best-1e-6){best=cur;}if(cur<1e-6){zero++;printf("ZERO");for(int x=0;x<n;x++){printf(" ");for(int s=0;s<6;s++)printf("%d",w[x][s]);}puts("");fflush(stdout);break;}}
      tot++;}
    runs++;
    printf("run %ld best %.1f end %.1f | overall %.1f\n",runs,rb,cur,best);fflush(stdout);}
  printf("moves %ld runs %ld zero %ld best %.2f %.0fs\n",tot,runs,zero,best,now()-t0);}

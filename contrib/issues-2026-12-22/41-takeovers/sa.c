/* Annealing on the library's whole order with incremental scoring.
   usage: sa M K B seed seconds mode staysMax qrMax sym < caps(10) + draw (0-based, block by block, pair by pair)
   mode bits: 1 = groups fixed (only lanes and block order move), 2 = ignore seats (bowling order added later),
              4 = symmetric: bowlers fall in orbits of size h=sym, pairs p -> p+1 inside blocks of h pairs; fresh start
              8 = time-reversal symmetry too is not supported here (see rev.c)
             16 = fresh random start (no use of the input draw except as the key to beat)
             32 = only the walking phase
   Key: hard violations, -min_link, link_spread (unlinked follows from min_link), succ_max, share_max, succ_sum, share_over, -lambda2, w+l, worst, total
   Output: the key, then the best draw as pair-by-pair seats, or nothing better. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#define N 50
#define MB 12
static int M,K,B,n,noseat,fixedg,sym,capst,capqr,cap[10];
static int P[MB][N],Z[MB][N],cell[MB][10][5],pred[5];
static int me[N][N],D[N][N],U[N][N],F[N][N],V[N][10],co[10][10],pc[N][5],lf[N],st[N],qr[N],pv[N];
static int hD[80],hU[160],hC[60],hL[20],tgt,vlo,vhi,mreq;
static long rep,frep,urep,xmeet,xmin,xf,xu,xvis,xpos,nst,nqr,ssum,sover,exS,exH,exL,zeros,gver;
static int S,H,lo,hi,useL;
static unsigned long long s0;
static inline unsigned rnd(unsigned m){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (unsigned)((s0>>20)%m);}
static inline double ru(){return (rnd(1<<30)+0.5)/(1<<30);}
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static inline int pos_(int x){return x>0?x:0;}
static inline void DU(int a,int b,int dd,int du){ /* D[a][b]+=dd, U+=du */
  int d=abs(D[a][b]),u=U[a][b];hD[d]--;hU[u]--;ssum-=d;exS-=pos_(d-S);sover-=pos_(u-tgt);exH-=pos_(u-H);
  D[a][b]+=dd;D[b][a]=-D[a][b];u+=du;U[a][b]=U[b][a]=u;d=abs(D[a][b]);
  hD[d]++;hU[u]++;ssum+=d;exS+=pos_(d-S);sover+=pos_(u-tgt);exH+=pos_(u-H);}
static inline void ME(int a,int b,int s){int m=me[a][b];rep-=pos_(m-1);xmeet-=pos_(m-cap[1]);xmin-=pos_(mreq-m);zeros-=m==0;
  m+=s;me[a][b]=me[b][a]=m;rep+=pos_(m-1);xmeet+=pos_(m-cap[1]);xmin+=pos_(mreq-m);zeros+=m==0;if(m==0||(m==1&&s>0))gver++;}
static inline void FO(int a,int b,int s){int f=F[a][b],u=f+F[b][a];frep-=pos_(f-1);xf-=pos_(f-cap[2]);urep-=pos_(u-1);xu-=pos_(u-cap[5]);
  f+=s;u+=s;F[a][b]=f;frep+=pos_(f-1);xf+=pos_(f-cap[2]);urep+=pos_(u-1);xu+=pos_(u-cap[5]);}
static void LC(int p,int q,int s){int c=co[p][q];hC[c]--;exL-=pos_(lo-c)+pos_(c-hi);c+=s;co[p][q]=co[q][p]=c;hC[c]++;exL+=pos_(lo-c)+pos_(c-hi);}
static void visit(int x,int b,int p,int s){ /* x must not be in cell */
  for(int t=0;t<B;t++)for(int k=0;k<K;k++){int z=cell[t][p][k];if(z<0||z==x)continue;
    if(t==b)ME(x,z,s);else DU(x,z,t<b?s:-s,s);}
  int v=V[x][p];xvis-=pos_(v-vhi)+pos_(vlo-v);v+=s;V[x][p]=v;xvis+=pos_(v-vhi)+pos_(vlo-v);
  if(useL&&((s>0&&v==1)||(s<0&&v==0)))for(int q=0;q<M;q++)if(q!=p&&V[x][q])LC(p,q,s);}
static void seatc(int x,int k,int s){hL[lf[x]]--;pc[x][k]+=s;if(k%2==0)lf[x]+=s;hL[lf[x]]++;}
static void refpos(int x){int a=99,c=0;for(int k=0;k<K;k++){if(pc[x][k]<a)a=pc[x][k];if(pc[x][k]>c)c=pc[x][k];}int v=pos_(c-a-cap[9]);xpos+=v-pv[x];pv[x]=v;}
static void refmove(int x){int s=0,q=0;for(int b=1;b<B;b++){s+=P[b][x]==P[b-1][x];if(b>1)q+=P[b][x]==P[b-2][x];}nst+=s-st[x];nqr+=q-qr[x];st[x]=s;qr[x]=q;}
static void cyc(int b,int p,int s){if(noseat)return;for(int k=0;k<K;k++)FO(cell[b][p][k],cell[b][p][pred[k]],s);}
static int spreadL(){int a=0,c=19;while(!hL[a])a++;while(!hL[c])c--;return c-a;}
static void build(int src[MB][10][5]){
  memset(me,0,sizeof me);memset(D,0,sizeof D);memset(U,0,sizeof U);memset(F,0,sizeof F);memset(V,0,sizeof V);memset(co,0,sizeof co);
  memset(pc,0,sizeof pc);memset(lf,0,sizeof lf);memset(st,0,sizeof st);memset(qr,0,sizeof qr);memset(pv,0,sizeof pv);
  memset(hD,0,sizeof hD);memset(hU,0,sizeof hU);memset(hC,0,sizeof hC);memset(hL,0,sizeof hL);
  long cp=(long)n*(n-1)/2;hD[0]=hU[0]=cp;hC[0]=M*(M-1)/2;hL[0]=n;
  rep=frep=urep=xmeet=xf=xu=xpos=nst=nqr=ssum=sover=exS=exH=0;zeros=cp;xmin=mreq*cp;xvis=(long)vlo*n*M;exL=(long)lo*hC[0];
  static int s2[MB][10][5];memcpy(s2,src,sizeof s2);memset(cell,-1,sizeof cell);
  for(int b=0;b<B;b++)for(int p=0;p<M;p++)for(int k=0;k<K;k++){int x=s2[b][p][k];visit(x,b,p,1);cell[b][p][k]=x;P[b][x]=p;Z[b][x]=k;seatc(x,k,1);}
  for(int b=0;b<B;b++)for(int p=0;p<M;p++)cyc(b,p,1);
  for(int x=0;x<n;x++){refpos(x);refmove(x);}}
static inline long hard(){long v=3*xvis+xmeet*2+xmin*2+pos_(rep-cap[3])+pos_(nst-capst)+pos_(nqr-capqr);
  if(!noseat)v+=2*xf+2*xu+pos_(frep-cap[4])+pos_(urep-cap[6])+xpos+pos_(spreadL()-cap[8]);return v;}
/* relocate a set of bowlers in block b: each x[i] to (p[i],k[i]) ; positions are a permutation of the old ones */
static void reloc(int b,int m,int*x,int*p,int*k){int op[N],cs[N],nc=0;
  for(int i=0;i<m;i++){op[i]=P[b][x[i]];int f=0;for(int j=0;j<nc;j++)f|=cs[j]==op[i];if(!f)cs[nc++]=op[i];}
  for(int j=0;j<nc;j++)cyc(b,cs[j],-1);
  for(int i=0;i<m;i++){int q=op[i];cell[b][q][Z[b][x[i]]]=-1;if(q!=p[i])visit(x[i],b,q,-1);seatc(x[i],Z[b][x[i]],-1);}
  /* those that stay on the pair are out of cell while others were removed: fix by a second pass */
  for(int i=0;i<m;i++){int q=p[i];if(op[i]!=q)visit(x[i],b,q,1);cell[b][q][k[i]]=x[i];P[b][x[i]]=q;Z[b][x[i]]=k[i];seatc(x[i],k[i],1);}
  for(int j=0;j<nc;j++)cyc(b,cs[j],1);
  for(int i=0;i<m;i++){refpos(x[i]);refmove(x[i]);}}
static void bpair(int t,int u,int s){for(int p=0;p<M;p++)for(int i=0;i<K;i++)for(int j=0;j<K;j++){int b=cell[t][p][i],a=cell[u][p][j];if(a!=b)DU(a,b,s,0);}}
static void swapblk(int t,int u){if(t>u){int z=t;t=u;u=z;}
  /* pairs (t,v),(v,u),(t,u) change direction */
  for(int v=t+1;v<=u;v++)bpair(t,v,-2);for(int v=t+1;v<u;v++)bpair(v,u,-2);
  int tmp[10][5];memcpy(tmp,cell[t],sizeof tmp);memcpy(cell[t],cell[u],sizeof tmp);memcpy(cell[u],tmp,sizeof tmp);
  int r[N];memcpy(r,P[t],sizeof r);memcpy(P[t],P[u],sizeof r);memcpy(P[u],r,sizeof r);memcpy(r,Z[t],sizeof r);memcpy(Z[t],Z[u],sizeof r);memcpy(Z[u],r,sizeof r);
  for(int x=0;x<n;x++)refmove(x);}
static double lam(){static double A[N*N],w[N],wk[N*40];__LAPACK_int nn=n,lw=N*40,info;if(!zeros)return n;
  for(int a=0;a<n;a++){int d=0;for(int b=0;b<n;b++){int e=a!=b&&me[a][b]>0;A[a*n+b]=-e;d+=e;}A[a*n+a]=d;}
  dsyev_("N","U",&nn,A,&nn,w,wk,&lw,&info);return floor(w[1]*1000+0.5)/1000;}
static void walkf(long*w){int W=0,L=0,T=0;for(int x=0;x<n;x++){int s=0;for(int b=1;b<B;b++){int d=abs(P[b][x]-P[b-1][x]);s+=d;if(d>L)L=d;}T+=s;if(s>W)W=s;}w[0]=W+L;w[1]=W;w[2]=T;}
#define NK 11
#define NU 7
static void ukey(long*k){k[0]=hard();if(useL){int a=0,c=59;while(!hC[a])a++;while(!hC[c])c--;k[1]=-a;k[2]=c-a;if(a==0)k[1]=hC[0];}else k[1]=k[2]=0;
  int m=79;while(!hD[m])m--;k[3]=m;m=159;while(!hU[m])m--;k[4]=m;k[5]=ssum;k[6]=sover;}
static int cmp(long*a,long*b,int m){for(int i=0;i<m;i++)if(a[i]!=b[i])return a[i]<b[i]?-1:1;return 0;}
/* ---- moves with undo ---- */
static int mt,mb,mc,mm,mx[N],mp[N],mk[N],op[N],ok[N];
static void doreloc(){for(int i=0;i<mm;i++){op[i]=P[mb][mx[i]];ok[i]=Z[mb][mx[i]];}reloc(mb,mm,mx,mp,mk);mt=1;}
static void undo(){if(mt==1)reloc(mb,mm,mx,op,ok);else if(mt==2)swapblk(mb,mc);else if(mt==3){/* relabel p<->q everywhere */}}
static int propose(){int r=rnd(100);mb=rnd(B);
  if(sym){int h=sym,c=M/h; /* orbit o = bowlers o*h..o*h+h-1 ; image i sits i steps on within its block of h pairs */
    if(r<8){mc=rnd(B);if(mc==mb)return 0;swapblk(mb,mc);mt=2;return 1;}
    int o=rnd(n/h);
    if(c==1||r<55){int s=1+rnd(h-1);if(h==1)return 0;mm=h;/* need seats: take the seats of the bowlers replaced -> orbit keeps its seat */
      for(int i=0;i<h;i++){int x=o*h+i,p=P[mb][x];mx[i]=x;mp[i]=p/h*h+(p%h+s)%h;}
      for(int i=0;i<h;i++){int x=o*h+(i+s)%h;/* bowler now at the target */ mk[i]=-1;for(int j=0;j<h;j++)if(P[mb][o*h+j]==mp[i])mk[i]=Z[mb][o*h+j];(void)x;}
      doreloc();return 1;}
    int o2=rnd(n/h);if(o==o2)return 0;int g=P[mb][o*h]/h,g2=P[mb][o2*h]/h;if(g==g2)return 0;int s=rnd(h),s2=rnd(h);mm=2*h;
    for(int i=0;i<h;i++){mx[i]=o*h+i;mp[i]=g2*h+(P[mb][o*h+i]%h+s)%h;mx[h+i]=o2*h+i;mp[h+i]=g*h+(P[mb][o2*h+i]%h+s2)%h;}
    for(int i=0;i<2*h;i++){int oo=i<h?o2:o;mk[i]=-1;for(int j=0;j<h;j++)if(P[mb][oo*h+j]==mp[i])mk[i]=Z[mb][oo*h+j];}
    doreloc();return 1;}
  if(fixedg){
    if(r<45){mc=rnd(B);if(mc==mb)return 0;swapblk(mb,mc);mt=2;return 1;}
    int c=(r<85||M<3)?2:3,p[3];p[0]=rnd(M);do p[1]=rnd(M);while(p[1]==p[0]);if(c==3)do p[2]=rnd(M);while(p[2]==p[0]||p[2]==p[1]);
    mm=0;for(int i=0;i<c;i++)for(int k=0;k<K;k++){mx[mm]=cell[mb][p[i]][k];mp[mm]=p[(i+1)%c];mk[mm++]=k;}
    doreloc();return 1;}
  if(r<4){mc=rnd(B);if(mc==mb)return 0;swapblk(mb,mc);mt=2;return 1;}
  if(r<10){int p=rnd(M),q=rnd(M);if(p==q)return 0;mm=0;for(int i=0;i<2;i++)for(int k=0;k<K;k++){mx[mm]=cell[mb][i?q:p][k];mp[mm]=i?p:q;mk[mm++]=k;}doreloc();return 1;}
  if(!noseat&&r<30){int p=rnd(M),i=rnd(K),j=rnd(K);if(i==j)return 0;mm=2;mx[0]=cell[mb][p][i];mx[1]=cell[mb][p][j];mp[0]=mp[1]=p;mk[0]=j;mk[1]=i;doreloc();return 1;}
  if(!noseat&&r<36){int p=rnd(M),s=1+rnd(K-1);/* turn the lane cycle: follows unchanged */int c[5],a=0;for(int k=0;k<K;k+=2)c[a++]=k;for(int k=1;k<K;k+=2)c[a++]=k;
    mm=K;for(int i=0;i<K;i++){mx[i]=cell[mb][p][c[i]];mp[i]=p;mk[i]=c[(i+s)%K];}doreloc();return 1;}
  int x=rnd(n),y=rnd(n);if(P[mb][x]==P[mb][y])return 0;
  mm=2;mx[0]=x;mx[1]=y;mp[0]=P[mb][y];mp[1]=P[mb][x];mk[0]=Z[mb][y];mk[1]=Z[mb][x];
  if(!noseat&&K>2&&r<45){ /* 3-way */ int z=rnd(n);if(P[mb][z]!=P[mb][x]&&P[mb][z]!=P[mb][y]){mm=3;mx[2]=z;mp[1]=P[mb][z];mk[1]=Z[mb][z];mp[2]=P[mb][x];mk[2]=Z[mb][x];}}
  doreloc();return 1;}
static int best[MB][10][5];static long bk[NK];
static int snap(){long k[NK];ukey(k);int c=cmp(k,bk,NU);if(c>0)return 0;k[7]=-(long)(lam()*1000+0.5);walkf(k+8);if(c==0&&cmp(k,bk,NK)>=0)return 0;memcpy(bk,k,sizeof k);memcpy(best,cell,sizeof best);return 1;}
int main(int c,char**v){M=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);s0=atoll(v[4])*2654435761ULL+88172645463325252ULL;double TT=atof(v[5]);int mode=atoi(v[6]);
  capst=atoi(v[7]);capqr=atoi(v[8]);sym=(mode&4)?atoi(v[9]):0;double wl=c>10?atof(v[10]):0.25;fixedg=mode&1;noseat=!!(mode&2);n=M*K;for(int i=0;i<20;i++)rnd(2);
  for(int i=0;i<10;i++)if(scanf("%d",cap+i)!=1)return 1;
  static int src[MB][10][5];for(int b=0;b<B;b++)for(int p=0;p<M;p++)for(int k=0;k<K;k++)if(scanf("%d",&src[b][p][k])!=1)return 1;
  int a=0,cy[5];for(int k=0;k<K;k+=2)cy[a++]=k;for(int k=1;k<K;k+=2)cy[a++]=k;for(int i=0;i<K;i++)pred[cy[i]]=cy[(i+K-1)%K];
  vlo=B/M;vhi=(B+M-1)/M;mreq=-cap[7];useL=B<M;long cp=(long)n*(n-1)/2;
  long tot=0;for(int p=0;p<M;p++)tot+=(long)K*K*(B*(B-1)/2);{long q=B/M,r=B%M;tot-=(long)n*(r*(q+1)*q/2+(M-r)*q*(q-1)/2);}tgt=(tot+cp-1)/cp;
  long lt=(long)n*B*(B-1)/2,lp=M*(M-1)/2;lo=useL?lt/lp:0;hi=useL?(lt+lp-1)/lp:99;
  S=1;H=99;build(src);ukey(bk);bk[7]=-(long)(lam()*1000+0.5);walkf(bk+8);memcpy(best,cell,sizeof best);long k0[NK];memcpy(k0,bk,sizeof bk);
  double beg=now(),upper=(mode&32)?0:TT*(1-wl);long it=0;
  if(mode&(4|16)){bk[0]=1<<20;}
  int cycn=0;double ct=upper/ (upper>60?8:upper>10?6:3);long fin=0;
  while(now()-beg<upper-1e-3){
    /* targets */
    int bs=bk[0]?6:bk[3],bh=bk[0]?99:bk[4];int w=cycn%4;
    if(w==0||w==2||bk[0]){S=bs>0?bs-1:0;H=99;if(w==2&&bs>1&&rnd(2))S=bs-2;if(bk[0])S=2;}
    else if(w==1){S=bs;H=bh-1<tgt?tgt:bh-1;}
    else {S=bs;H=bh;}
    if(useL){long g=lt/lp;lo=g;hi=(lt+lp-1)/lp;if(w>=1&&!bk[0]&&rnd(2)){lo=-bk[1];hi=lo+bk[2];}}
    if(sym){static int q[MB][10][5];int h=sym,no=n/h,cb=M/h;for(int b=0;b<B;b++){int od[N];for(int i=0;i<no;i++)od[i]=i;for(int i=no-1;i>0;i--){int j=rnd(i+1),t=od[i];od[i]=od[j];od[j]=t;}
        for(int i=0;i<no;i++){int s=rnd(h);for(int j=0;j<h;j++)q[b][(i%cb)*h+(j+s)%h][i/cb]=od[i]*h+j;}}build(q);}
    else if((mode&16)&&(bk[0]||rnd(2))){static int q[MB][10][5];for(int b=0;b<B;b++){int od[N];for(int i=0;i<n;i++)od[i]=i;for(int i=n-1;i>0;i--){int j=rnd(i+1),t=od[i];od[i]=od[j];od[j]=t;}for(int i=0;i<n;i++)q[b][i/K][i%K]=od[i];}build(q);}
    else build(best);
    double WV=(double[]){10,20,40}[rnd(3)],WS=(double[]){6,12,25}[rnd(3)],WH=WS/2,WL=20;
    double T0=(double[]){3,8,20}[rnd(3)];if(sym){double f=sqrt(sym);WV*=f;WS*=f;T0*=f*2;WL*=f;}
    double T1=0.25,tc=T0,c0=now(),ce;if(sym)T1=1;
    #define EN() (WV*hard()+WS*exS+WH*exH+WL*exL+ssum+0.1*sover)
    ce=EN();
    while(1){if((it++&127)==0){double t=(now()-c0)/ct;if(t>=1||now()-beg>upper)break;tc=T0*pow(T1/T0,t);}
      if(!propose())continue;double e=EN();
      if(e<=ce||ru()<exp((ce-e)/tc)){ce=e;if(!hard()||bk[0]){long k[NK];ukey(k);if(cmp(k,bk,NU)<0)snap();}}
      else undo();}
    cycn++;}
  /* phase 2: hold the upper key, raise lambda2 then shorten the walk */
  S=1;H=99;build(best);double p2=now(),plen=TT-(p2-beg);long cu[NK];memcpy(cu,bk,sizeof bk);cycn=0;
  static int cur[MB][10][5];
  while(plen>0.01&&now()-beg<TT&&!sym){
    build(best);memcpy(cu,bk,sizeof bk);double c0=now(),ct2=plen/4,T0=30,T1=0.3,tc=T0;double ce=cu[8]*12.0+cu[9]*4+cu[10]*0.3-(cu[7]<0?-cu[7]:0)*0.0;
    long lastg=gver;
    while(1){if((it++&63)==0){double t=(now()-c0)/ct2;if(t>=1)break;tc=T0*pow(T1/T0,t);}
      if(rnd(3)==0){int p=rnd(M),q=rnd(M);if(p==q)continue; /* rename two physical pairs */
        int d0[3];(void)d0;for(int b=0;b<B;b++)for(int x=0;x<n;x++)if(P[b][x]==p)P[b][x]=q;else if(P[b][x]==q)P[b][x]=p;
        long w[3];walkf(w);double e=w[0]*12.0+w[1]*4+w[2]*0.3;
        if(e<=ce||ru()<exp((ce-e)/tc)){ce=e;for(int b=0;b<B;b++){int t[5];memcpy(t,cell[b][p],sizeof t);memcpy(cell[b][p],cell[b][q],sizeof t);memcpy(cell[b][q],t,sizeof t);}
          for(int x=0;x<n;x++){int t=V[x][p];V[x][p]=V[x][q];V[x][q]=t;}
          for(int r=0;r<M;r++)if(r!=p&&r!=q){int t=co[p][r];co[p][r]=co[r][p]=co[q][r];co[q][r]=co[r][q]=t;}
          snap();}
        else for(int b=0;b<B;b++)for(int x=0;x<n;x++)if(P[b][x]==p)P[b][x]=q;else if(P[b][x]==q)P[b][x]=p;
        continue;}
      if(!propose())continue;long k[NK];if(hard()){undo();continue;}ukey(k);int cc=cmp(k,bk,NU);if(cc>0){undo();continue;}
      if(cc<0){snap();walkf(k+8);ce=k[8]*12.0+k[9]*4+k[10]*0.3;lastg=gver;continue;}
      walkf(k+8);double e=k[8]*12.0+k[9]*4+k[10]*0.3;int acc=e<=ce||ru()<exp((ce-e)/tc);
      if(gver!=lastg&&zeros){long l=-(long)(lam()*1000+0.5);if(l>bk[7])acc=0;else if(l<bk[7])acc=1;}
      if(acc){ce=e;lastg=gver;snap();}else{undo();lastg=gver;}}}
  (void)cur;(void)fin;
  fprintf(stderr,"it %ld old",it);for(int i=0;i<NK;i++)fprintf(stderr," %ld",k0[i]);fprintf(stderr," new");for(int i=0;i<NK;i++)fprintf(stderr," %ld",bk[i]);fprintf(stderr,"\n");
  for(int i=0;i<NK;i++)printf("%ld ",bk[i]);puts("");for(int b=0;b<B;b++){for(int p=0;p<M;p++)for(int k=0;k<K;k++)printf("%d ",best[b][p][k]);puts("");}}

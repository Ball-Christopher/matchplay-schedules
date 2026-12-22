/* Fast annealing over whole draws. Every couple's meetings, takeover gap and sharing sit in byte rows of 64; a swap of two
   bowlers is scored from four row sums (NEON) before anything is changed.
   usage: fast M K B seed seconds mode staysMax qrMax wl   (stdin: ten caps, then the draw, 0-based)
   mode 2 = ignore seats, 1 = groups fixed, 32 = walking phase only, 16 = random starts, 64 = check against a full recount (slow)
   Same key and output as sa.c. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <arm_neon.h>
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#define N 64
#define MB 12
typedef signed char i8;typedef unsigned char Y;
#define AL __attribute__((aligned(64)))
static int M,K,B,n,noseat,fixedg,capst,capqr,cap[10],tgt,vlo,vhi,mreq,useL,S,H,lo,hi,pred[5];
static int P[MB][N],Z[MB][N],cell[MB][10][5];
static i8 D[N][N] AL,U[N][N] AL,me[N][N] AL,Sg[MB][10][N] AL,Nv[MB][10][N] AL,IN[MB][10][N] AL,F[N][N];
static int V[N][10],co[10][10],pc[N][5],lf[N],st[N],qr[N],pv[N],hL[20];
static long frep,urep,xf,xu,xvis,xpos,nst,nqr,exL;
typedef struct{int sum,exS,exH,over,rep,xm,xn;}R;static R tt;
static unsigned long long s0;
static inline unsigned rnd(unsigned m){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (unsigned)((s0>>20)%m);}
static inline double ru(){return (rnd(1<<30)+0.5)/(1<<30);}
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static inline int pos_(int x){return x>0?x:0;}
static inline void one(R*r,int d,int u,int m,int s){d=abs(d);r->sum+=s*d;r->exS+=s*pos_(d-S);r->exH+=s*pos_(u-H);r->over+=s*pos_(u-tgt);r->rep+=s*pos_(m-1);r->xm+=s*pos_(m-cap[1]);r->xn+=s*pos_(mreq-m);}
/* change of row x if x moves p->q in block b, leaving out bowler y (and x) */
static inline void rowd(R*r,int x,int b,int p,int q,int y){
  uint8x16_t vS=vdupq_n_u8(S),vH=vdupq_n_u8(H),vT=vdupq_n_u8(tgt),v1=vdupq_n_u8(1),vc=vdupq_n_u8(cap[1]),vr=vdupq_n_u8(pos_(mreq));
  i8 sv[3]={D[x][y],U[x][y],me[x][y]};(void)sv;
  static const i8 iota[64] AL={0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63};
  int8x16_t vx=vdupq_n_s8(x),vy=vdupq_n_s8(y);int16x8_t a1=vdupq_n_s16(0),a2=a1,a3=a1,a4=a1,a5=a1,a6=a1,a7=a1;
  for(int i=0;i<n;i+=16){int8x16_t io=vld1q_s8(iota+i);uint8x16_t kp=vmvnq_u8(vorrq_u8(vceqq_s8(io,vx),vceqq_s8(io,vy)));if(i+16>n)kp=vandq_u8(kp,vcltq_s8(io,vdupq_n_s8(n)));
    int8x16_t d=vld1q_s8(D[x]+i),u=vld1q_s8(U[x]+i),m=vld1q_s8(me[x]+i);
    int8x16_t d2=vaddq_s8(d,vsubq_s8(vld1q_s8(Sg[b][q]+i),vld1q_s8(Sg[b][p]+i))),u2=vaddq_s8(u,vsubq_s8(vld1q_s8(Nv[b][q]+i),vld1q_s8(Nv[b][p]+i))),m2=vaddq_s8(m,vsubq_s8(vld1q_s8(IN[b][q]+i),vld1q_s8(IN[b][p]+i)));
    uint8x16_t A=vreinterpretq_u8_s8(vabsq_s8(d)),A2=vreinterpretq_u8_s8(vabsq_s8(d2)),u_=vreinterpretq_u8_s8(u),u2_=vreinterpretq_u8_s8(u2),m_=vreinterpretq_u8_s8(m),m2_=vreinterpretq_u8_s8(m2);
    #define ACC(acc,f1,f0) acc=vpadalq_s8(acc,vreinterpretq_s8_u8(vandq_u8(vsubq_u8(f1,f0),kp)))
    ACC(a1,A2,A);ACC(a2,vqsubq_u8(A2,vS),vqsubq_u8(A,vS));ACC(a3,vqsubq_u8(u2_,vH),vqsubq_u8(u_,vH));ACC(a4,vqsubq_u8(u2_,vT),vqsubq_u8(u_,vT));
    ACC(a5,vqsubq_u8(m2_,v1),vqsubq_u8(m_,v1));ACC(a6,vqsubq_u8(m2_,vc),vqsubq_u8(m_,vc));ACC(a7,vqsubq_u8(vr,m2_),vqsubq_u8(vr,m_));}
  r->sum+=vaddvq_s16(a1);r->exS+=vaddvq_s16(a2);r->exH+=vaddvq_s16(a3);r->over+=vaddvq_s16(a4);r->rep+=vaddvq_s16(a5);r->xm+=vaddvq_s16(a6);r->xn+=vaddvq_s16(a7);}
static int mlo,mhi;
static inline void rowm(R*r,int x,int b,int p,int q){ /* as rowd, leaving out bowlers mlo..mhi-1 */
  i8 a0[N],b0[N],c0[N];(void)a0;(void)b0;(void)c0;R z={0};rowd(&z,x,b,p,q,x);
  for(int y=mlo;y<mhi;y++)if(y!=x){one(&z,D[x][y],U[x][y],me[x][y],1);one(&z,D[x][y]+Sg[b][q][y]-Sg[b][p][y],U[x][y]+Nv[b][q][y]-Nv[b][p][y],me[x][y]+IN[b][q][y]-IN[b][p][y],-1);}*r=z;}
static void LC(int p,int q,int s){int c=co[p][q];exL-=pos_(lo-c)+pos_(c-hi);c+=s;co[p][q]=co[q][p]=c;exL+=pos_(lo-c)+pos_(c-hi);}
static void vis(int x,int p,int s){int v=V[x][p];xvis-=pos_(v-vhi)+pos_(vlo-v);v+=s;V[x][p]=v;xvis+=pos_(v-vhi)+pos_(vlo-v);
  if(useL&&((s>0&&v==1)||(s<0&&v==0)))for(int q=0;q<M;q++)if(q!=p&&V[x][q])LC(p,q,s);}
/* move x from p to q in block b: byte rows, no cost */
static void upd(int x,int b,int p,int q){for(int z=0;z<n;z++){int d=Sg[b][q][z]-Sg[b][p][z],u=Nv[b][q][z]-Nv[b][p][z],m=IN[b][q][z]-IN[b][p][z];
    if(z==x)continue;D[x][z]+=d;D[z][x]=-D[x][z];U[x][z]+=u;U[z][x]=U[x][z];me[x][z]+=m;me[z][x]=me[x][z];}
  IN[b][p][x]=0;IN[b][q][x]=1;
  for(int t=0;t<B;t++)if(t!=b){int s=t>b?1:-1;Sg[t][p][x]-=s;Sg[t][q][x]+=s;Nv[t][p][x]--;Nv[t][q][x]++;}
  vis(x,p,-1);vis(x,q,1);}
static inline void FO(int a,int b,int s){int f=F[a][b],u=f+F[b][a];frep-=pos_(f-1);xf-=pos_(f-cap[2]);urep-=pos_(u-1);xu-=pos_(u-cap[5]);
  f+=s;u+=s;F[a][b]=f;frep+=pos_(f-1);xf+=pos_(f-cap[2]);urep+=pos_(u-1);xu+=pos_(u-cap[5]);}
static void cyc(int b,int p,int s){if(noseat)return;for(int k=0;k<K;k++)FO(cell[b][p][k],cell[b][p][pred[k]],s);}
static void seatc(int x,int k,int s){hL[lf[x]]--;pc[x][k]+=s;if(k%2==0)lf[x]+=s;hL[lf[x]]++;}
static void refpos(int x){int a=99,c=0;for(int k=0;k<K;k++){if(pc[x][k]<a)a=pc[x][k];if(pc[x][k]>c)c=pc[x][k];}int v=pos_(c-a-cap[9]);xpos+=v-pv[x];pv[x]=v;}
static void refmove(int x){int s=0,q=0;for(int b=1;b<B;b++){s+=P[b][x]==P[b-1][x];if(b>1)q+=P[b][x]==P[b-2][x];}nst+=s-st[x];nqr+=q-qr[x];st[x]=s;qr[x]=q;}
static int spreadL(){int a=0,c=19;while(!hL[a])a++;while(!hL[c])c--;return c-a;}
static R full(){R r={0};for(int a=0;a<n;a++)for(int b=0;b<a;b++)one(&r,D[a][b],U[a][b],me[a][b],1);return r;}
static void build(int src[MB][10][5]){static int s2[MB][10][5];memcpy(s2,src,sizeof s2);memcpy(cell,s2,sizeof s2);
  memset(D,0,sizeof D);memset(U,0,sizeof U);memset(me,0,sizeof me);memset(Sg,0,sizeof Sg);memset(Nv,0,sizeof Nv);memset(IN,0,sizeof IN);memset(F,0,sizeof F);memset(V,0,sizeof V);memset(co,0,sizeof co);
  memset(pc,0,sizeof pc);memset(lf,0,sizeof lf);memset(st,0,sizeof st);memset(qr,0,sizeof qr);memset(pv,0,sizeof pv);memset(hL,0,sizeof hL);hL[0]=n;
  frep=urep=xf=xu=xpos=nst=nqr=0;xvis=(long)vlo*n*M;exL=(long)lo*M*(M-1)/2;
  for(int b=0;b<B;b++)for(int p=0;p<M;p++)for(int k=0;k<K;k++){int x=cell[b][p][k];P[b][x]=p;Z[b][x]=k;IN[b][p][x]=1;for(int t=0;t<B;t++)if(t!=b){Sg[t][p][x]+=t>b?1:-1;Nv[t][p][x]++;}}
  for(int b=0;b<B;b++)for(int x=0;x<n;x++){int p=P[b][x];for(int z=0;z<n;z++)if(z!=x){D[x][z]+=Sg[b][p][z];U[x][z]+=Nv[b][p][z];me[x][z]+=IN[b][p][z];}vis(x,p,1);seatc(x,Z[b][x],1);}
  for(int b=0;b<B;b++)for(int p=0;p<M;p++)cyc(b,p,1);for(int x=0;x<n;x++){refpos(x);refmove(x);}
  tt=full();}
static inline long hardr(const R*r){return 2*r->xm+2*r->xn+pos_(r->rep-cap[3]);}
static inline long hardo(){long v=3*xvis+pos_(nst-capst)+pos_(nqr-capqr);if(!noseat)v+=2*xf+2*xu+pos_(frep-cap[4])+pos_(urep-cap[6])+xpos+pos_(spreadL()-cap[8]);return v;}
static double WV,WS,WH,WL,WG=1;static int foc;
static inline double EN(const R*r){return WV*(hardr(r)+hardo())+WS*r->exS+WH*r->exH+WL*exL+WG*(r->sum+0.1*r->over);}
static double lam(){static double A[N*N],w[N],wk[N*40];int zz=0;for(int a=0;a<n;a++)for(int b=0;b<a;b++)zz+=!me[a][b];if(!zz)return n;__LAPACK_int nn=n,lw=N*40,info;
  for(int a=0;a<n;a++){int d=0;for(int b=0;b<n;b++){int e=a!=b&&me[a][b]>0;A[a*n+b]=-e;d+=e;}A[a*n+a]=d;}dsyev_("N","U",&nn,A,&nn,w,wk,&lw,&info);return floor(w[1]*1000+0.5)/1000;}
static void walkf(long*w){int W=0,L=0,T=0;for(int x=0;x<n;x++){int s=0;for(int b=1;b<B;b++){int d=abs(P[b][x]-P[b-1][x]);s+=d;if(d>L)L=d;}T+=s;if(s>W)W=s;}w[0]=W+L;w[1]=W;w[2]=T;}
#define NK 11
#define NU 7
static void ukey(long*k){k[0]=hardr(&tt)+hardo();k[1]=k[2]=0;if(useL){int a=99,c=0,z=0;for(int p=0;p<M;p++)for(int q=0;q<p;q++){int v=co[p][q];if(v<a)a=v;if(v>c)c=v;z+=!v;}k[1]=a?-a:z;k[2]=c-a;}
  int m=0,u=0;for(int a=0;a<n;a++){for(int b=0;b<a;b++){int d=abs(D[a][b]);if(d>m)m=d;if(U[a][b]>u)u=U[a][b];}}k[3]=m;k[4]=u;k[5]=tt.sum;k[6]=tt.over;}
static int cmp(long*a,long*b,int m){for(int i=0;i<m;i++)if(a[i]!=b[i])return a[i]<b[i]?-1:1;return 0;}
static int best[MB][10][5];static long bk[NK];
static int snap(){long k[NK];ukey(k);int c=cmp(k,bk,NU);if(c>0)return 0;k[7]=-(long)(lam()*1000+0.5);walkf(k+8);if(c==0&&cmp(k,bk,NK)>=0)return 0;memcpy(bk,k,sizeof k);memcpy(best,cell,sizeof best);return 1;}
static double ce,lim;static long nprop,nacc;
/* one annealing step; returns 1 if the state changed. ok(new energy) means new<=lim. In walk mode (wm) the caller tests. */
static void swapb(int b,int x,int y){int p=P[b][x],q=P[b][y],i=Z[b][x],j=Z[b][y];cyc(b,p,-1);cyc(b,q,-1);upd(x,b,p,q);upd(y,b,q,p);
  cell[b][p][i]=y;cell[b][q][j]=x;P[b][x]=q;P[b][y]=p;Z[b][x]=j;Z[b][y]=i;seatc(x,i,-1);seatc(y,j,-1);seatc(x,j,1);seatc(y,i,1);cyc(b,p,1);cyc(b,q,1);refpos(x);refpos(y);refmove(x);refmove(y);}
static R dswap(int b,int x,int y){int p=P[b][x],q=P[b][y];R r=tt;rowd(&r,x,b,p,q,y);rowd(&r,y,b,q,p,x);
  int d=D[x][y],u=U[x][y],m=me[x][y];one(&r,d,u,m,-1);d+=Sg[b][q][y]-Sg[b][p][y]-Sg[b][p][x]+Sg[b][q][x];u+=Nv[b][q][y]-Nv[b][p][y]+Nv[b][p][x]-Nv[b][q][x];one(&r,d,u,m,1);return r;}
static void seatperm(int b,int p,const int*to){int o[5];memcpy(o,cell[b][p],sizeof o);cyc(b,p,-1);for(int k=0;k<K;k++)seatc(o[k],k,-1);for(int k=0;k<K;k++){cell[b][p][to[k]]=o[k];Z[b][o[k]]=to[k];seatc(o[k],to[k],1);}cyc(b,p,1);for(int k=0;k<K;k++)refpos(o[k]);}
static int ut,ub,ux,uy,uinv[5];static R uo;static int sv[MB][10][5];
static void undo(){if(ut==1){swapb(ub,ux,uy);}else if(ut==2)seatperm(ub,ux,uinv);else if(ut==3){for(int k=0;k<K;k++)swapb(ub,cell[ub][ux][k],cell[ub][uy][k]);}else if(ut==4)build(sv);tt=uo;}
/* apply a proposal; for swaps with no seat or movement trouble outstanding the score is known first and bad ones are never applied */
static int seatonly;
static int propose(){int r=seatonly?100+rnd(200):rnd(1000),b=rnd(B);uo=tt;nprop++;
  if(fixedg||r<20){if(fixedg?r<100:r<2){memcpy(sv,cell,sizeof sv);int c=rnd(B);if(c==b)return 0;int q[MB][10][5];memcpy(q,cell,sizeof q);memcpy(q[b],cell[c],sizeof q[b]);memcpy(q[c],cell[b],sizeof q[b]);build(q);ut=4;return 1;}
    int p=rnd(M),q=rnd(M);if(p==q)return 0;for(int k=0;k<K;k++){int x=cell[b][p][k],y=cell[b][q][k];tt=dswap(b,x,y);swapb(b,x,y);}ut=3;ub=b;ux=p;uy=q;return 1;}
  if(!noseat&&r<300){int p=rnd(M),to[5];for(int k=0;k<K;k++)to[k]=k;
    if(r<220){int i=rnd(K),j=rnd(K);if(i==j)return 0;to[i]=j;to[j]=i;}
    else{int s=1+rnd(K-1),c[5],a=0;for(int k=0;k<K;k+=2)c[a++]=k;for(int k=1;k<K;k+=2)c[a++]=k;for(int i=0;i<K;i++)to[c[i]]=c[(i+s)%K];}
    for(int k=0;k<K;k++)uinv[to[k]]=k;seatperm(b,p,to);ut=2;ub=b;ux=p;return 1;}
  int x=rnd(n),y=rnd(n);if(P[b][x]==P[b][y])return 0;
  R nr=dswap(b,x,y);long ho=hardo();
  /* the rest can improve by at most what is outstanding */
  if(WV*hardr(&nr)+WS*nr.exS+WH*nr.exH+WG*(nr.sum+0.1*nr.over)+(ho?0:0)>lim)return 0;
  swapb(b,x,y);tt=nr;ut=1;ub=b;ux=x;uy=y;return 1;}
static inline void addr(R*a,const R*b,int k){a->sum+=k*b->sum;a->exS+=k*b->exS;a->exH+=k*b->exH;a->over+=k*b->over;a->rep+=k*b->rep;a->xm+=k*b->xm;a->xn+=k*b->xn;}
/* orbit o (bowlers o*h..) goes in block b so that its first bowler lands on q0 (same cycle of pairs or another); score change only */
static void dorb(R*t,int h,int o,int b,int q0){int x=o*h,p0=P[b][x];mlo=x;mhi=x+h;R r;rowm(&r,x,b,p0,q0);addr(t,&r,h);R in={0};
  int cq=q0/h*h,sq=q0%h;for(int j=1;j<h;j++){int y=x+j,pj=P[b][y],qj=cq+(sq+j)%h;int d=D[x][y],u=U[x][y];one(&in,d,u,me[x][y],-1);
    d+=Sg[b][q0][y]-Sg[b][p0][y]-Sg[b][qj][x]+Sg[b][pj][x];u+=Nv[b][q0][y]-Nv[b][p0][y]+Nv[b][qj][x]-Nv[b][pj][x];one(&in,d,u,me[x][y],1);}
  t->sum+=in.sum*h/2;t->exS+=in.exS*h/2;t->exH+=in.exH*h/2;t->over+=in.over*h/2;t->rep+=in.rep*h/2;t->xm+=in.xm*h/2;t->xn+=in.xn*h/2;}
static void aorb(int h,int o,int b,int q0){int x=o*h,cq=q0/h*h,sq=q0%h;for(int j=0;j<h;j++){int p=P[b][x+j],q=cq+(sq+j)%h;if(p!=q)upd(x+j,b,p,q);P[b][x+j]=q;}for(int j=0;j<h;j++)refmove(x+j);}
static void cells(void){for(int b=0;b<B;b++){int f[10]={0};for(int x=0;x<n;x++){int p=P[b][x];Z[b][x]=f[p];cell[b][p][f[p]++]=x;}}}
static void symrun(int h,double secs,long g){int no=n/h,cb=M/h;double beg=now(),ct=secs/(getenv("CYC")?atof(getenv("CYC")):6);long it=0;int cyc_=rnd(4);
  while(now()-beg<secs-1e-3){int w=cyc_++%4,bs=bk[0]?3:bk[3],bh=bk[0]?99:bk[4];lo=g;hi=useL?((long)n*B*(B-1)/2+M*(M-1)/2-1)/(M*(M-1)/2):99;
    if(!bk[0]&&w==1){S=bs;H=bh-1<tgt?tgt:bh-1;}else if(!bk[0]&&w==3){S=bs;H=bh;if(useL){lo=bk[1]<0?-bk[1]:0;hi=lo+bk[2];}}else{S=bs>0?bs-1:0;H=99;}
    static int q[MB][10][5];for(int b=0;b<B;b++){int od[N];for(int i=0;i<no;i++)od[i]=i;for(int i=no-1;i>0;i--){int j=rnd(i+1),t=od[i];od[i]=od[j];od[j]=t;}for(int i=0;i<no;i++){int s=rnd(h);for(int j=0;j<h;j++)q[b][(i%cb)*h+(j+s)%h][i/cb]=od[i]*h+j;}}
    build(q);WV=(double[]){10,20,40}[rnd(3)];WS=(double[]){6,12,25}[rnd(3)];WH=WS/2;WL=(double[]){10,20,40}[rnd(3)];
    double T0=h*(double[]){20,40,70}[rnd(3)],T1=h*(double[]){1.5,4,8}[rnd(3)],tc=T0,c0=now(),e0=EN(&tt);
    while(1){if((it++&127)==0){double t=(now()-c0)/ct;if(t>=1||now()-beg>secs)break;tc=T0*pow(T1/T0,t);}
      nprop++;double lm=e0-tc*log(ru());int b=rnd(B),o=rnd(no),p0=P[b][o*h],o2=-1,q2=0,p2=0;R nr=tt;uo=tt;
      if(cb==1||rnd(2)){if(h==1)continue;int q0=p0/h*h+(p0%h+1+rnd(h-1))%h;dorb(&nr,h,o,b,q0);
        if(WV*hardr(&nr)+WS*nr.exS+WH*nr.exH+WG*(nr.sum+0.1*nr.over)>lm)continue;aorb(h,o,b,q0);}
      else{o2=rnd(no);p2=P[b][o2*h];if(p2/h==p0/h)continue;int q0=p2/h*h+rnd(h);q2=p0/h*h+rnd(h);dorb(&nr,h,o,b,q0);aorb(h,o,b,q0);dorb(&nr,h,o2,b,q2);aorb(h,o2,b,q2);}
      tt=nr;double e=EN(&tt);if(e<=lm){e0=e;nacc++;if(hardr(&tt)+hardo()==0){long k[NK];ukey(k);if(cmp(k,bk,NU)<0){cells();snap();}}
          if(tt.exS+tt.exH+exL==0&&hardr(&tt)+hardo()==0&&S>0&&!bk[0]&&w!=1&&w!=3){S--;tt=full();e0=EN(&tt);}}
      else{if(o2>=0)aorb(h,o2,b,p2);aorb(h,o,b,p0);tt=uo;}}}}
int main(int c,char**v){M=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);s0=atoll(v[4])*2654435761ULL+88172645463325252ULL;double TT=atof(v[5]);int mode=atoi(v[6]);
  capst=atoi(v[7]);capqr=atoi(v[8]);double wl=c>9?atof(v[9]):0.2;fixedg=mode&1;noseat=!!(mode&2);n=M*K;for(int i=0;i<20;i++)rnd(2);
  for(int i=0;i<10;i++)if(scanf("%d",cap+i)!=1)return 1;
  static int src[MB][10][5];for(int b=0;b<B;b++)for(int p=0;p<M;p++)for(int k=0;k<K;k++)if(scanf("%d",&src[b][p][k])!=1)return 1;
  int a=0,cy[5];for(int k=0;k<K;k+=2)cy[a++]=k;for(int k=1;k<K;k+=2)cy[a++]=k;for(int i=0;i<K;i++)pred[cy[i]]=cy[(i+K-1)%K];
  vlo=B/M;vhi=(B+M-1)/M;mreq=-cap[7];useL=B<M;long cp=(long)n*(n-1)/2,tot=0;for(int p=0;p<M;p++)tot+=(long)K*K*(B*(B-1)/2);{long q=B/M,r=B%M;tot-=(long)n*(r*(q+1)*q/2+(M-r)*q*(q-1)/2);}tgt=(tot+cp-1)/cp;
  long lt=(long)n*B*(B-1)/2,lp=M*(M-1)/2;lo=useL?lt/lp:0;hi=useL?(lt+lp-1)/lp:99;
  S=1;H=99;WV=WS=WH=WL=1;build(src);ukey(bk);bk[7]=-(long)(lam()*1000+0.5);walkf(bk+8);memcpy(best,cell,sizeof best);long k0[NK];memcpy(k0,bk,sizeof bk);
  double beg=now(),upper=(mode&32)?0:TT*(1-wl);long it=0;int cycn=rnd(4);int nc=upper>60?12:upper>10?8:4;foc=getenv("FOC")!=0;if(getenv("NC"))nc=atoi(getenv("NC"));double ct=upper/nc;
  if(mode&16)bk[0]=1<<20;
  if(mode&128){ /* groups and lanes kept: only the bowling order moves, until every seat field is within the caps */
    seatonly=1;S=99;H=120;lo=0;hi=99;WV=1;WS=WH=WL=0;build(src);double T0=2,T1=0.12;long hb=1e9;while(now()-beg<TT&&hb){double c0=now(),ct2=TT/4>5?5:TT/4,tc=T0;ce=EN(&tt);
      while(1){if((it++&255)==0){double t=(now()-c0)/ct2;if(t>=1)break;tc=T0*pow(T1/T0,t);}lim=ce-tc*log(ru());if(!propose())continue;double e=EN(&tt);if(e<=lim){ce=e;long q=hardr(&tt)+hardo();if(q<hb){hb=q;memcpy(best,cell,sizeof best);ukey(bk);bk[7]=0;walkf(bk+8);if(!q)break;}}else undo();}}
    goto out;}
  if(mode&4){bk[0]=1<<20;symrun(atoi(v[10]),TT,lo);R q=full();if(memcmp(&q,&tt,sizeof q))fprintf(stderr,"SYM MISMATCH ");goto out;}
  while(now()-beg<upper-1e-3){int bs=bk[0]?((mode&16)?6:bk[3]+1):bk[3],bh=bk[0]?99:bk[4],w=foc?1:cycn%4;
    if(foc&&bk[0]&&getenv("FS")){S=atoi(getenv("FS"));H=atoi(getenv("FH"));}else if(w==0||w==2||bk[0]){S=bs>0?bs-1:0;H=99;}else if(w==1){S=bs;H=bh-1<tgt?tgt:bh-1;}else{S=bs;H=bh;}
    if(useL){long g=lt/lp;lo=g;hi=(lt+lp-1)/lp;if(foc&&bk[0]&&getenv("FLO")){lo=atoi(getenv("FLO"));hi=atoi(getenv("FHI"));}else if(w>=1&&!bk[0]&&rnd(2)){lo=bk[1]<0?-bk[1]:0;hi=lo+bk[2];}}
    if((mode&16)&&(bk[0]||rnd(2))){static int q[MB][10][5];for(int b=0;b<B;b++){int od[N];for(int i=0;i<n;i++)od[i]=i;for(int i=n-1;i>0;i--){int j=rnd(i+1),t=od[i];od[i]=od[j];od[j]=t;}for(int i=0;i<n;i++)q[b][i/K][i%K]=od[i];}build(q);}
    else build(best);
    WV=(double[]){10,20,40}[rnd(3)];WS=(double[]){6,12,25}[rnd(3)];WH=WS/2;WL=20;double T0=getenv("B0")?atof(getenv("B0")):(double[]){2.5,5,10}[rnd(3)],T1=getenv("B1")?atof(getenv("B1")):0.25,tc=T0,c0=now();if(foc){WG=getenv("WG")?atof(getenv("WG")):0.002;WV=(double[]){1,1.5,2.5}[rnd(3)];WS=(double[]){.7,1,1.5}[rnd(3)];WH=(double[]){.7,1,1.5}[rnd(3)];WL=1.5;}ce=EN(&tt);double me_=1e18;
    while(1){if((it++&127)==0){double t=(now()-c0)/ct;if(t>=1||now()-beg>upper){if(foc&&getenv("V"))fprintf(stderr,"[S%d H%d end: hard %ld exS %d exH %d exL %ld min %.1f T %.2f-%.2f acc %.4f]\n",S,H,hardr(&tt)+hardo(),tt.exS,tt.exH,exL,me_,T0,T1,nacc/(double)nprop);break;}tc=T0*pow(T1/T0,t);if(mode&64){R f=full();if(memcmp(&f,&tt,sizeof f)){fprintf(stderr,"MISMATCH\n");return 3;}long q[4]={xvis,exL,nst,nqr};static int z[MB][10][5];memcpy(z,cell,sizeof z);long qf=frep,qu=urep,qp=xpos;i8 DD[N][N];memcpy(DD,D,sizeof D);build(z);if(q[0]!=xvis||q[1]!=exL||q[2]!=nst||q[3]!=nqr||qf!=frep||qu!=urep||qp!=xpos||memcmp(DD,D,sizeof D)){fprintf(stderr,"MISMATCH2\n");return 3;}}}
      lim=ce-tc*log(ru());if(!propose())continue;double e=EN(&tt);
      if(e<=lim){ce=e;nacc++;if(e<me_)me_=e;if(tt.exS==0&&tt.exH==0&&(bk[0]||tt.sum<=bk[5]||S<bs||H<bh||useL)&&hardr(&tt)+hardo()==0){long k[NK];ukey(k);if(cmp(k,bk,NU)<0){snap();if(S<bs||H<bh){/* target met: go on down */bs=bk[3];bh=bk[4];if(w!=1){S=bs>0?bs-1:0;}else H=bh-1<tgt?tgt:bh-1;tt=full();ce=EN(&tt);me_=1e18;}}}}
      else undo();}
    cycn++;}
  /* hold the upper key; raise lambda2, then shorten the walk */
  S=99;H=120;lo=0;hi=99;WV=1e6;WS=WH=WL=0;lim=1e18;double p2=now(),plen=TT-(p2-beg);
  while(plen>0.01&&now()-beg<TT){build(best);double c0=now(),ct2=plen/3,T0=30,T1=0.3,tc=T0;double we=bk[8]*12.0+bk[9]*4+bk[10]*0.3;
    while(1){if((it++&63)==0){double t=(now()-c0)/ct2;if(t>=1)break;tc=T0*pow(T1/T0,t);}
      if(rnd(3)==0){int p=rnd(M),q=rnd(M);if(p==q)continue;long w[3];for(int b=0;b<B;b++)for(int k=0;k<K;k++){P[b][cell[b][p][k]]=q;P[b][cell[b][q][k]]=p;}walkf(w);double e=w[0]*12.0+w[1]*4+w[2]*0.3;
        for(int b=0;b<B;b++)for(int k=0;k<K;k++){P[b][cell[b][p][k]]=p;P[b][cell[b][q][k]]=q;}
        if(e<=we||ru()<exp((we-e)/tc)){we=e;int g[MB][10][5];memcpy(g,cell,sizeof g);for(int b=0;b<B;b++){memcpy(g[b][p],cell[b][q],sizeof g[b][p]);memcpy(g[b][q],cell[b][p],sizeof g[b][p]);}build(g);snap();}
        continue;}
      lim=bk[5]+0.1*bk[6]+3;/* takeover total no higher */
      if(!propose())continue;if(hardr(&tt)+hardo()||tt.sum>bk[5]){undo();continue;}long k[NK];ukey(k);int cc=cmp(k,bk,NU);if(cc>0){undo();continue;}
      walkf(k+8);double e=k[8]*12.0+k[9]*4+k[10]*0.3;long l=-(long)(lam()*1000+0.5);if(cc<0||l<bk[7]){snap();we=e;continue;}
      if(l>bk[7]||!(e<=we||ru()<exp((we-e)/tc)))undo();else{we=e;snap();}}}
  out:fprintf(stderr,"prop %ld acc %ld old",nprop,nacc);for(int i=0;i<NK;i++)fprintf(stderr," %ld",k0[i]);fprintf(stderr," new");for(int i=0;i<NK;i++)fprintf(stderr," %ld",bk[i]);fprintf(stderr,"\n");
  for(int i=0;i<NK;i++)printf("%ld ",bk[i]);puts("");for(int b=0;b<B;b++){for(int p=0;p<M;p++)for(int k=0;k<K;k++)printf("%d ",best[b][p][k]);puts("");}}

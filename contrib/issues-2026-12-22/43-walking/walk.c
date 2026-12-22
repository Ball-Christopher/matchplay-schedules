/* Annealing for less walking with everything ranked above it held. Built from 42-sharing/fast.c (byte rows, NEON); new: walk per
   bowler, the places of the pairs on the line, and an energy that charges only for what breaks a limit or a walking target. */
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
static int num[10],wx[N],wl_[N],Wt,Lt;static long tw,xw,xl;            /* place of each pair on the line; walk per bowler; excess over the targets */
static inline void wsum(int x,int b0,int p0,int*w,int*l){int a=0,e=0,pv=num[b0==0?p0:P[0][x]];for(int b=1;b<B;b++){int c=num[b==b0?p0:P[b][x]],d=abs(c-pv);a+=d;e+=pos_(d-Lt);pv=c;}*w=a;*l=e;}
static void refmove(int x){int s=0,q=0;for(int b=1;b<B;b++){s+=P[b][x]==P[b-1][x];if(b>1)q+=P[b][x]==P[b-2][x];}nst+=s-st[x];nqr+=q-qr[x];st[x]=s;qr[x]=q;
  int w,l;wsum(x,-1,0,&w,&l);tw+=w-wx[x];xw+=pos_(w-Wt)-pos_(wx[x]-Wt);xl+=l-wl_[x];wx[x]=w;wl_[x]=l;}
static int spreadL(){int a=0,c=19;while(!hL[a])a++;while(!hL[c])c--;return c-a;}
static R full(){R r={0};for(int a=0;a<n;a++)for(int b=0;b<a;b++)one(&r,D[a][b],U[a][b],me[a][b],1);return r;}
static void build(int src[MB][10][5]){static int s2[MB][10][5];memcpy(s2,src,sizeof s2);memcpy(cell,s2,sizeof s2);
  memset(D,0,sizeof D);memset(U,0,sizeof U);memset(me,0,sizeof me);memset(Sg,0,sizeof Sg);memset(Nv,0,sizeof Nv);memset(IN,0,sizeof IN);memset(F,0,sizeof F);memset(V,0,sizeof V);memset(co,0,sizeof co);
  memset(pc,0,sizeof pc);memset(lf,0,sizeof lf);memset(st,0,sizeof st);memset(qr,0,sizeof qr);memset(pv,0,sizeof pv);memset(hL,0,sizeof hL);hL[0]=n;memset(wx,0,sizeof wx);memset(wl_,0,sizeof wl_);tw=xw=xl=0;
  frep=urep=xf=xu=xpos=nst=nqr=0;xvis=(long)vlo*n*M;exL=(long)lo*M*(M-1)/2;
  for(int b=0;b<B;b++)for(int p=0;p<M;p++)for(int k=0;k<K;k++){int x=cell[b][p][k];P[b][x]=p;Z[b][x]=k;IN[b][p][x]=1;for(int t=0;t<B;t++)if(t!=b){Sg[t][p][x]+=t>b?1:-1;Nv[t][p][x]++;}}
  for(int b=0;b<B;b++)for(int x=0;x<n;x++){int p=P[b][x];for(int z=0;z<n;z++)if(z!=x){D[x][z]+=Sg[b][p][z];U[x][z]+=Nv[b][p][z];me[x][z]+=IN[b][p][z];}vis(x,p,1);seatc(x,Z[b][x],1);}
  for(int b=0;b<B;b++)for(int p=0;p<M;p++)cyc(b,p,1);for(int x=0;x<n;x++){refpos(x);refmove(x);}
  tt=full();}
static inline long hardr(const R*r){return 2*r->xm+2*r->xn+pos_(r->rep-cap[3]);}
static inline long hardo(){long v=3*xvis+pos_(nst-capst)+pos_(nqr-capqr);if(!noseat)v+=2*xf+2*xu+pos_(frep-cap[4])+pos_(urep-cap[6])+xpos+pos_(spreadL()-cap[8]);return v;}
static double lam(){static double A[N*N],w[N],wk[N*40];int zz=0;for(int a=0;a<n;a++)for(int b=0;b<a;b++)zz+=!me[a][b];if(!zz)return n;__LAPACK_int nn=n,lw=N*40,info;
  for(int a=0;a<n;a++){int d=0;for(int b=0;b<n;b++){int e=a!=b&&me[a][b]>0;A[a*n+b]=-e;d+=e;}A[a*n+a]=d;}dsyev_("N","U",&nn,A,&nn,w,wk,&lw,&info);return floor(w[1]*1000+0.5)/1000;}
static void swapb(int b,int x,int y){int p=P[b][x],q=P[b][y],i=Z[b][x],j=Z[b][y];cyc(b,p,-1);cyc(b,q,-1);upd(x,b,p,q);upd(y,b,q,p);
  cell[b][p][i]=y;cell[b][q][j]=x;P[b][x]=q;P[b][y]=p;Z[b][x]=j;Z[b][y]=i;seatc(x,i,-1);seatc(y,j,-1);seatc(x,j,1);seatc(y,i,1);cyc(b,p,1);cyc(b,q,1);refpos(x);refpos(y);refmove(x);refmove(y);}
static R dswap(int b,int x,int y){int p=P[b][x],q=P[b][y];R r=tt;rowd(&r,x,b,p,q,y);rowd(&r,y,b,q,p,x);
  int d=D[x][y],u=U[x][y],m=me[x][y];one(&r,d,u,m,-1);d+=Sg[b][q][y]-Sg[b][p][y]-Sg[b][p][x]+Sg[b][q][x];u+=Nv[b][q][y]-Nv[b][p][y]+Nv[b][p][x]-Nv[b][q][x];one(&r,d,u,m,1);return r;}
static void seatperm(int b,int p,const int*to){int o[5];memcpy(o,cell[b][p],sizeof o);cyc(b,p,-1);for(int k=0;k<K;k++)seatc(o[k],k,-1);for(int k=0;k<K;k++){cell[b][p][to[k]]=o[k];Z[b][o[k]]=to[k];seatc(o[k],to[k],1);}cyc(b,p,1);for(int k=0;k<K;k++)refpos(o[k]);}
static int ut,ub,ux,uy,uinv[5];static R uo;static int sv[MB][10][5];
static void undo(){if(ut==1){swapb(ub,ux,uy);}else if(ut==2)seatperm(ub,ux,uinv);else if(ut==3){for(int k=0;k<K;k++)swapb(ub,cell[ub][ux][k],cell[ub][uy][k]);}else if(ut==4)build(sv);tt=uo;}

static double WV,WS,WH,WL,WG,WO,WW,WM,WT;static long capsum,capover,capun,Tt;static double caplam;
static inline double ER(const R*r){return WV*hardr(r)+WS*r->exS+WH*r->exH+WG*pos_(r->sum-capsum)+WO*pos_(r->over-capover);}
static inline double EW(long a,long b,long t){return WW*a+WM*b+WT*pos_(t-Tt);}
static inline double EN(void){return ER(&tt)+WV*hardo()+WL*exL+EW(xw,xl,tw);}
static int links_ok(void){if(!useL)return 1;int z=0;for(int p=0;p<M;p++)for(int q=0;q<p;q++)z+=!co[p][q];return z<=capun;}
static double lim;static long nprop,nacc;
static int propose(){int r=rnd(1000),b=rnd(B);uo=tt;nprop++;
  if(r<(fixedg?700:60)){int p=rnd(M),q=rnd(M);if(p==q)return 0;for(int k=0;k<K;k++){int x=cell[b][p][k],y=cell[b][q][k];tt=dswap(b,x,y);swapb(b,x,y);}ut=3;ub=b;ux=p;uy=q;return 1;}
  if(r<(fixedg?800:90)){int p=rnd(M),q=rnd(M);if(p==q)return 0;ut=5;ux=p;uy=q;int t=num[p];num[p]=num[q];num[q]=t;for(int x=0;x<n;x++)refmove(x);return 1;}
  if(r<(fixedg?1000:92)){memcpy(sv,cell,sizeof sv);int c=rnd(B);if(c==b)return 0;int q[MB][10][5];memcpy(q,cell,sizeof q);
    if(rnd(2)){memcpy(q[b],cell[c],sizeof q[b]);memcpy(q[c],cell[b],sizeof q[b]);}
    else{int d=b<c?1:-1;for(int i=b;i!=c;i+=d)memcpy(q[i],cell[i+d],sizeof q[i]);memcpy(q[c],cell[b],sizeof q[c]);}
    build(q);ut=4;return 1;}
  if(r<300&&!noseat){int p=rnd(M),to[5];for(int k=0;k<K;k++)to[k]=k;int i=rnd(K),j=rnd(K);if(i==j)return 0;to[i]=j;to[j]=i;for(int k=0;k<K;k++)uinv[to[k]]=k;seatperm(b,p,to);ut=2;ub=b;ux=p;return 1;}
  int x=rnd(n),y=rnd(n);if(P[b][x]==P[b][y])return 0;
  int a1,l1,a2,l2;wsum(x,b,P[b][y],&a1,&l1);wsum(y,b,P[b][x],&a2,&l2);
  double ew=EW(xw+pos_(a1-Wt)+pos_(a2-Wt)-pos_(wx[x]-Wt)-pos_(wx[y]-Wt),xl+l1+l2-wl_[x]-wl_[y],tw+a1+a2-wx[x]-wx[y]);if(ew>lim)return 0;
  R nr=dswap(b,x,y);if(ER(&nr)+ew>lim)return 0;
  swapb(b,x,y);tt=nr;ut=1;ub=b;ux=x;uy=y;return 1;}
static void undo2(void){if(ut==5){int t=num[ux];num[ux]=num[uy];num[uy]=t;for(int x=0;x<n;x++)refmove(x);tt=uo;}else undo();}
static int best[MB][10][5],bnum[10];static long bw,bl,bt;
static void walkf(void){long W=0,L=0,T=0;for(int x=0;x<n;x++){if(wx[x]>W)W=wx[x];T+=wx[x];for(int b=1;b<B;b++){int d=abs(num[P[b][x]]-num[P[b-1][x]]);if(d>L)L=d;}}bw=W;bl=L;bt=T;}
/* walk43 M K B seed seconds groupsfixed stays quick T0lo T0hi lbW lbL lbT capsum capover smax hmax lo hi unlinked lambda  (stdin: ten caps, draw) */
int main(int c,char**v){M=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);s0=atoll(v[4])*2654435761ULL+88172645463325252ULL;double TT=atof(v[5]);fixedg=atoi(v[6]);
  capst=atoi(v[7]);capqr=atoi(v[8]);double Ta=atof(v[9]),Tb=atof(v[10]);int lbW=atoi(v[11]),lbL=atoi(v[12]),lbT=atoi(v[13]);capsum=atol(v[14]);capover=atol(v[15]);S=atoi(v[16]);H=atoi(v[17]);lo=atoi(v[18]);hi=atoi(v[19]);capun=atoi(v[20]);caplam=atof(v[21]);
  noseat=K==2?0:0;n=M*K;for(int i=0;i<20;i++)rnd(2);for(int i=0;i<10;i++)if(scanf("%d",cap+i)!=1)return 1;
  static int src[MB][10][5];for(int b=0;b<B;b++)for(int p=0;p<M;p++)for(int k=0;k<K;k++)if(scanf("%d",&src[b][p][k])!=1)return 1;
  int a=0,cy[5];for(int k=0;k<K;k+=2)cy[a++]=k;for(int k=1;k<K;k+=2)cy[a++]=k;for(int i=0;i<K;i++)pred[cy[i]]=cy[(i+K-1)%K];
  vlo=B/M;vhi=(B+M-1)/M;mreq=-cap[7];useL=B<M;long cp=(long)n*(n-1)/2,tot=0;for(int p=0;p<M;p++)tot+=(long)K*K*(B*(B-1)/2);{long q=B/M,r=B%M;tot-=(long)n*(r*(q+1)*q/2+(M-r)*q*(q-1)/2);}tgt=(tot+cp-1)/cp;
  for(int p=0;p<M;p++)num[p]=bnum[p]=p;memcpy(best,src,sizeof best);Wt=99;Lt=9;build(src);walkf();
  if(hardr(&tt)+hardo()||tt.exS||tt.exH||exL||tt.sum>capsum||tt.over>capover){fprintf(stderr,"START NOT FEASIBLE hr %ld ho %ld S %d H %d L %ld sum %d over %d\n",hardr(&tt),hardo(),tt.exS,tt.exH,exL,tt.sum,tt.over);return 2;}
  double beg=now();long it=0;double ct=TT/8;int w=rnd(3),lamrej=0;double mn=1e9;int lbA=lbW+lbL;
  while(now()-beg<TT){ if(bw+bl<=lbA&&bw<=lbW&&bt<=lbT)break;
    /* pick what to improve: 0,1 = worst + longest one lower; 2 = total (or worst alone) */
    int g=w++%3;if(bw+bl<=lbA)g=2;memcpy(num,bnum,sizeof num);
    #define TARGET() do{ if(g<2){int A=bw+bl-1,L=bl-(g==1?1:0)-(rnd(3)==0);if(L<lbL)L=lbL;if(A-L<lbW)L=A-lbW;Lt=L;Wt=A-L;Tt=1<<30;}else{Lt=bl;Wt=bw;Tt=bt-1;if(rnd(4)==0&&bw>lbW&&bl<M-1){Wt--;Lt++;Tt=1<<30;}}}while(0)
    TARGET();build(best);mn=1e9;
    WV=(double[]){1,2,4}[rnd(3)];WS=(double[]){1,2}[rnd(2)];WH=WS;WL=1.5;WG=(double[]){.25,.5,1}[rnd(3)];WO=WG;WW=(double[]){.5,1,2}[rnd(3)];WM=WW;WT=(double[]){.1,.25,.5}[rnd(3)];
    double T0=Ta*pow(Tb/Ta,ru()),T1=.12,tc=T0,c0=now(),ce=EN();
    while(1){if((it++&127)==0){double t=(now()-c0)/ct;if(t>=1||now()-beg>TT)break;tc=T0*pow(T1/T0,t);
#ifdef CHECK
        {static int z[MB][10][5];memcpy(z,cell,sizeof z);R q=tt;long h=hardo(),x1=xw,x2=xl,x3=tw,x4=exL;R f=full();build(z);if(memcmp(&f,&q,sizeof f)||h!=hardo()||x1!=xw||x2!=xl||x3!=tw||x4!=exL){fprintf(stderr,"MISMATCH\n");return 3;}}
#endif
      }
      lim=ce-tc*log(ru());if(!propose())continue;double e=EN();
      if(e<=lim){ce=e;nacc++;if(e<mn)mn=e;if(e<1e-9&&links_ok()){if(lam()>=caplam-1e-9){walkf();memcpy(best,cell,sizeof best);memcpy(bnum,num,sizeof num);
            if(bw+bl<=lbA)g=2;if(bw+bl<=lbA&&bw<=lbW&&bt<=lbT)break;TARGET();for(int x=0;x<n;x++)wx[x]=wl_[x]=0;tw=xw=xl=0;/* recount under the new targets */
            for(int x=0;x<n;x++){int q1,q2;wsum(x,-1,0,&q1,&q2);wx[x]=q1;wl_[x]=q2;tw+=q1;xw+=pos_(q1-Wt);xl+=q2;}ce=EN();}else lamrej++;}}
      else undo2();}
    if(getenv("V"))fprintf(stderr,"[g%d W%d L%d T%ld T0 %.2f min %.2f end %.2f acc %.4f]\n",g,Wt,Lt,Tt,T0,mn,EN(),nacc/(double)nprop);}
  fprintf(stderr,"prop %.1fM acc %ld lamrej %d\n",nprop/1e6,nacc,lamrej);printf("%ld %ld %ld\n",bw+bl,bw,bt);
  for(int b=0;b<B;b++){int inv[10];for(int p=0;p<M;p++)inv[bnum[p]]=p;for(int p=0;p<M;p++)for(int k=0;k<K;k++)printf("%d ",best[b][inv[p]][k]);puts("");}}

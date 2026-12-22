// Week order and lanes annealed together. Groups never change.
// ./joint in.txt seed restarts moves T0 T1 wSpread wGap wStay wConsec wWalk pSeason laneMoveShare [strict=1] > out
// in.txt: v k W vacFlag nb b1..bnb | refs: spMax spCnt gapMax gapCnt stay consec walk season patt vacseason | W lines of v bowlers (0-based; vac = v-1)
// Prints one line per new best: "BEST E spMax spCnt gapMax gapCnt stay consec walk season patt" and the weeks. strict: only no-worse-on-all results count.
#include <arm_neon.h>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <algorithm>
#include <chrono>
using namespace std; typedef unsigned char u8; typedef unsigned long long u64;
u64 s_[2]; inline u64 rn(){u64 a=s_[0],b=s_[1];s_[0]=b;a^=a<<23;s_[1]=a^b^(a>>17)^(b>>26);return s_[1]+b;} inline int R(int n){return (rn()>>32)*n>>32;} inline double U(){return (rn()>>11)*0x1p-53;}
const int MW=36,MV=40,MC=800;
int v,k,W,vac,nr,L,nb,B[MW],bs[MW+1],blk[MW],NC,NCp;
int wk0[MW][MV]; alignas(16) u8 cinc[MW][MC],cp[MW+1][MC],scp[MW+1][MC]; alignas(16) u8 lane[MW][48]; int at[MW][16][4]; // at[w][l] = bowlers
alignas(16) u8 one[48]; int ord_[MW],K[MW][MW]; uint8x16_t LI[16]; alignas(16) u8 lp[MW+1][MV][16],slp[MW+1][MV][16]; u8 gp[MW][MV],sgp[MW][MV]; int sp[MW],ssp[MW];
int lo,hi; struct M{int spm,spc,gm,gc,stay,cons,walk,sea,pat,vs;} rf;
double wS,wG,wSt,wC,wW,pS;
double fs[16],hg[40]; // costs of spread and gap values
inline int stayf(int a,int b){int r=0;for(int i=0;i<nr;i+=16)r+=vaddvq_u8(vandq_u8(vceqq_u8(vld1q_u8(lane[a]+i),vld1q_u8(lane[b]+i)),vld1q_u8(one+i)));return r;}
inline int walkf(int a,int b){int r=0;for(int i=0;i<nr;i+=16)r+=vaddlvq_u8(vabdq_u8(vld1q_u8(lane[a]+i),vld1q_u8(lane[b]+i)));return r;}
int seaf(const u8*c){int e=0;for(int l=0;l<L;l++)e+=max(0,(int)c[l]-hi)+max(0,lo-(int)c[l]);return e;}
int patf(int p){int e=0;for(int b=0;b<nb;b++){int c[16]={0};for(int t=bs[b];t<bs[b+1];t++)c[lane[ord_[t]][p]]++;int n=bs[b+1]-bs[b],h=(n+L-1)/L,o=n/L;for(int l=0;l<L;l++)e+=max(0,c[l]-h)+max(0,o-c[l]);}return e;}
int patt(int p){return nb>1?patf(p):0;}
double Esp,Egp;M cur;
struct {int l[MW];} vl; // vac lane by week
void accW(int w,int p,int l){ if(p==v-1&&vac)vl.l[w]=l; else lane[w][p]=l; }
int gl(int w,int p){return (vac&&p==v-1)?vl.l[w]:lane[w][p];}
void full(){Esp=Egp=0;memset(cp[0],0,NCp);memset(lp[0],0,sizeof lp[0]);cur={0,0,0,0,0,0,0,0,0,0};
 for(int t=0;t<W;t++){int w=ord_[t];int mx=0,mn=255;for(int c=0;c<NCp;c++){cp[t+1][c]=cp[t][c]+cinc[w][c];mx=max(mx,(int)cp[t+1][c]);mn=min(mn,(int)cp[t+1][c]);}sp[t]=mx-mn;Esp+=fs[sp[t]];
  for(int p=0;p<nr;p++){uint8x16_t x=vaddq_u8(vld1q_u8(lp[t][p]),LI[lane[w][p]]);vst1q_u8(lp[t+1][p],x);gp[t][p]=vmaxvq_u8(x)-vminvq_u8(x);Egp+=hg[gp[t][p]];}
  if(t){cur.stay+=stayf(ord_[t-1],w);cur.walk+=walkf(ord_[t-1],w);cur.cons+=K[ord_[t-1]][w];}}
 for(int p=0;p<nr;p++){cur.sea+=seaf(lp[W][p]);cur.pat+=patt(p);} if(vac){u8 c[16]={0};for(int w=0;w<W;w++)c[vl.l[w]]++;cur.vs=seaf(c);}}
void caps(){cur.spm=0;cur.gm=0;for(int t=0;t<W;t++){cur.spm=max(cur.spm,sp[t]);for(int p=0;p<nr;p++)cur.gm=max(cur.gm,(int)gp[t][p]);}cur.spc=cur.gc=0;for(int t=0;t<W;t++){cur.spc+=sp[t]==cur.spm;for(int p=0;p<nr;p++)cur.gc+=gp[t][p]==cur.gm;}}
double pS0=0,rmp=getenv("RMP")?atof(getenv("RMP")):1;double PX=getenv("PX")?atof(getenv("PX")):1.5; int strict=1;
inline double over(double x,double r){return x>r?x-r:0;}
double refS,refG;
inline double EN(double es,double eg,int st,int co,int wa,int se,int pa,int vs){
 double e=wS*es+wG*eg+wSt*st+wC*co+wW*wa+pS*(over(se,rf.sea)+over(vs,rf.vs))+pS*over(pa,rf.pat);
 if(strict)e+=PX*wS*over(es,refS)+PX*wG*over(eg,refG)+PX*wSt*over(st,rf.stay)+PX*wC*over(co,rf.cons)+PX*wW*over(wa,rf.walk);
 return e;}
bool ok(){caps();return cur.sea<=rf.sea&&cur.vs<=rf.vs&&cur.pat<=rf.pat&&(!strict||(make_pair(cur.spm,cur.spc)<=make_pair(rf.spm,rf.spc)&&make_pair(cur.gm,cur.gc)<=make_pair(rf.gm,rf.gc)&&cur.stay<=rf.stay&&cur.cons<=rf.cons&&cur.walk<=rf.walk));}
double Ecur,Ebest=1e18;
void out(const char*tag="BEST"){printf("%s %.3f %d %d %d %d %d %d %d %d %d %d |",tag,Ecur,cur.spm,cur.spc,cur.gm,cur.gc,cur.stay,cur.cons,cur.walk,cur.sea,cur.pat,cur.vs);printf(" blocks");if(nb>1)for(int b=0;b<nb;b++)printf(" %d",bs[b+1]-bs[b]);else printf(" 0");printf(" |");
 for(int t=0;t<W;t++)for(int l=0;l<L;l++)for(int q=0;q<k;q++)printf(" %d",at[ord_[t]][l][q]);puts("");fflush(stdout);}
long nm=0,na[6]={0},nt[6]={0};
// evaluate a new order that differs from ord_ only on [i..j]
bool tryOrder(const int*no,int i,int j,double T,int nbs_changed){
 double es=Esp,eg=Egp;int st=cur.stay,co=cur.cons,wa=cur.walk;
 for(int t=max(1,i);t<=min(W-1,j+1);t++){int a=ord_[t-1],b=ord_[t],c=t-1>=i&&t-1<=j?no[t-1]:a,d=t<=j?no[t]:b;st+=stayf(c,d)-stayf(a,b);co+=K[c][d]-K[a][b];wa+=walkf(c,d)-walkf(a,b);}
 double thr=-T*log(U()+1e-300);
 for(int t=i;t<j;t++){int w=no[t];const u8*pc=t==i?cp[t]:scp[t];uint8x16_t mx=vdupq_n_u8(0),mn=vdupq_n_u8(255);
  for(int c=0;c<NCp;c+=16){uint8x16_t x=vaddq_u8(vld1q_u8(pc+c),vld1q_u8(cinc[w]+c));vst1q_u8(scp[t+1]+c,x);mx=vmaxq_u8(mx,x);mn=vminq_u8(mn,x);}
  ssp[t]=vmaxvq_u8(mx)-vminvq_u8(mn);es+=fs[ssp[t]]-fs[sp[t]];
  u8(*pl)[16]=t==i?lp[t]:slp[t];for(int p=0;p<nr;p++){uint8x16_t x=vaddq_u8(vld1q_u8(pl[p]),LI[lane[w][p]]);vst1q_u8(slp[t+1][p],x);int g=vmaxvq_u8(x)-vminvq_u8(x);sgp[t][p]=g;eg+=hg[g]-hg[gp[t][p]];}}
 double e=EN(es,eg,st,co,wa,cur.sea,cur.pat,cur.vs);if(e-Ecur>thr)return false;
 for(int t=i;t<j;t++){memcpy(cp[t+1],scp[t+1],NCp);memcpy(lp[t+1],slp[t+1],16*nr);memcpy(gp[t],sgp[t],nr);sp[t]=ssp[t];}
 for(int t=i;t<=j;t++)ord_[t]=no[t];Esp=es;Egp=eg;cur.stay=st;cur.cons=co;cur.walk=wa;Ecur=e;return true;}
int pos_[MW];
void swl(int w,int a,int b){for(int q=0;q<k;q++){swap(at[w][a][q],at[w][b][q]);}for(int q=0;q<k;q++){accW(w,at[w][a][q],a);accW(w,at[w][b][q],b);}}
// lane swaps: list of (week position, a, b)
bool tryLane(int m,int(*mv)[3],double T){
 bool adj[MW+1]={0};int t0=W;int ps[MV],np=0;bool in[MV]={0};
 for(int i=0;i<m;i++){int t=mv[i][0];adj[t]=adj[t+1]=1;t0=min(t0,t);int w=ord_[t];for(int s=1;s<=2;s++)for(int q=0;q<k;q++){int p=at[w][mv[i][s]][q];if(!in[p]){in[p]=1;ps[np++]=p;}}}
 int st=cur.stay,wa=cur.walk,se=cur.sea,pa=cur.pat,vs=cur.vs;double eg=Egp;
 for(int t=1;t<W;t++)if(adj[t]){st-=stayf(ord_[t-1],ord_[t]);wa-=walkf(ord_[t-1],ord_[t]);}
 for(int i=0;i<np;i++)if(ps[i]<nr)pa-=patt(ps[i]);
 for(int i=0;i<m;i++)swl(ord_[mv[i][0]],mv[i][1],mv[i][2]);
 for(int t=1;t<W;t++)if(adj[t]){st+=stayf(ord_[t-1],ord_[t]);wa+=walkf(ord_[t-1],ord_[t]);}
 for(int i=0;i<np;i++){int p=ps[i];if(p>=nr){u8 c[16]={0};for(int w=0;w<W;w++)c[vl.l[w]]++;vs=seaf(c);continue;}pa+=patt(p);
  uint8x16_t x=vld1q_u8(lp[t0][p]);for(int t=t0;t<W;t++){x=vaddq_u8(x,LI[lane[ord_[t]][p]]);vst1q_u8(slp[t+1][p],x);int g=vmaxvq_u8(x)-vminvq_u8(x);sgp[t][p]=g;eg+=hg[g]-hg[gp[t][p]];}
  se+=seaf(slp[W][p])-seaf(lp[W][p]);}
 double e=EN(Esp,eg,st,cur.cons,wa,se,pa,vs);
 if(e-Ecur>-T*log(U()+1e-300)){for(int i=m-1;i>=0;i--)swl(ord_[mv[i][0]],mv[i][1],mv[i][2]);return false;}
 for(int i=0;i<np;i++){int p=ps[i];if(p<nr)for(int t=t0;t<W;t++){memcpy(lp[t+1][p],slp[t+1][p],16);gp[t][p]=sgp[t][p];}}
 Egp=eg;cur.stay=st;cur.walk=wa;cur.sea=se;cur.pat=pa;cur.vs=vs;Ecur=e;return true;}
// ---- lanes that move with a symmetry of the groups: phi on bowlers and weeks, psi on lane pairs (file SYM: order, phi, psi)
int gPh[MV],gPs[16],gWp[MW],gM;
struct SM{int n;int w[MW];signed char s[MW][16];};vector<SM> SMv;vector<int> reps;int nam[16],inm[16],wpos[MW];bool symon=false;
void symInit(const char*fn){FILE*f=fopen(fn,"r");int m,ph[MV],ps[16];if(fscanf(f,"%d",&m)!=1)exit(2);for(int i=0;i<v;i++)if(fscanf(f,"%d",ph+i)!=1)exit(2);for(int i=0;i<L;i++)if(fscanf(f,"%d",ps+i)!=1)exit(2);fclose(f);
 int wp[MW];for(int w=0;w<W;w++){wp[w]=-1;for(int x=0;x<W&&wp[w]<0;x++){bool g=true;for(int l=0;l<L&&g;l++)for(int q=0;q<k;q++){int p=ph[wk0[w][l*k+q]];bool in=false;for(int r=0;r<k;r++)in|=wk0[x][ps[l]*k+r]==p;if(!in){g=false;break;}}if(g)wp[w]=x;}if(wp[w]<0){fprintf(stderr,"not symmetric at week %d\n",w);exit(3);}}
 gM=m;memcpy(gPh,ph,sizeof ph);memcpy(gPs,ps,sizeof ps);memcpy(gWp,wp,sizeof wp);
 bool dn[MW]={0};for(int w=0;w<W;w++)if(!dn[w]){int s=0,x=w;int orb[MW];do{orb[s++]=x;dn[x]=1;x=wp[x];}while(x!=w);
  int pw[16];for(int l=0;l<L;l++){pw[l]=l;for(int i=0;i<s;i++)pw[l]=ps[pw[l]];} vector<vector<int>> sig;
  // cycles of psi^s; lane permutations commuting with it: turn one cycle, or exchange two equal cycles at any offset
  vector<vector<int>> cy;bool se[16]={0};for(int l=0;l<L;l++)if(!se[l]){vector<int>c;int y=l;while(!se[y]){se[y]=1;c.push_back(y);y=pw[y];}cy.push_back(c);}
  for(auto&c:cy)for(size_t o=1;o<c.size();o++){vector<int>q(L);for(int l=0;l<L;l++)q[l]=l;for(size_t i=0;i<c.size();i++)q[c[i]]=c[(i+o)%c.size()];sig.push_back(q);}
  for(size_t i=0;i<cy.size();i++)for(size_t j=0;j<i;j++)if(cy[i].size()==cy[j].size()){int n=cy[i].size();for(int o=0;o<n;o++){vector<int>q(L);for(int l=0;l<L;l++)q[l]=l;for(int z=0;z<n;z++){q[cy[i][z]]=cy[j][(z+o)%n];q[cy[j][(z+o)%n]]=cy[i][z];}sig.push_back(q);}}
  for(auto&q:sig){SM M_;M_.n=s;int cu[16];for(int l=0;l<L;l++)cu[l]=q[l];for(int i=0;i<s;i++){M_.w[i]=orb[i];int nx[16];for(int l=0;l<L;l++){M_.s[i][l]=cu[l];nx[ps[l]]=ps[cu[l]];}memcpy(cu,nx,sizeof cu);}SMv.push_back(M_);}}
 fprintf(stderr,"symmetry of order %d: %zu lane moves\n",m,SMv.size());symon=true;bool sn[MV]={0};for(int p=0;p<nr;p++)if(!sn[p]){reps.push_back(p);int y=p;do{sn[y]=1;y=ph[y];}while(!sn[y]);}}
void permW(int w,const signed char*s,bool inv_){int t[16][4];memcpy(t,at[w],sizeof t);for(int o=0;o<L;o++){int d=nam[(int)s[inm[o]]];int from=inv_?d:o,to=inv_?o:d;for(int q=0;q<k;q++){at[w][to][q]=t[from][q];accW(w,t[from][q],to);}}}
bool trySym(const SM&S,const SM*S2,double T){ for(int i=0;i<S.n;i++)permW(S.w[i],S.s[i],false);if(S2)for(int i=0;i<S2->n;i++)permW(S2->w[i],S2->s[i],false);
 M sv=cur;double eg=0;int st=0,wa=0,se=0,pa=0,vs=cur.vs;for(int t=1;t<W;t++){st+=stayf(ord_[t-1],ord_[t]);wa+=walkf(ord_[t-1],ord_[t]);}
 for(int t=0;t<W;t++){int w=ord_[t];for(int p=0;p<nr;p++){uint8x16_t x=vaddq_u8(vld1q_u8(t?slp[t][p]:lp[0][p]),LI[lane[w][p]]);vst1q_u8(slp[t+1][p],x);int g=vmaxvq_u8(x)-vminvq_u8(x);sgp[t][p]=g;eg+=hg[g];}}
 for(int p=0;p<nr;p++){se+=seaf(slp[W][p]);pa+=patt(p);}if(vac){u8 c[16]={0};for(int w=0;w<W;w++)c[vl.l[w]]++;vs=seaf(c);}
 double e=EN(Esp,eg,st,cur.cons,wa,se,pa,vs);if(e-Ecur>-T*log(U()+1e-300)){if(S2)for(int i=0;i<S2->n;i++)permW(S2->w[i],S2->s[i],true);for(int i=0;i<S.n;i++)permW(S.w[i],S.s[i],true);return false;}
 for(int t=1;t<=W;t++)memcpy(lp[t],slp[t],16*nr);for(int t=0;t<W;t++)memcpy(gp[t],sgp[t],nr);Egp=eg;cur.stay=st;cur.walk=wa;cur.sea=se;cur.pat=pa;cur.vs=vs;Ecur=e;return true;}
// Season repair: every set of up to 3 symmetric lane moves on different week orbits that makes the season exact; the best few by energy are kept.
struct V64{alignas(16) signed char b[96];};
int repair(vector<vector<int>>&sol,int cap){ int m=SMv.size(),R_=reps.size(),nv=(R_*L+15)/16;static vector<V64> D;D.assign(m,V64{});V64 C{};
 for(int i=0;i<R_;i++)for(int w=0;w<W;w++)C.b[i*L+lane[w][reps[i]]]++; for(int i=R_*L;i<nv*16;i++)C.b[i]=lo;
 vector<int> orb(m);for(int j=0;j<m;j++){int mn=99;for(int i=0;i<SMv[j].n;i++){int w=SMv[j].w[i];mn=min(mn,w);for(int r=0;r<R_;r++){int o=lane[w][reps[r]],d=nam[(int)SMv[j].s[i][inm[o]]];D[j].b[r*L+o]--;D[j].b[r*L+d]++;}}orb[j]=mn;}
 int8x16_t vl_=vdupq_n_s8(lo),vh=vdupq_n_s8(hi);
 auto good=[&](const signed char*x,const signed char*y){for(int i=0;i<nv;i++){int8x16_t z=vaddq_s8(vld1q_s8(x+16*i),vld1q_s8(y+16*i));if(vmaxvq_u8(vorrq_u8(vcltq_s8(z,vl_),vcgtq_s8(z,vh))))return false;}return true;};
 for(int i=0;i<m;i++)if(good(C.b,D[i].b))sol.push_back({i});
 for(int i=0;i<m;i++){V64 A;for(int q=0;q<nv*16;q++)A.b[q]=C.b[q]+D[i].b[q];for(int j=0;j<i;j++)if(orb[j]!=orb[i]&&good(A.b,D[j].b))sol.push_back({i,j});}
 for(int i=0;i<m&&(int)sol.size()<cap;i++)for(int j=0;j<i;j++)if(orb[j]!=orb[i]){V64 A;for(int q=0;q<nv*16;q++)A.b[q]=C.b[q]+D[i].b[q]+D[j].b[q];for(int l=0;l<j;l++)if(orb[l]!=orb[i]&&orb[l]!=orb[j]&&good(A.b,D[l].b))sol.push_back({i,j,l});}
 return sol.size();}
// random exact symmetric lanes: anneal the counts of one bowler per orbit only (about 60 times faster than the full kernel)
bool sampleExact(double N,double T0,double T1){ int R_=reps.size();static signed char ln[MW][MV];int cnt[MV][16]={{0}};for(int w=0;w<W;w++)for(int r=0;r<R_;r++){ln[w][r]=lane[w][reps[r]];cnt[r][ln[w][r]]++;}
 auto g=[&](int x){return max(0,x-hi)+max(0,lo-x);};int E=0;for(int r=0;r<R_;r++)for(int l=0;l<L;l++)E+=g(cnt[r][l]);
 for(double it=-3000;it<N&&(E||it<0);it++){static double T=1;if(it<0)T=T0;else if(((long)it&4095)==0)T=T0*pow(T1/T0,it/N);const SM&S=SMv[R(SMv.size())];int d=0;
  for(int i=0;i<S.n;i++)for(int r=0;r<R_;r++){int o=ln[S.w[i]][r],n=S.s[i][o];if(o!=n){d+=g(cnt[r][o]-1)-g(cnt[r][o]);cnt[r][o]--;d+=g(cnt[r][n]+1)-g(cnt[r][n]);cnt[r][n]++;}}
  if(it<0||d<=0||d<-T*log(U()+1e-300)){E+=d;for(int i=0;i<S.n;i++)for(int r=0;r<R_;r++)ln[S.w[i]][r]=S.s[i][ln[S.w[i]][r]];}
  else for(int i=0;i<S.n;i++)for(int r=0;r<R_;r++){int o=ln[S.w[i]][r],n=S.s[i][o];if(o!=n){cnt[r][o]++;cnt[r][n]--;}}}
 if(E)return false; static int nl[MW][MV];for(int w=0;w<W;w++)for(int r=0;r<R_;r++){int x=w,p=reps[r],l=ln[w][r];for(int i=0;i<gM;i++){nl[x][p]=l;x=gWp[x];p=gPh[p];l=gPs[l];}}
 if(vac)for(int w=0;w<W;w++){int l=0;bool u[16]={0};int cn[16]={0};for(int p=0;p<nr;p++)cn[nl[w][p]]++;for(int i=0;i<L;i++)if(cn[i]<k)l=i;nl[w][v-1]=l;(void)u;}
 for(int w=0;w<W;w++){int f[16]={0};for(int p=0;p<v;p++){int l=nl[w][p];at[w][l][f[l]++]=p;accW(w,p,l);}}
 return true;}
int main(int c,char**a){FILE*f=fopen(a[1],"r");int seed=atoi(a[2]),rs=atoi(a[3]);double mvs=atof(a[4]),T0=atof(a[5]),T1=atof(a[6]);wS=atof(a[7]);wG=atof(a[8]);wSt=atof(a[9]);wC=atof(a[10]);wW=atof(a[11]);pS=atof(a[12]);pS0=pS;double ls=atof(a[13]);if(c>14)strict=atoi(a[14]);
 s_[0]=seed*0x9E3779B97F4A7C15ull+1;s_[1]=seed^0xD1B54A32D192ED03ull;for(int i=0;i<20;i++)rn();
 if(fscanf(f,"%d%d%d%d%d",&v,&k,&W,&vac,&nb)!=5)return 1;for(int i=0;i<nb;i++)if(fscanf(f,"%d",B+i)!=1)return 1;
 if(fscanf(f,"%d%d%d%d%d%d%d%d%d%d",&rf.spm,&rf.spc,&rf.gm,&rf.gc,&rf.stay,&rf.cons,&rf.walk,&rf.sea,&rf.pat,&rf.vs)!=10)return 1;
 L=v/k;nr=v-vac;lo=W/L;hi=(W+L-1)/L;for(int w=0;w<W;w++)for(int i=0;i<v;i++)if(fscanf(f,"%d",&wk0[w][i])!=1)return 1;
 for(int l=0;l<16;l++){u8 x[16]={0};if(l<L)x[l]=1;if(l==0)for(int i=L;i<16;i++)x[i]=1;LI[l]=vld1q_u8(x);}
 int id[MV][MV];NC=0;for(int i=0;i<nr;i++)for(int j=i+1;j<nr;j++)id[i][j]=id[j][i]=NC++;NCp=(NC+15)/16*16;
 for(int w=0;w<W;w++){memset(cinc[w],0,MC);for(int l=0;l<L;l++)for(int q=0;q<k;q++)for(int r=q+1;r<k;r++){int x=wk0[w][l*k+q],y=wk0[w][l*k+r];if(x<nr&&y<nr)cinc[w][id[x][y]]=1;}for(int i=NC;i<NCp;i++)cinc[w][i]=cinc[w][0];}
 for(int x=0;x<W;x++)for(int y=0;y<W;y++){K[x][y]=0;for(int i=0;i<NC;i++)K[x][y]+=cinc[x][i]&cinc[y][i];}
 for(int i=0;i<nr;i++)one[i]=1; // bytes beyond nr stay 0 in lane[], and one[] masks them in stayf
 for(int s=0;s<16;s++)fs[s]=s<rf.spm?0:s==rf.spm?1:1+25*(s-rf.spm); for(int g=0;g<40;g++)hg[g]=g<rf.gm?0:g==rf.gm?1:1+10*(g-rf.gm);
 refS=rf.spc;refG=rf.gc;
 for(int i=0;i<16;i++)nam[i]=inm[i]=i;if(getenv("SYM"))symInit(getenv("SYM"));
 auto t00=chrono::steady_clock::now();
 if(getenv("COUNT")){for(int w=0;w<W;w++){memset(lane[w],0,48);ord_[w]=w;for(int l=0;l<L;l++)for(int q=0;q<k;q++){at[w][l][q]=wk0[w][l*k+q];accW(w,wk0[w][l*k+q],l);}}vector<vector<int>> so;repair(so,1<<30);int z[4]={0};for(auto&x:so)z[x.size()]++;fprintf(stderr,"neutral sets of 1,2,3 moves: %d %d %d\n",z[1],z[2],z[3]);return 0;}
 int NB=max(nb,1);int keep=getenv("KEEP")?atoi(getenv("KEEP")):0;
 for(int r=0;r<rs;r++){
  if(r&&keep)goto go;
  for(int w=0;w<W;w++){memset(lane[w],0,48);ord_[w]=w;for(int l=0;l<L;l++)for(int q=0;q<k;q++){at[w][l][q]=wk0[w][l*k+q];accW(w,wk0[w][l*k+q],l);}}
  for(int i=0;i<16;i++)nam[i]=inm[i]=i;
  bs[0]=0;if(nb<=1){bs[1]=W;}else for(int b=0;b<nb;b++)bs[b+1]=bs[b]+B[b];
  if(getenv("GEN")){double g=atof(getenv("GEN"));if(!sampleExact(g,getenv("GT0")?atof(getenv("GT0")):1.5,getenv("GT1")?atof(getenv("GT1")):0.35))continue;for(int i=W-1;i>0;i--)swap(ord_[i],ord_[R(i+1)]);}
  go:pS=pS0*rmp;full();Ecur=EN(Esp,Egp,cur.stay,cur.cons,cur.walk,cur.sea,cur.pat,cur.vs);if(r==0){caps();ok();fprintf(stderr,"start E %.3f: spread %d %d gap %d %d stay %d cons %d walk %d sea %d pat %d vs %d\n",Ecur,cur.spm,cur.spc,cur.gm,cur.gc,cur.stay,cur.cons,cur.walk,cur.sea,cur.pat,cur.vs);if(Ecur<Ebest){Ebest=Ecur;}}
  int stage=0;double T0s=T0;again:;double T0=stage?0.6:T0s;if(stage){pS=1;Ecur=EN(Esp,Egp,cur.stay,cur.cons,cur.walk,cur.sea,cur.pat,cur.vs);}long N=(long)mvs/(stage?2:1);for(long it=0;it<N;it++){double T=T0*pow(T1/T0,(double)it/N);nm++;if(!stage&&!(it&1023)){double x=(double)it/N;pS=pS0*(rmp+(1-rmp)*min(1.,x*1.25));Ecur=EN(Esp,Egp,cur.stay,cur.cons,cur.walk,cur.sea,cur.pat,cur.vs);}bool ac=false;double u=U();int ty;
   if(u<ls&&symon){ty=0;nt[0]++;const SM&a1=SMv[R(SMv.size())];const SM*a2=U()<.5?&SMv[R(SMv.size())]:0;ac=trySym(a1,a2,T);}
   else if(u<ls){ty=0;int mv[4][3];int m=1;double z=U();
     if(z<.45){int t=R(W),x=R(L),y=R(L-1);if(y>=x)y++;mv[0][0]=t;mv[0][1]=x;mv[0][2]=y;m=1;ty=0;}
     else if(z<.8){int t=R(W),t2=R(W-1);if(t2>=t)t2++;int x=R(L),y=R(L-1);if(y>=x)y++;mv[0][0]=t;mv[1][0]=t2;mv[0][1]=mv[1][1]=x;mv[0][2]=mv[1][2]=y;m=2;ty=1;}
     else {int t=R(W),x=R(L),y=R(L-1),z2;if(y>=x)y++;do z2=R(L);while(z2==x||z2==y);mv[0][0]=mv[1][0]=t;mv[0][1]=x;mv[0][2]=y;mv[1][1]=y;mv[1][2]=z2;m=2;ty=2;}
     nt[ty]++;
     if(ty==2){ // 3-cycle in one week: the affected set is all three groups
       int w=ord_[mv[0][0]];(void)w; // collect third group by listing it in the first swap set through a no-op pair
       int mm[3][3]={{mv[0][0],mv[0][1],mv[0][2]},{mv[1][0],mv[1][1],mv[1][2]},{0,0,0}};ac=tryLane(2,mm,T);}
     else ac=tryLane(m,mv,T);}
   else if(u<ls+0.02){ty=3;nt[3]++; // rename two lane pairs everywhere: only walking changes
     int x=R(L),y=R(L-1);if(y>=x)y++;for(int w=0;w<W;w++)swl(w,x,y);int wa=0;for(int t=1;t<W;t++)wa+=walkf(ord_[t-1],ord_[t]);double e=EN(Esp,Egp,cur.stay,cur.cons,wa,cur.sea,cur.pat,cur.vs);
     if(e-Ecur>-T*log(U()+1e-300)){for(int w=0;w<W;w++)swl(w,x,y);}else{ac=true;for(int t=1;t<=W;t++)for(int p=0;p<nr;p++){swap(lp[t][p][x],lp[t][p][y]);if(L<16)for(int i=L;i<16;i++)lp[t][p][i]=lp[t][p][0];}cur.walk=wa;Ecur=e;int ix=inm[x],iy=inm[y];nam[ix]=y;nam[iy]=x;inm[x]=iy;inm[y]=ix;}}
   else if(NB>1&&U()<.04){ty=5;nt[5]++;int b=R(NB),d=R(NB-1);if(d>=b)d++;if(b>d)swap(b,d);int no[MW],n=0,nbs[MW+1];nbs[0]=0;for(int x=0;x<NB;x++){int y=x==b?d:x==d?b:x;for(int t=bs[y];t<bs[y+1];t++)no[n++]=ord_[t];nbs[x+1]=n;}
     ac=tryOrder(no,bs[b],bs[d+1]-1,T,1);if(ac)memcpy(bs,nbs,sizeof(int)*(NB+1));}
   else {ty=4;nt[4]++;int b=NB>1?R(NB):0;int s=bs[b],n=bs[b+1]-s;if(n<2)continue;int i=s+R(n),j=s+R(n-1);if(j>=i)j++;if(i>j)swap(i,j);int no[MW];for(int t=i;t<=j;t++)no[t]=ord_[t];int z=R(4);
     if(z<2)swap(no[i],no[j]);else if(z==2){if(R(2))rotate(no+i,no+i+1,no+j+1);else rotate(no+i,no+j,no+j+1);}else reverse(no+i,no+j+1);
     ac=tryOrder(no,i,j,T,0);}
   na[ty]+=ac;
   if(ac&&Ecur<Ebest-1e-6&&cur.sea<=rf.sea&&cur.pat<=rf.pat&&cur.vs<=rf.vs){M sv=cur;if(ok()){Ebest=Ecur;out();}}
  }
  if(symon&&!stage&&cur.sea>rf.sea){vector<vector<int>> sol;repair(sol,20000);if(sol.size()){double be=1e18;int bi=0;for(size_t i=0;i<sol.size();i++){auto&S=sol[i];for(int j:S)for(int q=0;q<SMv[j].n;q++)permW(SMv[j].w[q],SMv[j].s[q],false);
     full();double e=EN(Esp,Egp,cur.stay,cur.cons,cur.walk,cur.sea,cur.pat,cur.vs);if(e<be){be=e;bi=i;}for(int z=S.size()-1;z>=0;z--){int j=S[z];for(int q=0;q<SMv[j].n;q++)permW(SMv[j].w[q],SMv[j].s[q],true);}}
     for(int j:sol[bi])for(int q=0;q<SMv[j].n;q++)permW(SMv[j].w[q],SMv[j].s[q],false);full();fprintf(stderr,"repair: %zu ways, sea %d stay %d gap3 E %.2f\n",sol.size(),cur.sea,cur.stay,be);stage=1;goto again;}else full(),fprintf(stderr,"repair: none\n");}
  caps();out("END");{double e0=Ecur;M m=cur;double s=Esp,g=Egp;full();caps();double e=EN(Esp,Egp,cur.stay,cur.cons,cur.walk,cur.sea,cur.pat,cur.vs);if(fabs(e-e0)>1e-4)fprintf(stderr,"DRIFT %.6f %.6f\n",e0,e);
   fprintf(stderr,"run %d end E %.3f best %.3f: spread %d %d gap %d %d stay %d cons %d walk %d sea %d pat %d vs %d\n",r,e,Ebest,cur.spm,cur.spc,cur.gm,cur.gc,cur.stay,cur.cons,cur.walk,cur.sea,cur.pat,cur.vs);}
 }
 double sec=chrono::duration<double>(chrono::steady_clock::now()-t00).count();fprintf(stderr,"%.0f moves/s; accept",nm/sec);for(int i=0;i<6;i++)fprintf(stderr," %.3f",nt[i]?(double)na[i]/nt[i]:0.);fprintf(stderr,"\n");}

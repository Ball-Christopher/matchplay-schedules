/* Anneal a one-meeting hybrid under a cyclic symmetry of prime order P acting on bowlers AND weeks, with chosen week shapes.
   usage: symanneal case seed seconds T0 T1 steps(millions) W out
   A base week holds every bowler and stands for P weeks. A fixed week is a union of block orbits: only orbit representatives are listed.
   Group sizes stay as the chosen shapes, so the number of groups per week is guaranteed. Shapes are drawn at random from the options each run.
   Cases: 26 = 26 bowlers, 10 weeks, Z3 with 2 fixed bowlers; 305 = 30 bowlers, Z5 (one 10-group week); 303 = 30 bowlers, Z3, two fixed weeks. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t rn(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline int ri(int n){return (int)((rn()>>32)*(uint64_t)n>>32);}
static inline double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
int V,P,M,NO,W=1,pid[40][40],np,cnt[256],d2[16],d4[16],m2,m4; /* M = moved bowlers (0..M-1), orbits of P consecutive */
int B[8][16][4],sz[8][16],nb[8],pt[8][32],nw,npt[8],isb[8],slot[8][32][2],cost;
static inline int orb(int p){return p<M?p/P:p-M+M/P;}
static inline int sh(int p,int k){return p<M?p/P*P+(p%P+k)%P:p;}
static inline void ck(int k,int g){int c=cnt[k];cnt[k]=c+g;cost+=g>0?2*c-1:3-2*c;}
static inline void md(int o,int n,int g){if(n==2){cost-=W*abs(d2[o]-m2);d2[o]+=g;cost+=W*abs(d2[o]-m2);}else if(n==4){cost-=W*abs(d4[o]-m4);d4[o]+=g;cost+=W*abs(d4[o]-m4);}}
/* add/remove bowler p's contribution against the rest of group b (slot i excluded) */
static inline void pt1(int w,int b,int i,int p,int g){int n=sz[w][b];int*q=B[w][b];md(orb(p),n,g);
  for(int j=0;j<n;j++)if(j!=i)ck(pid[p][q[j]],g);}
static void addw(int fix,const char*shape){/* shape digits = group sizes */int w=nw++;isb[w]=!fix;nb[w]=strlen(shape);for(int i=0;i<nb[w];i++)sz[w][i]=shape[i]-'0';npt[w]=0;}
static const char*S(int a,int b,int c){static char q[8][20];static int k;char*r=q[k=(k+1)%8],*t=r;while(c--)*t++='4';while(b--)*t++='3';while(a--)*t++='2';*t=0;return r;}
static const char*S9(int G,int a,int v){int b=4*G-v-2*a;return S(a,b,G-a-b);}
int fg[16][5],nfg; /* fixed groups: week, size, first bowlers  (whole orbit written out) */
static void fixg(int w,int n,int a,int b,int c,int d){int r[5]={w,a,b,c,d};memcpy(fg[nfg],r,sizeof r);if(n<4)fg[nfg][4]=-1;if(n<3)fg[nfg][3]=-1;nfg++;
  int q[4]={a,b,c,d};int done[256]={0};for(int i=0;i<n;i++){for(int j=0;j<i;j++){int k=pid[q[i]][q[j]];if(!done[k]){done[k]=1;cnt[k]++;}}
    if(q[i]>=M||q[i]%P==0){if(n==2)d2[orb(q[i])]++;if(n==4)d4[orb(q[i])]++;}}}
static void pts(int w,int skip){/* orbit reps not in mask skip */for(int o=0;o<M/P;o++)if(!(skip>>o&1))pt[w][npt[w]++]=o*P+ri(P);}
int main(int c,char**v){int cs=atoi(v[1]);long seed=atol(v[2]);double lim=atof(v[3]),T0=atof(v[4]),T1=atof(v[5]);long N=atof(v[6])*1e6;W=atoi(v[7]);
  s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed*0xD1B54A32D192ED03ULL+7;for(int i=0;i<50;i++)rn();
  if(cs==26){V=26;P=3;M=24;m2=1;m4=6;}else{V=30;M=30;P=cs==305?5:3;m2=1;m4=8;}
  memset(pid,-1,sizeof pid);for(int a=0;a<V;a++)for(int b=0;b<a;b++)if(pid[a][b]<0){for(int k=0;k<P;k++)pid[sh(a,k)][sh(b,k)]=pid[sh(b,k)][sh(a,k)]=np;np++;}
  NO=M/P+V-M;time_t t0=time(0);int best=999,hist[128]={0},runs=0;
  while(time(0)-t0<lim){nw=nfg=0;memset(cnt,0,sizeof cnt);memset(d2,0,sizeof d2);memset(d4,0,sizeof d4);char desc[64];
    if(cs==26){int p=ri(3),a1=0,a2;do{a1=ri(4);a2=4-p-a1;}while(a2<0||a2>3);
      addw(0,S9(8,a1,26));addw(0,S9(8,a2,26));
      addw(1,"44");fixg(2,2,24,25,0,0);pts(2,0);
      addw(1,"4");pts(3,0xC3);fixg(3,4,24,0,1,2);fixg(3,4,25,3,4,5);fixg(3,3,18,19,20,0);fixg(3,3,21,22,23,0);
      for(int i=0;i<2;i++){addw(1,i<p?"42":"33");int o=2+2*i;pts(4+i,3<<o);fixg(4+i,4,24,3*o,3*o+1,3*o+2);fixg(4+i,4,25,3*o+3,3*o+4,3*o+5);}
      sprintf(desc,"p%d a%d,%d",p,a1,a2);}
    else if(cs==305){int a=ri(2);addw(0,S9(8,a,30));addw(0,S9(9,2-a,30));addw(1,"42");pts(2,0);sprintf(desc,"a%d",a);}
    else{int k=ri(3),a0,a1,a2;do{a0=ri(2);a1=ri(4);a2=5-(k==0)-a0-a1;}while(a2<0||a2>3);
      addw(0,S9(8,a0,30));addw(0,S9(9,a1,30));addw(0,S9(9,a2,30));
      addw(1,"44");pts(3,0x300);fixg(3,3,24,25,26,0);fixg(3,3,27,28,29,0);
      if(k==0){addw(1,"442");pts(4,0);}else if(k==1){addw(1,"433");pts(4,0);}else{addw(1,"43");pts(4,7);for(int i=0;i<3;i++)fixg(4,3,3*i,3*i+1,3*i+2,0);}
      sprintf(desc,"k%d a%d,%d,%d",k,a0,a1,a2);}
    for(int w=0;w<nw;w++){if(isb[w]){npt[w]=V;for(int i=0;i<V;i++)pt[w][i]=i;}
      int n=npt[w];for(int i=n-1;i>0;i--){int j=ri(i+1),t=pt[w][i];pt[w][i]=pt[w][j];pt[w][j]=t;}
      n=0;for(int b=0;b<nb[w];b++)for(int i=0;i<sz[w][b];i++){slot[w][n][0]=b;slot[w][n][1]=i;B[w][b][i]=pt[w][n++];}
      if(n!=npt[w]){printf("shape error week %d %s: %d %d\n",w,desc,n,npt[w]);return 2;}}
    cost=0;for(int k=0;k<np;k++)cost+=(cnt[k]-1)*(cnt[k]-1);for(int o=0;o<NO;o++)cost+=W*(abs(d2[o]-m2)+abs(d4[o]-m4));
    for(int w=0;w<nw;w++)for(int b=0;b<nb[w];b++)for(int i=0;i<sz[w][b];i++){md(orb(B[w][b][i]),sz[w][b],1);for(int j=0;j<i;j++)ck(pid[B[w][b][i]][B[w][b][j]],1);}
    double T=T0,al=pow(T1/T0,1.0/(N/1000));int rb=cost;int base=0;for(int w=0;w<nw;w++)base+=isb[w];
    for(long it=0;it<N;it++){if(it%1000==0)T*=al;int w=ri(16)<13?ri(base):base+ri(nw-base),old=cost,*x=slot[w][ri(npt[w])],a=x[0],i=x[1],p=B[w][a][i];
      if(!isb[w]&&(rn()&1)){int q=sh(p,1+ri(P-1));pt1(w,a,i,p,-1);B[w][a][i]=q;pt1(w,a,i,q,1);
        if(cost>old&&rd()>=exp((old-cost)/T)){pt1(w,a,i,q,-1);B[w][a][i]=p;pt1(w,a,i,p,1);}}
      else{int*y=slot[w][ri(npt[w])],b=y[0],j=y[1],q=B[w][b][j];if(a==b)continue;
        pt1(w,a,i,p,-1);pt1(w,b,j,q,-1);B[w][a][i]=q;B[w][b][j]=p;pt1(w,a,i,q,1);pt1(w,b,j,p,1);
        if(cost>old&&rd()>=exp((old-cost)/T)){pt1(w,a,i,q,-1);pt1(w,b,j,p,-1);B[w][a][i]=p;B[w][b][j]=q;pt1(w,a,i,p,1);pt1(w,b,j,q,1);}}
      if(cost<rb){rb=cost;if(!cost)break;}}
    runs++;hist[rb<127?rb:127]++;printf("R %s %d\n",desc,rb);if(rb<best){best=rb;printf("best %d %s run %d\n",rb,desc,runs);}
    if(runs%10==0||!rb){printf("seed %ld runs %d best %d hist",seed,runs,best);for(int i=0;i<128;i++)if(hist[i])printf(" %d:%d",i,hist[i]);printf("  %lds\n",(long)(time(0)-t0));fflush(stdout);}
    if(!cost){FILE*f=fopen(v[8],"w");fprintf(f,"%d %d %d %s\n",V,P,M,desc);
      for(int w=0;w<nw;w++){fprintf(f,isb[w]?"base":"fixed");for(int b=0;b<nb[w];b++){fprintf(f," |");for(int i=0;i<sz[w][b];i++)fprintf(f," %d",B[w][b][i]);}
        for(int g=0;g<nfg;g++)if(fg[g][0]==w){fprintf(f," !");for(int i=1;i<5;i++)if(fg[g][i]>=0&&(i<3||fg[g][i]))fprintf(f," %d",fg[g][i]);}fprintf(f,"\n");}
      fclose(f);puts("FOUND");return 0;}}
  return 1;}

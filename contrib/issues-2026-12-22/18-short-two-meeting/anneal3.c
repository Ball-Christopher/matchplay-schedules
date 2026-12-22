/* One-meeting round of regular groups (2-4, every couple in a group scores), annealed under a symmetry of order 3
   that also moves the weeks (as 24-hybrid-26/z3anneal.c), or with no symmetry (c=0). Group sizes are free.
   Points: c three-cycles 3i,3i+1,3i+2, then f fixed points. Weeks: M base weeks (any partition; each stands for 3 weeks
   when c>0), then fixed weeks (invariant). A fixed week is given as "P" = one group of all fixed points, or
   "Xi.j..." = fixed point k sits with whole cycle i (k-th number); the other cycles are free: single cycles (a trio) or
   transversal groups of 2-4 cycles (three images).
   Input file: c f M F / F words / targets: one "a2 a4" per point orbit (cycles, then fixed points), -1 = free.
   usage: anneal3 cfg seed seconds T0 T1 steps(millions) W out ; output: one week per line, groups split by |, base weeks first */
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
enum{V=48,MW=24,MB=24};
int c,f,M,F,v,pid[V][V],np,cnt[V*V],c0[V*V],d2[V],d4[V],b2[V],b4[V],t2[V],t4[V],W=2;
int B[MW][MB][4],sz[MW][MB],nb[MW],cost,fr[MW][V],nfr[MW]; char spec[MW][64];
static inline int orb(int p){return p<3*c?p/3:p-2*c;}
static inline int dev(int o){return (t2[o]<0?0:abs(d2[o]-t2[o]))+(t4[o]<0?0:abs(d4[o]-t4[o]));}
static inline void add(int k,int sg){int x=cnt[k];cnt[k]=x+sg;cost+=sg>0?2*x-1:3-2*x;}
static void app(int w,int b,int sg){int n=sz[w][b],*q=B[w][b];
  for(int i=0;i<n;i++){int o=orb(q[i]);
    if(n==2||n==4){cost-=W*dev(o);if(n==2)d2[o]+=sg;else d4[o]+=sg;cost+=W*dev(o);}
    for(int j=0;j<i;j++)add(pid[q[i]][q[j]],sg);}
  if(n==1){int o=q[0]/3*3;add(pid[o][o+1],sg);}}
static void shape(int w){int n=nfr[w],lo=w<M?2:1;for(;;){int left=n;nb[w]=0;while(left){int k=lo+ri(5-lo);if(k>left)break;sz[w][nb[w]++]=k;left-=k;}if(!left)return;}}
int main(int ac,char**av){FILE*g=fopen(av[1],"r");if(fscanf(g,"%d %d %d %d",&c,&f,&M,&F)!=4)return 2;for(int i=0;i<F;i++)if(fscanf(g,"%63s",spec[i])!=1)return 2;
  for(int i=0;i<c+f;i++)if(fscanf(g,"%d %d",t2+i,t4+i)!=2)return 2;fclose(g);
  int seed=atoi(av[2]);double lim=atof(av[3]),T0=atof(av[4]),T1=atof(av[5]);long N=(long)(atof(av[6])*1e6);W=atoi(av[7]);v=3*c+f;
  s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed*0xD1B54A32D192ED03ULL+7;for(int i=0;i<50;i++)rn();
  memset(pid,-1,sizeof pid);
  for(int a=0;a<v;a++)for(int b=0;b<a;b++)if(pid[a][b]<0){int x=a,y=b;for(int i=0;i<3;i++){pid[x][y]=pid[y][x]=np;if(x<3*c)x=x/3*3+(x+1)%3;if(y<3*c)y=y/3*3+(y+1)%3;}np++;}
  for(int w=0;w<M;w++)for(int i=0;i<v;i++)fr[w][nfr[w]++]=i;
  for(int i=0;i<F;i++){int w=M+i,used[V]={0};
    if(spec[i][0]=='P'){for(int a=0;a<f;a++){for(int b=0;b<a;b++)c0[pid[3*c+a][3*c+b]]++;if(f==2)b2[c+a]++;if(f==4)b4[c+a]++;}}
    else{char*p=spec[i]+1;for(int k=0;k<f;k++){int o=strtol(p,&p,10);p++;used[o]=1;c0[pid[3*o][3*o+1]]++;c0[pid[3*c+k][3*o]]++;b4[o]++;b4[c+k]++;}}
    for(int o=0;o<c;o++)if(!used[o])fr[w][nfr[w]++]=3*o;}
  int TW=M+F;time_t t0=time(0);int best=9999,hist[64]={0};long runs=0;double steps=0;
  while(time(0)-t0<lim){memcpy(cnt,c0,sizeof cnt);memcpy(d2,b2,sizeof d2);memcpy(d4,b4,sizeof d4);
    cost=0;for(int k=0;k<np;k++)cost+=(cnt[k]-1)*(cnt[k]-1);for(int o=0;o<c+f;o++)cost+=W*dev(o);
    for(int w=0;w<TW;w++){shape(w);int l[V],n=nfr[w];for(int i=0;i<n;i++)l[i]=fr[w][i]+(w<M?0:ri(3));
      for(int i=n-1;i>0;i--){int j=ri(i+1),t=l[i];l[i]=l[j];l[j]=t;}
      n=0;for(int b=0;b<nb[w];b++){for(int i=0;i<sz[w][b];i++)B[w][b][i]=l[n++];app(w,b,1);}}
    double T=T0,al=pow(T1/T0,1.0/(N/1000));int rb=cost;long it;
    for(it=0;it<N;it++){if(it%1000==0)T*=al;
      int w=ri(TW),a=ri(nb[w]),b=ri(nb[w]),old=cost,lo=w<M?2:1;
      if(w>=M&&ri(3)==0){int i=ri(sz[w][a]),p=B[w][a][i];app(w,a,-1);B[w][a][i]=p/3*3+(p+1+ri(2))%3;app(w,a,1);
        if(cost>old&&rd()>=exp((old-cost)/T)){app(w,a,-1);B[w][a][i]=p;app(w,a,1);}continue;}
      int u=ri(8);
      if(u==0&&nb[w]<MB-1&&sz[w][a]>=2*lo){ /* split a group in two */
        int n=sz[w][a],k=n==4?2:1;if(k<lo)continue;int z=nb[w];for(int i=n-1;i>0;i--){int j=ri(i+1),t=B[w][a][i];B[w][a][i]=B[w][a][j];B[w][a][j]=t;}
        app(w,a,-1);for(int i=0;i<k;i++)B[w][z][i]=B[w][a][n-k+i];sz[w][z]=k;sz[w][a]=n-k;nb[w]++;app(w,a,1);app(w,z,1);
        if(cost>old&&rd()>=exp((old-cost)/T)){app(w,a,-1);app(w,z,-1);nb[w]--;sz[w][a]=n;app(w,a,1);}continue;}
      if(a==b)continue;
      if(u==1&&sz[w][a]+sz[w][b]<=4){ /* join */
        if(a>b){int t=a;a=b;b=t;}int n=sz[w][a],m=sz[w][b];app(w,a,-1);app(w,b,-1);int sv[4];memcpy(sv,B[w][b],sizeof sv);for(int i=0;i<m;i++)B[w][a][n+i]=sv[i];sz[w][a]=n+m;app(w,a,1);
        if(cost>old&&rd()>=exp((old-cost)/T)){app(w,a,-1);sz[w][a]=n;app(w,a,1);app(w,b,1);}
        else{int z=--nb[w];if(b!=z){memcpy(B[w][b],B[w][z],sizeof sv);sz[w][b]=sz[w][z];}}continue;}
      if(u<=3){ /* move one */
        if(sz[w][a]<=lo||sz[w][b]>=4)continue;int i=ri(sz[w][a]),p=B[w][a][i];app(w,a,-1);app(w,b,-1);B[w][a][i]=B[w][a][--sz[w][a]];B[w][b][sz[w][b]++]=p;app(w,a,1);app(w,b,1);
        if(cost>old&&rd()>=exp((old-cost)/T)){app(w,a,-1);app(w,b,-1);sz[w][b]--;B[w][a][sz[w][a]++]=p;app(w,a,1);app(w,b,1);}}
      else{int i=ri(sz[w][a]),j=ri(sz[w][b]),p=B[w][a][i],q=B[w][b][j];app(w,a,-1);app(w,b,-1);B[w][a][i]=q;B[w][b][j]=p;app(w,a,1);app(w,b,1);
        if(cost>old&&rd()>=exp((old-cost)/T)){app(w,a,-1);app(w,b,-1);B[w][a][i]=p;B[w][b][j]=q;app(w,a,1);app(w,b,1);}}
      if(cost<rb){rb=cost;if(!cost)break;}}
    steps+=it;runs++;hist[rb<63?rb:63]++;if(rb<best)best=rb;
    if(runs%10==0||!rb||time(0)-t0>=lim){printf("%s seed %d runs %ld steps %.3g best %d hist",av[1],seed,runs,steps,best);for(int i=0;i<64;i++)if(hist[i])printf(" %d:%d",i,hist[i]);printf("  %lds\n",(long)(time(0)-t0));fflush(stdout);}
    if(!cost){FILE*o=fopen(av[8],"w");for(int w=0;w<TW;w++){for(int b=0;b<nb[w];b++){for(int i=0;i<sz[w][b];i++)fprintf(o,"%d ",B[w][b][i]);fprintf(o,"| ");}fprintf(o,"\n");}fclose(o);puts("FOUND");return 0;}}
  return 1;}

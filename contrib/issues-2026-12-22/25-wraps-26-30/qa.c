/* Anneal base weeks that are each kept by an involution (or by nothing), on pair orbits of a larger group. Problems come from qa.py on stdin:
   v np no nw; pair-orbit matrix; pair targets; point orbit of each bowler; doubles targets; fours targets; then per week: weight, tau[v], groups, sizes, slot involution, filling.
   Many problems may follow each other. usage: qa seed T0 T1 steps(millions) restarts out */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t rn(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline int ri(int n){return (int)((rn()>>32)*(uint64_t)n>>32);}
static inline double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
#define MW 8
int v,np,no,nw,pid[40][40],cnt[800],po[40],d2[40],d4[40],wt[MW],tau[MW][40],ng[MW],gs[MW][20],st[MW][20],gof[MW][40],inv[MW][40],X[MW][40],cost;
static void app(int w,int g,int sg){int n=gs[w][g],*q=X[w]+st[w][g],u=sg*wt[w];
  for(int i=0;i<n;i++){if(n!=3){int*d=(n==2?d2:d4)+po[q[i]];cost-=abs(*d);*d-=u;cost+=abs(*d);}
    for(int j=0;j<i;j++){int*c=cnt+pid[q[i]][q[j]];cost-=*c**c;*c-=u;cost+=*c**c;}}}
int main(int c,char**a){long seed=atol(a[1]);double T0=atof(a[2]),T1=atof(a[3]);long N=atof(a[4])*1e6;int RS=atoi(a[5]);
  s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed*0xD1B54A32D192ED03ULL+7;for(int i=0;i<50;i++)rn();int prob=0;
  while(scanf("%d%d%d%d",&v,&np,&no,&nw)==4){prob++;int hist[64]={0},c0[800],e2[40],e4[40];
    for(int i=0;i<v;i++)for(int j=0;j<v;j++)scanf("%d",&pid[i][j]);for(int i=0;i<np;i++)scanf("%d",c0+i);for(int i=0;i<v;i++)scanf("%d",po+i);
    for(int i=0;i<no;i++)scanf("%d",e2+i);for(int i=0;i<no;i++)scanf("%d",e4+i);
    for(int w=0;w<nw;w++){scanf("%d",wt+w);for(int i=0;i<v;i++)scanf("%d",&tau[w][i]);scanf("%d",ng+w);int n=0;for(int g=0;g<ng[w];g++){scanf("%d",&gs[w][g]);st[w][g]=n;for(int i=0;i<gs[w][g];i++)gof[w][n++]=g;}
      for(int i=0;i<v;i++)scanf("%d",&inv[w][i]);for(int i=0;i<v;i++)scanf("%d",&X[w][i]);}
    int best=999;
    for(int r=0;r<RS;r++){memcpy(cnt,c0,sizeof c0);memcpy(d2,e2,sizeof e2);memcpy(d4,e4,sizeof e4);cost=0;for(int i=0;i<np;i++)cost+=cnt[i]*cnt[i];for(int i=0;i<no;i++)cost+=abs(d2[i])+abs(d4[i]);
      for(int w=0;w<nw;w++)for(int g=0;g<ng[w];g++)app(w,g,1);
      double T=T0,al=pow(T1/T0,1000./N);int rb=cost;
      for(long it=0;it<N;it++){if(it%1000==0)T*=al;int w=ri(nw),*x=X[w],*iv=inv[w],p=ri(v),q=ri(v);if(p==q)continue;int pi=iv[p],qi=iv[q];if((pi==p)!=(qi==q))continue;
        int G[4]={gof[w][p],gof[w][q],gof[w][pi],gof[w][qi]},n=0,U[4];if(G[0]==G[1])continue;for(int i=0;i<4;i++){int k=0;while(k<n&&U[k]!=G[i])k++;if(k==n)U[n++]=G[i];}
        int old=cost;for(int i=0;i<n;i++)app(w,U[i],-1);int P=x[p],Q=x[q];
        x[p]=Q;x[q]=P;if(q!=pi){x[pi]=tau[w][Q];x[qi]=tau[w][P];}
        for(int i=0;i<n;i++)app(w,U[i],1);
        if(cost>old&&rd()>=exp((old-cost)/T)){for(int i=0;i<n;i++)app(w,U[i],-1);x[p]=P;x[q]=Q;if(q!=pi){x[pi]=tau[w][P];x[qi]=tau[w][Q];}for(int i=0;i<n;i++)app(w,U[i],1);}
        if(cost<rb){rb=cost;if(!cost)break;}}
      hist[rb<63?rb:63]++;if(rb<best)best=rb;
      if(!cost){FILE*f=fopen(a[6],"w");fprintf(f,"%d\n",prob);for(int w=0;w<nw;w++){for(int g=0;g<ng[w];g++){for(int i=0;i<gs[w][g];i++)fprintf(f,"%d ",X[w][st[w][g]+i]);fprintf(f,"| ");}fprintf(f,"\n");}fclose(f);printf("%d FOUND\n",prob);return 0;}}
    printf("%d best %d hist",prob,best);for(int i=0;i<64;i++)if(hist[i])printf(" %d:%d",i,hist[i]);puts("");fflush(stdout);}
  return 1;}

/* 26 bowlers, 12 weeks, mix 1/9/2, with a symmetry of order three that keeps the weeks.
   Counting (README) forces: 8 three-cycles + 2 fixed bowlers X=24,Y=25; 3 fixed weeks + 3 three-cycles of weeks.
   Fixed weeks: {X,Y}; {X,O0}{Y,O1}; {X,O2}{Y,O3}; the rest of each is a union of transversal block orbits or whole-orbit trios.
   State: three base weeks (any groups) and the transversal parts. Cost = sum (cover-1)^2 over the 108 couple orbits + W*mix error.
   usage: z3anneal seed seconds T0 T1 steps(millions) out */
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
int pid[26][26],np,cnt[128],d2[10],d4[10],W=2;
/* weeks 0..2 base (26 points), 3..5 fixed (points are orbit representatives) */
int B[6][14][4],sz[6][14],nb[6],cost;
static inline int orb(int p){return p<24?p/3:p-16;}
static inline int dev(int o){return abs(d2[o]-1)+abs(d4[o]-2);}
static void app(int w,int b,int sg){int n=sz[w][b],*q=B[w][b];
  for(int i=0;i<n;i++){int o=orb(q[i]);
    if(n==2||n==4){cost-=W*dev(o);if(n==2)d2[o]+=sg;else d4[o]+=sg;cost+=W*dev(o);}
    for(int j=0;j<i;j++){int k=pid[q[i]][q[j]],c=cnt[k];cnt[k]=c+sg;cost+=sg>0?2*c-1:3-2*c;}}
  if(n==1&&w>2){int k=pid[q[0]][q[0]/3*3+(q[0]+1)%3],c=cnt[k];cnt[k]=c+sg;cost+=sg>0?2*c-1:3-2*c;}}
static void shape(){int tot2,tot4,tot1;
  for(;;){tot2=tot4=tot1=0;
    for(int w=0;w<6;w++){int left=w<3?26:w==3?8:6;nb[w]=0;
      while(left){int k=w<3?(ri(4)?3:2+2*ri(2)):(ri(6)?2+ri(3):1);if(k>left||(w<3&&left-k==1)){if(w<3&&left<=4)k=left;else continue;}
        sz[w][nb[w]++]=k;left-=k;if(k==2)tot2++;if(k==4)tot4++;if(k==1)tot1++;}}
    if(tot2==4&&tot4==3&&(tot1==0||tot1==3))return;}}
int main(int c,char**v){int seed=atoi(v[1]);double lim=atof(v[2]),T0=atof(v[3]),T1=atof(v[4]);long N=atol(v[5])*1000000L;
  s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed*0xD1B54A32D192ED03ULL+7;for(int i=0;i<50;i++)rn();
  memset(pid,-1,sizeof pid);
  for(int a=0;a<26;a++)for(int b=0;b<a;b++)if(pid[a][b]<0){int x=a,y=b;for(int i=0;i<3;i++){pid[x][y]=pid[y][x]=np;if(x<24)x=x/3*3+(x+1)%3;if(y<24)y=y/3*3+(y+1)%3;}np++;}
  int XY=pid[25][24];time_t t0=time(0);int best=999,hist[64]={0},runs=0;
  while(time(0)-t0<lim){shape();memset(cnt,0,sizeof cnt);memset(d2,0,sizeof d2);memset(d4,0,sizeof d4);
    cnt[XY]=1;d2[8]=d2[9]=1;d4[8]=d4[9]=2;
    for(int o=0;o<4;o++){d4[o]=1;cnt[pid[3*o][3*o+1]]++;for(int i=0;i<1;i++)cnt[pid[24+(o&1)][3*o]]++;}
    cost=0;for(int k=0;k<np;k++)cost+=(cnt[k]-1)*(cnt[k]-1);for(int o=0;o<10;o++)cost+=W*dev(o);
    for(int w=0;w<6;w++){int l[26],n=0;if(w<3)for(;n<26;n++)l[n]=n;else for(int o=0;o<8;o++)if(w==3||(o/2!=w-4))l[n++]=3*o+ri(3);
      for(int i=n-1;i>0;i--){int j=ri(i+1),t=l[i];l[i]=l[j];l[j]=t;}
      n=0;for(int b=0;b<nb[w];b++){for(int i=0;i<sz[w][b];i++)B[w][b][i]=l[n++];app(w,b,1);}}
    double T=T0,al=pow(T1/T0,1.0/(N/1000));int rb=cost;
    for(long it=0;it<N;it++){if(it%1000==0)T*=al;
      int w=ri(8);if(w>5)w-=6;int a=ri(nb[w]),b=ri(nb[w]),old=cost;
      if(w>2&&ri(3)==0){int i=ri(sz[w][a]),p=B[w][a][i];app(w,a,-1);B[w][a][i]=p/3*3+(p+1+ri(2))%3;app(w,a,1);
        if(cost>old&&rd()>=exp((old-cost)/T)){app(w,a,-1);B[w][a][i]=p;app(w,a,1);}}
      else{if(a==b)continue;
        if(sz[w][a]>sz[w][b]-0&&ri(4)==0&&sz[w][a]>(w<3?2:1)&&sz[w][b]<4||(sz[w][a]==3&&sz[w][b]==3&&ri(8)==0)){
          int i=ri(sz[w][a]),p=B[w][a][i];app(w,a,-1);app(w,b,-1);B[w][a][i]=B[w][a][--sz[w][a]];B[w][b][sz[w][b]++]=p;app(w,a,1);app(w,b,1);
          if(cost>old&&rd()>=exp((old-cost)/T)){app(w,a,-1);app(w,b,-1);sz[w][b]--;B[w][a][sz[w][a]++]=p;app(w,a,1);app(w,b,1);}}
        else{int i=ri(sz[w][a]),j=ri(sz[w][b]),p=B[w][a][i],q=B[w][b][j];app(w,a,-1);app(w,b,-1);B[w][a][i]=q;B[w][b][j]=p;app(w,a,1);app(w,b,1);
          if(cost>old&&rd()>=exp((old-cost)/T)){app(w,a,-1);app(w,b,-1);B[w][a][i]=p;B[w][b][j]=q;app(w,a,1);app(w,b,1);}}}
      if(cost<rb){rb=cost;if(!cost)break;}}
    runs++;hist[rb<63?rb:63]++;if(rb<best)best=rb;
    if(runs%5==0||!rb){printf("seed %d runs %d best %d hist",seed,runs,best);for(int i=0;i<64;i++)if(hist[i])printf(" %d:%d",i,hist[i]);printf("  %lds\n",(long)(time(0)-t0));fflush(stdout);}
    if(!cost){FILE*f=fopen(v[6],"w");for(int w=0;w<6;w++){for(int b=0;b<nb[w];b++){for(int i=0;i<sz[w][b];i++)fprintf(f,"%d ",B[w][b][i]);fprintf(f,"| ");}fprintf(f,"\n");}fclose(f);puts("FOUND");return 0;}}
  return 1;}

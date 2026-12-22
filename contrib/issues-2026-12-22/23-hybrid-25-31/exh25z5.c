/* 25 bowlers, 10 weeks, 0/6/4: complete search for a symmetry of order five on bowlers (5 five-cycles) and weeks (2 five-cycles).
   base week A = 7 trios + a four, base week B = 3 trios + 4 fours. Items: 60 couple orbits, 25 places in A, 25 in B.
   Fours first (1 in A up to symmetry, 4 in B), each bowler-cycle 4 four-places in all, then trios by exact cover.
   usage: exh25z5 [relax]   relax = number of couple orbits to stop caring about (positive control) */
#include "cover.h"
static int pid[25][25],np;static Opt F[30000],T[6000];static int nF,nT;static int cnt5[5];static long lev[6];static char first[30000];static int top,tot;static int rlx;
static void found(void){printf("SOLUTION");for(int i=0;i<nsel;i++){printf(" %c:",'A'+sel[i]->sl);for(int j=0;j<sel[i]->n;j++)printf("%d%s",sel[i]->p[j],j<sel[i]->n-1?",":"");}puts("");fflush(stdout);if(rlx&&sols>=20)exit(0);}
static void add(Opt*L,int*n,int sl,int k,int*p){M m={{0,0,0}};for(int i=0;i<k;i++){set(&m,60+25*sl+p[i]);for(int j=0;j<i;j++){int q=pid[p[i]][p[j]];if(q<rlx)continue;if(has(&m,q))return;set(&m,q);}}
  Opt*o=L+(*n)++;o->m=m;o->sl=sl;o->n=k;memcpy(o->p,p,k*4);}
static void four(int d,M U,const Opt**L,int n,const Opt**R,int r){lev[d]++;
  if(d==4){leaves++;for(int t=0;t<5;t++)if(cnt5[t]!=4)return;trio(U,R,r);return;}
  const Opt**K=malloc((n+r+2)*sizeof*K),**Q=K+n+1;
  for(int i=0;i<n;i++){int ok=1;if(!d){if(!first[L[i]-F])continue;if(++top%200==0){printf("  top %d leaves %ld nodes %ld\n",top,leaves,nodes);fflush(stdout);}}for(int j=0;j<4;j++)if(++cnt5[L[i]->p[j]/5]>4)ok=0;
    if(ok){int m=0,q=0;for(int j=i+1;j<n;j++)if(!hit(&L[j]->m,&L[i]->m))K[m++]=L[j];
      if(m>=3-d){for(int j=0;j<r;j++)if(!hit(&R[j]->m,&L[i]->m))Q[q++]=R[j];
      sel[nsel++]=L[i];four(d+1,orr(U,L[i]->m),K,m,Q,q);nsel--;}}
    for(int j=0;j<4;j++)cnt5[L[i]->p[j]/5]--;}
  free(K);}
static char seen[25][25][25][25];
static void mark(int*p){int P[5]={0,1,2,3,4};
  /* orbit under track permutations, multipliers, rotations of each track */
  int tr[4],nt=0,used[5]={0};for(int i=0;i<4;i++)if(!used[p[i]/5]++)tr[nt++]=p[i]/5;(void)tr;
  for(int a=0;a<120;a++){int q[5],av=a,u[5]={0};for(int i=0;i<5;i++){int k=av%(5-i);av/=5-i;for(int j=0;j<5;j++)if(!u[j]&&k--==0){q[i]=j;u[j]=1;break;}}
    for(int m=1;m<5;m++)for(int r=0;r<3125;r++){int R[5],x=r;for(int i=0;i<5;i++){R[i]=x%5;x/=5;}int o[4];
      for(int i=0;i<4;i++)o[i]=q[p[i]/5]*5+(p[i]%5*m+R[p[i]/5])%5;for(int i=1;i<4;i++)for(int j=i;j&&o[j]<o[j-1];j--){int t=o[j];o[j]=o[j-1];o[j-1]=t;}seen[o[0]][o[1]][o[2]][o[3]]=1;}}(void)P;}
int main(int c,char**v){rlx=c>1?atoi(v[1]):0;memset(pid,-1,sizeof pid);
  int ord[25];for(int i=0;i<25;i++)ord[i]=i;
  for(int a=0;a<25;a++)for(int b=0;b<a;b++)if(pid[a][b]<0){for(int i=0;i<5;i++){int x=a/5*5+(a+i)%5,y=b/5*5+(b+i)%5;pid[x][y]=pid[y][x]=np;}np++;}
  NI=110;for(int i=0;i<110;i++)if(i>=rlx)set(&ALL,i);printf("couple orbits %d\n",np);
  int p[4];static Opt FA[13000];int nA=0;
  for(p[0]=0;p[0]<25;p[0]++)for(p[1]=p[0]+1;p[1]<25;p[1]++)for(p[2]=p[1]+1;p[2]<25;p[2]++){add(T,&nT,0,3,p);add(T,&nT,1,3,p);
    for(p[3]=p[2]+1;p[3]<25;p[3]++){if(!seen[p[0]][p[1]][p[2]][p[3]]){int b=nA;add(FA,&nA,0,4,p);if(nA>b)mark(p);}}}
  /* fours of B sorted by orbit; the first one chosen is always the first translate of its orbit (B can be started on any of 5 days) */
  static char dn[25][25][25][25];
  for(p[0]=0;p[0]<25;p[0]++)for(p[1]=p[0]+1;p[1]<25;p[1]++)for(p[2]=p[1]+1;p[2]<25;p[2]++)for(p[3]=p[2]+1;p[3]<25;p[3]++)if(!dn[p[0]][p[1]][p[2]][p[3]])
    for(int s=0;s<5;s++){int o[4];for(int i=0;i<4;i++)o[i]=p[i]/5*5+(p[i]+s)%5;for(int i=1;i<4;i++)for(int j=i;j&&o[j]<o[j-1];j--){int t=o[j];o[j]=o[j-1];o[j-1]=t;}dn[o[0]][o[1]][o[2]][o[3]]=1;int b=nF;add(F,&nF,1,4,o);if(nF>b)first[b]=s==0;}
  printf("fours %d trios %d classes of the four in A %d\n",nF,nT,nA);fflush(stdout);
  for(int i=0;i<nA;i++){static const Opt*L[30000],*R[6000];int n=0,r=0;for(int j=0;j<nF;j++)if(!hit(&F[j].m,&FA[i].m))L[n++]=F+j;for(int j=0;j<nT;j++)if(!hit(&T[j].m,&FA[i].m))R[r++]=T+j;
    memset(cnt5,0,sizeof cnt5);for(int j=0;j<4;j++)cnt5[FA[i].p[j]/5]++;sel[0]=FA+i;nsel=1;four(0,FA[i].m,L,n,R,r);
    printf("class %d (%d %d %d %d): 4-sets of fours %ld, trio nodes %ld, deepest %d of 15, solutions %ld\n",i,FA[i].p[0],FA[i].p[1],FA[i].p[2],FA[i].p[3],leaves,nodes,deepest,sols);fflush(stdout);}
  printf("DONE solutions %ld\n",sols);}

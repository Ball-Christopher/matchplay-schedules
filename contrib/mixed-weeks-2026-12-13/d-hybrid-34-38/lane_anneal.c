/* Anneal lanes for fixed weekly groups: every bowler on each of n lanes floor/ceil(R/n) times.
   stdin: v R n extra ; then per week: number of groups, then per group: size members (1-based).
   Each week wraps max(0, groups - n) couples of 2-way matches, plus "extra" more in total.
   argv: seconds seed [constant temperature]. stdout: best penalty, then per week n entries: k g1 .. gk (group indices, k<=2) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>
static uint64_t s; static inline uint64_t rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s*0x2545F4914F6CDD1DULL>>11;}
static inline double ru(){return (rn()&((1ull<<42)-1))/(double)(1ull<<42);}
int v,R,n,ex,ng[32],sz[32][32],g[32][32][4],sl[32][24][2],sc[32][24],c[64][24],lo,hi,bs[32][24][2],bc[32][24];
static inline int pen(int x){return x<lo?lo-x:x>hi?x-hi:0;}
int main(int a,char**b){double T0=atof(b[1]);s=atoi(b[2])*0x9E3779B97F4A7C15ULL+1;
 if(scanf("%d%d%d%d",&v,&R,&n,&ex)!=4)return 1;lo=R/n;hi=(R+n-1)/n;
 for(int w=0;w<R;w++){scanf("%d",&ng[w]);for(int i=0;i<ng[w];i++){scanf("%d",&sz[w][i]);for(int k=0;k<sz[w][i];k++)scanf("%d",&g[w][i][k]);}}
 int wr[32];for(int w=0;w<R;w++)wr[w]=ng[w]>n?ng[w]-n:0;
 int mv=0;while(ex>0&&mv<1000){mv++;int w=rn()%R,t=0;for(int i=0;i<ng[w];i++)t+=sz[w][i]==2;if(wr[w]<t/2){wr[w]++;ex--;}}
 for(int w=0;w<R;w++){int L=wr[w],o=0;for(int i=0;i<ng[w];i++)if(sz[w][i]==2&&o<2*wr[w]){sl[w][o/2][o%2]=i;sc[w][o/2]=o%2+1;o++;}
  else{if(L>=n){fprintf(stderr,"too many\n");return 1;}sl[w][L][0]=i;sc[w][L]=1;L++;}}
 for(int w=0;w<R;w++)for(int L=0;L<n;L++)for(int k=0;k<sc[w][L];k++)for(int q=0;q<sz[w][sl[w][L][k]];q++)c[g[w][sl[w][L][k]][q]][L]++;
 int E=0;for(int p=1;p<=v;p++)for(int L=0;L<n;L++)E+=pen(c[p][L]);int B=E;clock_t t0=clock();double T=1;long it=0;double se=0;long ne=0;
 memcpy(bs,sl,sizeof sl);memcpy(bc,sc,sizeof sc);
 double per=6e7;
 while(E>0){it++;if(!(it&4095)){if((clock()-t0)/(double)CLOCKS_PER_SEC>T0)break;double f=fmod(it,per)/per;T=a>3?atof(b[3]):0.5*pow(0.2/0.5,f);se+=E;ne++;}
  int w=rn()%R,x=rn()%n,y=rn()%(n-1);if(y>=x)y++;int A[8],Bb[8],na=0,nb=0,single=0,i=0,k=0;
  if((sc[w][x]==2||sc[w][y]==2)&&(rn()&1)){if(sc[w][x]!=2){int t=x;x=y;y=t;}if(!sc[w][y])continue;i=rn()&1;k=rn()%sc[w][y];if(sz[w][sl[w][y][k]]!=2)continue;single=1;
   int G=sl[w][x][i],H=sl[w][y][k];for(int q=0;q<2;q++){A[na++]=g[w][G][q];Bb[nb++]=g[w][H][q];}}
  else{for(int u=0;u<sc[w][x];u++)for(int q=0;q<sz[w][sl[w][x][u]];q++)A[na++]=g[w][sl[w][x][u]][q];
   for(int u=0;u<sc[w][y];u++)for(int q=0;q<sz[w][sl[w][y][u]];q++)Bb[nb++]=g[w][sl[w][y][u]][q];if(!na&&!nb)continue;}
  int d=0;for(int q=0;q<na;q++){int p=A[q];d+=pen(c[p][x]-1)-pen(c[p][x])+pen(c[p][y]+1)-pen(c[p][y]);}
  for(int q=0;q<nb;q++){int p=Bb[q];d+=pen(c[p][y]-1)-pen(c[p][y])+pen(c[p][x]+1)-pen(c[p][x]);}
  if(d<=0||ru()<exp(-d/T)){E+=d;for(int q=0;q<na;q++){c[A[q]][x]--;c[A[q]][y]++;}for(int q=0;q<nb;q++){c[Bb[q]][y]--;c[Bb[q]][x]++;}
   if(single){int t=sl[w][x][i];sl[w][x][i]=sl[w][y][k];sl[w][y][k]=t;}
   else{int t0_=sl[w][x][0],t1=sl[w][x][1],t=sc[w][x];sl[w][x][0]=sl[w][y][0];sl[w][x][1]=sl[w][y][1];sc[w][x]=sc[w][y];sl[w][y][0]=t0_;sl[w][y][1]=t1;sc[w][y]=t;}
   if(E<B){B=E;memcpy(bs,sl,sizeof sl);memcpy(bc,sc,sizeof sc);}}}
 fprintf(stderr,"best penalty %d  mean %.1f  %.0fs %ld moves\n",B,se/(ne+1),(clock()-t0)/(double)CLOCKS_PER_SEC,it);
 printf("%d\n",B);for(int w=0;w<R;w++){for(int L=0;L<n;L++){printf("%d",bc[w][L]);for(int k=0;k<bc[w][L];k++)printf(" %d",bs[w][L][k]);printf("  ");}printf("\n");}}

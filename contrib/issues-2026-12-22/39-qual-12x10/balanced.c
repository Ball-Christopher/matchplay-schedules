// Local search for the whole draw: 10 blocks, 3 lane pairs, a directed 4-cycle (lane order) on each.
// cost = 4*(repeated follows + meetings above 3) + BW*(visits to a lane pair outside 3..4) + SW*(meetings below 2).
// Prints every grouping+lanes with follows <= 1, meetings <= 3 and balanced lanes. usage: balanced seed seconds
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define B 10
static unsigned long long s_; static inline unsigned long long rn(){s_^=s_<<13;s_^=s_>>7;s_^=s_<<17;return s_;}
static double u01(){return (rn()>>11)*(1.0/9007199254740992.0);}
static int d[B][12],F[12][12],M[12][12],V[12][3],cost;
static inline int fc(int k){return k>1?4*(k-1):0;} static inline int mc(int k){return k>3?4*(k-3):k<2?SW*(2-k):0;} static inline int vc(int k){return k>4?BW*(k-4):k<3?BW*(3-k):0;}
static void grp(int t,int g,int s){int*q=d[t]+4*g;for(int i=0;i<4;i++){int*f=&F[q[i]][q[(i+1)&3]];cost-=fc(*f);*f+=s;cost+=fc(*f);
  int*w=&V[q[i]][g];cost-=vc(*w);*w+=s;cost+=vc(*w);
  for(int j=0;j<i;j++){int a=q[i],b=q[j];if(a>b){int z=a;a=b;b=z;}int*m=&M[a][b];cost-=mc(*m);*m+=s;cost+=mc(*m);}}}
static void sw(int t,int i,int j){int q=d[t][i];d[t][i]=d[t][j];d[t][j]=q;}
int main(int c,char**v){s_=atoi(v[1])*2654435761ULL+88172645463325252ULL;for(int i=0;i<20;i++)rn();double tl=atof(v[2]);time_t t0=time(0);long runs=0,hist[16]={0};
 while(time(0)-t0<tl){memset(F,0,sizeof F);memset(M,0,sizeof M);memset(V,0,sizeof V);cost=66*2*SW+36*3*BW;
  for(int t=0;t<B;t++){for(int i=0;i<12;i++)d[t][i]=i;for(int i=11;i>0;i--)sw(t,i,rn()%(i+1));for(int g=0;g<3;g++)grp(t,g,1);}
  int bl=999;double T=1;
  for(long it=0;it<NIT;it++){if(!(it&1023))T=TT*pow(TR,(double)it/NIT);int t=rn()%B,old=cost;
   int whole=!(rn()%8),i,j;if(whole){i=rn()%3;j=rn()%3;}else{i=rn()%12;j=rn()%12;}if(i==j)continue;int gi=whole?i:i>>2,gj=whole?j:j>>2;
   #define DO grp(t,gi,-1);if(gi!=gj)grp(t,gj,-1);if(whole)for(int k=0;k<4;k++)sw(t,4*i+k,4*j+k);else sw(t,i,j);grp(t,gi,1);if(gi!=gj)grp(t,gj,1);
   DO
   if(cost>old&&u01()>=exp((old-cost)/T)){DO}
   if(cost<bl){bl=cost;if(!cost)break;}}
  runs++;hist[bl<15?bl:15]++;
  if(!bl){for(int t=0;t<B;t++)for(int i=0;i<12;i++)printf("%d ",d[t][i]);puts("");fflush(stdout);}
 }
 fprintf(stderr,"runs %ld hist",runs);for(int i=0;i<16;i++)fprintf(stderr," %d:%ld",i,hist[i]);fprintf(stderr,"\n");}

// Local search with no symmetry: 10 blocks x 3 directed 4-cycles on 12 bowlers.
// cost = sum (follows-1)+ * W + sum (meet-3)+^2 *W + (2-meet)+ + couples never following.  usage: sa seed seconds
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define B 10
#ifndef W
#define W 2
#endif
#ifndef TR
#define TR 0.25
#endif
#ifndef TT
#define TT 0.75
#endif
#ifndef TOL
#define TOL 8
#endif
#ifndef NIT
#define NIT 30000000
#endif
static unsigned long long s_; static inline unsigned long long rn(){s_^=s_<<13;s_^=s_>>7;s_^=s_<<17;return s_;}
static double u01(){return (rn()>>11)*(1.0/9007199254740992.0);}
static int d[B][12],F[12][12],M[12][12];
static inline int fc(int k){return k>1?(k-1):0;} static inline int mc(int k){return k>3?(k-3):0;}
static int cost;
static inline void addF(int a,int b,int s){cost-=fc(F[a][b]);int o=F[a][b]+F[b][a]==0;F[a][b]+=s;int n=F[a][b]+F[b][a]==0;cost+=fc(F[a][b]);(void)n;(void)o;}
static inline void addM(int a,int b,int s){if(a>b){int t=a;a=b;b=t;}cost-=mc(M[a][b]);M[a][b]+=s;cost+=mc(M[a][b]);}
static void grp(int*q,int s){for(int i=0;i<4;i++){addF(q[i],q[(i+1)&3],s);for(int j=0;j<i;j++)addM(q[i],q[j],s);}}
int main(int c,char**v){s_=atoi(v[1])*2654435761ULL+88172645463325252ULL;for(int i=0;i<20;i++)rn();double tl=atof(v[2]);time_t t0=time(0);int bb=999;long runs=0,hist[12]={0};
 FILE*f=fopen(v[3],"r");static int S[2000][120];int nS=0,z;while(nS<2000&&fscanf(f,"%d :",&z)==1){for(int i=0;i<120;i++)if(fscanf(f,"%d",&S[nS][i])!=1)return 1;nS++;}
 while(time(0)-t0<tl){memset(F,0,sizeof F);memset(M,0,sizeof M);cost=0;int w=rn()%nS;for(int t=0;t<B;t++){memcpy(d[t],S[w]+12*t,48);for(int g=0;g<3;g++)grp(d[t]+4*g,1);}
  long N=NIT;int bl=999;double T=1;
  for(long it=0;it<N;it++){if(!(it&1023))T=TT;int t=rn()%B,i=rn()%12,j=rn()%12;if(i==j)continue;int gi=i>>2,gj=j>>2,old=cost;
   grp(d[t]+4*gi,-1);if(gi!=gj)grp(d[t]+4*gj,-1);int q=d[t][i];d[t][i]=d[t][j];d[t][j]=q;grp(d[t]+4*gi,1);if(gi!=gj)grp(d[t]+4*gj,1);
   if(cost>old&&u01()>=exp((old-cost)/T)){grp(d[t]+4*gi,-1);if(gi!=gj)grp(d[t]+4*gj,-1);q=d[t][i];d[t][i]=d[t][j];d[t][j]=q;grp(d[t]+4*gi,1);if(gi!=gj)grp(d[t]+4*gj,1);}
   if(cost<old||it==0){if(cost<bl)bl=cost;if(!cost){int so=0;for(int a=0;a<12;a++)for(int b=0;b<a;b++){int m=M[b][a];so+=(m<2?100*(2-m):0)+(F[a][b]+F[b][a]==0);}printf("%d : ",so);for(int t=0;t<B;t++)for(int i=0;i<12;i++)printf("%d ",d[t][i]);puts("");fflush(stdout);}}
   if(cost<=TOL&&cost<old){int h=0;for(int a=0;a<12;a++)for(int b=0;b<12;b++){if(F[a][b]>1)h=1;if(a<b&&M[a][b]>3)h=1;}if(!h){printf("%d : ",cost);for(int t=0;t<B;t++)for(int i=0;i<12;i++)printf("%d ",d[t][i]);puts("");fflush(stdout);}}}
  runs++;hist[bl<11?bl:11]++;if(bl<bb){bb=bl;fprintf(stderr,"best %d at %lds run %ld\n",bb,(long)(time(0)-t0),runs);}
 }
 fprintf(stderr,"runs %ld hist",runs);for(int i=0;i<12;i++)fprintf(stderr," %d:%ld",i,hist[i]);fprintf(stderr,"\n");}

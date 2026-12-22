/* Lanes for fixed weekly groups by parallel tempering; same cost and move as lanesa.c, K copies at fixed temperatures that trade places.
   stdin as lanesa. usage: pt seed cpu_seconds Tlow Thigh K solutions_wanted keep(print states of cost <= keep, once per visit to a new low) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
static uint64_t s;static inline uint64_t rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static int v,n,R,k[20][16],g[20][16][4];typedef struct{int at[20][16];int8_t c[16][64];int cost,low,nv;int16_t vl[640],vp[16][64];}S;static S r[24];
static const int8_t up[16]={-1,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14},dn[16]={0,1,0,-1,-2,-3,-4,-5,-6,-7,-8,-9,-10,-11,-12,-13};
static inline void fix(S*q,int l,int p){int x=q->c[l][p],bad=x==0||x>2,at=q->vp[l][p];
 if(bad&&at<0){q->vp[l][p]=q->nv;q->vl[q->nv++]=l<<6|p;}else if(!bad&&at>=0){int o=q->vl[--q->nv];q->vl[at]=o;q->vp[o>>6][o&63]=at;q->vp[l][p]=-1;}}
static int where[20][64]; /* group of bowler p in week w */
static void out(S*q){printf("SOL");for(int w=0;w<R;w++){printf(" |");for(int l=0;l<n;l++)printf(" %d",q->at[w][l]);}puts("");fflush(stdout);}
int main(int ac,char**av){s=atol(av[1])*0x9E3779B97F4A7C15ULL+77;double lim=atof(av[2]),T0=atof(av[3]),T1=atof(av[4]);int K=atoi(av[5]),want=atoi(av[6]),keep=atoi(av[7]),sols=0;for(int i=0;i<20;i++)rn();
 scanf("%d%d%d",&v,&n,&R);for(int w=0;w<R;w++)for(int l=0;l<n;l++){scanf("%d",&k[w][l]);for(int i=0;i<k[w][l];i++)scanf("%d",&g[w][l][i]);}
 double T[24];static uint32_t thr[24][64];static long H[24][64],sw[24],visits[8];int id[24];
 for(int z=0;z<K;z++){id[z]=z;T[z]=T0*pow(T1/T0,(double)z/(K-1));for(int d=0;d<64;d++)thr[z][d]=(uint32_t)(4294967295.0*exp(-d/T[z]));
  S*q=r+z;for(int w=0;w<R;w++){for(int l=0;l<n;l++)q->at[w][l]=l;for(int l=n-1;l;l--){int j=rn()%(l+1),t=q->at[w][l];q->at[w][l]=q->at[w][j];q->at[w][j]=t;}
   for(int l=0;l<n;l++){int b=q->at[w][l];for(int i=0;i<k[w][b];i++)q->c[l][g[w][b][i]]++;}}
  for(int l=0;l<n;l++)for(int p=1;p<=v;p++){int x=q->c[l][p];q->cost+=x?x>2?(x-2)*(x-1)/2:0:1;}q->low=99;memset(q->vp,-1,sizeof q->vp);for(int l=0;l<n;l++)for(int p=1;p<=v;p++)fix(q,l,p);}
 uint32_t foc=(uint32_t)(65536*atof(av[8]));for(int w=0;w<R;w++)for(int l=0;l<n;l++)for(int i=0;i<k[w][l];i++)where[w][g[w][l][i]]=l;
 long round=0;clock_t t0=clock();const int M=40000;
 for(;;round++){if((round&255)==0&&(clock()-t0)/(double)CLOCKS_PER_SEC>lim)break;
  for(int z=0;z<K;z++){S*q=r+id[z];int cost=q->cost;uint32_t*th=thr[z];
   for(int it=0;it<M;it++){uint64_t e=rn();int w=(uint32_t)(e&0xffff)*R>>16,a=(uint32_t)(e>>16&0xffff)*n>>16,b=(uint32_t)(e>>32&0xffff)*(n-1)>>16;if(b>=a)b++;
    if(q->nv&&(uint32_t)(e>>48)<foc){uint64_t f=rn();int o=q->vl[(f&0xffff)*q->nv>>16],l=o>>6,p=o&63;w=(f>>16&0xffff)*R>>16;
     int grp=where[w][p],cur=0;while(q->at[w][cur]!=grp)cur++;if(!q->c[l][p]){a=cur;b=l;}else{if(cur!=l)continue;a=l;b=(uint32_t)(f>>32&0xffff)*(n-1)>>16;if(b>=a)b++;}}
    int x=q->at[w][a],y=q->at[w][b],d=0;int8_t*A=q->c[a],*B=q->c[b];int*gx=g[w][x],*gy=g[w][y];
    for(int i=0;i<k[w][x];i++)d+=dn[A[gx[i]]]+up[B[gx[i]]];for(int i=0;i<k[w][y];i++)d+=dn[B[gy[i]]]+up[A[gy[i]]];
    if(d<=0||(uint32_t)(rn()>>32)<th[d>63?63:d]){cost+=d;q->at[w][a]=y;q->at[w][b]=x;for(int i=0;i<k[w][x];i++){A[gx[i]]--;B[gx[i]]++;}for(int i=0;i<k[w][y];i++){B[gy[i]]--;A[gy[i]]++;}
     for(int i=0;i<k[w][x];i++){fix(q,a,gx[i]);fix(q,b,gx[i]);}for(int i=0;i<k[w][y];i++){fix(q,a,gy[i]);fix(q,b,gy[i]);}
     if(cost<q->low){q->low=cost;if(cost<8)visits[cost]++;if(cost<=keep){fprintf(stderr,"cost %d at T %.3f, %.0fs, %.2fG moves\n",cost,T[z],(clock()-t0)/(double)CLOCKS_PER_SEC,round*(double)M*K/1e9);out(q);if(!cost&&++sols>=want)goto end;}}}}
   q->cost=cost;H[z][cost<63?cost:63]++;if(cost>=q->low+8)q->low=99; /* climbed out: the next low counts as a new visit */}
  for(int z=round&1;z+1<K;z+=2){double x=(1/T[z]-1/T[z+1])*(r[id[z]].cost-r[id[z+1]].cost);if(x>=0||(rn()>>32)<4294967296.0*exp(x)){int t=id[z];id[z]=id[z+1];id[z+1]=t;sw[z]++;}}}
end:fprintf(stderr,"%.1fG moves, %.0f cpu s; separate visits to cost 0..7:",round*(double)M*K/1e9,(clock()-t0)/(double)CLOCKS_PER_SEC);for(int i=0;i<8;i++)fprintf(stderr," %ld",visits[i]);
 fprintf(stderr,"\nT:swap rate:mean cost");for(int z=0;z<K;z++){double m=0;for(int i=0;i<64;i++)m+=i*(double)H[z][i];fprintf(stderr," %.3f:%.2f:%.1f",T[z],2.0*sw[z]/(round+1),m/(round+1));}fprintf(stderr,"\n");}

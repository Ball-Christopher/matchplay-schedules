/* Exact lane question for the 25-bowler groups on 8 lane pairs, settled completely.
   A lane's season is one group a week (a week of 7 groups may leave it empty) seeing every bowler once or twice, except the bowlers excused.
   Lists all such lane seasons, then covers the 75 groups with 8 disjoint ones.
   stdin: R, then per week: count, groups "k p.."; arg1 = bitmask of excused bowlers (0 = exact), arg2 = max solutions */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 U;
static int R,gn[12],id[12][9],ng,sfx1[12];static uint32_t gm[80],ex,FULL=(1<<25)-1;static U*col;static long nc,cap;static int emp[12];
static void rec(int w,uint32_t o,uint32_t t,U s){
  /* bowlers still unseen must fit: each remaining week shows at most 4 */
  if(__builtin_popcount(FULL&~(o|ex))>4*(R-w))return;
  if(w==R){if((o|ex)==FULL){if(nc==cap)col=realloc(col,(cap=cap*2+1000)*sizeof(U));col[nc++]=s;}return;}
  for(int i=0;i<gn[w];i++){uint32_t m=gm[id[w][i]];if(m&t&~ex)continue;rec(w+1,o|m,t|(o&m),s|(U)1<<id[w][i]);}
  if(gn[w]==7)rec(w+1,o,t,s);}
static long sols,nodes,lim=1;static U ch[8];
static void cov(int d,U u,U*L,long n){nodes++;if(d==8){U all=((U)1<<ng)-1;if(u==all){sols++;printf("lanes");for(int i=0;i<8;i++){printf(" |");for(int g=0;g<ng;g++)if(ch[i]>>g&1)printf(" %d",g);}puts("");}return;}
  /* week 1 has 8 groups: lane d takes its d-th group */
  U bit=(U)1<<id[0][d];U*K=malloc((n+1)*sizeof(U));
  for(long i=0;i<n&&sols<lim;i++)if(L[i]&bit){long m=0;for(long j=0;j<n;j++)if(!(L[j]&L[i]))K[m++]=L[j];ch[d]=L[i];cov(d+1,u|L[i],K,m);}free(K);}
int main(int c,char**v){ex=strtoul(v[1],0,0);if(c>2)lim=atol(v[2]);scanf("%d",&R);for(int w=0;w<R;w++){scanf("%d",gn+w);for(int i=0;i<gn[w];i++){int k,p;scanf("%d",&k);id[w][i]=ng;while(k--){scanf("%d",&p);gm[ng]|=1u<<(p-1);}ng++;}}
  rec(0,0,0,0);printf("excused %x: %ld lane seasons\n",ex,nc);fflush(stdout);cov(0,0,col,nc);printf("solutions %ld nodes %ld\n",sols,nodes);}

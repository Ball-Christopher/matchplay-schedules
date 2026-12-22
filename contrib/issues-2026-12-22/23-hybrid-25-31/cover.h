/* exact cover on up to 192 items; shared by exh25z5.c and exh25z3.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct{uint64_t w[3];}M;
typedef struct{M m;int sl,n,p[4];}Opt;           /* items covered, week slot, points */
static inline int hit(const M*a,const M*b){return ((a->w[0]&b->w[0])|(a->w[1]&b->w[1])|(a->w[2]&b->w[2]))!=0;}
static inline M orr(M a,M b){for(int i=0;i<3;i++)a.w[i]|=b.w[i];return a;}
static inline int has(const M*a,int i){return a->w[i>>6]>>(i&63)&1;}
static inline void set(M*a,int i){a->w[i>>6]|=1ULL<<(i&63);}
static int NI;static M ALL;static long nodes,leaves,sols;static int deepest;
static const Opt*sel[40];static int nsel;
static void found(void);
/* cover everything left with trios from list L */
static void trio(M U,const Opt**L,int n){nodes++;
  if(U.w[0]==ALL.w[0]&&U.w[1]==ALL.w[1]&&U.w[2]==ALL.w[2]){sols++;found();return;}
  if(nsel>deepest)deepest=nsel;
  M o={{0,0,0}},o2={{0,0,0}};for(int i=0;i<n;i++)for(int k=0;k<3;k++){o2.w[k]|=o.w[k]&L[i]->m.w[k];o.w[k]|=L[i]->m.w[k];}
  int it=-1,one=0;for(int k=0;k<3;k++){uint64_t need=ALL.w[k]&~U.w[k];if(need&~o.w[k])return;uint64_t s=need&~o2.w[k];if(s&&!one){one=1;it=64*k+__builtin_ctzll(s);}}
  if(!one){static __thread int c[192];memset(c,0,sizeof c);for(int i=0;i<n;i++)for(int k=0;k<3;k++)for(uint64_t x=L[i]->m.w[k];x;x&=x-1)c[64*k+__builtin_ctzll(x)]++;
    int b=1<<30;for(int i=0;i<NI;i++)if(has(&ALL,i)&&!has(&U,i)&&c[i]<b){b=c[i];it=i;}}
  const Opt*K[n+1];
  for(int i=0;i<n;i++)if(has(&L[i]->m,it)){int m=0;for(int j=0;j<n;j++)if(!hit(&L[j]->m,&L[i]->m))K[m++]=L[j];
    sel[nsel++]=L[i];trio(orr(U,L[i]->m),K,m);nsel--;}}

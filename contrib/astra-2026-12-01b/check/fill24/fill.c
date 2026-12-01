/* Independent check. For each case (3 fixed clash-free fours weeks on 24 bowlers):
   - enumerate all unordered sets of 3 new fours weeks keeping the 6 weeks clash-free (six-week packings)
   - (B) for each, count triangle factors (trio weeks) in the 5-regular leave, and edge-disjoint pairs of them
   - (A) for each, extend by a 4th new week (new weeks ordered by player 0's group mask, so every
         7-week packing is counted once), check the 2-regular leave: all even cycles?
   Input lines: tag then 72 ints (0-based players, 3 weeks x 6 groups x 4). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef unsigned int u32;
#define N 24
#define FULL ((1u<<N)-1)
static u32 al[N];               /* al[i]: partners i has NOT met yet */
static long n6, n7, n7even, ntri, ntri2, ncase_trio_first;
static int odd7_all_triangles;   /* count of 7-packings whose leave is 8 triangles */
static int ctz(u32 x){return __builtin_ctz(x);}
static int pc(u32 x){return __builtin_popcount(x);}

static void meet(u32 g, int on){ /* toggle couples of group g */
  for(u32 a=g;a;a&=a-1){int i=ctz(a); u32 o=g&~(1u<<i); if(on) al[i]&=~o; else al[i]|=o;}
}
/* enumerate a full week by exact cover; callback on completion */
static void (*week_cb)(void);
static u32 lo0;  /* player 0's group must be > lo0 */
static void week_rec(u32 rem, u32 *gs, int k){
  if(!rem){ week_cb(); return; }
  int p=ctz(rem); u32 c=al[p]&rem&~(1u<<p);
  for(u32 A=c;A;A&=A-1){int a=ctz(A); u32 cb=c&al[a]&~((2u<<a)-1);
    for(u32 B=cb;B;B&=B-1){int b=ctz(B); u32 cc=cb&al[b]&~((2u<<b)-1);
      for(u32 C=cc;C;C&=C-1){int d=ctz(C);
        u32 g=(1u<<p)|(1u<<a)|(1u<<b)|(1u<<d);
        if(k==0 && g<=lo0) continue;
        gs[k]=g; meet(g,1); week_rec(rem&~g,gs,k+1); meet(g,0);
      }}}
}
/* depth handling */
static int depth, target; static u32 wk[8][6]; static u32 p0g[8];
static void leave_check6(void);
static void leave_check7(void);
static void on_week(void){
  /* weeks are found in on_week with groups already applied to al (meet called during recursion) */
  int d=depth;
  p0g[d]=wk[d][0];
  if(d+1==3){ /* six-week packing complete */
    n6++; leave_check6();
    /* (A): fourth new week */
    u32 save=lo0; lo0=p0g[d]; depth=3; week_cb=on_week;
    { u32 gs[6]; (void)gs; week_rec(FULL,wk[3],0); }
    lo0=save; depth=d; return;
  }
  if(d+1==4){ n7++; leave_check7(); return; }
  u32 save=lo0; lo0=p0g[d]; depth=d+1;
  week_rec(FULL,wk[d+1],0);
  lo0=save; depth=d;
}
/* triangle factors of the leave */
#define MAXF 100000
static u32 F[MAXF][N]; static int nf;
static u32 cur[N];
static void tri_rec(u32 rem){
  if(!rem){ if(nf<MAXF) memcpy(F[nf],cur,sizeof cur); nf++; return; }
  int p=ctz(rem); u32 c=al[p]&rem&~(1u<<p);
  for(u32 A=c;A;A&=A-1){int a=ctz(A); u32 cb=c&al[a]&~((2u<<a)-1);
    for(u32 B=cb;B;B&=B-1){int b=ctz(B);
      cur[p]=(1u<<a)|(1u<<b); cur[a]=(1u<<p)|(1u<<b); cur[b]=(1u<<p)|(1u<<a);
      tri_rec(rem&~((1u<<p)|(1u<<a)|(1u<<b)));
    }}
}
static void leave_check6(void){
  for(int i=0;i<N;i++) if(pc(al[i])!=5){fprintf(stderr,"leave not 5-regular\n");exit(1);}
  nf=0; tri_rec(FULL); if(nf>MAXF){fprintf(stderr,"MAXF\n");exit(1);}
  ntri+=nf;
  for(int x=0;x<nf;x++) for(int y=x+1;y<nf;y++){
    int ok=1; for(int i=0;i<N&&ok;i++) if(F[x][i]&F[y][i]) ok=0;
    if(ok){ ntri2++;
      for(int i=0;i<N;i++) if(pc(al[i]&~F[x][i]&~F[y][i])!=1){fprintf(stderr,"remainder not matching\n");exit(1);} }
  }
}
static void leave_check7(void){
  for(int i=0;i<N;i++) if(pc(al[i])!=2){fprintf(stderr,"leave not 2-regular\n");exit(1);}
  u32 seen=0; int alleven=1, alltri=1;
  for(int s=0;s<N;s++) if(!(seen>>s&1)){
    int len=0, prev=-1, v=s;
    do{ seen|=1u<<v; len++; u32 nb=al[v]; int a=ctz(nb), b=31-__builtin_clz(nb);
        int nx=(a==prev)?b:a; prev=v; v=nx; }while(v!=s);
    if(len&1) alleven=0; if(len!=3) alltri=0;
  }
  if(alleven) n7even++; if(alltri) odd7_all_triangles++;
}
int main(int argc,char**argv){
  char tag[64]; int x[72];
  while(scanf("%63s",tag)==1){
    int nw=0; /* read until newline: support 72 or 168 ints */
    int v[168]; int c;
    while(nw<168 && scanf("%d",&v[nw])==1){ nw++; c=getchar(); if(c=='\n'||c==EOF) break; ungetc(c,stdin);}
    for(int i=0;i<N;i++) al[i]=FULL&~(1u<<i);
    int nweeks=nw/24;
    for(int w=0;w<nweeks;w++){ u32 seenp=0;
      for(int g=0;g<6;g++){ u32 m=0; for(int j=0;j<4;j++) m|=1u<<v[w*24+g*4+j];
        for(u32 a=m;a;a&=a-1){int i=ctz(a); if((al[i]&m&~(1u<<i))!=(m&~(1u<<i))){fprintf(stderr,"%s: clash in input\n",tag);exit(1);}}
        meet(m,1); seenp|=m; }
      if(seenp!=FULL){fprintf(stderr,"bad week\n");exit(1);} }
    clock_t t0=clock();
    if(nweeks==7){ /* sanity: leave of a full 7-week packing */
      n7=n7even=0; odd7_all_triangles=0; leave_check7();
      printf("%s leave: all-even=%ld all-triangles=%d\n",tag,n7even,odd7_all_triangles); continue; }
    if(nweeks!=3){fprintf(stderr,"need 3 weeks\n");exit(1);}
    n6=n7=n7even=ntri=ntri2=0; odd7_all_triangles=0;
    depth=0; lo0=0; week_cb=on_week; week_rec(FULL,wk[0],0);
    printf("%s six=%ld trioA=%ld trioPairs=%ld seven=%ld sevenEven=%ld sevenAllTri=%d  %.2fs\n",
      tag,n6,ntri,ntri2,n7,n7even,odd7_all_triangles,(double)(clock()-t0)/CLOCKS_PER_SEC);
    fflush(stdout);
  }
  return 0;
}

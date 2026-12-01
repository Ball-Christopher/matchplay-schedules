/* Count clash-free third fours weeks given two clash-free weeks of each of the 4 types.
   Week 1: groups G_i = {4i..4i+3}. Week 2 from a 6x6 0/1 matrix M (4 ones per row/col,
   complement = 2-regular with given cycle type): bowler in row i, col j -> week-2 group j. */
#include <stdio.h>
#include <time.h>
typedef unsigned int u32;
#define N 24
static u32 al[N]; static long cnt;
static void rec(u32 rem){
  if(!rem){cnt++;return;}
  int p=__builtin_ctz(rem); u32 c=al[p]&rem&~(1u<<p);
  for(u32 A=c;A;A&=A-1){int a=__builtin_ctz(A); u32 cb=c&al[a]&~((2u<<a)-1);
    for(u32 B=cb;B;B&=B-1){int b=__builtin_ctz(B); u32 cc=cb&al[b]&~((2u<<b)-1);
      for(u32 C=cc;C;C&=C-1){int d=__builtin_ctz(C); rec(rem&~((1u<<p)|(1u<<a)|(1u<<b)|(1u<<d)));}}}
}
static void meet(u32 g){for(u32 a=g;a;a&=a-1){int i=__builtin_ctz(a); al[i]&=~(g&~(1u<<i));}}
int main(void){
  const char *name[4]={"12","8+4","6+6","4+4+4"};
  int cyc[4][4]={{12,0},{8,4},{6,6},{4,4,4}};
  for(int t=0;t<4;t++){
    int Z[6][6]={{0}}; /* complement edges: cycles r0 c0 r1 c1 ... on consecutive rows/cols */
    int base=0;
    for(int k=0;k<4&&cyc[t][k];k++){ int h=cyc[t][k]/2; /* h rows, h cols */
      for(int s=0;s<h;s++){ Z[base+s][base+s]=1; Z[base+(s+1)%h][base+s]=1; }
      base+=h; }
    /* verify complement 2-regular and cycle type */
    u32 w2[6]={0}; int next[6]={0};
    for(int i=0;i<6;i++){int r=0,c=0; for(int j=0;j<6;j++){r+=Z[i][j];c+=Z[j][i];} if(r!=2||c!=2){printf("bad\n");return 1;}}
    for(int i=0;i<6;i++) for(int j=0;j<6;j++) if(!Z[i][j]){ int b=4*i+next[i]++; w2[j]|=1u<<b; }
    /* cycle type of complement, recomputed */
    int seenr=0, seenc=0; printf("type %-6s complement cycles:",name[t]);
    for(int s=0;s<6;s++) if(!(seenr>>s&1)){ int len=0,r=s,pc=-1;
      do{ seenr|=1<<r; int c=-1; for(int j=0;j<6;j++) if(Z[r][j]&&j!=pc){c=j;break;}
          seenc|=1<<c; len+=2; int r2=-1; for(int i=0;i<6;i++) if(Z[i][c]&&i!=r){r2=i;break;}
          pc=c; r=r2; }while(r!=s);
      printf(" %d",len); }
    for(int i=0;i<N;i++) al[i]=((1u<<N)-1)&~(1u<<i);
    for(int i=0;i<6;i++){ meet(0xFu<<(4*i)); if(__builtin_popcount(w2[i])!=4){printf("bad w2\n");return 1;} }
    for(int j=0;j<6;j++){ for(int i=0;i<6;i++) if(__builtin_popcount(w2[j]&(0xFu<<(4*i)))>1){printf("clash\n");return 1;} meet(w2[j]); }
    clock_t t0=clock(); cnt=0; rec((1u<<N)-1);
    printf("  third weeks = %ld  (%.2fs)\n",cnt,(double)(clock()-t0)/CLOCKS_PER_SEC); fflush(stdout);
  }
  return 0;
}

/* Independent check, word form, for 3 lane pairs x 5 bowlers x 10 blocks (15 bowlers).
   A bowler's draw is a word of 10 lane labels (0-2) with counts {4,3,3} (lane balance).
   Couples meet at most CAP times <=> two words agree in at most CAP positions.
   Each block has 5 bowlers per lane <=> each (position,label) cell is used by exactly 5 words.
   Symmetry: blocks and lane labels can be permuted, so one word is 0000111222.
   Search: exact cover with capacity 5, branching on the cell with least spare. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define L 10
#define MAXW 12600
#define NB ((MAXW+63)/64)
typedef struct{uint64_t b[NB];} set;
int nw=0, word[MAXW][L], CAP; set compat[MAXW], incell[L][3];
long long nodes=0, sols=0; int stopfirst, chosen[15];
static int pc_and(const set*a,const set*b){int c=0;for(int i=0;i<NB;i++)c+=__builtin_popcountll(a->b[i]&b->b[i]);return c;}
void dfs(set cand,int need[L][3],int k){
  nodes++;
  if(k==15){sols++; if(stopfirst){for(int i=0;i<15;i++){for(int j=0;j<L;j++)printf("%d",word[chosen[i]][j]);printf("\n");}exit(0);} return;}
  for(int t=0;t<3;t++){int ns=0;for(int c=0;c<L;c++)ns+=need[c][t]; if(ns<3*(15-k)) return;}
  int bc=-1,bs=-1,best=1<<30;
  for(int c=0;c<L;c++)for(int s=0;s<3;s++) if(need[c][s]>0){
    int spare=pc_and(&cand,&incell[c][s])-need[c][s];
    if(spare<0) return;
    if(spare<best){best=spare;bc=c;bs=s;}
  }
  if(bc<0) return;
  set opts; for(int i=0;i<NB;i++)opts.b[i]=cand.b[i]&incell[bc][bs].b[i];
  for(int i=0;i<NB;i++) while(opts.b[i]){
    int x=i*64+__builtin_ctzll(opts.b[i]); opts.b[i]&=opts.b[i]-1;
    set nc; for(int j=0;j<NB;j++) nc.b[j]=cand.b[j]&compat[x].b[j];
    for(int c=0;c<L;c++){ need[c][word[x][c]]--; if(need[c][word[x][c]]==0) for(int j=0;j<NB;j++) nc.b[j]&=~incell[c][word[x][c]].b[j]; }
    chosen[k]=x; dfs(nc,need,k+1);
    for(int c=0;c<L;c++) need[c][word[x][c]]++;
    cand.b[x/64]&=~(1ULL<<(x%64));
  }
}
int main(int argc,char**argv){
  CAP=atoi(argv[1]); stopfirst=argc>2;
  int w[L];
  for(int code=0;code<59049;code++){int t=code,cnt[3]={0};for(int j=0;j<L;j++){w[j]=t%3;t/=3;cnt[w[j]]++;}
    int four=0,ok=1;for(int s=0;s<3;s++){if(cnt[s]<3||cnt[s]>4)ok=0;if(cnt[s]==4)four++;} if(!ok||four!=1)continue;
    memcpy(word[nw++],w,sizeof w);}
  int seed=-1;
  for(int i=0;i<nw;i++){ int s=1; for(int c=0;c<L;c++) if(word[i][c]!=(c<4?0:c<7?1:2)) s=0; if(s) seed=i;
    for(int c=0;c<L;c++) incell[c][word[i][c]].b[i/64]|=1ULL<<(i%64);
    for(int j=0;j<nw;j++){int a=0;for(int c=0;c<L;c++)a+=word[i][c]==word[j][c]; if(i!=j&&a<=CAP) compat[i].b[j/64]|=1ULL<<(j%64);}}
  int need[L][3]; for(int c=0;c<L;c++)for(int s=0;s<3;s++)need[c][s]=5;
  for(int c=0;c<L;c++) need[c][word[seed][c]]--;
  chosen[0]=seed;
  dfs(compat[seed],need,1);
  printf("words %d; cap %d: solutions %lld, nodes %lld\n",nw,CAP,sols,nodes);
}

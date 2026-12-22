/* Second complete search, sharing nothing with exact.py. A bowler is a word (pair in each block). Pick a set of M*K words,
   every two compatible (meetings within lo..hi, sharing <= t), each pair holding K bowlers in every block, repeats <= rep.
   With B <= M the first word is 0123.. after renaming the pairs.
   usage: dfs M K B t lo hi rep [gap [lmin lmax]]     gap: largest takeover gap allowed (99 if left out);
   lmin, lmax: fewest and most bowlers on both of any two pairs (B < M only)
   Two bowlers with the same word are not allowed, so hi must be below B. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long L;
static int M,K,B,T,lo,hi,rep,n,W,G=99,w[16384][8],nw,ch[60],cnt[8][10];static L ok[16384][256],nodes,has[8][10][256];
static unsigned char cost[16384][16384];
static int U(int*a,int*b,int*m){int u=0,g=0;*m=0;for(int i=0;i<B;i++)for(int j=0;j<B;j++)if(a[i]==b[j]){if(i==j)++*m;else{u++;g+=i>j?1:-1;}}return abs(g)>G?999:u;}
static int l0=-1,l1=99,co[10][10];
static int lnk(int x,int s){int bad=0;for(int a=0;a<B;a++)for(int b=0;b<a;b++){int p=w[x][a],q=w[x][b],v;if(p<q){v=p;p=q;q=v;}v=co[p][q]+=s;if(v>l1)bad=1;}return bad;}
static int dfs(int d,const L*c,int r){nodes++;if(l0>0){int z=0;for(int p=0;p<M;p++)for(int q=0;q<p;q++)if(co[p][q]<l0)z+=l0-co[p][q];if(z>(n-d)*B*(B-1)/2)return 0;}if(d==n)return 1;
  /* branch on the open place (block, pair) with the fewest spare candidates; a candidate that has been tried is then left out */
  int bb=0,bp=0,bs=1<<30;for(int b=0;b<B;b++)for(int p=0;p<M;p++){int need=K-cnt[b][p];if(need<=0)continue;int s=0;for(int i=0;i<nw&&s<need+bs;i++)s+=__builtin_popcountll(c[i]&has[b][p][i]);if(s<need)return 0;if(s-need<bs){bs=s-need;bb=b;bp=p;}}
  L e_[256];memcpy(e_,c,nw*8);int left=bs+1;               /* after bs+1 failures too few are left */
  for(int i=0;i<nw&&left;i++)for(L z=d?c[i]&has[bb][bp][i]:c[i]&has[0][0][i];z&&left;z&=z-1){int x=i*64+__builtin_ctzll(z);int q=r;for(int e=0;e<d;e++)q+=cost[ch[e]][x];e_[i]&=~(1ULL<<(x%64));left-=d>0;if(q>rep)continue;
    L k[256];for(int j=0;j<nw;j++)k[j]=e_[j]&ok[x][j];
    for(int b=0;b<B;b++)if(++cnt[b][w[x][b]]==K)for(int j=0;j<nw;j++)k[j]&=~has[b][w[x][b]][j];
    ch[d]=x;int f=0;if(l0>=0){if(!lnk(x,1))f=dfs(d+1,k,q);lnk(x,-1);}else f=dfs(d+1,k,q);for(int b=0;b<B;b++)cnt[b][w[x][b]]--;if(f)return 1;
    if(d==0&&B<=M)return 0;}
  return 0;}
int main(int c,char**v){M=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);T=atoi(v[4]);lo=atoi(v[5]);hi=atoi(v[6]);rep=atoi(v[7]);if(c>8)G=atoi(v[8]);if(c>10){l0=atoi(v[9]);l1=atoi(v[10]);}if(hi>=B)return 3;n=M*K;int tot=1;for(int b=0;b<B;b++)tot*=M;
  for(int i=0;i<tot;i++){int a[8]={0},q=i,h[10]={0},g=1;for(int b=B-1;b>=0;b--){a[b]=q%M;q/=M;h[a[b]]++;}for(int p=0;p<M;p++)if(h[p]<B/M||h[p]>(B+M-1)/M)g=0;if(g){if(W>=16384)return 2;memcpy(w[W++],a,sizeof a);}}
  nw=(W+63)/64;L all[256]={0};
  for(int x=0;x<W;x++){all[x/64]|=1ULL<<x%64;for(int b=0;b<B;b++)has[b][w[x][b]][x/64]|=1ULL<<x%64;for(int y=0;y<W;y++)if(x!=y){int m,u=U(w[x],w[y],&m);cost[x][y]=m>1?m-1:0;if(m>=lo&&m<=hi&&u<=T)ok[x][y/64]|=1ULL<<y%64;}}
  int f=dfs(0,all,0);printf("%dx%d %d blocks sharing <= %d meet %d-%d repeats <= %d gap <= %d links %d-%d: %s, %d words, %llu nodes\n",M,K,B,T,lo,hi,rep,G,l0,l1,f?"FOUND":"none",W,nodes);
  if(f)for(int d=0;d<n;d++){for(int b=0;b<B;b++)putchar('0'+w[ch[d]][b]);putchar(d==n-1?'\n':' ');}}

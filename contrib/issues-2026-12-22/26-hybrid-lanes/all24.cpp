/* Every split of each 4-GDD of type 3^8 (S(2,4,25) minus a bowler) into 8 weeks on 7 lane pairs: six weeks of 6 fours, two of 4 trios + 3 fours.
   usage: all24 pts24 K [node limit] [max splits per design]   K<0: only count. */
#include "col.h"
#include <set>
static vector<uint32_t> g(50);static vector<uint64_t> A,B;static vector<vector<int>> atA(50);
static void par(uint32_t c,uint64_t u,int lo,int hi,vector<uint64_t>&out,int trios){if(c==(1u<<24)-1){if(trios==0)out.push_back(u);return;}int p=__builtin_ctz(~c);for(int i=0;i<50;i++)if(g[i]>>p&1&&!(g[i]&c)&&(i<42||trios>0))par(c|g[i],u|1ull<<i,lo,hi,out,trios-(i>=42));}
int main(int c,char**a){FILE*f=fopen(a[1],"r");int K=atoi(a[2]);long lim=c>3?atol(a[3]):-1,mx=c>4?atol(a[4]):1L<<60;int d,p,o;long tot=0,un=0;
 while(fscanf(f,"%d %d %d",&d,&p,&o)==3){vector<vector<int>> G(50);for(int i=0;i<50;i++){g[i]=0;int k=i<42?4:3;for(int j=0;j<k;j++){int x;if(fscanf(f,"%d",&x)!=1)return 1;g[i]|=1u<<x;G[i].push_back(x);}}
  A.clear();B.clear();par(0,0,0,0,A,0);par(0,0,0,0,B,4);for(auto&x:atA)x.clear();for(size_t k=0;k<A.size();k++)for(int i=0;i<42;i++)if(A[k]>>i&1)atA[i].push_back(k);
  long n=0,sol=0,imp=0;clock_t t0=clock();const uint64_t F=(1ull<<50)-1;vector<uint64_t> w;
  auto leaf=[&](){n++;if(K<0||n>mx)return;Season s;s.v=24;s.G=7;s.R=8;for(uint64_t x:w){vector<vector<int>> q;for(int i=0;i<50;i++)if(x>>i&1)q.push_back(G[i]);s.w.push_back(q);}ColSolver C;int r=C.solve(s,K,lim);if(r==0)imp++;else if(r<0)un++;else{sol++;if(sol==1){printf("SOLVED K %d design %d point %d order %d\nseason\n24 7 8\n",K,d,p,o);auto L=C.lanes();for(int t=0;t<8;t++){printf("%zu",s.w[t].size());for(size_t i=0;i<s.w[t].size();i++){printf("  %zu",s.w[t][i].size());for(int x:s.w[t][i])printf(" %d",x);}puts("");}printf("lanes");for(auto&l:L){for(int x:l)printf(" %d",x);printf(" /");}puts("");fflush(stdout);}}};
  auto rec=[&](auto&&self,uint64_t u)->void{if(u==F){leaf();return;}int b=-1,bn=1<<30;for(int i=0;i<42;i++)if(!(u>>i&1)){int m=0;for(int k:atA[i])m+=!(A[k]&u);if(m<bn){bn=m;b=i;if(!m)return;}}for(int k:atA[b])if(!(A[k]&u)){w.push_back(A[k]);self(self,u|A[k]);w.pop_back();}};
  for(size_t i=0;i<B.size();i++)if(B[i]>>42&1)for(size_t j=0;j<B.size();j++)if(!(B[i]&B[j])){w={B[i],B[j]};rec(rec,B[i]|B[j]);}
  tot+=n;if(n||K<0)printf("design %d point %d order %d: %zu fours weeks, %zu mixed weeks, %ld splits, solved %ld, impossible %ld, %.1fs\n",d,p,o,A.size(),B.size(),n,sol,imp,(clock()-t0)/1e6),fflush(stdout);}
 printf("total splits %ld, undecided %ld\n",tot,un);}

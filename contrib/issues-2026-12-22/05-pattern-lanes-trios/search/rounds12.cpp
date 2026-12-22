// All one-round schedules for 12 bowlers in patterns of 4+4+3 weeks with no couple twice in a pattern (repeated trios allowed).
// The 3-week pattern comes first.  Any two weeks with no common couple are alike up to renaming, so its first two weeks are fixed;
// its third runs over one choice from each orbit of the 48 symmetries of the first two (rows and columns of a 4 x 4 array minus its diagonal).  Pairs outside it (30) must be met in both 4-week patterns, pairs in it (36) in exactly one.
// usage: rounds12  -> one line per design: "w1 w2 w3 | P1's 4 weeks | P2's 4 weeks" as class numbers, after a table of classes
#include <cstdio>
#include <vector>
#include <algorithm>
#include <array>
#include <functional>
using namespace std; typedef unsigned __int128 M; 
int pc(M x){return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64));}
int main(){ int id[12][12],z=0; for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)id[i][j]=id[j][i]=z++;
  vector<M> C; vector<array<int,12>> G; array<int,12> cur; function<void(int,int,M)> go=[&](int k,int used,M m){ if(k==12){C.push_back(m);G.push_back(cur);return;} int p=0;while(used>>p&1)p++;
    for(int q=p+1;q<12;q++)if(!(used>>q&1))for(int r=q+1;r<12;r++)if(!(used>>r&1)){cur[k]=p;cur[k+1]=q;cur[k+2]=r;go(k+3,used|1<<p|1<<q|1<<r,m|(M)1<<id[p][q]|(M)1<<id[p][r]|(M)1<<id[q][r]);} }; go(0,0,0);
  int N=C.size(); fprintf(stderr,"%d classes\n",N); vector<vector<int>> E(66); for(int i=0;i<N;i++)for(int e=0;e<66;e++)if(C[i]>>e&1)E[e].push_back(i);
  int a=0,b=-1; for(int i=0;i<N&&b<0;i++)if(!(C[i]&C[0]))b=i; M all=((M)1<<66)-1; long total=0; int nw=0;
  // bowler x sits at (trio in week a, trio in week b); no bowler of week a's trio r meets one empty column: relabel columns by it
  int ro[12],co[12],at[4][4]; for(int k=0;k<12;k++)ro[G[a][k]]=k/3; for(int k=0;k<12;k++)co[G[b][k]]=k/3; int hole[4]; for(int r=0;r<4;r++){int s=6;for(int x=0;x<12;x++)if(ro[x]==r)s-=co[x];hole[s]=r;}
  for(int x=0;x<12;x++){co[x]=hole[co[x]];at[ro[x]][co[x]]=x;} vector<char> seen(N,0); int p4[4]={0,1,2,3}; vector<array<int,12>> gp; do for(int f=0;f<2;f++){array<int,12> h;for(int x=0;x<12;x++){int r=p4[ro[x]],c=p4[co[x]];h[x]=f?at[c][r]:at[r][c];}gp.push_back(h);}while(next_permutation(p4,p4+4));
  for(int c=0;c<N;c++){ if((C[c]&(C[a]|C[b])))continue; if(seen[c])continue; int os=0; for(auto&h:gp){M y=0;for(int k=0;k<12;k+=3)for(int i=0;i<3;i++)y|=(M)1<<id[h[G[c][k+i]]][h[G[c][k+(i+1)%3]]]; int j=0;while(C[j]!=y)j++; if((C[j]&(C[a]|C[b])))fprintf(stderr,"BUG\n"); if(!seen[j])os++;seen[j]=1;} nw++; fprintf(stderr,"orbit of %d: ",os); M g=C[a]|C[b]|C[c],R=all&~g; vector<pair<M,array<int,4>>> P; array<int,4> s;
    function<void(int,M)> dfs=[&](int d,M u){ M miss=R&~u; if(d==4){ if(!miss){auto t=s;sort(t.begin(),t.end());P.push_back({u&g,t});} return;} if(pc(miss)>12*(4-d))return;
      if(!miss){ // no missing pair to branch on: any compatible class
        for(int x=0;x<N;x++)if(!(C[x]&u)){s[d]=x;dfs(d+1,u|C[x]);} return;}
      int e=0;while(!(miss>>e&1))e++; for(int x:E[e])if(!(C[x]&u)){s[d]=x;dfs(d+1,u|C[x]);} };
    dfs(0,0); sort(P.begin(),P.end()); P.erase(unique(P.begin(),P.end()),P.end()); long h=0;
    for(size_t i=0;i<P.size();i++)for(size_t j=i;j<P.size();j++)if(!(P[i].first&P[j].first)&&(P[i].first|P[j].first)==g){h++; printf("D %d %d %d",a,b,c);for(int x:P[i].second)printf(" %d",x);for(int x:P[j].second)printf(" %d",x);puts("");}
    total+=h; fprintf(stderr,"third week %d (#%d): %zu possible 4-week patterns, %ld rounds\n",c,nw,P.size(),h); }
  fprintf(stderr,"third weeks %d, rounds %ld\n",nw,total); for(int i=0;i<N;i++){printf("C %d",i);for(int x:G[i])printf(" %d",x);puts("");} }

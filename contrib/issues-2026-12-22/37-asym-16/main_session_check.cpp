// 16 words of length n over 4 lane pairs; each column has each symbol 4 times; every two words agree somewhere.
// Visits per symbol lo..hi. Branch on the slot (column,symbol) with fewest candidates; siblings exclude earlier choices.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <array>
#include <set>
#include <algorithm>
#include <map>
using namespace std; int n,lo,hi; vector<vector<int>> W; vector<vector<uint64_t>> A; int S; long nodes=0; bool found=false; vector<int> pick;
vector<vector<vector<uint64_t>>> M;
void go(vector<uint64_t> C,array<array<int,4>,8> q,int left){
  if(found)return; nodes++; if(!left){found=true;return;}
  for(int c=0;c<n;c++)for(int s=0;s<4;s++)if(!q[c][s])for(int i=0;i<S;i++)C[i]&=~M[c][s][i];
  int bc=-1,bs=-1,b=1e9;
  for(int c=0;c<n;c++)for(int s=0;s<4;s++)if(q[c][s]){int k=0;for(int i=0;i<S;i++)k+=__builtin_popcountll(C[i]&M[c][s][i]);if(k<q[c][s])return;if(k<b)b=k,bc=c,bs=s;}
  for(int i=0;i<S;i++){uint64_t m=C[i]&M[bc][bs][i];while(m){int j=__builtin_ctzll(m);m&=m-1;int w=i*64+j;
    auto D=C;C[i]&=~(1ull<<j);for(int t=0;t<S;t++)D[t]&=A[w][t];auto r=q;for(int c=0;c<n;c++)r[c][W[w][c]]--;
    pick.push_back(w);go(D,r,left-1);if(found)return;pick.pop_back();}}
}
int main(int a,char**v){n=atoi(v[1]);lo=atoi(v[2]);hi=atoi(v[3]);
  int T=1<<(2*n);for(int x=0;x<T;x++){vector<int>w(n);int k[4]={};for(int c=0;c<n;c++)w[c]=(x>>(2*c))&3,k[w[c]]++;bool ok=1;for(int s=0;s<4;s++)ok&=k[s]>=lo&&k[s]<=hi;if(ok)W.push_back(w);}
  int N=W.size();S=(N+63)/64;A.assign(N,vector<uint64_t>(S));M.assign(n,vector<vector<uint64_t>>(4,vector<uint64_t>(S)));
  for(int i=0;i<N;i++){for(int c=0;c<n;c++)M[c][W[i][c]][i/64]|=1ull<<(i%64);for(int j=0;j<N;j++){int g=0;for(int c=0;c<n;c++)g+=W[i][c]==W[j][c];if(g)A[i][j/64]|=1ull<<(j%64);}}
  // Pair orbits under column order and lane-pair renaming, most agreements first. After an orbit is searched
  // without success no solution holds any pair from it, so all its pairs leave the graph.
  auto canon=[&](const vector<int>&a,const vector<int>&b){vector<int>p={0,1,2,3},best;do{vector<int>t(n);for(int c=0;c<n;c++)t[c]=p[a[c]]*4+p[b[c]];sort(t.begin(),t.end());if(best.empty()||t<best)best=t;}while(next_permutation(p.begin(),p.end()));return best;};
  vector<vector<int>> can(N);
  struct O{int ag;vector<int>key;int i,j;};vector<O>os;set<vector<int>>seen;vector<int>rep;set<vector<int>>cls;
  for(int i=0;i<N;i++){int k[4]={};for(int c:W[i])k[c]++;vector<int>key(k,k+4);sort(key.begin(),key.end());if(cls.insert(key).second)rep.push_back(i);}
  auto add=[&](int i,int j){auto k1=canon(W[i],W[j]),k2=canon(W[j],W[i]);auto k=min(k1,k2);if(seen.insert(k).second){int g=0;for(int c=0;c<n;c++)g+=W[i][c]==W[j][c];if(g)os.push_back({g,k,i,j});}};
  for(int i:rep)for(int j=0;j<N;j++)add(i,j);
  sort(os.begin(),os.end(),[](const O&a,const O&b){return a.ag>b.ag;});
  map<vector<int>,int> id;for(size_t t=0;t<os.size();t++)id[os[t].key]=t;
  vector<vector<short>> pid(N,vector<short>(N,-1));for(int i=0;i<N;i++)for(int j=i;j<N;j++)if(A[i][j/64]>>(j%64)&1){auto k=min(canon(W[i],W[j]),canon(W[j],W[i]));pid[i][j]=pid[j][i]=id[k];}
  for(size_t t=0;t<os.size()&&!found;t++){int i=os[t].i,j=os[t].j;array<array<int,4>,8>q;for(auto&r:q)r.fill(4);for(int c=0;c<n;c++)q[c][W[i][c]]--,q[c][W[j][c]]--;
    vector<uint64_t>C=A[i];for(int x=0;x<S;x++)C[x]&=A[j][x];pick={i,j};long b=nodes;go(C,q,14);printf("orbit %zu/%zu agree %d nodes %ld%s\n",t+1,os.size(),os[t].ag,nodes-b,found?" FOUND":"");fflush(stdout);
    for(int x=0;x<N;x++)for(int y=0;y<N;y++)if(pid[x][y]==(int)t)A[x][y/64]&=~(1ull<<(y%64));}
  if(found)for(int p:pick){for(int c:W[p])printf("%d",c+1);printf(" ");}
  printf("\nn=%d visits %d-%d words %d nodes %ld %s\n",n,lo,hi,N,nodes,found?"FOUND":"none, complete");}

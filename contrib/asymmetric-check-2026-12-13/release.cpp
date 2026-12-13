// Release exactly R intact fours (reinstating allowed), repack, then look for disjoint triangles. Independent of pack.cpp.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
#include <atomic>
#include <thread>
#include <mutex>
using namespace std; typedef unsigned long long u64; typedef vector<int> V;
int n,nI,quota,need,tri,R,nA,nP; vector<array<int,4>> I; vector<array<int,2>> A; vector<V> P;
atomic<long long> tested{0},packs{0},surv{0},maxT{0};
struct W{ u64 adj[40]; int cap[40];
  bool triPack(u64 free,int k){ if(!k)return true; if(__builtin_popcountll(free)<3*k)return false; int v=__builtin_ctzll(free); free&=free-1; u64 N=adj[v]&free; for(u64 a=N;a;a&=a-1){int x=__builtin_ctzll(a); for(u64 b=adj[x]&N&~((2ULL<<x)-1);b;b&=b-1){int y=__builtin_ctzll(b); if(triPack(free&~(1ULL<<x)&~(1ULL<<y),k-1))return true;}} return triPack(free,k);}
  void rec(vector<array<int,4>>&L,int k){ if(!k){ packs++; if(!tri||triPack((1ULL<<n)-1,tri)){surv++;} return; }
    if((int)L.size()<k)return; int cnt[40]={0}; u64 nb[40]={0}; for(auto&c:L)for(int x:c){cnt[x]++;for(int y:c)if(y!=x)nb[x]|=1ULL<<y;}
    int tot=0; for(int x=0;x<n;x++)tot+=min(cap[x],min(cnt[x],__builtin_popcountll(nb[x])/3)); if(tot<4*k)return;
    // branch on the first clique: in, then out
    vector<array<int,4>> M; auto c=L[0]; 
    for(int x:c){cap[x]--;for(int y:c)if(x!=y)adj[x]&=~(1ULL<<y);}
    for(size_t i=1;i<L.size();i++){int s=0;bool ok=true;for(int x:L[i]){if(!cap[x])ok=false;for(int y:c)s+=x==y;} if(ok&&s<2)M.push_back(L[i]);}
    rec(M,k-1);
    for(int x:c){cap[x]++;for(int y:c)if(x!=y)adj[x]|=1ULL<<y;}
    M.assign(L.begin()+1,L.end()); rec(M,k); }
  void test(const int*s){ tested++; for(int x=0;x<n;x++){adj[x]=0;cap[x]=quota;} for(auto&e:A){adj[e[0]]|=1ULL<<e[1];adj[e[1]]|=1ULL<<e[0];}
    bool out[200]={0}; for(int i=0;i<R;i++)out[s[i]]=true; for(int i=0;i<nI;i++)for(int x:I[i]){ if(!out[i])cap[x]--; else for(int y:I[i])if(x!=y)adj[x]|=1ULL<<y; }
    for(int x=0;x<n;x++)if(cap[x]<0)return;
    vector<array<int,4>> L; for(int a=0;a<n;a++)if(cap[a])for(u64 m=adj[a]&~((2ULL<<a)-1);m;m&=m-1){int b=__builtin_ctzll(m);if(!cap[b])continue;u64 q=m&(m-1)&adj[b];for(;q;q&=q-1){int c=__builtin_ctzll(q);if(!cap[c])continue;for(u64 r=q&(q-1)&adj[c];r;r&=r-1){int d=__builtin_ctzll(r);if(cap[d])L.push_back({a,b,c,d});}}}
    rec(L,need-(nI-R)); }
};
int main(){ if(scanf("%d%d%d%d%d%d%d%d",&n,&nI,&quota,&need,&tri,&R,&nA,&nP)!=8)return 2; I.resize(nI);A.resize(nA);P.assign(nP,V(nI)); for(auto&b:I)for(int&x:b)scanf("%d",&x); for(auto&e:A)for(int&x:e)scanf("%d",&x); for(auto&p:P)for(int&x:p)scanf("%d",&x);
  vector<vector<u64>> C(nI+1,vector<u64>(R+2,0)); for(int i=0;i<=nI;i++){C[i][0]=1;for(int j=1;j<=R;j++)C[i][j]=i?C[i-1][j-1]+C[i-1][j]:0;}
  auto unrank=[&](u64 r,int*s){int x=nI-1;for(int j=R;j>=1;j--){while(C[x][j]>r)x--;s[j-1]=x;r-=C[x][j];}}; auto rank=[&](int*s){sort(s,s+R);u64 r=0;for(int j=0;j<R;j++)r+=C[s[j]][j+1];return r;};
  u64 N=C[nI][R]; vector<char> seen; vector<u64> reps; if(nP){seen.assign(N,0);vector<u64> q;for(u64 i=0;i<N;i++)if(!seen[i]){reps.push_back(i);seen[i]=1;q={i};while(q.size()){u64 t=q.back();q.pop_back();int s[16],z[16];unrank(t,s);for(auto&p:P){for(int j=0;j<R;j++)z[j]=p[s[j]];u64 k=rank(z);if(!seen[k]){seen[k]=1;q.push_back(k);}}}}}
  u64 M=nP?reps.size():N; atomic<u64> nx{0}; vector<thread> T; for(int t=0;t<16;t++)T.emplace_back([&]{W w;int s[16];for(;;){u64 a=nx.fetch_add(64);if(a>=M)return;for(u64 i=a;i<min(M,a+64);i++){unrank(nP?reps[i]:i,s);w.test(s);}}}); for(auto&t:T)t.join();
  printf("n %d release %d sets %llu tested %lld packings %lld survivors %lld\n",n,R,(unsigned long long)N,(long long)tested,(long long)packs,(long long)surv); }

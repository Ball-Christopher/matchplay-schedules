// Claim 3: for each 8-subset of the 10 SOMA blocks, enumerate all K4-factors of the
// unmet graph G (pairs not met in the kept 8 blocks), then count sets of 2 and of 3
// pairwise edge-disjoint K4-factors. A repeat-free 11-block draw keeping those 8
// blocks exists iff some 3 edge-disjoint K4-factors exist.
#include <cstdio>
#include <cstring>
#include <vector>
#include <array>
#include <chrono>
#include <algorithm>
using namespace std;
typedef unsigned long long u64;
int blk[10][40];
bool adj[40][40]; int eid[40][40]; int nE;
vector<array<int,4>> quads; // all K4 of G
vector<vector<int>> quadsAt; // quads whose min vertex is v
struct BS { u64 w[5]; };
vector<BS> facs; vector<int> cur;
void rec(u64 used){
  if(used==(1ULL<<40)-1){ BS b{}; for(int q:cur) for(int i=0;i<4;i++) for(int j=i+1;j<4;j++){int e=eid[quads[q][i]][quads[q][j]]; b.w[e>>6]|=1ULL<<(e&63);} facs.push_back(b); return; }
  int v=__builtin_ctzll(~used);
  for(int q:quadsAt[v]){ u64 m=0; for(int x:quads[q]) m|=1ULL<<x; if(m&used) continue; cur.push_back(q); rec(used|m); cur.pop_back(); }
}
static inline bool disj(const BS&a,const BS&b){ for(int i=0;i<5;i++) if(a.w[i]&b.w[i]) return false; return true; }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); for(int b=0;b<10;b++) for(int i=0;i<40;i++) fscanf(f,"%d",&blk[b][i]);
  long long totF=0, totPairs=0, totTriples=0;
  for(int d1=0;d1<10;d1++) for(int d2=d1+1;d2<10;d2++){
    auto t0=chrono::steady_clock::now();
    memset(adj,1,sizeof adj); for(int i=0;i<40;i++) adj[i][i]=0;
    for(int b=0;b<10;b++){ if(b==d1||b==d2) continue; for(int g=0;g<10;g++) for(int i=0;i<4;i++) for(int j=0;j<4;j++) if(i!=j) adj[blk[b][4*g+i]][blk[b][4*g+j]]=0; }
    nE=0; for(int i=0;i<40;i++) for(int j=i+1;j<40;j++) if(adj[i][j]) eid[i][j]=eid[j][i]=nE++;
    quads.clear(); quadsAt.assign(40,{});
    for(int a=0;a<40;a++) for(int b=a+1;b<40;b++) if(adj[a][b]) for(int c=b+1;c<40;c++) if(adj[a][c]&&adj[b][c]) for(int d=c+1;d<40;d++) if(adj[a][d]&&adj[b][d]&&adj[c][d]){ quadsAt[a].push_back(quads.size()); quads.push_back({a,b,c,d}); }
    facs.clear(); rec(0);
    // control: the two dropped blocks must appear among the factors
    auto findBlock=[&](int b){ BS x{}; for(int g=0;g<10;g++) for(int i=0;i<4;i++) for(int j=i+1;j<4;j++){int e=eid[blk[b][4*g+i]][blk[b][4*g+j]]; x.w[e>>6]|=1ULL<<(e&63);} for(auto&y:facs) if(!memcmp(&x,&y,sizeof x)) return true; return false; };
    bool ctl=findBlock(d1)&&findBlock(d2);
    int F=facs.size(); long long pairs=0, triples=0;
    vector<vector<int>> nb(F);
    for(int i=0;i<F;i++) for(int j=i+1;j<F;j++) if(disj(facs[i],facs[j])){ nb[i].push_back(j); pairs++; }
    for(int i=0;i<F;i++){ auto&L=nb[i]; for(size_t a=0;a<L.size();a++) for(size_t b=a+1;b<L.size();b++) if(disj(facs[L[a]],facs[L[b]])) triples++; }
    double s=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
    printf("drop blocks %d,%d: edges=%d K4s=%zu K4-factors=%d disjoint pairs=%lld disjoint triples=%lld control(dropped blocks found)=%s %.2fs\n",d1+1,d2+1,nE,quads.size(),F,pairs,triples,ctl?"yes":"NO",s);
    totF+=F; totPairs+=pairs; totTriples+=triples; fflush(stdout);
  }
  printf("TOTAL over 45 cases: factors=%lld disjoint pairs=%lld disjoint triples=%lld\n",totF,totPairs,totTriples);
}

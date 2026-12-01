// Lane balance for an 11-block draw of 40 bowlers in foursomes on 10 lane pairs.
// Question: can each block's 10 groups be put on the 10 pairs (any permutation per block)
// so that every bowler visits every pair (=> 9 pairs once, 1 pair twice)?
// Method: lanes are interchangeable, so block 0's group g sits on lane g. A lane's column is
// one group from each block covering all 40 bowlers. Enumerate columns per lane, then exact
// cover: every (block>=1, group) used once, every lane once. Reads cases: 440 ints each.
// Output: per case "idx found/none cols nodes" and, if found, verifies the assignment.
#include <cstdio>
#include <cstring>
#include <vector>
#include <chrono>
using namespace std;
typedef unsigned long long u64; typedef unsigned __int128 u128;
const int NB=11;
int G[NB][10][4]; u64 gm[NB][10];
struct Col{ int lane; u128 items; int pick[NB]; };
vector<Col> cols; int pick[NB]; long long nodes;
void enumc(int lane,int b,u64 cov,int over){
  if(b==NB){ if(cov==(1ULL<<40)-1){ Col c; c.lane=lane; c.items=(u128)1<<(100+lane); memcpy(c.pick,pick,sizeof pick);
      for(int k=1;k<NB;k++) c.items|=(u128)1<<((k-1)*10+pick[k]); cols.push_back(c);} return; }
  for(int g=0;g<10;g++){ int o=__builtin_popcountll(gm[b][g]&cov); if(over+o>4) continue; pick[b]=g; enumc(lane,b+1,cov|gm[b][g],over+o); }
}
vector<vector<int>> byItem; vector<int> sol;
bool cover(u128 used){
  nodes++;
  const u128 ALL=(((u128)1)<<110)-1;
  if(used==ALL) return true;
  int best=-1, bc=1<<30;
  for(int it=0;it<110;it++){ if(used>>it&1) continue; int c=0; for(int ci:byItem[it]) if(!(cols[ci].items&used)) c++; if(c<bc){bc=c;best=it; if(!c) return false;} }
  for(int ci:byItem[best]) if(!(cols[ci].items&used)){ sol.push_back(ci); if(cover(used|cols[ci].items)) return true; sol.pop_back(); }
  return false;
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); int idx=0, nfound=0;
  while(true){
    bool ok=true; for(int b=0;b<NB&&ok;b++) for(int g=0;g<10&&ok;g++){ gm[b][g]=0; for(int i=0;i<4;i++){ if(fscanf(f,"%d",&G[b][g][i])!=1){ok=false;break;} gm[b][g]|=1ULL<<G[b][g][i]; } }
    if(!ok) break;
    auto t0=chrono::steady_clock::now();
    cols.clear(); for(int L=0;L<10;L++){ pick[0]=L; enumc(L,1,gm[0][L],0); }
    byItem.assign(110,{}); for(int ci=0;ci<(int)cols.size();ci++) for(int it=0;it<110;it++) if(cols[ci].items>>it&1) byItem[it].push_back(ci);
    nodes=0; sol.clear(); bool found=cover(0);
    double s=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
    printf("%d %s cols=%zu nodes=%lld %.3fs",idx,found?"FOUND":"none",cols.size(),nodes,s);
    if(found){ // independent verification of the lane assignment
      int lane[NB][10]; memset(lane,-1,sizeof lane);
      for(int ci:sol) for(int b=0;b<NB;b++){ if(lane[b][cols[ci].pick[b]]!=-1) puts(" DOUBLE"); lane[b][cols[ci].pick[b]]=cols[ci].lane; }
      int cnt[40][10]={}; bool perm=true;
      for(int b=0;b<NB;b++){ int seen=0; for(int g=0;g<10;g++){ seen|=1<<lane[b][g]; for(int i=0;i<4;i++) cnt[G[b][g][i]][lane[b][g]]++; } if(seen!=1023) perm=false; }
      bool bal=true; for(int x=0;x<40;x++) for(int l=0;l<10;l++) if(cnt[x][l]<1) bal=false;
      printf(" verify perm=%d balanced=%d",perm,bal); nfound++;
    }
    puts(""); fflush(stdout); idx++;
  }
  fprintf(stderr,"cases=%d found=%d\n",idx,nfound);
}

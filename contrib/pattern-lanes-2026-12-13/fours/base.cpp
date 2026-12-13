// Randomised DFS for one base week of a (G x 4 layers) oil block.
// A block is the translate orbit of the base week; lane of (group j)+h is f(j)+h.
// Conditions on the base week:
//   * every pure difference class (layer i, +-d) used at most once,
//   * every mixed difference (layers i<j, d) used at most once,
//   * (sigma mode) each orbit of non-zero mixed differences under the layer 3-cycle
//     (0 1 2) is used at most twice, so that B, sigma B, sigma^2 B together use every
//     non-zero mixed difference exactly twice,
//   * lane condition: for each layer i the map b -> f(group of (b,i)) - b is injective.
// Counting then forces every pure and every zero mixed difference to be used exactly once.
// usage: base <z5|z9|f9> <sigma 0/1> <seed> <nsol> <nodes per restart>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <random>
#include <algorithm>
#include <string>
using namespace std;
int n; int addt[16][16], negt[16];
int pureSlot[4][16], mixSlot[4][4][16]; // slot ids
int nslots; vector<int> orbitOf; vector<int> cap, used, ocap, oused;
int sigmaMode;
int V; vector<int> order_, covered; int fUsed[16], layLane[4][16];
int grp[16][4], gf[16]; int ng;
long long nodes, nodeLimit; int found=0, want;
mt19937 rng;
inline int sub(int a,int b){return addt[a][negt[b]];}
int slotOf(int p,int q){ int i=p/n,x=p%n,j=q/n,y=q%n; if(i==j) return pureSlot[i][sub(x,y)]; if(i<j) return mixSlot[i][j][sub(y,x)]; return mixSlot[j][i][sub(x,y)]; }
bool takeSlot(int s){ if(used[s]>=cap[s]) return false; int o=orbitOf[s]; if(o>=0 && oused[o]>=ocap[o]) return false; used[s]++; if(o>=0) oused[o]++; return true; }
void freeSlot(int s){ used[s]--; int o=orbitOf[s]; if(o>=0) oused[o]--; }
void output(){
  printf("SOL");
  for(int g=0;g<ng;g++){ printf(" %d:",gf[g]); for(int k=0;k<4;k++) printf("%d%s",grp[g][k],k<3?",":""); }
  printf("\n"); fflush(stdout); found++;
}
bool dfs(){
  if(found>=want) return true;
  if(++nodes>nodeLimit) return true;
  if(ng==n){ output(); return found>=want; }
  int p=-1; for(int k=0;k<V;k++) if(!covered[order_[k]]){p=order_[k];break;}
  vector<int> rest; for(int k=0;k<V;k++){int q=order_[k]; if(!covered[q]&&q!=p) rest.push_back(q);}
  shuffle(rest.begin(),rest.end(),rng);
  int m=rest.size();
  int fl[16]; for(int i=0;i<n;i++) fl[i]=i; shuffle(fl,fl+n,rng);
  for(int a=0;a<m;a++){ int q=rest[a]; int s1=slotOf(p,q); if(!takeSlot(s1)) continue;
   for(int b=a+1;b<m;b++){ int r=rest[b]; int s2=slotOf(p,r); if(!takeSlot(s2)) continue; int s3=slotOf(q,r); if(!takeSlot(s3)){freeSlot(s2);continue;}
    for(int c=b+1;c<m;c++){ int s=rest[c]; int t[3]={slotOf(p,s),slotOf(q,s),slotOf(r,s)}; int k=0; for(;k<3;k++) if(!takeSlot(t[k])) break;
      if(k==3){
        int pts[4]={p,q,r,s};
        for(int fi=0;fi<n;fi++){ int f=fl[fi]; if(fUsed[f]) continue;
          int lv[4]; bool ok=true;
          for(int u=0;u<4&&ok;u++){ lv[u]=sub(f,pts[u]%n); if(layLane[pts[u]/n][lv[u]]) ok=false; }
          // two points of same layer in the group have different x so different lv automatically
          if(!ok) continue;
          for(int u=0;u<4;u++){ layLane[pts[u]/n][lv[u]]=1; covered[pts[u]]=1; grp[ng][u]=pts[u]; }
          fUsed[f]=1; gf[ng]=f; ng++;
          bool stop=dfs();
          ng--; fUsed[f]=0; for(int u=0;u<4;u++){ layLane[pts[u]/n][lv[u]]=0; covered[pts[u]]=0; }
          if(stop){ for(int z=0;z<3;z++) freeSlot(t[z]); freeSlot(s3); freeSlot(s2); freeSlot(s1); return true; }
        }
      }
      for(int z=0;z<k;z++) freeSlot(t[z]);
    }
    freeSlot(s3); freeSlot(s2);
   }
   freeSlot(s1);
  }
  return false;
}
int main(int argc,char**argv){
  string g=argv[1]; sigmaMode=atoi(argv[2]); int seed=atoi(argv[3]); want=atoi(argv[4]); nodeLimit=atoll(argv[5]);
  if(g=="z5") n=5; else n=9;
  for(int a=0;a<n;a++) for(int b=0;b<n;b++){ if(g=="f9") addt[a][b]=((a%3+b%3)%3)+3*((a/3+b/3)%3); else addt[a][b]=(a+b)%n; }
  for(int a=0;a<n;a++) for(int b=0;b<n;b++) if(addt[a][b]==0) negt[a]=b;
  nslots=0;
  for(int i=0;i<4;i++){ for(int d=0;d<n;d++) pureSlot[i][d]=-1; for(int d=1;d<n;d++) if(pureSlot[i][d]<0){ pureSlot[i][d]=pureSlot[i][negt[d]]=nslots++; } }
  int npure=nslots;
  for(int i=0;i<4;i++) for(int j=i+1;j<4;j++) for(int d=0;d<n;d++) mixSlot[i][j][d]=nslots++;
  cap.assign(nslots,1); used.assign(nslots,0); orbitOf.assign(nslots,-1);
  int norb=0;
  if(sigmaMode){ // sigma: layers 0->1->2->0, 3 fixed, x unchanged
    for(int d=1;d<n;d++){ // orbit {01 d, 12 d, 02 -d}
      orbitOf[mixSlot[0][1][d]]=norb; orbitOf[mixSlot[1][2][d]]=norb; orbitOf[mixSlot[0][2][negt[d]]]=norb; norb++;
      orbitOf[mixSlot[0][3][d]]=norb; orbitOf[mixSlot[1][3][d]]=norb; orbitOf[mixSlot[2][3][d]]=norb; norb++;
    }
  }
  ocap.assign(norb,2); oused.assign(norb,0);
  (void)npure;
  V=4*n; rng.seed(seed);
  for(int rs=0; found<want; rs++){
    order_.resize(V); for(int i=0;i<V;i++) order_[i]=i; shuffle(order_.begin(),order_.end(),rng);
    covered.assign(V,0); memset(fUsed,0,sizeof fUsed); memset(layLane,0,sizeof layLane); ng=0; nodes=0;
    fill(used.begin(),used.end(),0); fill(oused.begin(),oused.end(),0);
    dfs(); fprintf(stderr,"restart %d nodes %lld found %d\n",rs,nodes,found); if(getenv("ONE")) break;
    if(rs%1000==999) {fprintf(stderr,"restart %d found %d\n",rs+1,found);}
    if(rs>2000000) break;
  }
}

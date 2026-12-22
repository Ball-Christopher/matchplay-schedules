// Every base week of the family of starter.py for small n (4 or 6), then every way to put three together.
// For patterns 1/2: base week + fixed week; for pattern 3: base week.  Signature = set of pair orbits met (at most once each).
// A round exists iff the sets MISSED by patterns 1, 2, 3 split all pair orbits.
// usage: exhaust n lanes(1|0)       lanes=0 ignores the lane condition (positive control)
#include <cstdio>
#include <cstdlib>
#include <map>
#include <array>
#include <vector>
#include <unordered_map>
#include <functional>
using namespace std; typedef unsigned long long u64;
int main(int c,char**a){ int n=atoi(a[1]),m=n-1,v=3*n,useL=atoi(a[2]); map<array<int,3>,int> id; vector<vector<int>> orb(v,vector<int>(v,-1));
  for(int p=0;p<3*m;p++)for(int q=p+1;q<v;q++){array<int,3>k; if(q>=3*m)k={p/m,3,q}; else{int d=((q%m)-(p%m)+m)%m; if(p/m==q/m)d=min(d,m-d); k={p/m,q/m,d};} if(!id.count(k)){int z=id.size();id[k]=z;} orb[p][q]=orb[q][p]=id[k];}
  int NO=id.size(); u64 all=(1ull<<NO)-1; unordered_map<u64,long> P1,P3; long base=0,fw=0; vector<array<int,3>> t; 
  auto fin=[&](u64 cov){ base++; // choose the trio for lane F, then lanes for the rest
    if(!useL){P3[cov]++; for(int y=0;y<m;y++)for(int z=0;z<m;z++){u64 x=1ull<<orb[0][m+y],w=1ull<<orb[0][2*m+z],u=1ull<<orb[m+y][2*m+z]; if(!((x|w|u)&cov)&&x!=w&&x!=u&&w!=u){P1[cov|x|w|u]++;fw++;}} return;}
    for(int f=0;f<n;f++){ if(!(t[f][0]/m==0&&t[f][1]/m==1&&t[f][2]/m==2))continue; vector<int>o;for(int i=0;i<n;i++)if(i!=f)o.push_back(i); u64 used[4]={0,0,0,0};
      function<void(int)> rec=[&](int i){ if(i==m){P3[cov]++; int d[3];for(int k=0;k<3;k++){for(d[k]=0;used[k]>>d[k]&1;d[k]++);} // fixed week forced: a_0 on lane d0, b_(d0-d1), c_(d0-d2)
          int y=(d[0]-d[1]+m)%m,z=(d[0]-d[2]+m)%m;u64 x=1ull<<orb[0][m+y],w=1ull<<orb[0][2*m+z],u=1ull<<orb[m+y][2*m+z]; if(!((x|w|u)&cov)){P1[cov|x|w|u]++;fw++;} return;}
        for(int l=0;l<(i?m:1);l++){ if(used[3]>>l&1)continue; u64 sv[4]={used[0],used[1],used[2],used[3]};bool ok=true; for(int q:t[o[i]]){if(q>=3*m)continue;int k=q/m,d=(l-q%m+m)%m;if(used[k]>>d&1){ok=false;break;}used[k]|=1ull<<d;} if(ok){used[3]|=1ull<<l;rec(i+1);} for(int k=0;k<4;k++)used[k]=sv[k]; } }; rec(0);} };
  function<void(u64,u64)> go=[&](u64 pts,u64 cov){ if((int)t.size()==n){fin(cov);return;} int p=0; while(pts>>p&1)p++; if(p>=3*m)return;
    for(int q=p+1;q<v;q++){if(pts>>q&1)continue; u64 x=1ull<<orb[p][q]; if(x&cov)continue; for(int r=q+1;r<v;r++){if(pts>>r&1||q>=3*m)continue; u64 y=1ull<<orb[p][r],z=1ull<<orb[q][r]; if((y|z)&cov||x==y||y==z||x==z)continue; t.push_back({p,q,r});go(pts|1ull<<p|1ull<<q|1ull<<r,cov|x|y|z);t.pop_back();}}};
  go(0,0); printf("n %d lanes %d: %d pair orbits; %ld base weeks (translates counted), %zu pattern-3 sets, %zu pattern-1/2 sets\n",n,useL,NO,base,P3.size(),P1.size()); fflush(stdout);
  long hits=0; vector<u64> S;for(auto&e:P1)S.push_back(all&~e.first); // missed sets
  for(size_t i=0;i<S.size();i++)for(size_t j=i;j<S.size();j++)if(!(S[i]&S[j])){ if(P3.count(S[i]|S[j])){ if(!hits++)printf("  first: missed sets %llx %llx\n",S[i],S[j]); } }
  printf("  ways to combine into a round: %ld\n",hits); }

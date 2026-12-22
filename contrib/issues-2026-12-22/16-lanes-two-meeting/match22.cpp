/* 22 bowlers, 18 weeks, 6 lane pairs. A nine-week round with lanes even on its own gives each bowler a set S of three lane pairs visited
   twice. Two layouts of the round join exactly when, after renaming lanes and bowlers, each S meets its complement. Layouts are
   collected by a low-temperature walk and hashed by their multiset of S up to the 720 lane renamings.
   usage: match22 round.txt seed layouts > matches   (per match: bowler renaming-independent data: two layouts and the lane renaming) */
#include "lay.h"
#include <unordered_map>
int main(int ac,char**av){Round R;R.read(av[1]);rs^=(atoll(av[2])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)rnd();long N=atol(av[3]);int v=R.v,n=6;
  vector<vector<int>> P;vector<int>p(6);for(int i=0;i<6;i++)p[i]=i;do P.push_back(p);while(next_permutation(p.begin(),p.end()));
  static int pm[720][64];for(int k=0;k<720;k++)for(int m=0;m<64;m++){int r=0;for(int l=0;l<6;l++)if(m>>l&1)r|=1<<P[k][l];pm[k][m]=r;}
  uint64_t Z[64];uint64_t s=0x1234567;for(auto&z:Z){s+=0x9E3779B97F4A7C15ULL;uint64_t x=s;x=(x^(x>>30))*0xBF58476D1CE4E5B9ULL;x=(x^(x>>27))*0x94D049BB133111EBULL;z=x^(x>>31);}
  struct Rec{Lay l;int k;};unordered_multimap<uint64_t,int> A;vector<Rec> rec;vector<uint64_t> comp;unordered_map<uint64_t,int> seen;
  Walk w(R);long nm=0,dup=0;auto canon=[&](int*m,int x,int&bk){uint64_t b=~0ULL;for(int k=0;k<720;k++){uint64_t h=0;for(int i=0;i<v;i++)h+=Z[pm[k][m[i]^x]];if(h<b)b=h,bk=k;}return b;};
  vector<pair<uint64_t,pair<int,int>>> C;
  while((long)rec.size()<N){w.shuffle();if(!w.solve(1,.2,2000000))continue;w.T=.3+.1*ur();
    for(long i=0;i<3000000&&(long)rec.size()<N;i++)if(w.step()&&!w.cost){int m[64];for(int b=0;b<v;b++){m[b]=0;for(int l=0;l<6;l++)if(w.c[b][l]==2)m[b]|=1<<l;}
      int k1,k2;uint64_t h=canon(m,0,k1);if(++seen[h]>1){dup++;if(seen[h]>4)continue;}uint64_t g=canon(m,63,k2);int id=rec.size();rec.push_back({w.l,k1});A.emplace(h,id);C.push_back({g,{id,k2}});}}
  for(auto&c:C){auto r=A.equal_range(c.first);for(auto i=r.first;i!=r.second;++i){int a=i->second,b=c.second.first;if(a>b)continue; /* lanes of b renamed: inv(P[k1a]) o P[k2b] */
      nm++;int inv[6];for(int l=0;l<6;l++)inv[P[rec[a].k][l]]=l;for(auto&x:rec[a].l)for(int l:x)printf("%d ",l);for(auto&x:rec[b].l)for(int l:x)printf("%d ",inv[P[c.second.second][l]]);printf("\n");}}
  fprintf(stderr,"layouts %zu types %zu dup %ld matches %ld\n",rec.size(),seen.size(),dup,nm);}

// Classify all 6- and 7-week packings found, and check every count against orbit-stabiliser.
// usage: classify <known7.txt> <stage letters>
#include "common.h"
#include <string>
#include <set>
#include <iostream>
#include <fstream>
#include <sstream>
typedef std::vector<Week> Pack;
static std::vector<Perm> GI[4];
static Week parse(const std::string&s){REQ(s.size()==24);Week w;for(int i=0;i<24;i++)w[i]=s[i]-'0';return w;}
static std::string str(const Week&w){std::string s;for(int x:w)s+=char('0'+x);return s;}
// canonical form: min over pairs of the least type present and over all isomorphisms of the pair to its base,
// of the sorted list of images of the remaining weeks. Number of minimisers = |Aut|.
static Pack canon(const Pack&P,u64&aut,int&bt){ int k=P.size(); bt=9; for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){int t=pairType(P[i],P[j]);REQ(t>=0);bt=std::min(bt,t);}
  Pack best; aut=0; for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)if(pairType(P[i],P[j])==bt){ Perm f;isoToBase(P[i],P[j],f); Pack im; for(int m=0;m<k;m++)if(m!=i&&m!=j){Week w;for(int p=0;p<24;p++)w[f[p]]=P[m][p];im.push_back(w);}
    for(auto&gi:GI[bt]){Pack q;for(auto&w:im){Week x;for(int p=0;p<24;p++)x[p]=w[gi[p]];q.push_back(normal(x));} std::sort(q.begin(),q.end()); if(best.empty()||q<best){best=q;aut=1;}else if(q==best)aut++;} }
  return best; }
static void partitions(const std::vector<u32>&blk,u32 fr,std::vector<u32>&cur,std::vector<std::vector<u32>>&out){ if(!fr){out.push_back(cur);return;} u32 low=fr&-fr; for(u32 b:blk)if((b&low)&&(b&fr)==b){cur.push_back(b);partitions(blk,fr&~b,cur,out);cur.pop_back();} }
struct Cls{Pack rep;u64 aut;u64 found=0;std::map<long,u64> byTriple;std::set<long> sources;};
int main(int c,char**v){ initBases(); for(int t=0;t<4;t++)for(auto&g:BASE[t].G){Perm gi;for(int p=0;p<24;p++)gi[g[p]]=p;GI[t].push_back(gi);}
  std::vector<std::array<int,4>> TR; std::vector<Week> TZ; std::map<std::pair<int,std::string>,long> tri; { std::ifstream f("out/triples.txt"); int t,a,b,au;std::string z; while(f>>t>>a>>b>>au>>z){tri[{t,z}]=TR.size();TR.push_back({t,a,b,au});TZ.push_back(parse(z));} } REQ(tri.size()==TR.size());
  std::vector<char> done(TR.size(),0); typedef std::map<std::pair<int,Pack>,Cls> M; M cl[2]; u64 rows[2]={0,0}, n6=0,n7=0;
  for(char*s=v[2];*s;s++)for(int i=0;i<3;i++){ std::string pre=std::string("out/")+*s+char('0'+i); std::string ln; {std::ifstream f(pre+".res"); while(std::getline(f,ln)){std::istringstream is(ln);long idx;int au;std::string ty;u64 n,n5,x6,x7;is>>idx>>au>>ty>>n>>n5>>x6>>x7;REQ(is&&au==TR[idx][3]);REQ(!done[idx]);done[idx]=1;n6+=x6;n7+=x7;}}
    for(int q=0;q<2;q++){std::ifstream f(pre+(q?".p7":".p6")); while(std::getline(f,ln)){std::istringstream is(ln);long idx;int au;is>>idx>>au; if(!q){int x;is>>x>>x;} Pack P; std::string w; while(is>>w)P.push_back(parse(w)); REQ(idx<(long)TR.size()); if(!q){P.push_back(BASE[TR[idx][0]].A);P.push_back(BASE[TR[idx][0]].B);P.push_back(TZ[idx]);} REQ((int)P.size()==6+q); REQ(done[idx]); rows[q]++; u64 a;int bt;Pack k=canon(P,a,bt); auto&C=cl[q][{bt,k}]; if(C.rep.empty()){C.rep=P;C.aut=a;} REQ(C.aut==a); C.found++;C.byTriple[idx]++;}}
  }
  REQ(rows[0]==n6&&rows[1]==n7); u64 nd=0;for(char d:done)nd+=d; printf("triples extended %llu of %zu; 6-week rows %llu, 7-week rows %llu\n",nd,TR.size(),n6,n7);
  for(int q=0;q<2;q++){ double mass=0; u64 cells=0,bad=0,hit=0; std::map<u64,int> auts; std::map<int,int> ntp; int c2=0,k4=0; std::map<int,int> eligible;
    for(auto&[key,C]:cl[q]){ const Pack&P=C.rep; int k=P.size(); mass+=1.0/C.aut; auts[C.aut]++; std::map<long,u64> nR; int el=0;
      for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)for(int m=j+1;m<k;m++){ u64 a;int bt;Pack z=canon({P[i],P[j],P[m]},a,bt); auto it=tri.find({bt,str(z[0])}); REQ(it!=tri.end()); REQ((int)a==TR[it->second][3]); nR[it->second]++; el+=done[it->second]; }
      eligible[el]++; for(auto&[id,x]:nR)if(done[id]){ cells++; u64 num=x*TR[id][3]; u64 got=C.byTriple.count(id)?C.byTriple[id]:0; if(num%C.aut||got!=num/C.aut)bad++; else hit++; }
      for(auto&[id,x]:C.byTriple)if(!nR.count(id))bad++;
      // leave, by fresh code: list every triangle partition and compare pairs
      std::vector<u32> tr,qd; auto un=[&](int a,int b){for(auto&w:P)if(w[a]==w[b])return false;return true;};
      for(int a=0;a<24;a++)for(int b=a+1;b<24;b++)if(un(a,b))for(int d=b+1;d<24;d++)if(un(a,d)&&un(b,d)){tr.push_back(1u<<a|1u<<b|1u<<d);for(int e=d+1;e<24;e++)if(un(a,e)&&un(b,e)&&un(d,e))qd.push_back(1u<<a|1u<<b|1u<<d|1u<<e);}
      std::vector<std::vector<u32>> pt,pq; std::vector<u32> cur; partitions(tr,(1u<<24)-1,cur,pt); partitions(qd,(1u<<24)-1,cur,pq); ntp[pt.size()]++; k4+=pq.size()>0;
      bool two=0; for(size_t x=0;x<pt.size();x++)for(size_t y=x+1;y<pt.size();y++){bool ok=1;for(u32 r:pt[x])for(u32 s:pt[y])if(__builtin_popcount(r&s)>1)ok=0;two|=ok;} c2+=two;
      if(q==1){ int tc[4]={0};for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)tc[pairType(P[i],P[j])]++; printf("7-week class |Aut|=%llu found=%llu pair types 444:%d 66:%d 84:%d 12:%d; leave triangles=%zu triangle partitions=%zu; distinct triple classes %zu\n  ",C.aut,C.found,tc[0],tc[1],tc[2],tc[3],tr.size(),pt.size(),nR.size()); for(auto&w:P)printf("%s ",str(w).c_str()); puts(""); }
    }
    printf("%d-week classes: %zu, sum 1/|Aut| = %.9f; double-count cells %llu, wrong %llu\n",6+q,cl[q].size(),mass,cells,bad);
    printf("  |Aut| distribution:");for(auto&x:auts)printf(" %llu:%d",x.first,x.second); printf("\n  classes by number of extended sub-triples:");for(auto&x:eligible)printf(" %d:%d",x.first,x.second);
    printf("\n  classes by number of triangle partitions of the leave:");for(auto&x:ntp)printf(" %d:%d",x.first,x.second); printf("\n  leave has two edge-disjoint triangle partitions: %d classes; leave has a foursome week: %d classes\n",c2,k4); }
  { std::ifstream f(v[1]); Pack P; std::string w; while(f>>w)P.push_back(parse(w)); REQ(P.size()==7); u64 a;int bt;Pack k=canon(P,a,bt); auto it=cl[1].find({bt,k}); printf("known packing v24_0-1-7: |Aut|=%llu, %s\n",a,it==cl[1].end()?"NOT FOUND":"found in list"); }
  // every 6-subset of every 7-week class must be a listed 6-week class
  int miss=0; std::set<std::pair<int,Pack>> sub; for(auto&[key,C]:cl[1])for(int d=0;d<7;d++){Pack P=C.rep;P.erase(P.begin()+d);u64 a;int bt;Pack k=canon(P,a,bt);if(!cl[0].count({bt,k}))miss++;sub.insert({bt,k});} printf("6-subsets of 7-week classes: %zu classes, missing from list %d\n",sub.size(),miss);
}

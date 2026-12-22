// own check: expand each set, confirm it is 52 foursomes with every couple once except 13 disjoint doubles, then look for 7 disjoint
// weeks of 6 foursomes + 1 doubles match (every nine-week draw has at least 7) by exact depth-first search.
#include <cstdio>
#include <cstring>
#include <vector>
#include <string>
#include <iostream>
#include <sstream>
#include <algorithm>
#include <map>
using namespace std; typedef unsigned U; typedef unsigned long long L;
int main(){string l;long bad=0,n=0,found=0;map<int,int>hist;map<int,int>best;
 while(getline(cin,l)){istringstream is(l);int f,q,g;is>>f>>q>>g;vector<U>B;string s;
  while(is>>s){U a=0,b=0;for(char c:s){int y=c-'a';a|=1u<<y;b|=1u<<(y<26-f?y^1:y);}B.push_back(a);B.push_back(b);}
  sort(B.begin(),B.end());B.erase(unique(B.begin(),B.end()),B.end());n++;
  int m[26][26]={};bool ok=B.size()==52;for(U b:B){ok&=__builtin_popcount(b)==4;for(int i=0;i<26;i++)if(b>>i&1)for(int j=0;j<26;j++)if(j!=i&&b>>j&1)m[i][j]++;}
  int mate[26];for(int i=0;i<26&&ok;i++){int z=0;for(int j=0;j<26;j++)if(j!=i){if(m[i][j]>1)ok=false;if(!m[i][j]){z++;mate[i]=j;}}if(z!=1)ok=false;}
  if(!ok){bad++;continue;}
  vector<L>W;U all=(1u<<26)-1;vector<int>at[26];for(int k=0;k<52;k++)for(int i=0;i<26;i++)if(B[k]>>i&1)at[i].push_back(k);
  for(int d=0;d<26;d++)if(d<mate[d]){U u=1u<<d|1u<<mate[d];
   auto rec=[&](auto&&R,U u,L w)->void{if(u==all){W.push_back(w);return;}int i=__builtin_ctz(~u);for(int k:at[i])if(!(B[k]&u))R(R,u|B[k],w|1ull<<k);};rec(rec,u,0);}
  // different doubles give different weeks; the foursomes used decide the pair, so disjoint foursomes means disjoint doubles
  int mx=0;auto pk=[&](auto&&R,vector<L>&c,int dep)->void{mx=max(mx,dep);if(mx>=7||dep+(int)c.size()<=mx)return;for(size_t i=0;i<c.size();i++){if(dep+(int)(c.size()-i)<=mx)return;vector<L>d;for(size_t j=i+1;j<c.size();j++)if(!(c[i]&c[j]))d.push_back(c[j]);R(R,d,dep+1);if(mx>=7)return;}};
  pk(pk,W,0);best[mx]++;if(mx>=7)found++;hist[W.size()>200?200:(int)W.size()/20*20]++;}
 printf("sets %ld invalid %ld with 7 or more disjoint one-match weeks %ld\nmost disjoint one-match weeks:",n,bad,found);for(auto&x:best)printf(" %d:%d",x.first,x.second);puts("");}

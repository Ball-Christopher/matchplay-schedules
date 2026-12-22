// All designs for one X: every A block with every D cover of X. Prints repeats histogram, writes designs with few repeats.
// usage: expand var lo hi Afile maxrep out ; line: rep dinv | 23 weeks as 6 group masks (A, sA, s2A, D)
#include "fam.hpp"
int main(int c,char**v){int var=atoi(v[1]);u128 X=(u128)strtoull(v[2],0,10)|(u128)strtoull(v[3],0,10)<<64;int mr=atoi(v[5]);FILE*o=fopen(v[6],"w");build();
 int sa[6]={1,2,0,4,5,3},ph[4]={0,1,2,3},z[6]={};if(var==1){ph[1]=2;ph[2]=3;ph[3]=1;}Perm S=mk(sa,ph,z);
 vector<vector<int>> D;vector<int> cand;for(size_t i=0;i<items.size();i++)if(!(items[i].m&~X))cand.push_back(i);vector<int> st;
 auto rec=[&](auto&&f,u128 r,int w)->void{if(!w){if(!r)D.push_back(st);return;}u128 b=(u128)1<<low(r);for(int i:cand)if((items[i].m&b)&&!(items[i].m&~r)&&items[i].w<=w){st.push_back(i);f(f,r&~items[i].m,w-items[i].w);st.pop_back();}};rec(rec,X,5);
 auto ex=[&](const vector<int>&I){vector<vector<Wk>> R{{}};for(int i:I){vector<vector<Wk>> Q;for(auto&r:R)for(auto&g:items[i].g){auto q=r;for(auto&w:weeksOf(items[i].w,g))q.push_back(w);Q.push_back(q);}R=Q;}return R;};
 vector<pair<vector<Wk>,int>> DW;for(auto&d:D)for(auto&w:ex(d)){set<Wk> s(w.begin(),w.end()),t;for(auto&k:w)t.insert(apW(S,k));int inv=s==t;DW.push_back({w,inv});}
 int ni=0;for(auto&d:DW)ni+=d.second;map<int,long> HA,HT;FILE*f=fopen(v[4],"r");char ln[500];long na=0;
 while(fgets(ln,500,f)){vector<int> I;for(char*p=strtok(ln," \n");p;p=strtok(0," \n"))I.push_back(atoi(p));for(auto&A:ex(I)){na++;vector<Wk> W=A;for(int k=0;k<12;k++)W.push_back(apW(S,W[k]));set<G> s;int r=0;for(auto&w:W)for(G g:w)r+=!s.insert(g).second;HA[r]++;
   if(r<=mr)for(auto&d:DW){auto t=s;int q=r;for(auto&w:d.first)for(G g:w)q+=!t.insert(g).second;HT[q]++;if(q<=mr){fprintf(o,"%d %d",q,d.second);for(auto&w:W)for(G g:w)fprintf(o," %u",g);for(auto&w:d.first)for(G g:w)fprintf(o," %u",g);fputs("\n",o);}}}}
 printf("X %s %s D covers %zu (sigma-invariant %d) A blocks %ld | repeats within A,sA,s2A:",v[2],v[3],DW.size(),ni,na);for(auto&h:HA)printf(" %d:%ld",h.first,h.second);printf(" | whole:");for(auto&h:HT)printf(" %d:%ld",h.first,h.second);puts("");}

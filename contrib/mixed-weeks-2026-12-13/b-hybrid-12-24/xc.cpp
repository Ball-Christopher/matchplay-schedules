// Exact cover with count items. stdin: nItems nCount nOpt ; req[nCount] ; each option: k items.. ; c pairs(countitem mult).. 
// plus nForce forced option ids. args: cpu_seconds seed maxsol
#include <iostream>
#include <vector>
#include <random>
#include <algorithm>
#include <numeric>
#include <cstdio>
#include <ctime>
using namespace std; typedef unsigned long long u; 
struct B{u w[6];}; int NI,NC,NO; vector<B> M; vector<vector<int>> it; vector<vector<pair<int,int>>> ct; vector<int> req;
vector<int> sol; long nodes=0,sols=0,maxsol=1; double lim; mt19937 rng; bool to=false,rnd_=false; size_t deep=0;
static inline bool hit(const B&a,const B&b){for(int i=0;i<6;i++)if(a.w[i]&b.w[i])return true;return false;}
void rec(vector<int>&live,vector<char>&cov,int left,vector<int>&need){
  nodes++; if((nodes&1023)==0&&clock()/(double)CLOCKS_PER_SEC>lim){to=true;return;}
  if(!left){for(int c:need)if(c)return; sols++;printf("SOL");for(int s:sol)printf(" %d",s);puts("");fflush(stdout);return;}
  static thread_local vector<int> cnt;cnt.assign(NI,0);vector<int> cc(NC,0);
  for(int o:live){for(int x:it[o])cnt[x]++;for(auto&p:ct[o])cc[p.first]+=p.second;}
  for(int c=0;c<NC;c++)if(cc[c]<need[c])return;
  int b=-1;int tie=1;for(int x=0;x<NI;x++)if(!cov[x]){if(b<0||cnt[x]<cnt[b]){b=x;tie=1;if(!cnt[x])return;}else if(rnd_&&cnt[x]==cnt[b]&&rng()%(++tie)==0)b=x;}
  vector<int> br;for(int o:live)for(int x:it[o])if(x==b){br.push_back(o);break;}
  if(rnd_)shuffle(br.begin(),br.end(),rng);
  vector<char> dead; vector<int> nl;
  for(int o:br){ bool ok=true;for(auto&p:ct[o])if(need[p.first]<p.second)ok=false; if(!ok)continue;
    nl.clear(); for(auto&p:ct[o])need[p.first]-=p.second;
    for(int q:live)if(!hit(M[q],M[o])){bool k=true;for(auto&p:ct[q])if(need[p.first]<p.second){k=false;break;}if(k)nl.push_back(q);}
    for(int x:it[o])cov[x]=1; sol.push_back(o); rec(nl,cov,left-(int)it[o].size(),need); sol.pop_back();
    for(int x:it[o])cov[x]=0;for(auto&p:ct[o])need[p.first]+=p.second; if(to||sols>=maxsol)return;}
}
double est(vector<int> live,vector<char> cov,int left,vector<int> need){double tot=0,m=1;
 while(left){tot+=m;vector<int> cnt(NI,0),cc(NC,0);for(int o:live){for(int x:it[o])cnt[x]++;for(auto&p:ct[o])cc[p.first]+=p.second;}
  for(int c=0;c<NC;c++)if(cc[c]<need[c])return tot; int b=-1;for(int x=0;x<NI;x++)if(!cov[x]&&(b<0||cnt[x]<cnt[b]))b=x; if(!cnt[b])return tot;
  vector<int> br;for(int o:live)for(int x:it[o])if(x==b)br.push_back(o); m*=br.size();int o=br[rng()%br.size()];
  vector<int> nl;for(int q:live)if(!hit(M[q],M[o]))nl.push_back(q);live=nl;for(int x:it[o])cov[x]=1;left-=it[o].size();for(auto&p:ct[o])need[p.first]-=p.second;}
 return tot+m;}
int main(int c,char**v){lim=atof(v[1]);int seed=atoi(v[2]);maxsol=atol(v[3]);rnd_=seed>0;rng.seed(seed);int NF;
 cin>>NI>>NC>>NO;req.resize(NC);for(auto&x:req)cin>>x;M.resize(NO);it.resize(NO);ct.resize(NO);if(NI>384){puts("too many");return 2;}
 for(int o=0;o<NO;o++){int k;cin>>k;it[o].resize(k);M[o]={};for(auto&x:it[o]){cin>>x;M[o].w[x/64]|=1ull<<(x%64);}cin>>k;ct[o].resize(k);for(auto&p:ct[o])cin>>p.first>>p.second;}
 cin>>NF;vector<char> cov(NI,0);int left=NI;vector<int> live(NO);iota(live.begin(),live.end(),0);
 for(int i=0;i<NF;i++){int o;cin>>o;sol.push_back(o);left-=it[o].size();for(int x:it[o])cov[x]=1;for(auto&p:ct[o])req[p.first]-=p.second;vector<int> n;for(int q:live)if(!hit(M[q],M[o]))n.push_back(q);live=n;}
 if(seed<0){rng.seed(-seed);double s=0;int K=(int)lim;for(int i=0;i<K;i++)s+=est(live,cov,left,req);printf("EST %.3g nodes 0\n",s/K);return 0;}
 rec(live,cov,left,req); printf("%s nodes %ld sols %ld cpu %.1f\n",to?"TIMEOUT":(sols>=maxsol?"SAT":(sols?"COMPLETE":"UNSAT")),nodes,sols,clock()/(double)CLOCKS_PER_SEC);}

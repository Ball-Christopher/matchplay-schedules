// Join three base weeks (from sa36) into a 36-bowler round: the mixed differences they leave
// out must be disjoint and cover all 48 non-zero ones (difference 0, after shifting layers,
// is used by all three), so eight transversal weeks finish the design.
// Output per solution: three transformed base weeks (lane of each point), then octs.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
#include <unordered_map>
#include <string>
#include <set>
using namespace std; typedef unsigned long long u64;
int add_(int x,int y){return (x%3+y%3)%3+3*((x/3+y/3)%3);} int neg(int x){return (3-x%3)%3+3*((3-x/3)%3);} int sub_(int x,int y){return add_(x,neg(y));}
int main(int argc,char**argv){ int maxoct=atoi(argv[1]); long maxout=atol(argv[2]); vector<array<int,36>> S; vector<int> oct; set<array<int,36>> seen;
 int b,o; while(scanf("%d %d",&b,&o)==2){array<int,36>L; for(int&x:L)if(scanf("%d",&x)!=1)return 1; if(seen.insert(L).second){S.push_back(L);oct.push_back(o);}}
 int GM[48][9],ng=0; for(int a=0;a<81;a++){int A=a%3,B=a/3%3,C=a/9%3,D=a/27; if((A*D-B*C+9)%3==0)continue; for(int x=0;x<9;x++){int u=x%3,v=x/3;GM[ng][x]=(A*u+B*v)%3+3*((C*u+D*v)%3);}ng++;}
 int PM[24][4],np=0; {int p[4]={0,1,2,3};do{for(int i=0;i<4;i++)PM[np][i]=p[i];np++;}while(next_permutation(p,p+4));}
 int pb[4][4],k=0; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)pb[i][j]=k++;
 struct N{int s;int c[3];}; vector<N> norm; vector<u64> nm; vector<u64> vm; vector<pair<int,int>> vi; 
 auto trans=[&](const array<int,36>&L,const int*c,int g,int q){array<int,36>R; for(int i=0;i<4;i++)for(int x=0;x<9;x++){int y=i?sub_(x,c[i-1]):x; R[9*PM[q][i]+GM[g][y]]=GM[g][L[9*i+x]];}return R;};
 auto mask=[&](const array<int,36>&L)->u64{u64 u=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int x=0;x<9;x++)for(int y=0;y<9;y++)if(L[9*i+x]==L[9*j+y]){int d=sub_(y,x); if(d)u|=1ull<<(8*pb[i][j]+d-1);} return ((1ull<<48)-1)&~u;};
 for(int s=0;s<(int)S.size();s++){ if(oct[s]>maxoct)continue; bool use[4][4][9]={}; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int x=0;x<9;x++)for(int y=0;y<9;y++)if(S[s][9*i+x]==S[s][9*j+y])use[i][j][sub_(y,x)]=true;
  for(int c=0;c<729;c++){int C[4]={0,c%9,c/9%9,c/81};bool ok=true;for(int i=0;i<4&&ok;i++)for(int j=i+1;j<4;j++)if(!use[i][j][sub_(C[j],C[i])]){ok=false;break;} if(!ok)continue;
   N n{s,{C[1],C[2],C[3]}}; int id=norm.size(); auto L0=trans(S[s],n.c,0,0); (void)L0; norm.push_back(n);
   for(int g=0;g<ng;g++)for(int q=0;q<24;q++){u64 m=mask(trans(S[s],n.c,g,q)); vm.push_back(m);vi.push_back({id,g*24+q});}
  }}
 int idg=0,idq=0; for(int g=0;g<ng;g++){bool e=true;for(int x=0;x<9;x++)e&=GM[g][x]==x;if(e)idg=g;}

 int limA=argc>3?atoi(argv[3]):99,limT=argc>4?atoi(argv[4]):999;
 struct E{u64 m;int id;}; vector<E> E_(vm.size()); for(size_t i=0;i<vm.size();i++)E_[i]={vm[i],(int)i}; sort(E_.begin(),E_.end(),[](const E&x,const E&y){return x.m<y.m;});
 fprintf(stderr,"starters %zu normalised %zu variants %zu\n",S.size(),norm.size(),vm.size());
 vector<u64> bloom(1<<22,0); auto hh=[](u64 m){return (m*0x9E3779B97F4A7C15ull)>>36;}; for(auto&e:E_){u64 h=hh(e.m);bloom[h>>6]|=1ull<<(h&63);}
 u64 full=(1ull<<48)-1; long out=0,dis=0; u64 A; size_t a; 
 auto oc=[&](int t){return oct[norm[vi[t].first].s];};
 auto leaf=[&](const E&e){ if((size_t)(e.id/1152)<a)return; dis++; u64 C=full&~A&~e.m; if(C<e.m)return; u64 h=hh(C); if(!(bloom[h>>6]>>(h&63)&1))return;
  auto it=lower_bound(E_.begin(),E_.end(),C,[](const E&x,u64 c){return x.m<c;}); for(;it!=E_.end()&&it->m==C;++it){ if((size_t)(it->id/1152)<a)continue; int ids[3]={(int)(a*1152+idg*24+idq),e.id,it->id}; int to=0;for(int t:ids)to+=oc(t); if(to>limT)continue; out++; if(out<=maxout){printf("%d",to); for(int t:ids){auto L=trans(S[norm[vi[t].first].s],norm[vi[t].first].c,vi[t].second/24,vi[t].second%24);for(int x:L)printf(" %d",x);} puts("");}}};
 // walk the sorted masks byte by byte, skipping every prefix that meets A
 auto walk=[&](auto&self,const E*lo,const E*hi,int sh)->void{ if(hi-lo<24||sh<0){for(;lo<hi;lo++)if(!(lo->m&A))leaf(*lo);return;}
  while(lo<hi){ u64 p=lo->m>>sh; const E*e=lo+1; size_t st=1; while(e<hi&&(e->m>>sh)==p){lo+=0;e+=st;st*=2;} if(e>hi)e=hi; const E*x=lo+1,*y=e; while(x<y){const E*m=x+(y-x)/2; if((m->m>>sh)==p)x=m+1;else y=m;} if(!((p<<sh)&A))self(self,lo,x,sh-8); lo=x; }};
 for(a=0;a<norm.size();a++){ if(oct[norm[a].s]>limA)break; A=vm[a*1152+idg*24+idq]; walk(walk,E_.data(),E_.data()+E_.size(),40);} 
 fprintf(stderr,"disjoint pairs %ld solutions %ld\n",dis,out);}

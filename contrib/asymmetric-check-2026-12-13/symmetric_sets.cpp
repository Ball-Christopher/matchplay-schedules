// independent: enumerate all invariant quartet sets by exact cover on edge orbits. mode: 13,19 (two rows), 3 (order three on 24 + 2 fixed)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <set>
#include <map>
#include <string>
#include <algorithm>
#include <functional>
using namespace std; typedef unsigned __int128 B; typedef vector<int> V;
int n,mode; vector<V> gen; int colOf[40][40]; int C=0; 
struct R{B m=0; V g; vector<V> orb;}; vector<R> rows; vector<vector<int>> by; 
int g1(int x){ if(mode==3) return x>=24?x:(x/3*3+(x%3+1)%3); return x<mode?(x+1)%mode:mode+(x-mode+1)%mode; }
bool dbl(int a,int b){ if(a>b)swap(a,b); if(mode==3) return (a==24&&b==25)||(b<24&&b-a==3&&(a/3)%2==0); return b==a+mode; }
V img(const V&v,function<int(int)> f){V r;for(int x:v)r.push_back(f(x));sort(r.begin(),r.end());return r;}
long long nsol=0; vector<int> st; function<void()> emit; B FULL;
void go(B used){ if(used==FULL){emit();return;} int best=-1,bc=1<<30; 
  for(int c=0;c<C;c++) if(!((used>>c)&1)){int k=0;for(int r:by[c]) if(!(rows[r].m&used)) if(++k>=bc)break; if(k<bc){bc=k;best=c;if(!k)return;}}
  for(int r:by[best]) if(!(rows[r].m&used)){st.push_back(r);go(used|rows[r].m);st.pop_back();}}
int main(int c,char**a){ mode=atoi(a[1]); n=mode==3?26:2*mode; memset(colOf,-1,sizeof colOf);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(!dbl(i,j)&&colOf[i][j]<0){int x=i,y=j;do{colOf[x][y]=colOf[y][x]=C;x=g1(x);y=g1(y);}while(!((x==i&&y==j)||(x==j&&y==i)));C++;}
  FULL=(((B)1)<<C)-1; by.resize(C); set<V> seen; map<V,int> id;
  for(int p=0;p<n;p++)for(int q=p+1;q<n;q++)for(int r=q+1;r<n;r++)for(int s=r+1;s<n;s++){V v{p,q,r,s}; if(seen.count(v))continue; R R0; V w=v; do{R0.orb.push_back(w);seen.insert(w);w=img(w,g1);}while(w!=v);
    bool ok=true; map<pair<int,int>,int> e; for(auto&b:R0.orb)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){ if(dbl(b[i],b[j]))ok=false; else{ if(e[{b[i],b[j]}]++)ok=false; R0.m|=((B)1)<<colOf[b[i]][b[j]];}} if(!ok)continue;
    R0.g=v; int k=rows.size(); rows.push_back(R0); for(auto&b:R0.orb)id[b]=k; for(int i=0;i<C;i++)if((R0.m>>i)&1)by[i].push_back(k);}
  // normaliser as row permutations
  vector<vector<int>> N; auto add=[&](function<int(int)> f){vector<int> p;for(auto&r:rows){auto it=id.find(img(r.g,f)); if(it==id.end()){puts("norm bug");exit(1);}p.push_back(it->second);}N.push_back(p);};
  if(mode!=3){ for(int u=1;u<mode;u++)for(int s=0;s<2;s++)add([=](int x){int rw=x/mode,y=x%mode*u%mode;return (rw^s)*mode+y;}); }
  else { // generators only: swap pairs of triples, flip, shift pair, negate (fixing 24,25)
    for(int k=0;k<3;k++)add([=](int x){if(x>=24)return x;int b=x/6;return (b==k?k+1:b==k+1?k:b)*6+x%6;});
    add([](int x){return x<6?(x+3)%6:x;}); add([](int x){return x<6?x/3*3+(x%3+1)%3:x;}); add([](int x){return x>=24?x:x/3*3+(3-x%3)%3;}); }
  fprintf(stderr,"mode %d cols %d rows %zu\n",mode,C,rows.size());
  auto print=[&](){ for(int r:st)for(auto&b:rows[r].orb){for(int x:b)printf("%c",'A'+x<='Z'?'A'+x:'a'+x-26);} puts(""); };
  if(mode!=3){ set<vector<int>> all; emit=[&]{vector<int> s=st;sort(s.begin(),s.end());all.insert(s);}; go(0); int cls=0; set<vector<int>> done; for(auto&s:all){ if(done.count(s))continue; cls++; for(auto&p:N){vector<int> t;for(int r:s)t.push_back(p[r]);sort(t.begin(),t.end());done.insert(t);} st=s;print(); } fprintf(stderr,"lists %zu classes under multipliers+row swap %d\n",all.size(),cls); return 0; }
  // mode 3: all ways to cover player 24, orbits under normaliser, one rep each
  B P24=0; for(int x=0;x<24;x++)P24|=((B)1)<<colOf[x][24]; set<vector<int>> firsts; 
  function<void(B)> f1=[&](B u){ if((u&P24)==P24){auto s=st;sort(s.begin(),s.end());firsts.insert(s);return;} int c0=0;while(!((P24>>c0)&1)||((u>>c0)&1))c0++; for(int r:by[c0])if(!(rows[r].m&u)){st.push_back(r);f1(u|rows[r].m);st.pop_back();}}; f1(0);
  set<vector<int>> done; vector<vector<int>> reps; for(auto&s:firsts){if(done.count(s))continue; reps.push_back(s); vector<vector<int>> q{s};done.insert(s); while(q.size()){auto t=q.back();q.pop_back();for(auto&p:N){vector<int> z;for(int r:t)z.push_back(p[r]);sort(z.begin(),z.end());if(done.insert(z).second)q.push_back(z);}}}
  fprintf(stderr,"first choices %zu orbits %zu\n",firsts.size(),reps.size());
  if(c<3)return 0; int k=atoi(a[2]),K=atoi(a[3]); emit=[&]{nsol++;print();}; 
  // split second level: cover of player 25
  B P25=0; for(int x=0;x<24;x++)P25|=((B)1)<<colOf[x][25]; long idx=0,nodes=0;
  for(auto&s:reps){ B u=0;for(int r:s)u|=rows[r].m; st=s; function<void(B)> f2=[&](B u){ if((u&P25)==P25){ nodes++; if(idx++%K==k)go(u); return;} int c0=0;while(!((P25>>c0)&1)||((u>>c0)&1))c0++; for(int r:by[c0])if(!(rows[r].m&u)){st.push_back(r);f2(u|rows[r].m);st.pop_back();}}; f2(u);}
  fprintf(stderr,"second-level nodes %ld solutions here %lld\n",nodes,nsol);
}

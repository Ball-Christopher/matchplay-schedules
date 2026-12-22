/* 14 bowlers, 5 + 6 weeks, 4 lane pairs: every lane layout of each round, up to renaming lane pairs and bowlers, and the least number of
   visits out of place WITHIN the rounds over all exact seasons with any allowed renaming of round 2. Complete, no randomness.
   A bowler's lane counts in a round are four 4-bit fields of a 16-bit word; a week is a vector of 14 words added in one go. In an exact
   season (2 or 3 visits everywhere) no round count passes 3, so any field reaching 4 prunes; so does a partial count of visits out.
   Layouts are kept once per multiset of rows (class B and the other twelve apart), up to the 24 lane renamings.
   usage: exact14 round1.txt round2.txt cap [list]   cap: look for seasons with visits out <= cap. list: for each total <= list, the fewest
   same-lane moves over every layout, week order and renaming that repeats no three or four, one BEST line each for write.py */
#include "lay.h"
#include <array>
#include <map>
#include <unordered_map>
#include <unordered_set>
#include <string>
typedef array<uint16_t,16> V; typedef array<uint16_t,14> Key; /* key: 2 B rows sorted, then 12 sorted */
struct KH{size_t operator()(const Key&k)const{uint64_t h=1469598103934665603ULL;for(auto x:k)h=(h^x)*1099511628211ULL;h^=h>>29;return h;}};
struct Opt{V a;vector<int> l;}; uint8_t Qf[65536],Ql[65536]; uint16_t P[24][65536]; int cap; long nodes=0,leaves=0;
struct Side{Round R;int B[2];vector<vector<Opt>> o;vector<int> seq;unordered_map<Key,pair<int,vector<int>>,KH> best;int mx;
  void prep(const char*f,bool r1){R.read(f);int F[14][5]={0};for(auto&w:R.g)for(auto&g:w)for(int i=0;i<g.s;i++)F[g.p[i]][g.s]++;int k=0;for(int b=0;b<14;b++)if(r1?F[b][2]==1:F[b][2]==1){if(k<2)B[k]=b;k++;}if(k!=2){printf("class B is not two bowlers\n");exit(1);}
    o.resize(R.W);for(int w=0;w<R.W;w++){auto&g=R.g[w];vector<int> l(g.size());unordered_set<string> seen; /* all legal lanes; two single 2s may share */
      struct D{static void go(size_t i,vector<G>&g,vector<int>&l,int*u,vector<Opt>&o){if(i==g.size()){Opt x;x.a.fill(0);for(size_t j=0;j<g.size();j++)for(int q=0;q<g[j].s;q++)x.a[g[j].p[q]]=1<<(4*l[j]);x.l=l;o.push_back(x);return;}int c=g[i].s>2?2:1;for(int x=0;x<4;x++)if(u[x]+c<=2){u[x]+=c;l[i]=x;go(i+1,g,l,u,o);u[x]-=c;}}};int u[4]={0};D::go(0,g,l,u,o[w]);}
    for(int w=0;w<R.W;w++)seq.push_back(w);sort(seq.begin(),seq.end(),[&](int a,int b){return o[a].size()<o[b].size();});} /* first week, all lanes distinct, fixes the lane names */
  Key key(const V&v){Key m;m.fill(0xffff);for(int p=0;p<24;p++){Key k;k[0]=P[p][v[B[0]]];k[1]=P[p][v[B[1]]];if(k[0]>k[1])swap(k[0],k[1]);int j=2;for(int b=0;b<14;b++)if(b!=B[0]&&b!=B[1])k[j++]=P[p][v[b]];sort(k.begin()+2,k.end());if(k<m)m=k;}return m;}
  unordered_set<Key,KH> raw; vector<int> ch;
  void go(int d,const V&v){nodes++;auto&O=o[seq[d]];bool last=d+1==R.W;int left=R.W-d-1;for(size_t i=0;i<(d?O.size():1);i++){V n;uint16_t bad=0;for(int b=0;b<16;b++){n[b]=v[b]+O[i].a[b];bad|=n[b]&0x4444;}if(bad)continue;
      int q=0;const uint8_t*T=last?Qf:Ql;for(int b=0;b<14;b++)q+=T[n[b]];if(q>mx)continue;ch[d]=i;
      if(!last){go(d+1,n);continue;}leaves++;if(keep){Key k=key(n);if(keep->count(k)){Leaf f;f.k=k;f.v=n;for(int x=0;x<R.W;x++)f.c[seq[x]]=ch[x];all.push_back(f);}continue;}Key r;for(int b=0;b<14;b++)r[b]=n[b];if(raw.size()<4000000&&!raw.insert(r).second)continue;Key k=key(n);if(!best.count(k))best[k]={q,ch};}}
  struct Leaf{Key k;V v;int c[6];};vector<Leaf> all;unordered_set<Key,KH>*keep=0;
  void run(int m){mx=m;ch.assign(R.W,0);V z;z.fill(0);go(0,z);raw.clear();}
};
bool joins(const Key&a,const Key&b,int p){uint16_t t[14];for(int i=0;i<14;i++)t[i]=P[p][b[i]];auto e=[&](int i,int j){uint16_t s=a[i]+t[j];/* each field 2 or 3 */return (s&0xeeee)==0x2222;};
  if(!((e(0,0)&&e(1,1))||(e(0,1)&&e(1,0))))return false;uint32_t adj[12];for(int i=0;i<12;i++){adj[i]=0;for(int j=0;j<12;j++)if(e(i+2,j+2))adj[i]|=1u<<j;if(!adj[i])return false;}
  int own[12];memset(own,-1,sizeof own);struct A{static bool go(int i,uint32_t*adj,int*own,uint32_t&s){uint32_t m;while((m=adj[i]&~s)){int j=__builtin_ctz(m);s|=1u<<j;if(own[j]<0||go(own[j],adj,own,s)){own[j]=i;return true;}}return false;}};
  for(int i=0;i<12;i++){uint32_t s=0;if(!A::go(i,adj,own,s))return false;}return true;}
int main(int ac,char**av){cap=atoi(av[3]);for(int x=0;x<65536;x++){int f=0,l=0;for(int i=0;i<4;i++){int c=x>>(4*i)&15;f+=c<1?1:c>2?c-2:0;l+=c>2?c-2:0;}Qf[x]=min(f,99);Ql[x]=min(l,99);}
  int p[4]={0,1,2,3},k=0;do{for(int x=0;x<65536;x++){int r=0;for(int i=0;i<4;i++)r|=(x>>(4*i)&15)<<(4*p[i]);P[k][x]=r;}k++;}while(next_permutation(p,p+4));
  Side a,b;a.prep(av[1],true);b.prep(av[2],false);clock_t t=clock();a.run(cap);map<int,int> h;int m1=99;for(auto&x:a.best){h[x.second.first]++;m1=min(m1,x.second.first);}
  printf("round 1: %ld leaves, %zu classes; visits out:",leaves,a.best.size());for(auto&x:h)printf(" %d:%d",x.first,x.second);printf("  %.1fs\n",(clock()-t)/1e6);fflush(stdout);if(m1==99){printf("none\n");return 0;}
  t=clock();leaves=nodes=0;b.run(cap-m1);h.clear();for(auto&x:b.best)h[x.second.first]++;printf("round 2 (at most %d out): %ld nodes %ld leaves, %zu classes; visits out:",cap-m1,nodes,leaves,b.best.size());for(auto&x:h)printf(" %d:%d",x.first,x.second);printf("  %.1fs\n",(clock()-t)/1e6);fflush(stdout);
  t=clock();vector<pair<int,pair<Key,vector<int>>>> A,C;for(auto&x:a.best)A.push_back({x.second.first,{x.first,x.second.second}});for(auto&x:b.best)C.push_back({x.second.first,{x.first,x.second.second}});
  auto by=[](auto&x,auto&y){return x.first<y.first;};sort(A.begin(),A.end(),by);sort(C.begin(),C.end(),by);long tests=0;map<int,long> tot;vector<pair<int,pair<Key,Key>>> want;unordered_set<Key,KH> wa,wb;
  for(auto&x:A)for(auto&y:C){if(x.first+y.first>cap)break;for(int p=0;p<24;p++){tests++;if(joins(x.second.first,y.second.first,p)){int s=x.first+y.first;tot[s]++;
      if(ac>4&&s<=atoi(av[4])){want.push_back({s,{x.second.first,y.second.first}});wa.insert(x.second.first);wb.insert(y.second.first);break;}}}}
  printf("tests %ld, exact seasons (class pairs) by visits out within rounds:",tests);for(auto&x:tot)printf(" %d:%ld",x.first,x.second);printf("  %.1fs\n",(clock()-t)/1e6);
  if(want.empty())return 0;t=clock();
  /* every layout of the wanted classes, every week order and every renaming: the fewest same-lane moves */
  a.keep=&wa;b.keep=&wb;a.run(cap);b.run(cap-m1);struct Lx{const Side::Leaf*f;int w[6],first[6][6];vector<int> ord[6];};
  auto expand=[&](Side&S,bool lastw){map<Key,vector<Lx>> M;for(auto&f:S.all){Lx x;x.f=&f;int W=S.R.W,c[6][6];for(int i=0;i<W;i++)for(int j=0;j<W;j++){c[i][j]=0;for(int z=0;z<14;z++)c[i][j]+=S.o[i][f.c[i]].a[z]==S.o[j][f.c[j]].a[z];}
      for(int i=0;i<6;i++)x.w[i]=999;vector<int> q(W);for(int i=0;i<W;i++)q[i]=i;do{int m=0;for(int i=1;i<W;i++)m+=c[q[i-1]][q[i]];int e=lastw?q[W-1]:q[0];if(m<x.w[e])x.w[e]=m,x.ord[e]=q;}while(next_permutation(q.begin(),q.end()));M[f.k].push_back(x);}return M;};
  auto MA=expand(a,true),MB=expand(b,false);printf("layouts in those classes: %zu and %zu\n",a.all.size(),b.all.size());vector<int> big1;vector<vector<int>> big2;for(auto&w:a.R.g)for(auto&g:w)if(g.s>2){int m=0;for(int i=0;i<g.s;i++)m|=1<<g.p[i];big1.push_back(m);}for(auto&w:b.R.g)for(auto&g:w)if(g.s>2)big2.push_back(vector<int>(g.p,g.p+g.s));
  map<int,int> bm;map<int,string> bs;long comb=0;
  for(auto&z:want){int s=z.first;if(!bm.count(s))bm[s]=999;int&B=bm[s];for(auto&x:MA[z.second.first])for(auto&y:MB[z.second.second])for(int p=0;p<24;p++){V u;for(int j=0;j<14;j++)u[j]=P[p][y.f->v[j]];
      uint32_t adj[14];bool ok=true;for(int i=0;i<14&&ok;i++){adj[i]=0;bool bi=i==a.B[0]||i==a.B[1];for(int j=0;j<14;j++)if((j==b.B[0]||j==b.B[1])==bi&&((x.f->v[i]+u[j])&0xeeee)==0x2222)adj[i]|=1u<<j;ok=adj[i];}if(!ok)continue;
      for(int e=0;e<a.R.W;e++)for(int f=0;f<b.R.W;f++){if(x.w[e]+y.w[f]>=B)continue;comb++;auto&la=a.o[e][x.f->c[e]].a;auto&lb=b.o[f][y.f->c[f]].a;
        static int dp[16384];static int8_t fr[16384];fill(dp,dp+16384,99);dp[0]=0;for(int m=0;m<16383;m++)if(dp[m]<99){int i=__builtin_popcount(m);for(uint32_t r=adj[i]&~m;r;r&=r-1){int j=__builtin_ctz(r),c=dp[m]+(la[i]==P[p][lb[j]]);if(c<dp[m|1<<j])dp[m|1<<j]=c,fr[m|1<<j]=j;}}
        int c=x.w[e]+y.w[f]+dp[16383];if(c>=B)continue;
        /* the matching bound beats the best so far: go through the matchings for one that repeats no three or four */
        static int own[14],bo[14];int lim=B-x.w[e]-y.w[f];bool got=false;struct Dm{static void go(int i,int used,int cost,int&lim,uint32_t*adj,const V&la,const V&lb,int p,const vector<int>&big1,const vector<vector<int>>&big2,bool&got){if(cost>=lim)return;
            if(i==14){for(auto&g:big2){int m=0;for(int j:g)m|=1<<own[j];for(int z:big1)if(z==m)return;}lim=cost;got=true;memcpy(bo,own,sizeof own);return;}
            for(uint32_t r=adj[i]&~used;r;r&=r-1){int j=__builtin_ctz(r);own[j]=i;go(i+1,used|1<<j,cost+(la[i]==P[p][lb[j]]),lim,adj,la,lb,p,big1,big2,got);}}};
        Dm::go(0,0,0,lim,adj,la,lb,p,big1,big2,got);if(!got)continue;c=x.w[e]+y.w[f]+lim;B=c;char q[64];sprintf(q,"BEST 0 %d 1 %d |",s,c);string o=q;for(int w:x.ord[e])o+=" "+to_string(w);for(int w:y.ord[f])o+=" "+to_string(w+a.R.W);o+=" |";
        for(int w=0;w<a.R.W;w++)for(int l:a.o[w][x.f->c[w]].l)o+=" "+to_string(l);for(int w=0;w<b.R.W;w++)for(int l:b.o[w][y.f->c[w]].l){int r=0;while(P[p][1<<4*l]!=1<<4*r)r++;o+=" "+to_string(r);}o+=" |";for(int j=0;j<14;j++)o+=" "+to_string(bo[j]);bs[s]=o;}}}
  printf("combinations %ld  %.1fs\n",comb,(clock()-t)/1e6);for(auto&x:bs)printf("%s\n",x.second.c_str());}

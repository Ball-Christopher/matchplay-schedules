/* Exact lanes, settled completely (after ../23-hybrid-25-31/lanecol.c, with shared lane pairs added).
   A lane pair's season holds, each week, nothing, one group or two doubles matches, and sees every bowler lo or hi times (excused bowlers: any number).
   Lists every such season, then covers the 64 groups with n disjoint ones.
   stdin as lanan (lin.py); usage: lanecover [excused bitmask] [max wraps] [max solutions] [out, appended in lanan format]  ->  number of lane seasons, FOUND or IMPOSSIBLE */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;
typedef uint64_t u64;struct U{int m;u64 g;int z;};struct S{u64 g;int z;};
int R,n,lo,hi,ex,mw=99,wk[64],ng,sfx[13];long lim=1,sols,nodes,cap=300000000;vector<U> opt[12];vector<S> A;const int FULL=(1<<24)-1;const char*outf;vector<u64> ch;
void rec(int w,int c1,int c2,u64 g,int z){ // lo=1 or 1..: c1 seen once or more, c2 seen hi times when hi==2
  int need=lo?FULL&~c1&~ex:0;if(__builtin_popcount(need)>sfx[w])return;if(z>mw||A.size()>20000000)return;
  if(w==R){A.push_back({g,z});return;}
  for(auto&o:opt[w]){if(o.m&(hi==2?c2:c1)&~ex)continue;rec(w+1,c1|o.m,c2|(c1&o.m),g|o.g,z+o.z);}}
void cov(u64 left,const vector<S>&L,int d,int z){nodes++;if(sols>=lim||nodes>cap)return;
  if(d==n){if(!left){sols++;if(outf){FILE*f=fopen(outf,"a");int w0=0;for(int w=0;w<R;w++){int st=w0;while(w0<ng&&wk[w0]==w)w0++;for(int l=0;l<n;l++)for(int i=st;i<w0;i++)if(ch[l]>>i&1)fprintf(f,"%d:%d ",l,i-st);fprintf(f,w==R-1?"\n":"| ");}fclose(f);}}return;}
  int cnt[64]={0};for(auto&s:L)for(u64 x=s.g;x;x&=x-1)cnt[__builtin_ctzll(x)]++;
  int b=-1;for(u64 x=left;x;x&=x-1){int i=__builtin_ctzll(x);if(b<0||cnt[i]<cnt[b])b=i;}if(b<0||!cnt[b])return;
  vector<S> B;for(auto&s:L)if(s.g>>b&1){B.clear();for(auto&t:L)if(!(t.g&s.g)&&z+s.z+t.z<=mw)B.push_back(t);ch.push_back(s.g);cov(left&~s.g,B,d+1,z+s.z);ch.pop_back();}}
int main(int c,char**v){if(c>1)ex=strtoul(v[1],0,0);if(c>2)mw=atoi(v[2]);if(c>3)lim=atol(v[3]);if(c>4)outf=v[4];
  if(scanf("%d%d",&R,&n)!=2)return 9;lo=R/n;hi=(R+n-1)/n;if(hi>2)return 8;int big[12]={0};
  for(int w=0;w<R;w++){int k;scanf("%d",&k);vector<U> d;int nb=0;for(int i=0;i<k;i++){int s,p,m=0;scanf("%d",&s);while(s--){scanf("%d",&p);m|=1<<(p-1);}U u{m,1ULL<<ng,0};wk[ng++]=w;opt[w].push_back(u);if(__builtin_popcount(m)==2)d.push_back(u);else nb++;big[w]=max(big[w],__builtin_popcount(m));}
    if(nb+(int)(d.size()+1)/2>n){puts("does not fit");return 1;}
    for(size_t i=0;i<d.size();i++)for(size_t j=0;j<i;j++){opt[w].push_back({d[i].m|d[j].m,d[i].g|d[j].g,1});big[w]=4;}
    if(nb+(int)(d.size()+1)/2<n)opt[w].push_back({0,0,0});}
  for(int w=R-1;w>=0;w--)sfx[w]=sfx[w+1]+big[w];
  rec(0,0,0,0,0);u64 all=ng==64?~0ULL:(1ULL<<ng)-1;cov(all,A,0,0);
  printf("lane seasons %zu, %s, solutions %ld, nodes %ld\n",A.size(),sols?"FOUND":nodes>cap?"STOPPED":"IMPOSSIBLE",sols,nodes);return !sols;}

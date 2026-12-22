// Take r blocks out of a draw and list every way to put r blocks back (nobody meets twice or repeats a lane pair).
// argv: r part nparts [maxsets]. stdin: SOL lines. Prints new draws as SOL lines (the original refill is skipped).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;typedef uint64_t u64;
static const int N=50,B=9;static int L[B][N];static long cls,found;static int nl[B][N],R;static vector<int> rm_;
struct St{u64 adj[N];uint16_t fr[N];};
static char nm[200];static long lim=0,nod=0;
static void solve(const St&s,int k,int last);
static void out(){ // skip the original
 bool same=true;for(int p=0;p<N&&same;p++){int a=0,b=0;for(int i=0;i<R;i++){a|=1<<L[rm_[i]][p];b|=1<<nl[i][p];}same=a==b;}
 if(same){ // same lane sets: compare groups
  bool all=true;for(int i=0;i<R&&all;i++){bool any=false;for(int j=0;j<R;j++)any|=!memcmp(nl[i],L[rm_[j]],sizeof nl[i]);all=any;}if(all)return;}
 found++;string t="SOL "+string(nm)+"_";for(int x:rm_)t+=char('0'+x);printf("%s",t.c_str());int i=0;for(int b=0;b<B;b++){bool r=find(rm_.begin(),rm_.end(),b)!=rm_.end();int*q=r?nl[i]:L[b];if(r)i++;for(int p=0;p<N;p++)printf(" %d",q[p]);}puts("");fflush(stdout);}
static void solve(const St&s,int k,int last){if(k==R){out();return;}
 vector<u64> cand[10];
 for(int l=0;l<10;l++){u64 V=0;for(int p=0;p<N;p++)if(s.fr[p]>>l&1)V|=1ull<<p;
  if(__builtin_popcountll(V)<5*(R-k))return;
  for(u64 a=V;a;a&=a-1){int p=__builtin_ctzll(a);u64 A=s.adj[p]&V&~((2ull<<p)-1);for(u64 b=A;b;b&=b-1){int q=__builtin_ctzll(b);u64 C=A&s.adj[q]&~((2ull<<q)-1);for(u64 c=C;c;c&=c-1){int r=__builtin_ctzll(c);u64 D=C&s.adj[r]&~((2ull<<r)-1);for(u64 d=D;d;d&=d-1){int t=__builtin_ctzll(d);for(u64 e=D&s.adj[t]&~((2ull<<t)-1);e;e&=e-1)
     cand[l].push_back(1ull<<p|1ull<<q|1ull<<r|1ull<<t|(e&-e));}}}}
  if((int)cand[l].size()<R-k)return;}
 // one block: one group per lane, all disjoint; bowler 0's lane increases from block to block
 u64 pick[10];
 auto rec=[&](auto&&self,vector<u64>*c,int left,u64 used)->void{nod++;if(!left){cls++;St q=s;int l0=0;for(int l=0;l<10;l++){for(u64 a=pick[l];a;a&=a-1){int p=__builtin_ctzll(a);nl[k][p]=l;q.adj[p]&=~pick[l];q.fr[p]&=~(1<<l);if(!p)l0=l;}}solve(q,k+1,l0);return;}
  int b=-1;for(int l=0;l<10;l++)if(left>>l&1&&(b<0||c[l].size()<c[b].size()))b=l;if(c[b].empty())return;
  // every uncovered bowler must still be coverable
  {u64 u=used;for(int l=0;l<10;l++)if(left>>l&1)for(u64 g:c[l])u|=g;if(u!=(1ull<<50)-1)return;}
  for(u64 g:c[b]){pick[b]=g;vector<u64> d[10];bool ok=true;for(int l=0;l<10&&ok;l++)if((left>>l&1)&&l!=b){d[l].reserve(c[l].size());for(u64 h:c[l])if(!(h&g))d[l].push_back(h);ok=!d[l].empty();}if(ok||left==(1<<b))self(self,d,left&~(1<<b),used|g);}};
 for(int l=0;l<=last;l++){auto&v=cand[l];v.erase(remove_if(v.begin(),v.end(),[](u64 g){return g&1;}),v.end());}
 rec(rec,cand,1023,0);}
int main(int c,char**a){R=atoi(a[1]);int part=c>2?atoi(a[2]):0,np=c>3?atoi(a[3]):1;static char line[20000];while(fgets(line,sizeof line,stdin)){if(strncmp(line,"SOL ",4))continue;int off;sscanf(line,"SOL %199s%n",nm,&off);char*q=line+off;for(int b=0;b<B;b++)for(int p=0;p<N;p++)L[b][p]=strtol(q,&q,10);
  int idx=0;long f0=found;for(int m=0;m<512;m++)if(__builtin_popcount(m)==R){if(idx++%np!=part)continue;rm_.clear();for(int b=0;b<B;b++)if(m>>b&1)rm_.push_back(b);St s;for(int p=0;p<N;p++){s.adj[p]=((1ull<<50)-1)&~(1ull<<p);s.fr[p]=1023;}
    for(int b=0;b<B;b++)if(!(m>>b&1))for(int p=0;p<N;p++){s.fr[p]&=~(1<<L[b][p]);for(int r=0;r<N;r++)if(L[b][p]==L[b][r])s.adj[p]&=~(1ull<<r);}
    long c0=cls,f1=found;solve(s,0,-1);if(getenv("V"))fprintf(stderr,"%s out",nm),fprintf(stderr," %03x: classes %ld new %ld nodes %ld\n",m,cls-c0,found-f1,nod);}
  fprintf(stderr,"%s r %d: block candidates %ld, new draws %ld\n",nm,R,cls,found-f0);}
}

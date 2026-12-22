/* Random S(2,4,25) with a symmetry of order 3 fixing f bowlers (f = 1 or 4): randomised exact cover of couple orbits by block orbits.
   usage: z3sts f seed seconds > blocks (one design per line, 50 blocks as 200 numbers) */
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <random>
#include <ctime>
#include <cstdint>
using namespace std;struct M{unsigned long long a[4]={0,0,0,0};bool operator==(const M&o)const{return a[0]==o.a[0]&&a[1]==o.a[1]&&a[2]==o.a[2]&&a[3]==o.a[3];}bool t(int i)const{return a[i>>6]>>(i&63)&1;}void s(int i){a[i>>6]|=1ULL<<(i&63);}};static inline bool meet(const M&x,const M&y){return (x.a[0]&y.a[0])|(x.a[1]&y.a[1])|(x.a[2]&y.a[2])|(x.a[3]&y.a[3]);}static inline M un(const M&x,const M&y){M r;for(int i=0;i<4;i++)r.a[i]=x.a[i]|y.a[i];return r;}static int f,s[64],id[64][64],no=0;struct O{M m;vector<vector<int>> b;};static vector<O> o;static vector<int> at[256];static mt19937_64 r;static long nodes,lim;static vector<int> st;
static bool rec(M c,M full){if(c==full)return true;if(++nodes>lim)return false;int bi=-1,bn=1e9;static thread_local int dummy;for(int i=0;i<no;i++)if(!c.t(i)){int n=0;for(int k:at[i])if(!meet(o[k].m,c)&&++n>=bn)break;if(n<bn){bn=n;bi=i;if(!n)return false;}}
 vector<int> v;for(int k:at[bi])if(!meet(o[k].m,c))v.push_back(k);shuffle(v.begin(),v.end(),r);for(int k:v){st.push_back(k);if(rec(un(c,o[k].m),full))return true;st.pop_back();if(nodes>lim)return false;}return false;}
int main(int c,char**a){f=atoi(a[1]);int nofix=c>5;const int V=atoi(a[4]);r.seed(atoi(a[2]));double T=atof(a[3]);for(int i=0;i<V;i++)s[i]=i<f?i:f+(i-f)/3*3+(i-f+1)%3;
 for(auto&x:id)for(int&y:x)y=-1;for(int i=0;i<V;i++)for(int j=0;j<i;j++)if(id[i][j]<0){int x=i,y=j;for(int t=0;t<3;t++){id[x][y]=id[y][x]=no;x=s[x];y=s[y];}no++;}
 for(int i=0;i<V;i++)for(int j=i+1;j<V;j++)for(int k=j+1;k<V;k++)for(int l=k+1;l<V;l++){vector<int> b={i,j,k,l};vector<vector<int>> B={b};for(int t=0;t<2;t++){auto q=B.back();for(int&x:q)x=s[x];sort(q.begin(),q.end());B.push_back(q);}
  if(B[1]<b||B[2]<b)continue;int n[256]={0};bool fx=B[1]==b,ok=true;M m;for(int x=0;x<4;x++)for(int y=0;y<x;y++){int q=id[b[x]][b[y]];n[q]++;m.s(q);}if(!fx)for(int q=0;q<no;q++)ok&=n[q]<2; 
  /* a couple of two fixed bowlers may only be in a fixed block */ if(!fx){int nf=0;for(int x:b)nf+=x<f;if(nf>1)ok=false;}if(!ok||(nofix&&fx))continue;if(fx)B.resize(1);for(int q=0;q<no;q++)if(m.t(q))at[q].push_back(o.size());o.push_back({m,B});}
 fprintf(stderr,"orbits of couples %d, of blocks %zu\n",no,o.size());M full;for(int i=0;i<no;i++)full.s(i);clock_t t0=clock();long tr=0,fo=0;while((clock()-t0)/1e6<T){st.clear();nodes=0;lim=c>6?atol(a[6]):3000;tr++;if(rec(M(),full)){fo++;for(int k:st)for(auto&b:o[k].b)for(int x:b)printf("%d ",x);puts("");}}fprintf(stderr,"tries %ld found %ld\n",tr,fo);}

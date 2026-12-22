/* Random S(2,4,25) with a symmetry of order 3 fixing f bowlers (f = 1 or 4): randomised exact cover of couple orbits by block orbits.
   usage: z3sts f seed seconds > blocks (one design per line, 50 blocks as 200 numbers) */
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <random>
#include <ctime>
#include <cstdint>
using namespace std;typedef unsigned __int128 M;static int f,s[25],id[25][25],no=0;struct O{M m;vector<vector<int>> b;};static vector<O> o;static vector<int> at[128];static mt19937_64 r;static long nodes,lim;static vector<int> st;
static bool rec(M c,M full){if(c==full)return true;if(++nodes>lim)return false;int bi=-1,bn=1e9;static thread_local int dummy;for(int i=0;i<no;i++)if(!(c>>i&1)){int n=0;for(int k:at[i])if(!(o[k].m&c)&&++n>=bn)break;if(n<bn){bn=n;bi=i;if(!n)return false;}}
 vector<int> v;for(int k:at[bi])if(!(o[k].m&c))v.push_back(k);shuffle(v.begin(),v.end(),r);for(int k:v){st.push_back(k);if(rec(c|o[k].m,full))return true;st.pop_back();if(nodes>lim)return false;}return false;}
int main(int c,char**a){f=atoi(a[1]);r.seed(atoi(a[2]));double T=atof(a[3]);for(int i=0;i<25;i++)s[i]=i<f?i:f+(i-f)/3*3+(i-f+1)%3;
 for(auto&x:id)for(int&y:x)y=-1;for(int i=0;i<25;i++)for(int j=0;j<i;j++)if(id[i][j]<0){int x=i,y=j;for(int t=0;t<3;t++){id[x][y]=id[y][x]=no;x=s[x];y=s[y];}no++;}
 for(int i=0;i<25;i++)for(int j=i+1;j<25;j++)for(int k=j+1;k<25;k++)for(int l=k+1;l<25;l++){vector<int> b={i,j,k,l};vector<vector<int>> B={b};for(int t=0;t<2;t++){auto q=B.back();for(int&x:q)x=s[x];sort(q.begin(),q.end());B.push_back(q);}
  if(B[1]<b||B[2]<b)continue;int n[128]={0};bool fx=B[1]==b,ok=true;M m=0;for(int x=0;x<4;x++)for(int y=0;y<x;y++){int q=id[b[x]][b[y]];n[q]++;m|=(M)1<<q;}if(!fx)for(int q=0;q<no;q++)ok&=n[q]<2; 
  /* a couple of two fixed bowlers may only be in a fixed block */ if(!fx){int nf=0;for(int x:b)nf+=x<f;if(nf>1)ok=false;}if(!ok)continue;if(fx)B.resize(1);for(int q=0;q<no;q++)if(m>>q&1)at[q].push_back(o.size());o.push_back({m,B});}
 fprintf(stderr,"orbits of couples %d, of blocks %zu\n",no,o.size());M full=((M)1<<no)-1;clock_t t0=clock();long tr=0,fo=0;while((clock()-t0)/1e6<T){st.clear();nodes=0;lim=3000;tr++;if(rec(0,full)){fo++;for(int k:st)for(auto&b:o[k].b)for(int x:b)printf("%d ",x);puts("");}}fprintf(stderr,"tries %ld found %ld\n",tr,fo);}

/* Walk among S(2,4,25): remove k blocks (those meeting a random set of bowlers most), list every way to refill, print new-looking ones.
   usage: refill designs.txt seed seconds kmin kmax nodes   (200 numbers a line). Prints refills whose invariant is not yet seen. */
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <random>
#include <ctime>
#include <cstdint>
#include <map>
using namespace std;typedef unsigned __int128 M;typedef vector<vector<int>> D;static mt19937_64 r;
/* invariant: for each block pair-free count of 3-block triangles closed by a block (Pasch-like), hashed over bowlers */
static uint64_t inv(const D&d){static int bl[25][25];for(int b=0;b<50;b++)for(int i:d[b])for(int j:d[b])if(i!=j)bl[i][j]=b;vector<uint32_t> mk(50);for(int b=0;b<50;b++)for(int x:d[b])mk[b]|=1u<<x;
 vector<uint64_t> h(50);for(int b=0;b<50;b++){map<int,int> c;for(int e=0;e<50;e++)if(e!=b&&!(mk[e]&mk[b])){int n=0;for(int f=0;f<50;f++)if(f!=b&&f!=e&&(mk[f]&mk[b])&&(mk[f]&mk[e]))for(int g=f+1;g<50;g++)if(g!=b&&g!=e&&(mk[g]&mk[b])&&(mk[g]&mk[e])&&(mk[f]&mk[g])&&!(mk[f]&mk[g]&(mk[b]|mk[e])))n++;c[n]++;}uint64_t q=1469598103934665603ULL;for(auto&x:c)q=(q^(x.first*1000+x.second))*1099511628211ULL;h[b]=q;}sort(h.begin(),h.end());uint64_t q=7;for(auto x:h)q=(q^x)*1099511628211ULL+(q>>29);return q;}
int main(int c,char**a){vector<D> P;map<uint64_t,int> seen;FILE*f=fopen(a[1],"r");int x;D cur;vector<int> b;while(fscanf(f,"%d",&x)==1){b.push_back(x);if(b.size()==4){cur.push_back(b);b.clear();if(cur.size()==50){uint64_t h=inv(cur);if(!seen[h]++)P.push_back(cur);cur.clear();}}}
 fprintf(stderr,"%zu designs, %zu by invariant\n",P.size(),seen.size());r.seed(atoi(a[2]));double T=atof(a[3]);int k0=atoi(a[4]),k1=atoi(a[5]);long lim=atol(a[6]);clock_t t0=clock();long n=0,cp=0,cap=0;
 while((clock()-t0)/1e6<T){n++;D d=P[r()%P.size()];int k=k0+r()%(k1-k0+1),s=3+r()%8;uint32_t S=0;while(__builtin_popcount(S)<s)S|=1u<<(r()%25);vector<pair<double,int>> o;for(int i=0;i<50;i++){int m=0;for(int y:d[i])m+=S>>y&1;o.push_back({-m+(r()%1000)/1000.0,i});}sort(o.begin(),o.end());
  D kp;static int id[25][25];uint32_t nb[25]={0};int no=0;for(int i=k;i<50;i++)kp.push_back(d[o[i].second]);for(int i=0;i<k;i++)for(int y:d[o[i].second])for(int z:d[o[i].second])if(y<z){id[y][z]=no++;nb[y]|=1u<<z;nb[z]|=1u<<y;}
  if(no>126)continue;vector<M> m;vector<vector<int>> bl;vector<vector<int>> at(no);for(int p=0;p<25;p++)for(int q=p+1;q<25;q++)if(nb[p]>>q&1){uint32_t u=nb[p]&nb[q]&(~0u<<(q+1));for(;u;u&=u-1){int t=__builtin_ctz(u);uint32_t w=u&nb[t]&(~0u<<(t+1));for(;w;w&=w-1){int z=__builtin_ctz(w);M e=(M)1<<id[p][q]|(M)1<<id[p][t]|(M)1<<id[p][z]|(M)1<<id[q][t]|(M)1<<id[q][z]|(M)1<<id[t][z];for(int i=0;i<no;i++)if(e>>i&1)at[i].push_back(m.size());m.push_back(e);bl.push_back({p,q,t,z});}}}
  M full=((M)1<<no)-1;long nd=0;vector<int> st;auto rec=[&](auto&&self,M cv)->void{if(cv==full){D e=kp;for(int i:st)e.push_back(bl[i]);cp++;uint64_t h=inv(e);if(!seen[h]++){P.push_back(e);for(auto&g:e)for(int y:g)printf("%d ",y);puts("");fflush(stdout);fprintf(stderr,"new after %ld removals (k %d)\n",n,k);}return;}if(++nd>lim)return;int bi=-1,bn=1<<30;for(int i=0;i<no;i++)if(!(cv>>i&1)){int q=0;for(int j:at[i])q+=!(m[j]&cv);if(q<bn){bn=q;bi=i;if(q<2)break;}}if(!bn)return;for(int j:at[bi])if(!(m[j]&cv)){st.push_back(j);self(self,cv|m[j]);st.pop_back();}};rec(rec,0);cap+=nd>lim;}
 fprintf(stderr,"removals %ld, refills %ld (incl. originals), capped %ld, designs %zu\n",n,cp,cap,P.size());}

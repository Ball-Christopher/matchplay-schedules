// Best lanes that move with Z7 for a 32-bowler design, exhaustively (lanes32.cpp anneals the same problem).
// Each pattern: all 4*7! placements of its base week and 7 shifts of its invariant week, reduced to visit-count vectors
// (4 layers x 8 lane offsets, a nibble each) with few visits off; then a join of the four patterns on the season rule.
// Season rule: every layer visits each lane pair 3 or 4 times; relaxed (R=1): one of lane pairs 1-7 may have 5, two others 3
// (a second round: that bowler takes the name of someone whose three-visit lane pair in round 1 is that one).
// Totals are per orbit of 7. in: lines of f21dfs. usage: exact32 R cap out [N]   finds the best total <= cap per design; with N, writes N solutions of total <= cap
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <unordered_map>
#include <map>
#include <array>
using namespace std; typedef uint32_t u32; typedef uint64_t u64;
struct V{u32 a[4];int e;int id;}; int G[4][8][4],tr[3][4],R; u32 S0;
static inline bool ok(u32 t){if(((t+0x55555555u)&0x88888888u)!=0x88888888u)return false;if((t+0x22222222u)&0x88888888u)return false;u32 f=(t+0x33333333u)&0x88888888u;return !f||(R&&!(f>>28)&&!(f&(f-1)));}
static int over(const V&v){int s=0;for(u32 x:v.a)for(int o=0;o<8;o++)s+=max(0,(int)(x>>4*o&15)-1);return s;} // long: sum|c-1| = 2*over
struct Pat{vector<V> v;vector<array<signed char,9>> how;};
static Pat gen(int p,int cap){ // cap on over
 Pat P;map<array<u32,4>,int> seen;int perm[8];bool us[8]={};bool fx[8];for(int g=0;g<8;g++){fx[g]=false;for(int x:G[p][g])fx[g]|=x>=28;}
 for(int cc=0;cc<(p<3?7:1);cc++){V v;memset(&v,0,sizeof v);if(p<3)for(int i=0;i<4;i++)v.a[i]+=1u<<4*((cc-tr[p][i]+7)%7);
  auto rec=[&](auto&&self,int l,V&w)->void{if(l<0){V z=w;z.e=over(w);array<u32,4> k={w.a[0],w.a[1],w.a[2],w.a[3]};if(seen.count(k))return;seen[k]=1;z.id=P.how.size();array<signed char,9> h;for(int i=0;i<8;i++)h[i]=perm[i];h[8]=cc;P.how.push_back(h);P.v.push_back(z);return;}
   for(int g=0;g<8;g++)if(!us[g]&&!(l==7&&fx[g])){V z=w;for(int x:G[p][g])if(x<28)z.a[x/7]+=1u<<4*(l==7?7:(l-x%7+7)%7);if(over(z)>cap)continue;us[g]=true;perm[l]=g;self(self,l-1,z);us[g]=false;}};
  rec(rec,7,v);}
 sort(P.v.begin(),P.v.end(),[](const V&a,const V&b){return a.e<b.e;});return P;}
static u32 rot(u32 x,int s){u32 r=x&0xF0000000u;for(int o=0;o<7;o++)r|=(x>>4*o&15)<<4*((o+s)%7);return r;}
int main(int c,char**a){R=atoi(a[1]);int CAP=atoi(a[2]);FILE*out=fopen(a[3],"w");int inst=0;long NS=c>4?atol(a[4]):0;
 while(scanf("%d",&G[0][0][0])==1){for(int k=1;k<128;k++)if(scanf("%d",&G[0][0][0]+k)!=1)return 1;for(auto&q:tr)for(int&x:q)if(scanf("%d",&x)!=1)return 1;
  // minimum over the four patterns first
  Pat P[4];int m[4];for(int p=0;p<4;p++){int cp=0;for(;;cp++){P[p]=gen(p,cp);if(P[p].v.size())break;}m[p]=P[p].v[0].e;}
  int base=2*(m[0]+m[1]+m[2])+m[3];int best=-1;size_t nn[4]={};if(base<=CAP){int sl=CAP-base;for(int p=0;p<4;p++){P[p]=gen(p,m[p]+(p<3?sl/2:sl));nn[p]=P[p].v.size();}
   vector<V> C;for(auto&v:P[2].v)for(int s=0;s<7;s++){V z=v;for(int i=0;i<4;i++)z.a[i]=rot(v.a[i],s);z.id=v.id*7+s;C.push_back(z);}
   vector<V> B;for(auto&v:P[1].v)for(int s=0;s<7;s++){V z=v;for(int i=0;i<4;i++)z.a[i]=rot(v.a[i],s);z.id=v.id*7+s;B.push_back(z);}
   unordered_map<u32,vector<int>> H;for(int i=0;i<(int)C.size();i++)H[C[i].a[0]].push_back(i);
   // allowed layer vectors
   vector<u32> A0;for(int s=0;s<8;s++){A0.push_back(0x44444444u-(1u<<4*s));}if(R)for(int f=0;f<7;f++)for(int x=0;x<8;x++)for(int y=x+1;y<8;y++)if(x!=f&&y!=f)A0.push_back(0x44444444u+(1u<<4*f)-(1u<<4*x)-(1u<<4*y));
   int lim=CAP;long ns=0;unordered_map<u32,vector<int>> memo; // sums of layer 0 -> matching C, sorted
   for(auto&w:P[3].v){if(w.e+2*(m[0]+m[1]+m[2])>lim)break;for(auto&x:P[0].v){int e1=w.e+2*x.e;if(e1+2*(m[1]+m[2])>lim)break;V t;for(int i=0;i<4;i++)t.a[i]=w.a[i]+x.a[i];
    for(auto&y:B){int e2=e1+2*y.e;if(e2+2*m[2]>lim)break;u32 s=t.a[0]+y.a[0];auto it=memo.find(s);if(it==memo.end()){vector<int> r;if(!((s+0x22222222u)&0x88888888u))for(u32 q:A0){bool g=true;for(int o=0;o<8;o++)g&=(q>>4*o&15)>=(s>>4*o&15);if(!g)continue;auto h=H.find(q-s);if(h!=H.end())r.insert(r.end(),h->second.begin(),h->second.end());}sort(r.begin(),r.end());it=memo.emplace(s,r).first;}
     for(int k:it->second){auto&z=C[k];int e3=e2+2*z.e;if(e3>lim)break;if(ok(t.a[1]+y.a[1]+z.a[1])&&ok(t.a[2]+y.a[2]+z.a[2])&&ok(t.a[3]+y.a[3]+z.a[3])){{if(NS){if(++ns>NS)goto done;if(best<0||e3<best)best=e3;}else{best=e3;lim=e3-1;}}
       fprintf(out,"# design %d total %d\n32 31 4 8 7 8 8\n",inst,7*e3);int od[4]={0,3,1,2};for(int p:od){const V&u=p==0?x:p==3?w:p==1?y:z;int sh=p==1||p==2?u.id%7:0;auto h=P[p].how[p==1||p==2?u.id/7:u.id];
        if(p<3){for(int l=0;l<7;l++)for(int i=0;i<4;i++)fprintf(out,"%d ",7*i+(l-sh-h[8]+14+tr[p][i])%7+1);fprintf(out,"29 30 31 32\n");}
        for(int d=0;d<7;d++){for(int l=0;l<8;l++){int g=l==7?h[7]:h[(l-sh-d+14)%7];for(int q:G[p][g])fprintf(out,"%d ",(q<28?q/7*7+(q%7+d)%7:q)+1);}fputs("\n",out);}}
       fflush(out);if(!NS)break;}}}}}done:;}
  printf("%d min %d %d %d + %d base %d vectors %zu %zu %zu %zu best %d = %d\n",inst++,2*m[0],2*m[1],2*m[2],m[3],base,nn[0],nn[1],nn[2],nn[3],best,7*best);fflush(stdout);}
}

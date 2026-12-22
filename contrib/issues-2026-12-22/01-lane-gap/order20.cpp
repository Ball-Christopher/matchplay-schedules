// For each 19-week set of foursomes (95 20-bit masks on a line): list every lane assignment with exact season lanes,
// and decide whether some week order keeps opponent spread <= 2 and lane gap <= CAP after every week.
// Order search is over subsets of weeks (both gaps depend only on the subset). usage: order20 CAP [first last] < designs
// line: index, usable subsets by meetings, lane assignments, how many have an order, deepest week reached
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std; typedef unsigned __int128 u128; typedef uint32_t u32; typedef uint64_t u64;
const int B=19,L=5; const u32 all=(1u<<20)-1; u32 g[B][L]; int CAP;
struct Lane{int w[B];u64 lo,hi;}; vector<Lane> cand[L]; int cur[B];
int pc(u32 x){return __builtin_popcount(x);}
void en(int w,u32 a,u32 b,u32 c,u32 d){int rem=B-w; if(pc(all^a)+pc(all^b)+pc(all^c)>4*rem)return;
  if(!rem){Lane x;x.lo=0;x.hi=(u64)(all^d)<<31;for(int i=0;i<B;i++){x.w[i]=cur[i];int z=i*L+cur[i];if(z<64)x.lo|=1ull<<z;else x.hi|=1ull<<(z-64);}cand[cur[0]].push_back(x);return;}
  u32 rq=rem==1?all^c:rem==2?all^b:rem==3?all^a:0;
  for(int i=0;i<L;i++){u32 q=g[w][i];if((q&d)||(q&rq)!=rq)continue;cur[w]=i;en(w+1,a|q,b|(a&q),c|(b&q),d|(c&q));}}
u128 pm[B]; typedef unsigned __int128 M; struct P{u64 a[3];};
// 190 couples as three words
struct S3{u64 w[3];}; S3 mt[B];
vector<int> R[B+1]; vector<char> okm; vector<int> idx; u64 nas=0,nok=0; int deep=0; int design;
struct St{u128 c[5];}; vector<vector<char>> al; vector<vector<St>> st;
void order(const Lane**s){ u128 v[B]; for(int t=0;t<B;t++){v[t]=0;for(int l=0;l<L;l++)v[t]|=(u128)g[t][s[l]->w[t]]<<(20*l);}
  auto any=[](u128 m){return (u32)((m|m>>20|m>>40|m>>60|m>>80)&all);}; const u128 F=((u128)1<<100)-1;
  nas++; for(int k=0;k<=B;k++)fill(al[k].begin(),al[k].end(),0); al[0][0]=1; for(auto&z:st[0][0].c)z=0; int far=0;
  for(int k=0;k<B;k++){bool some=false; for(size_t i=0;i<R[k].size();i++)if(al[k][i]){int S=R[k][i];St&x=st[k][i];
      for(int t=0;t<B;t++)if(!(S>>t&1)){int N=S|1<<t;int j=idx[N];if(j<0||al[k+1][j])continue; St y;u128 q=v[t];y.c[0]=x.c[0]|q;for(int h=1;h<5;h++)y.c[h]=x.c[h]|(x.c[h-1]&q);
        if(k+1<B){ bool bad=false; for(int h=0;h+CAP<5;h++) if(any(y.c[h+CAP])&any(F&~y.c[h])){bad=true;break;} if(bad)continue;}
        al[k+1][j]=1;st[k+1][j]=y;some=true;}}
    if(some)far=k+1;else break;}
  deep=max(deep,far==B?B:far); if(far==B){nok++; if(nok==1||CAP==2){ // backtrack
      int S=(1<<B)-1; vector<int> o; for(int k=B;k>0;k--)for(int t=0;t<B;t++)if(S>>t&1){int j=idx[S^1<<t];if(j<0||!al[k-1][j])continue;
          // confirm the step is legal from the predecessor's own state: counts depend on the subset only, so it is
          o.push_back(t);S^=1<<t;break;}
      printf("SOL %d order",design);for(int k=B-1;k>=0;k--)printf(" %d",o[k]);printf(" lanes");for(int k=B-1;k>=0;k--){printf(" ");for(int l=0;l<L;l++)printf("%d",s[l]->w[o[k]]);}puts("");}}}
const Lane*sel[L];
void cover(int d,vector<const Lane*>*o){if(d==L){order(sel);return;}vector<const Lane*> n[L];for(auto a:o[d]){bool ok=true;for(int j=d+1;j<L&&ok;j++){n[j].clear();for(auto b:o[j])if(!(a->lo&b->lo)&&!(a->hi&b->hi))n[j].push_back(b);ok=!n[j].empty();}if(!ok)continue;sel[d]=a;cover(d+1,n);}}
int main(int c,char**v){CAP=atoi(v[1]);int f=c>2?atoi(v[2]):0,l=c>3?atoi(v[3]):1<<30;long tot=0;
  for(design=0;;design++){for(auto&w:g)for(auto&q:w)if(scanf("%u",&q)!=1){fprintf(stderr,"designs %d assignments %ld\n",design,tot);return 0;} if(design<f||design>=l)continue;
    int id[20][20],n=0;for(int i=0;i<20;i++)for(int j=i+1;j<20;j++)id[i][j]=n++;
    for(int t=0;t<B;t++){mt[t]={{0,0,0}};for(u32 q:g[t])for(int i=0;i<20;i++)for(int j=i+1;j<20;j++)if(q>>i&1&&q>>j&1)mt[t].w[id[i][j]/64]|=1ull<<(id[i][j]%64);}
    // subsets with opponent spread <= 2, reachable from the empty set and leading to the full set
    vector<char> fw(1<<B,0),bw(1<<B,0);fw[0]=1;const u64 T[3]={~0ull,~0ull,(1ull<<62)-1};
    for(int S=1;S<1<<B;S++){bool r=false;for(int x=S;x&&!r;x&=x-1)r=fw[S^(x&-x)];if(!r)continue; S3 a={{0,0,0}},b=a,d=a;for(int x=S;x;x&=x-1){S3&m=mt[__builtin_ctz(x)];for(int h=0;h<3;h++){d.w[h]|=b.w[h]&m.w[h];b.w[h]|=a.w[h]&m.w[h];a.w[h]|=m.w[h];}}
      bool three=d.w[0]|d.w[1]|d.w[2],zero=a.w[0]!=T[0]||a.w[1]!=T[1]||a.w[2]!=T[2];fw[S]=!(three&&zero);}
    bw[(1<<B)-1]=fw[(1<<B)-1];for(int S=(1<<B)-2;S>=0;S--)if(fw[S])for(int t=0;t<B&&!bw[S];t++)if(!(S>>t&1))bw[S]=bw[S|1<<t];
    idx.assign(1<<B,-1);long R0=0;for(auto&r:R)r.clear();for(int S=0;S<1<<B;S++)if(bw[S]&&fw[S]){auto&r=R[pc(S)];idx[S]=r.size();r.push_back(S);R0++;}
    nas=nok=0;deep=0; if(R0){al.assign(B+1,{});st.assign(B+1,{});for(int k=0;k<=B;k++)al[k].resize(R[k].size()),st[k].resize(R[k].size());
      for(auto&x:cand)x.clear();en(0,0,0,0,0);vector<const Lane*> o[L];for(int i=0;i<L;i++)for(auto&x:cand[i])o[i].push_back(&x);cover(0,o);}
    tot+=nas;printf("%d subsets %ld lanes %llu ok %llu deep %d\n",design,R0,nas,nok,deep);fflush(stdout);}}

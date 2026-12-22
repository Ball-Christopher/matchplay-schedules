// Complete search for PERFECT base weeks over Z3^2 x 4 layers that are invariant under a
// symmetry g of prime order: bowler (i,x)->(pi i, M x + c_i), lane l -> M l + t.
// Perfect: 16 same-layer classes once each, mixed differences at most once, offsets
// f(b)-b a permutation in every layer. Exact cover with one candidate per lane orbit.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <map>
#include <set>
#include <algorithm>
using namespace std; typedef unsigned __int128 u128; typedef unsigned long long u64;
struct B{u64 a,b,c; bool hit(const B&o)const{return (a&o.a)|(b&o.b);} B operator|(const B&o)const{return{a|o.a,b|o.b,c|o.c};}};
// a: points 0-35, pure classes 36-51 ; b: mixed 0-53 ; c: offsets 0-35
int add_(int x,int y){return (x%3+y%3)%3+3*((x/3+y/3)%3);} int neg(int x){return (3-x%3)%3+3*((3-x/3)%3);} int sub_(int x,int y){return add_(x,neg(y));}
int mul(const int*M,int x){int u=x%3,v=x/3;return (M[0]*u+M[1]*v)%3+3*((M[2]*u+M[3]*v)%3);}
int purei[9],mixb[4][4]; B pairb[36][36];
int BUD=0; static inline int dup(const B&m){return __builtin_popcountll(m.a&((1ull<<36)-1))-__builtin_popcountll(m.c);} long limit_; long nsol; vector<array<int,36>> sols; long nodes;
struct Cand{B m; int pts[4];};
int norb; int orbrep[9],orblen[9]; vector<Cand> cand[9]; int gp[36],gl[9]; int pickc[9][4];
void rec(int k,vector<vector<Cand>>&ls,B used){ if(nodes>limit_||nsol>20000)return; nodes++;
 if(k==norb){ nsol++; array<int,36> L; for(int o=0;o<norb;o++){int l=orbrep[o];int q[4];for(int a=0;a<4;a++)q[a]=pickc[o][a];for(int s=0;s<orblen[o];s++){for(int a=0;a<4;a++){L[q[a]]=l;q[a]=gp[q[a]];}l=gl[l];}} sols.push_back(L);return;}
 // choose smallest list
 int b=-1; for(int o=0;o<norb;o++)if(pickc[o][0]<0&&(b<0||ls[o].size()<ls[b].size()))b=o;
 if(ls[b].empty())return;
 for(auto&c:ls[b]){ for(int a=0;a<4;a++)pickc[b][a]=c.pts[a]; B u=used|c.m; vector<vector<Cand>> n(9); bool ok=true;
  u64 av=u.a,cv=u.c; for(int o=0;o<norb&&ok;o++)if(pickc[o][0]<0){for(auto&d:ls[o])if(!d.m.hit(c.m)&&dup(d.m|u)<=BUD){n[o].push_back(d);av|=d.m.a;cv|=d.m.c;} ok=!n[o].empty();}
  if(ok&&av==((1ull<<52)-1)&&__builtin_popcountll(cv)>=36-BUD)rec(k+1,n,u); pickc[b][0]=-1; if(nodes>limit_)return;}
}
int main(int argc,char**argv){ limit_=atol(argv[1]); BUD=argc>2?atoi(argv[2]):0; int MS=argc>3?atoi(argv[3]):0; int pn=0; for(int x=1;x<9;x++)if(x<neg(x)){purei[x]=purei[neg(x)]=pn++;} int mn=0; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)mixb[i][j]=mn++;
 for(int p=0;p<36;p++)for(int q=0;q<36;q++)if(p!=q){B z{0,0,0};int i=p/9,j=q/9,x=p%9,y=q%9; if(i==j)z.a=1ull<<(36+4*i+purei[sub_(x,y)]); else if(i<j)z.b=1ull<<(9*mixb[i][j]+sub_(y,x)); else z.b=1ull<<(9*mixb[j][i]+sub_(x,y)); pairb[p][q]=z;}
 int Ms[4][4]={{1,0,0,1},{2,0,0,2},{1,0,0,2},{1,1,0,1}}; const char*nm[4]={"I","-I","R","U"};
 struct Pi{int p[4];int ord;const char*n;}; Pi pis[5]={{{0,1,2,3},1,"id"},{{1,0,2,3},2,"(01)"},{{1,0,3,2},2,"(01)(23)"},{{1,2,0,3},3,"(012)"},{{0,1,2,3},1,"-"}};
 for(int mi=MS;mi<4;mi++)for(int pi=0;pi<4;pi++){ int om=mi==0?1:mi==3?3:2; int op=pis[pi].ord; int ord=0; if((om==1||om==2)&&(op==1||op==2)&&om*op>1)ord=2; vector<int> tr={0}; if((om==1||om==3)&&(op==1||op==3)){ord=3; if(om==1)tr={0,1,2,3,4,5,6,7,8}; else tr={0,3,6};} if(!ord)continue;
  vector<array<int,5>> cs; if(ord==2)cs.push_back({0,0,0,0,0}); else { if(op==3){for(int c3:tr)for(int t:tr)cs.push_back({0,0,0,c3,t});} else for(int a:tr)for(int b:tr)if(a<=b)for(int c:tr)if(b<=c)for(int d:tr)if(c<=d)for(int t:tr)cs.push_back({a,b,c,d,t}); }
  for(auto&c:cs){ for(int p=0;p<36;p++)gp[p]=9*pis[pi].p[p/9]+add_(mul(Ms[mi],p%9),c[p/9]); for(int l=0;l<9;l++)gl[l]=add_(mul(Ms[mi],l),c[4]);
   bool idp=true;for(int p=0;p<36;p++)idp&=gp[p]==p; if(idp&&c[4]==0)continue;
   norb=0; bool seen[9]={0}; for(int l=0;l<9;l++)if(!seen[l]){int k=0,x=l;do{seen[x]=1;x=gl[x];k++;}while(x!=l);orbrep[norb]=l;orblen[norb++]=k;}
   vector<vector<Cand>> ls(9); bool ok=true;
   for(int o=0;o<norb;o++){ int l0=orbrep[o]; for(int a=0;a<36;a++)for(int b=a+1;b<36;b++)for(int d=b+1;d<36;d++)for(int e=d+1;e<36;e++){ int q[4]={a,b,d,e}; int l=l0; B m{0,0,0}; bool good=true; 
      if(orblen[o]<ord){ u64 s=0,t=0;for(int k=0;k<4;k++){s|=1ull<<q[k];t|=1ull<<gp[q[k]];} if(s!=t)continue; }
      for(int s=0;s<orblen[o]&&good;s++){ for(int k=0;k<4&&good;k++){B z{1ull<<q[k],0,1ull<<(9*(q[k]/9)+sub_(l,q[k]%9))}; if(z.hit(m))good=false; m=m|z; for(int j=0;j<k&&good;j++){if(pairb[q[k]][q[j]].hit(m))good=false;m=m|pairb[q[k]][q[j]];}} for(int k=0;k<4;k++)q[k]=gp[q[k]]; l=gl[l];}
      if(good&&dup(m)<=BUD)ls[o].push_back({m,{a,b,d,e}}); }
    if(ls[o].empty()){ok=false;} pickc[o][0]=-1; }
   nsol=0;nodes=0;sols.clear(); if(ok)rec(0,ls,B{0,0,0});
   size_t mx=0;for(int o=0;o<norb;o++)mx=max(mx,ls[o].size());
   fprintf(stderr,"M=%s pi=%s c=%d%d%d%d t=%d lanesorb=%d maxcand=%zu nodes=%ld %s solutions=%ld\n",nm[mi],pis[pi].n,c[0],c[1],c[2],c[3],c[4],norb,mx,nodes,nodes>limit_?"CUT":"complete",nsol);
   for(auto&L:sols){{int bad=0,oc=0;for(int i=0;i<4;i++){int m=0;for(int x=0;x<9;x++)m|=1<<sub_(L[9*i+x],x);int e=9-__builtin_popcount(m);oc+=e;bad+=e>0;}printf("%d %d",bad,oc);}for(int x:L)printf(" %d",x);puts("");} fflush(stdout);
  }}
}

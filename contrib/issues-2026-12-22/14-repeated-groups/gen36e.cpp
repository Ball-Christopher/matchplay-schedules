// 36 trios, round 2 as 2 + 16 + 17 weeks with a Z_3 x Z_3 symmetry (four point orbits of 9, 70 kinds of couple).
// F = two fixed weeks; M = two kinds of F that match all bowlers; the 16 weeks take every kind but F-M (one base week developed over
// 9 weeks + 7 fixed weeks), the 17 weeks every kind but M (one base week + 8 fixed weeks).  Exact cover for the base weeks.
//   gen36 SEED SECONDS NODES EMBED     EMBED: lines of 72 (F, in slots) + 36 (name of each slot); then round 1's trios are avoided exactly.
//   Output is in names.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <cstdint>
#include <ctime>
#include <algorithm>
#include <array>
#include <map>
#include <string>
using namespace std;typedef unsigned __int128 H;typedef uint64_t M;int orb[36][36];int add(int x,int y){return (x%3+y%3)%3+3*((x/3+y/3)%3);}int neg(int x){return (3-x%3)%3+3*((3-x/3)%3);}
struct T{M p;H o;array<signed char,3> t;M id;};static M canon(int x,int y,int z){M b=~0ull;for(int s=0;s<9;s++){M m=1ull<<(x/9*9+add(x%9,s))|1ull<<(y/9*9+add(y%9,s))|1ull<<(z/9*9+add(z%9,s));b=min(b,m);}return b;}
vector<M> used;static bool isused(M i){return find(used.begin(),used.end(),i)!=used.end();}vector<T> tr,at[36];struct Fx{H o;int i;M a,b;vector<array<int,3>> t;};vector<Fx> fx;mt19937_64 g;long nodes,lim_;vector<T> st;
bool rec(M pts,H R){if(!pts)return true;if(++nodes>lim_)return false;int bx=0,bc=1e9;for(M y=pts;y;y&=y-1){int x=__builtin_ctzll(y),c=0;for(auto&t:at[x])if(!(t.p&~pts)&&!(t.o&~R)&&++c>=bc)break;if(c<bc){bc=c;bx=x;if(!c)return false;if(c==1)break;}}
 // every kind left must still fit: cheap check on the point only
 for(auto&t:at[bx])if(!(t.p&~pts)&&!(t.o&~R)){st.push_back(t);if(rec(pts&~t.p,R&~t.o))return true;st.pop_back();if(nodes>lim_)return false;}return false;}
int dup=0,DUP=getenv("DUP")?atoi(getenv("DUP")):1;bool pick(H R,int k,vector<int>&c,int&tries){if(!k)return true;if(--tries<0)return false;for(int a=0;a<60;a++){int i=g()%fx.size();if((fx[i].o&~R)||isused(fx[i].a))continue;int e=isused(fx[i].b);if(e>dup)continue;dup-=e;c.push_back(i);if(pick(R&~fx[i].o,k-1,c,tries))return true;c.pop_back();dup+=e;}return false;}
long full=0,sols[2]={0,0};
bool part(H R,int nf,vector<int>&c,vector<T>&b){c.clear();nodes=0;int tries=300;dup=nf==8?DUP:0;if(!pick(R,nf,c,tries))return false;for(int i:c)R&=~fx[i].o;st.clear();nodes=0;
 // only trios inside R
 for(auto&v:at)v.clear();for(auto&t:tr)if(!(t.o&~R)&&!isused(t.id))for(int x:t.t)at[x].push_back(t);bool ok=rec((1ull<<36)-1,R);if(nodes<=lim_)full++;b=st;return ok;}
int main(int a,char**v){g.seed(atoi(v[1]));double S=atof(v[2]);lim_=atol(v[3]);int n=0;for(auto&r:orb)for(int&x:r)x=-1;for(int x=0;x<36;x++)for(int y=x+1;y<36;y++)if(orb[x][y]<0){for(int s=0;s<9;s++){int p=x/9*9+add(x%9,s),q=y/9*9+add(y%9,s);orb[p][q]=orb[q][p]=n;}n++;}fprintf(stderr,"kinds %d\n",n);
 for(int x=0;x<36;x++)for(int y=x+1;y<36;y++)for(int z=y+1;z<36;z++){int p=orb[x][y],q=orb[x][z],r=orb[y][z];if(p==q||p==r||q==r)continue;tr.push_back({1ull<<x|1ull<<y|1ull<<z,(H)1<<p|(H)1<<q|(H)1<<r,{(signed char)x,(signed char)y,(signed char)z},canon(x,y,z)});}
 for(int i=0;i<4;i++)for(int d:{1,3,4,5})for(int s=0;s<9;s++)for(int u=0;u<9;u++){int o[3],k=0;for(int j=0;j<4;j++)if(j!=i)o[k++]=j;Fx w;w.i=i;w.o=0;for(int x=0;x<9;x++)w.t.push_back({9*o[0]+x,9*o[1]+add(x,s),9*o[2]+add(x,u)});M dn=0;for(int x=0;x<9;x++)if(!(dn>>x&1)){int y=add(x,d),z=add(y,d);dn|=1ull<<x|1ull<<y|1ull<<z;w.t.push_back({9*i+x,9*i+y,9*i+z});}for(auto&t:w.t)w.o|=(H)1<<orb[t[0]][t[1]]|(H)1<<orb[t[0]][t[2]]|(H)1<<orb[t[1]][t[2]];w.a=canon(w.t[0][0],w.t[0][1],w.t[0][2]);w.b=canon(w.t[9][0],w.t[9][1],w.t[9][2]);fx.push_back(w);}
 H all=((H)1<<n)-1;clock_t c0=clock();long tot=0,tryA=0;int found=0;
 static bool bad_[37][37][37];{FILE*f=fopen("tmp/r1_36","r");int z[3];while(fscanf(f,"%d%d%d",z,z+1,z+2)==3){sort(z,z+3);do bad_[z[0]][z[1]][z[2]]=1;while(next_permutation(z,z+3));}}
 FILE*ef=fopen(v[4],"r");vector<vector<int>>em;{vector<int>r(108);while([&]{for(int&x:r)if(fscanf(ef,"%d",&x)!=1)return false;return true;}())em.push_back(r);}
 vector<T> tr0=tr;vector<Fx> fx0=fx;map<string,int>dummy;long eA=0;
 while((clock()-c0)/double(CLOCKS_PER_SEC)<S){auto&e=em[g()%em.size()];int*nm=&e[72];auto okO=[&](int x,int y,int z){for(int s=0;s<9;s++)if(bad_[nm[x/9*9+add(x%9,s)]][nm[y/9*9+add(y%9,s)]][nm[z/9*9+add(z%9,s)]])return false;return true;};
  tr.clear();for(auto&t:tr0)if(okO(t.t[0],t.t[1],t.t[2]))tr.push_back(t);fx.clear();for(auto&w:fx0)if(okO(w.t[0][0],w.t[0][1],w.t[0][2])&&okO(w.t[9][0],w.t[9][1],w.t[9][2]))fx.push_back(w);
  H FF[2]={0,0};M fid[4];int fi=0;for(int w=0;w<2;w++)for(int l=0;l<12;l++){int*z=&e[w*36+l*3];FF[w]|=(H)1<<orb[z[0]][z[1]]|(H)1<<orb[z[0]][z[2]]|(H)1<<orb[z[1]][z[2]];M id=canon(z[0],z[1],z[2]);if(!l||l==9)fid[fi++]=id;}H F=FF[0]|FF[1];
  vector<H>ms;for(int j=1;j<4;j++){int k=j==1?2:1,l=6-j-k;for(int s=0;s<9;s++)for(int u=0;u<9;u++){H m=(H)1<<orb[0][9*j+s]|(H)1<<orb[9*k][9*l+u];if(!(m&~F))ms.push_back(m);}}if(ms.empty())continue;H m=ms[g()%ms.size()];
  vector<int>ca,cb;vector<T>ba,bb;bool A=false,B=false;used={fid[0],fid[1],fid[2],fid[3]};for(int r=0;r<60&&!A;r++){tryA++;A=part(all&~(F&~m),7,ca,ba);tot+=nodes;}if(!A)continue;sols[0]++;for(int i:ca)used.push_back(fx[i].a),used.push_back(fx[i].b);for(auto&t:ba)used.push_back(t.id);for(int r=0;r<150&&!B;r++){B=part(all&~m,8,cb,bb);tot+=nodes;}if(!B)continue;
  auto fix=[&](int i){for(auto&t:fx[i].t)printf("%d %d %d ",nm[t[0]],nm[t[1]],nm[t[2]]);};auto dev=[&](vector<T>&b){for(int s=0;s<9;s++)for(auto&t:b)for(int x:t.t)printf("%d ",nm[x/9*9+add(x%9,s)]);};for(int i=0;i<72;i++)printf("%d ",nm[e[i]]);dev(ba);for(int i:ca)fix(i);dev(bb);for(int i:cb)fix(i);puts("");fflush(stdout);found++;}
 fprintf(stderr,"embeddings %zu designs %d; 16-week tries %ld, searches completed %ld, 16-week parts %ld, nodes %ld in %.0f s\n",em.size(),found,tryA,full,sols[0],tot,(clock()-c0)/double(CLOCKS_PER_SEC));}

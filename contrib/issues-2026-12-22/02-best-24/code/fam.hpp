// Weeks of 24 bowlers that are whole under N = Z2xZ2.  Bowler = 4a+u, a = 0..5, u = 0..3 (xor).
// Couple classes under N: cross (a<b, d) bits 0..59, inner (a, i) bits 60..77.
// Items: single weeks fixed by N (weight 1) and pairs {W, tW} with W fixed by one involution (weight 2).
// Every distinct set of groups is kept; items with the same classes share a mask.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <map>
#include <unordered_map>
#include <set>
#include <array>
#include <algorithm>
#include <string>
using namespace std;
typedef unsigned __int128 u128; typedef uint32_t G; typedef array<G,6> Wk;
struct H{size_t operator()(const u128&x)const{uint64_t a=(uint64_t)x,b=(uint64_t)(x>>64);return a*0x9E3779B97F4A7C15ull^(b*0xD1B54A32D192ED03ull)^(a>>29);}};
static inline int pc(u128 x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
static inline int low(u128 x){uint64_t l=(uint64_t)x;return l?__builtin_ctzll(l):64+__builtin_ctzll((uint64_t)(x>>64));}
static int PI_[6][6];
static u128 bitof(int p,int q){int a=p/4,b=q/4,d=(p&3)^(q&3);if(a==b)return (u128)1<<(60+3*a+d-1);return (u128)1<<(4*PI_[a][b]+d);}
static inline G shiftG(G g,int n){G r=0;while(g){int p=__builtin_ctz(g);g&=g-1;r|=1u<<((p&~3)|((p&3)^n));}return r;}
static u128 clsG(G g){u128 m=0;int v[4],k=0;while(g){v[k++]=__builtin_ctz(g);g&=g-1;}for(int i=0;i<4;i++)for(int j=0;j<i;j++)m|=bitof(v[i],v[j]);return m;}
struct Item{u128 m;int w;vector<Wk> g;}; // for w=2 the partner week is shift by tp[]
static vector<Item> items; static unordered_map<u128,int,H> idx;
static Wk shiftW(Wk w,int n){for(auto&g:w)g=shiftG(g,n);sort(w.begin(),w.end());return w;}
static void addItem(u128 m,int w,Wk k){sort(k.begin(),k.end());auto it=idx.find(m);if(it==idx.end()){idx[m]=items.size();items.push_back({m,w,{k}});return;}Item&I=items[it->second];if(I.w!=w){fprintf(stderr,"weight clash\n");exit(1);}
  I.g.push_back(k);}
// weeks of an item
static vector<Wk> weeksOf(int w,const Wk&k){vector<Wk> r{k};if(w==2){for(int n=1;n<4;n++){Wk s=shiftW(k,n);if(s!=k){r.push_back(s);break;}}}return r;}
static void singles(){ // cover super-points by F (whole), H (two dyads of type i), R (transversal of 4 super-points)
  Wk k;auto rec=[&](auto&&self,int used,int ng,u128 m)->void{
    if(used==63){addItem(m,1,k);return;}
    int a=__builtin_ctz(~used);
    k[ng]=15u<<(4*a);self(self,used|1<<a,ng+1,m|clsG(k[ng]));
    for(int b=a+1;b<6;b++)if(!(used>>b&1))for(int i=1;i<4;i++){int j=i==1?2:1;for(int d:{0,j}){G g=1u<<(4*a)|1u<<(4*a+i)|1u<<(4*b+d)|1u<<(4*b+(d^i));k[ng]=g;k[ng+1]=shiftG(g,j);self(self,used|1<<a|1<<b,ng+2,m|clsG(g));}}
    for(int b=a+1;b<6;b++)if(!(used>>b&1))for(int c=b+1;c<6;c++)if(!(used>>c&1))for(int e=c+1;e<6;e++)if(!(used>>e&1))for(int t=0;t<64;t++){G g=1u<<(4*a)|1u<<(4*b+(t&3))|1u<<(4*c+(t>>2&3))|1u<<(4*e+(t>>4));if(ng+4>6)continue;for(int n=0;n<4;n++)k[ng+n]=shiftG(g,n);self(self,used|1<<a|1<<b|1<<c|1<<e,ng+4,m|clsG(g));}
  };rec(rec,0,0,0);
}
static void doubles(int i){int j=i==1?2:1;G dy[12];for(int a=0;a<6;a++)for(int s=0;s<2;s++){int x=s?j:0;dy[2*a+s]=1u<<(4*a+x)|1u<<(4*a+(x^i));}
  Wk k;auto rec=[&](auto&&self,int used,int ng,u128 m)->void{
    if(used==4095){Wk s=k;sort(s.begin(),s.end());if(shiftW(s,j)<s)return;addItem(m,2,s);return;}
    int d0=__builtin_ctz(~used),a=d0/2;
    if(ng+1<=6)for(int d1=d0+1;d1<12;d1++)if(!(used>>d1&1)&&d1/2!=a){G g=dy[d0]|dy[d1];u128 c=clsG(g);if(pc(c)!=4||(c&m))continue;k[ng]=g;self(self,used|1<<d0|1<<d1,ng+1,m|c);}
    if(ng+2<=6)for(int b=d0+1;b<12;b++)if(!(used>>b&1)&&b/2!=a)for(int c=b+1;c<12;c++)if(!(used>>c&1)&&c/2!=a&&c/2!=b/2)for(int e=c+1;e<12;e++)if(!(used>>e&1)&&e/2!=a&&e/2!=b/2&&e/2!=c/2)for(int f=0;f<8;f++){
      auto pt=[&](int d,int fl){int x=__builtin_ctz(dy[d]);return fl?((x&~3)|((x&3)^i)):x;};G g=1u<<pt(d0,0)|1u<<pt(b,f&1)|1u<<pt(c,f>>1&1)|1u<<pt(e,f>>2);u128 q=clsG(g);if(pc(q)!=6||(q&m))continue;k[ng]=g;k[ng+1]=shiftG(g,i);self(self,used|1<<d0|1<<b|1<<c|1<<e,ng+2,m|q);}
  };rec(rec,0,0,0);
}
static void build(){int k=0;for(int a=0;a<6;a++)for(int b=a+1;b<6;b++)PI_[a][b]=PI_[b][a]=k++;singles();size_t s=items.size();for(int i=1;i<4;i++)doubles(i);size_t ng=0;for(auto&I:items)ng+=I.g.size();fprintf(stderr,"class sets: %zu single, %zu double; week sets %zu\n",s,items.size()-s,ng);}
// bowler permutations: a -> sa[a], u -> phi[u]^sh[a]
struct Perm{int p[24];int c[78];};
static Perm mk(const int*sa,const int*phi,const int*sh){Perm P;for(int x=0;x<24;x++)P.p[x]=4*sa[x/4]+(phi[x&3]^sh[x/4]);for(int x=0;x<24;x++)for(int y=0;y<x;y++)P.c[low(bitof(x,y))]=low(bitof(P.p[x],P.p[y]));return P;}
static G apG(const Perm&P,G g){G r=0;while(g){r|=1u<<P.p[__builtin_ctz(g)];g&=g-1;}return r;}
static Wk apW(const Perm&P,Wk w){for(auto&g:w)g=apG(P,g);sort(w.begin(),w.end());return w;}
static u128 apC(const Perm&P,u128 x){u128 r=0;while(x){r|=(u128)1<<P.c[low(x)];x&=x-1;}return r;}

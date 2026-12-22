// Shared: orbits of couples on 4 layers x Z3^2, the group of 840 layer-shift/linear/layer-order symmetries, base weeks.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <unordered_map>
#include <unordered_set>
#include <string>
using namespace std; typedef unsigned long long u64; typedef unsigned __int128 u128;
static int A(int x,int y){return (x%3+y%3)%3+3*((x/3+y/3)%3);} static int N(int x){return (3-x%3)%3+3*((3-x/3)%3);} static int S(int x,int y){return A(x,N(y));}
static int idp[36][36],rp[70][2]; static vector<array<int,9>> GL; static u128 bit(int o){return (u128)1<<o;} static int pc(u128 x){return __builtin_popcountll((u64)x)+__builtin_popcountll((u64)(x>>64));} static int ctz(u128 x){return (u64)x?__builtin_ctzll((u64)x):64+__builtin_ctzll((u64)(x>>64));}
static const u128 ALL=(((u128)1)<<70)-1;
struct H128{size_t operator()(const u128&x)const{return ((u64)x*0x9E3779B97F4A7C15ull)^((u64)(x>>64)*0xC2B2AE3D27D4EB4Full)^((u64)x>>29);}};
static void init(){int pu[9],pn=0;for(int x=1;x<9;x++)if(x<N(x))pu[x]=pu[N(x)]=pn++;int mi[4][4],mn=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)mi[i][j]=mn++;
 for(int p=0;p<36;p++)for(int q=0;q<36;q++)if(p!=q){int x=p,y=q;if(x/9>y/9)swap(x,y);int o=idp[p][q]=x/9==y/9?4*(x/9)+pu[S(y%9,x%9)]:16+9*mi[x/9][y/9]+S(y%9,x%9);rp[o][0]=p;rp[o][1]=q;}
 for(int m=0;m<81;m++){int a=m%3,b=m/3%3,c=m/9%3,d=m/27;if((a*d-b*c+9)%3==0)continue;array<int,9>t;for(int x=0;x<9;x++)t[x]=(a*(x%3)+b*(x/3))%3+3*((c*(x%3)+d*(x/3))%3);GL.push_back(t);}}
// missing set of a base week given lane[36] (groups = same lane)
static u128 missing(const int*L){u128 u=0;for(int p=0;p<36;p++)for(int q=p+1;q<36;q++)if(L[p]==L[q])u|=bit(idp[p][q]);return ALL&~u;}
struct Sym{int g;int pi[4];int c[4];int f(int p)const{return 9*pi[p/9]+A(GL[g][p%9],c[p/9]);}};
template<class F> static void allsym(F fn){int q[4]={0,1,2,3};do{for(int g=0;g<48;g++)for(int s=0;s<729;s++){Sym y;y.g=g;memcpy(y.pi,q,16);y.c[0]=0;y.c[1]=s%9;y.c[2]=s/9%9;y.c[3]=s/81;fn(y);}}while(next_permutation(q,q+4));}
static u128 img(const Sym&y,u128 m){u128 r=0;while(m){int o=ctz(m);m&=m-1;r|=bit(idp[y.f(rp[o][0])][y.f(rp[o][1])]);}return r;}

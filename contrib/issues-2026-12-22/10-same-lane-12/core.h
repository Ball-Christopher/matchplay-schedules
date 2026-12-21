// Shared: a 12-slot resolvable design (weeks unordered), its overlap matrices, and the exhaustive list of lane assignments.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <functional>
using namespace std; typedef unsigned long long u64; typedef unsigned char u8;
static const int PM[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}}; // PM[p][group]=lane
struct D{ int g[11][12]; // g[w][player]=group
  int ov[11][11][3][3], opp[11][11]; u64 inc[11][6][3]; vector<u8> spreadOK; int vac=-1;
  void init(int vacant,int maxspread){ vac=vacant; // vacant player excluded from all counts
    for(int a=0;a<11;a++)for(int b=0;b<11;b++){memset(ov[a][b],0,sizeof ov[a][b]);opp[a][b]=0;for(int x=0;x<12;x++)if(x!=vac)ov[a][b][g[a][x]][g[b][x]]++;for(auto&r:ov[a][b])for(int c:r)opp[a][b]+=c*(c-1)/2;}
    for(int w=0;w<11;w++)for(int p=0;p<6;p++){for(int l=0;l<3;l++)inc[w][p][l]=0;for(int x=0;x<12;x++)if(x!=vac)inc[w][p][PM[p][g[w][x]]]|=1ULL<<(4*x);}
    spreadOK.assign(2048,0);for(int S=0;S<2048;S++){int lo=99,hi=0;for(int x=0;x<12;x++)for(int y=0;y<x;y++)if(x!=vac&&y!=vac){int c=0;for(int w=0;w<11;w++)if(S>>w&1)c+=g[w][x]==g[w][y];lo=min(lo,c);hi=max(hi,c);}spreadOK[S]=hi-lo<=maxspread;}}
  int stay(int a,int pa,int b,int pb)const{int s=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(PM[pa][i]==PM[pb][j])s+=ov[a][b][i][j];return s;}
};
static const u64 H=0x888888888888ULL,ONE=0x111111111111ULL;
// every lane assignment with week 0 fixed: all visits in 3..4 except at most `off` bowlers, who have 3,3,5
template<class F> void lanes(const D&d,int off,F f){ array<u8,11> A{};A[0]=0; int cap=off?5:4;
  u64 real=0;for(int x=0;x<12;x++)if(x!=d.vac)real|=1ULL<<(4*x);
  function<void(int,u64,u64,u64)> rec=[&](int w,u64 a,u64 b,u64 c){ u64 k=(7-cap)*ONE; if(((a+k)|(b+k)|(c+k))&H)return;
    if(off){u64 q=((a+3*ONE)|(b+3*ONE)|(c+3*ONE))&H;if(__builtin_popcountll(q)>off)return;}
    int rem=11-w; if(rem<3){u64 k2=(5+rem)*ONE; if((~(a+k2)|~(b+k2)|~(c+k2))&(real<<3))return;} // each count + rem >= 3
    if(w==11){f(A);return;} for(int p=0;p<6;p++){A[w]=p;rec(w+1,a+d.inc[w][p][0],b+d.inc[w][p][1],c+d.inc[w][p][2]);}};
  rec(1,d.inc[0][0][0],d.inc[0][0][1],d.inc[0][0][2]);}
static void gapOK(const D&d,const array<u8,11>&A,int G,u8*ok){ static thread_local u64 s[2048][3];s[0][0]=s[0][1]=s[0][2]=0;ok[0]=1;
  for(int S=1;S<2048;S++){int w=__builtin_ctz(S);for(int l=0;l<3;l++)s[S][l]=s[S&(S-1)][l]+d.inc[w][A[w]][l];bool o=d.spreadOK[S];
    if(o)for(int x=0;x<12&&o;x++)if(x!=d.vac){int c[3];for(int l=0;l<3;l++)c[l]=s[S][l]>>(4*x)&15;if(max({c[0],c[1],c[2]})-min({c[0],c[1],c[2]})>G)o=false;}
    ok[S]=o;}}
static vector<D> load(const char*f){vector<D> v;FILE*h=fopen(f,"r");int n;if(fscanf(h,"%d",&n)!=1)exit(1);v.resize(n);for(auto&d:v)for(auto&w:d.g)for(int&x:w)if(fscanf(h,"%d",&x)!=1)exit(1);fclose(h);return v;}

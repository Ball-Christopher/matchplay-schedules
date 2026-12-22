/* 16 bowlers in 5 weeks of fours: every lane layout of AG(2,4), the only design (the affine plane of order 4 is unique, and its split into weeks is forced).
   Week 1's lanes are fixed (renaming lanes), so 24^4 = 331,776 layouts. For each: bowlers off, visits out, most visits, stays for every order of weeks.
   Reads 5 weeks of 16 numbers. Prints how many layouts and orders give each result. */
#include <cstdio>
#include <algorithm>
#include <map>
#include <tuple>
#include <array>
using namespace std;
int main(){int g[5][16];for(auto&w:g)for(int&x:w)if(scanf("%d",&x)!=1)return 1;int gr[5][17];for(int w=0;w<5;w++)for(int i=0;i<16;i++)gr[w][g[w][i]]=i/4;
 array<array<int,4>,24> P;array<int,4> q={0,1,2,3};int n=0;do P[n++]=q;while(next_permutation(q.begin(),q.end()));
 map<tuple<int,int,int>,long> H;map<tuple<int,int,int>,array<int,5>> ex;long lay=0;int smin=999,smax=0;
 for(int a=0;a<24*24*24*24;a++){int c[5]={0,a%24,a/24%24,a/576%24,a/13824};int at[5][17];for(int w=0;w<5;w++)for(int p=1;p<17;p++)at[w][p]=P[c[w]][gr[w][p]];lay++;
  int off=0,out=0,mx=0;for(int p=1;p<17;p++){int k[4]={0};for(int w=0;w<5;w++)k[at[w][p]]++;int e=0;for(int x:k){e+=x<1?1:x>2?x-2:0;mx=max(mx,x);}off+=e>0;out+=e;}
  for(int i=0;i<5;i++)for(int j=0;j<i;j++){int s=0;for(int p=1;p<17;p++)s+=at[i][p]==at[j][p];smin=min(smin,s);smax=max(smax,s);}
  auto t=make_tuple(off,out,mx);if(!H[t]++)ex[t]={c[0],c[1],c[2],c[3],c[4]};}
 printf("layouts %ld; stays between any two weeks: %d to %d\noff out most : layouts (example)\n",lay,smin,smax);
 for(auto&[t,k]:H){auto&e=ex[t];printf("%d %d %d : %ld (%d %d %d %d %d)\n",get<0>(t),get<1>(t),get<2>(t),k,e[0],e[1],e[2],e[3],e[4]);}}

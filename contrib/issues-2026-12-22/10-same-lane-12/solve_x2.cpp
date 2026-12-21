// 4w12-x2 with round 1 and the published round 2 groups fixed (no renaming): every lane assignment of round 2 with exact season lanes,
// every order with spread <= 2 and running lane gap <= 4. designs.txt entry 5 = round 1 (weeks in order), entry 8 = round 2.
#include "core.h"
int main(){auto ds=load("designs.txt");D a=ds[5],d=ds[8];a.init(-1,2);d.init(-1,2);const int O=60,INF=1<<28;int base[12][3]={};for(auto&w:a.g)for(int x=0;x<12;x++)base[x][w[x]]++;
 int r1s=0,r1o=0;for(int w=1;w<11;w++){r1s+=a.stay(w-1,0,w,0);r1o+=a.opp[w-1][w];}
 vector<array<u8,11>> As;array<u8,11> A;int c[12][3];memcpy(c,base,sizeof c);
 function<void(int)> rec=[&](int w){if(w==11){As.push_back(A);return;}for(int p=0;p<6;p++){bool ok=true;for(int x=0;x<12;x++)c[x][PM[p][d.g[w][x]]]++;for(int x=0;x<12&&ok;x++){int need=0;for(int l=0;l<3;l++){if(c[x][l]>8)ok=false;need+=max(0,7-c[x][l]);}if(need>10-w)ok=false;}if(ok){A[w]=p;rec(w+1);}for(int x=0;x<12;x++)c[x][PM[p][d.g[w][x]]]--;}};rec(0);
 vector<int> f(2048*11*(O+1)),fr(O+1,INF);vector<u8> ok(2048);
 for(auto&B:As){for(int S=0;S<2048;S++){ok[S]=d.spreadOK[S];for(int x=0;x<12&&ok[S];x++){int q[3]={base[x][0],base[x][1],base[x][2]};for(int w=0;w<11;w++)if(S>>w&1)q[PM[B[w]][d.g[w][x]]]++;if(max({q[0],q[1],q[2]})-min({q[0],q[1],q[2]})>4)ok[S]=0;}}
  fill(f.begin(),f.end(),INF);auto F=[&](int S,int l,int o)->int&{return f[(S*11+l)*(O+1)+o];};
  for(int w=0;w<11;w++)if(ok[1<<w]){int o=0,s=0;int m[3][3]={};for(int x=0;x<12;x++){m[a.g[10][x]][d.g[w][x]]++;s+=a.g[10][x]==PM[B[w]][d.g[w][x]];}for(auto&r:m)for(int z:r)o+=z*(z-1)/2;F(1<<w,w,o)=s;}
  for(int S=1;S<2048;S++)if(ok[S])for(int l=0;l<11;l++)if(S>>l&1)for(int u=0;u<11;u++)if(!(S>>u&1)&&ok[S|1<<u]){int e=d.opp[l][u],s=d.stay(l,B[l],u,B[u]);for(int o=0;o+e<=O;o++){int z=F(S,l,o);if(z<INF){int&t=F(S|1<<u,u,o+e);t=min(t,z+s);}}}
  for(int o=0;o<=O;o++)for(int l=0;l<11;l++)fr[o]=min(fr[o],F(2047,l,o));}
 printf("round 1: %d stay %d meet; round 2 lane assignments %zu; season totals:",r1s,r1o,As.size());int b=INF;for(int o=0;o<=O;o++)if(fr[o]<b){b=fr[o];printf(" [%d meet: %d stay]",o+r1o,b+r1s);}puts("");}

// 12 in fours in 4 oil patterns (3+3+3+2 weeks): every design, every split with the fewest repeat meetings on a pattern (<= MAXCLASH),
// every lane assignment (one bowler one visit off), every order of patterns and of weeks inside them.
// Front over (visits off within patterns, consecutive-week meetings, prefix spread 2 or 3) -> fewest same-lane moves, then walking.
// PUBLISHED=1 keeps the four patterns of 4way/v12_oil (design 7 only). WALK=1 also lists fronts that trade on walking.
// EARLY=1: spread at most 2 through week 4, as in the published file.
// Usage: solve_oil DESIGN MAXCLASH MAXGAP TWOFIRST(1: the 2-week pattern must come first) OUT
#include "core.h"
#include <map>
int main(int c,char**v){auto ds=load("designs.txt");int di=atoi(v[1]),MC=atoi(v[2]),G=atoi(v[3]),TF=atoi(v[4]);
  const int O=70,INF=1<<28;vector<int>f(2048*11*(O+1));vector<u8>ok(2048);map<array<int,3>,pair<int,array<int,26>>> fr;long na=0,np=0;int minc=99;
  D d=ds[di];d.init(-1,3);D d2=ds[di];d2.init(-1,2);auto clash=[&](int S){int z=0;for(int a=0;a<11;a++)for(int b=0;b<a;b++)if(S>>a&1&&S>>b&1)z+=0;for(int x=0;x<12;x++)for(int y=0;y<x;y++){int m=0;for(int w=0;w<11;w++)if(S>>w&1)m+=d.g[w][x]==d.g[w][y];z+=max(0,m-1);}return z;};
  vector<int> cl(2048);for(int S=0;S<2048;S++)cl[S]=__builtin_popcount(S)<=3?clash(S):99;
  vector<array<int,4>> parts;for(int a=0;a<11;a++)for(int b=0;b<a;b++){int two=1<<a|1<<b,rest=2047^two;int lo=__builtin_ctz(rest);
    for(int S=rest;S;S=(S-1)&rest)if(__builtin_popcount(S)==3&&S>>lo&1){int r2=rest^S,l2=__builtin_ctz(r2);for(int T=r2;T;T=(T-1)&r2)if(__builtin_popcount(T)==3&&T>>l2&1){int U=r2^T,z=cl[two]+cl[S]+cl[T]+cl[U];minc=min(minc,z);if(z<=MC)parts.push_back({two,S,T,U});}}}
  if(getenv("PUBLISHED"))parts={{3,28,224,1792}};
  vector<array<u8,11>> As;lanes(d,1,[&](const array<u8,11>&A){As.push_back(A);});na=As.size();np=parts.size();
  for(auto&P:parts){vector<u8> bo(2048);for(int S=0;S<2048;S++){int part=0;for(int B:P)if((S&B)&&(S&B)!=B)part++;bo[S]=part<=1&&!(TF&&(S&P[0])!=P[0]&&(S&~P[0]));}
   for(auto&A0:As){int pat=0;for(int B:P){int b=__builtin_popcount(B),lo=b/3,hi=(b+2)/3;for(int x=0;x<12;x++){int q[3]={0};for(int w=0;w<11;w++)if(B>>w&1)q[PM[A0[w]][d.g[w][x]]]++;for(int z:q)pat+=max(0,z-hi)+max(0,lo-z);}}
    for(int sp=2;sp<=3;sp++){gapOK(sp==2?d2:d,A0,G,ok.data());if(getenv("EARLY"))for(int S=0;S<2048;S++)if(__builtin_popcount(S)<=4&&!d2.spreadOK[S])ok[S]=0;
    for(int mid=0;mid<3;mid++){int nm[3];nm[mid]=1;nm[(mid+1)%3]=0;nm[(mid+2)%3]=2;auto L=[&](int w,int g){return nm[PM[A0[w]][g]];};
      int co[11][11];for(int a=0;a<11;a++)for(int b=0;b<11;b++){co[a][b]=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++){int z=abs(L(a,i)-L(b,j));co[a][b]+=d.ov[a][b][i][j]*(z?z:1000);}}
      fill(f.begin(),f.end(),INF);auto F=[&](int S,int l,int o)->int&{return f[(S*11+l)*(O+1)+o];};
      for(int w=0;w<11;w++)if(ok[1<<w]&&bo[1<<w])F(1<<w,w,0)=0;
      for(int S=1;S<2048;S++)if(ok[S]&&bo[S])for(int l=0;l<11;l++)if(S>>l&1)for(int u=0;u<11;u++)if(!(S>>u&1)&&ok[S|1<<u]&&bo[S|1<<u]){int e=d.opp[l][u];for(int o=0;o+e<=O;o++){int z=F(S,l,o);if(z<INF){int&t=F(S|1<<u,u,o+e);t=min(t,z+co[l][u]);}}}
      for(int o=0;o<=O;o++)for(int l=0;l<11;l++)if(F(2047,l,o)<INF){auto&best=fr.emplace(array<int,3>{sp,pat,o},make_pair(INF,array<int,26>{})).first->second;if(F(2047,l,o)<best.first){best.first=F(2047,l,o);int S=2047,x=l,oo=o;auto&r=best.second;for(int k=0;k<4;k++)r[22+k]=P[k];
        for(int k=10;k>=0;k--){r[2*k]=x;int m=0;for(int g=0;g<3;g++)m=m*3+L(x,g);r[2*k+1]=m;if(!k)break;int T=S^(1<<x),got=-1;for(int y=0;y<11;y++)if(T>>y&1){int e=d.opp[y][x];if(oo>=e&&F(T,y,oo-e)+co[y][x]==F(S,x,oo)){got=y;break;}}S=T;oo-=d.opp[got][x];x=got;}}}
    }}}}
  printf("design %d: fewest repeats on a pattern %d, splits kept %ld, lane assignments %ld\n",di,minc,np,na);
  FILE*h=fopen(v[5],"a");for(auto&[k,b]:fr){bool dom=false;for(auto&[k2,b2]:fr)if(k2!=k&&k2[0]<=k[0]&&k2[1]<=k[1]&&k2[2]<=k[2]&&(getenv("WALK")?b2.first/1000<=b.first/1000&&b2.first%1000<=b.first%1000:b2.first/1000<=b.first/1000))dom=true;if(dom)continue;
    printf("  spread %d, off within patterns %d, meet %d: stay %d walk %d\n",k[0],k[1],k[2],b.first/1000,b.first%1000);fprintf(h,"%d %d %d %d %d %d",di,k[0],k[1],k[2],b.first/1000,b.first%1000);for(int x:b.second)fprintf(h," %d",x);fputs("\n",h);}
  fclose(h);}

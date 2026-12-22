// Random base weeks on GF(9) x 4 layers (point = 9*layer + a+3b) for the layer cycle 0-1-2-3:
// under translation they cover every same-layer difference once, every difference between
// neighbouring layers once, and difference 0 between opposite layers. For each, list all lane
// assignments whose translates visit every lane offset once, up to one doubled and one missed per layer.
// usage: starters seed restarts nodes_per_restart ; line: 36 points (4 per group), 9 lanes, doubled x4, missed x4 (9 = none)
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std; typedef unsigned long long u64;
int add9(int a,int b){return (a%3+b%3)%3+3*((a/3+b/3)%3);} int neg9(int a){return (3-a%3)%3+3*((3-a/3)%3);}
int sb(int a,int b){return add9(a,neg9(b));}
int cls[36][36]; mt19937 rng; long nodes,lim; int G[9][4]; long found=0,out=0;
int cnt[4][9],dbl[4],lam[9];
void lanes(int i,int used){
  if(i==9){ out++; for(int g=0;g<9;g++)for(int q=0;q<4;q++)printf("%d ",G[g][q]); for(int g=0;g<9;g++)printf("%d ",lam[g]);
    for(int v:{2,0})for(int j=0;j<4;j++){int o=9;for(int k=0;k<9;k++)if(cnt[j][k]==v)o=k;printf("%d ",o);} puts(""); return;}
  // first group's lane fixed to 0: translating all lanes shifts every offset alike
  for(int l=0;l<(i?9:1);l++){ if(used>>l&1)continue; bool ok=true;
    for(int q=0;q<4;q++){int j=G[i][q]/9,o=sb(l,G[i][q]%9); if(++cnt[j][o]==2)dbl[j]++; if(cnt[j][o]>2||dbl[j]>1)ok=false;}
    lam[i]=l; if(ok)lanes(i+1,used|1<<l);
    for(int q=0;q<4;q++){int j=G[i][q]/9,o=sb(l,G[i][q]%9); if(cnt[j][o]--==2)dbl[j]--;}
  }}
bool rec(int k,u64 fr,u64 used){
  if(++nodes>lim)return true;
  if(!fr){found++; lanes(0,0); return true;}
  // the free bowler with the fewest partners left
  int p=-1,bd=99; for(u64 f=fr;f;f&=f-1){int a=__builtin_ctzll(f),d=0; for(u64 g=fr;g;g&=g-1){int b=__builtin_ctzll(g); if(b!=a&&cls[a][b]>=0&&!(used>>cls[a][b]&1))d++;} if(d<bd)bd=d,p=a;}
  if(bd<3)return false;
  vector<array<int,3>> t; vector<int> c; for(u64 g=fr;g;g&=g-1){int b=__builtin_ctzll(g); if(b!=p&&cls[p][b]>=0&&!(used>>cls[p][b]&1))c.push_back(b);}
  int n=c.size(); vector<pair<array<int,3>,u64>> opt;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int x=cls[c[i]][c[j]]; if(x<0)continue; u64 u=(1ull<<cls[p][c[i]]); 
    auto put=[&](u64&u,int z){if(z<0||((used|u)>>z&1))return false;u|=1ull<<z;return true;};
    if(!put(u,cls[p][c[j]])||!put(u,x))continue;
    for(int l=j+1;l<n;l++){u64 v=u; if(put(v,cls[p][c[l]])&&put(v,cls[c[i]][c[l]])&&put(v,cls[c[j]][c[l]]))opt.push_back({{c[i],c[j],c[l]},v});}}
  shuffle(opt.begin(),opt.end(),rng);
  for(auto&o:opt){G[k][0]=p;for(int q=0;q<3;q++)G[k][q+1]=o.first[q];
    if(rec(k+1,fr&~(1ull<<p|1ull<<o.first[0]|1ull<<o.first[1]|1ull<<o.first[2]),used|o.second))return true;}
  return false;}
int main(int c,char**v){ rng.seed(atoi(v[1])); long R=atol(v[2]); lim=atol(v[3]);
  for(int p=0;p<36;p++)for(int q=0;q<36;q++){int i=p/9,j=q/9,x=p%9,y=q%9,&z=cls[p][q]; z=-1; if(p==q)continue;
    if(i==j){static const int pr[9]={-1,0,0,1,2,3,1,3,2}; z=4*i+pr[sb(x,y)];}
    else if((i-j)%2==0){if(x==y)z=16+min(i,j);}
    else {int a=i,b=j,X=x,Y=y; if((a+1)%4!=b)swap(a,b),swap(X,Y); z=18+9*a+sb(Y,X);} }
  for(long r=0;r<R;r++){nodes=0;rec(0,(1ull<<36)-1,0);}
  fprintf(stderr,"restarts %ld starters %ld with lanes %ld\n",R,found,out);}

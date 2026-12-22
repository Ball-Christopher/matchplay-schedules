/* For each kind of 4w16 layout (off, out, most visits): the best over all layouts, week orders and lane names of
   (longest run on one pair, running lane gap, walking). Complete: 331,776 layouts x 120 orders x 24 names. */
#include <cstdio>
#include <algorithm>
#include <map>
#include <array>
#include <cstdlib>
using namespace std;
int main(){int g[5][16];for(auto&w:g)for(int&x:w)if(scanf("%d",&x)!=1)return 1;int gr[5][16];for(int w=0;w<5;w++)for(int i=0;i<16;i++)gr[w][g[w][i]-1]=i/4;
 array<array<int,4>,24> P;array<int,4> q={0,1,2,3};int n=0;do P[n++]=q;while(next_permutation(q.begin(),q.end()));map<array<int,3>,array<int,3>> B;map<array<int,3>,array<int,11>> X;
 for(int a=0;a<331776;a++){int c[5]={0,a%24,a/24%24,a/576%24,a/13824},at[5][16];for(int w=0;w<5;w++)for(int p=0;p<16;p++)at[w][p]=P[c[w]][gr[w][p]];int off=0,out=0,mx=0;for(int p=0;p<16;p++){int k[4]={0};for(int w=0;w<5;w++)k[at[w][p]]++;int e=0;for(int x:k)e+=x<1?1:x>2?x-2:0,mx=max(mx,x);off+=e>0;out+=e;}
  array<int,3> K={off,out,mx};if(!((off==4&&mx==5)||(off==9)||(off==12&&mx==3)||(off==8)))continue;
  int o[5]={0,1,2,3,4};do{int run=0,gap=0;for(int p=0;p<16;p++){int k[4]={0},r=1;for(int t=0;t<5;t++){k[at[o[t]][p]]++;gap=max(gap,*max_element(k,k+4)-*min_element(k,k+4));if(t)r=at[o[t]][p]==at[o[t-1]][p]?r+1:1;run=max(run,r);}}
   auto it=B.find(K);if(it!=B.end()&&(run>it->second[0]||(run==it->second[0]&&gap>it->second[1])))continue;
   for(int m=0;m<24;m++){int wk=0;for(int t=1;t<5;t++)for(int p=0;p<16;p++)wk+=abs(P[m][at[o[t]][p]]-P[m][at[o[t-1]][p]]);array<int,3> V={run,gap,wk};auto i2=B.find(K);if(i2==B.end()||V<i2->second){B[K]=V;X[K]={c[0],c[1],c[2],c[3],c[4],o[0],o[1],o[2],o[3],o[4],m};}}
  }while(next_permutation(o,o+5));}
 for(auto&[K,V]:B){printf("off %d out %d most %d: longest run %d gap %d walk %d :",K[0],K[1],K[2],V[0],V[1],V[2]);for(int x:X[K])printf(" %d",x);puts("");}}

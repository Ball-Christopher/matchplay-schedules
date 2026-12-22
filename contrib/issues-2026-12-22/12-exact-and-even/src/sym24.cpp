// Complete search: lanes of a 24-bowler round (patterns 6 6 6 5) that follow an order-3 symmetry sigma of the groups, sigma turning
// patterns 1->2->3 into each other and lane pairs moving 0->1->2, 3->4->5. Two stages: which three foursomes of each week lie on
// lane pairs 0-2 (every bowler 11 or 12 times there), then the two halves independently. Exact season lanes, fewest visits off.
// usage: sym24 file(s) from mk24 (24 23 4 6 6 6 5, weeks, sigma)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;typedef unsigned long long u64;typedef unsigned __int128 u128;
int g[23][6][4],sg[24],wm[23],gm[23][6],gof[23][24];
struct Rep{int w;int len;};vector<Rep> R;int nr;int rx[8];int pw[3][24];
static u128 con[11][6][3];static int ac[11][6][8];
struct Co{int gr[3];u64 a;};static vector<pair<u128,array<int,3>>> op[11];
static inline u128 un(int r,int i){return (u128)1<<(4*(3*r+i));}
int main(int c,char**v){u128 M1=0;for(int i=0;i<24;i++)M1|=(u128)1<<(4*i);
 for(int a=1;a<c;a++){FILE*f=fopen(v[a],"r");int x;for(int i=0;i<7;i++)if(fscanf(f,"%d",&x)!=1)return 1;
  for(auto&w:g)for(auto&q:w)for(int&y:q){if(fscanf(f,"%d",&y)!=1)return 1;y--;}
  for(int&y:sg){if(fscanf(f,"%d",&y)!=1)return 1;y--;}fclose(f);
  for(int w=0;w<23;w++)for(int k=0;k<6;k++)for(int y:g[w][k])gof[w][y]=k;
  bool ok=1;for(int w=0;w<23;w++){wm[w]=-1;for(int u=0;u<23;u++){bool all=1;for(int k=0;k<6&&all;k++){int t=gof[u][sg[g[w][k][0]]];for(int i=1;i<4;i++)all&=gof[u][sg[g[w][k][i]]]==t;gm[w][k]=t;}if(all){wm[w]=u;break;}}ok&=wm[w]>=0;}
  if(!ok||wm[0]<6||wm[0]>17){printf("%s: not the assumed symmetry\n",v[a]);continue;}
  for(int y=0;y<24;y++){pw[0][y]=y;pw[1][y]=sg[y];pw[2][y]=sg[sg[y]];}
  nr=0;{bool s[24]={0};for(int y=0;y<24;y++)if(!s[y]){rx[nr++]=y;for(int j=0;j<3;j++)s[pw[j][y]]=1;}}
  R.clear();for(int w=0;w<6;w++)R.push_back({w,3});
  {bool s[23]={0};for(int w=18;w<23;w++)if(!s[w]){int l=1;s[w]=1;for(int u=wm[w];u!=w;u=wm[u]){s[u]=1;l++;}R.push_back({w,l});}}
  int n=R.size();int inv[3]={0,2,1};
  // foursome k of rep week i on half-lane t: bowler x is in week sigma^j W where sigma^-j x is in W, on lane t+j
  for(int i=0;i<n;i++)for(int k=0;k<6;k++)for(int t=0;t<3;t++){con[i][k][t]=0;for(int r=0;r<8;r++){if(!t)ac[i][k][r]=0;for(int j=0;j<R[i].len;j++)if(gof[R[i].w][pw[inv[j]][rx[r]]]==k){con[i][k][t]+=un(r,(t+j)%3);if(!t)ac[i][k][r]++;}}}
  vector<vector<Co>> co(n);bool bad=0;
  for(int i=0;i<n;i++){auto ad=[&](int p,int q,int s){Co o{{p,q,s},0};for(int r=0;r<8;r++)o.a+=(u64)(ac[i][p][r]+ac[i][q][r]+ac[i][s][r])<<(8*r);co[i].push_back(o);};
   if(R[i].len==3){for(int p=0;p<6;p++)for(int q=p+1;q<6;q++)for(int s=q+1;s<6;s++)ad(p,q,s);}
   else{bool s[6]={0};for(int k=0;k<6;k++)if(!s[k]){int k1=gm[R[i].w][k],k2=gm[R[i].w][k1];if(k1==k){bad=1;break;}s[k]=s[k1]=s[k2]=1;ad(k,k1,k2);}}}
  if(bad){printf("%s: a kept week keeps a foursome, lane cycle type does not fit\n",v[a]);continue;}
  long coarse=0,ha=0,both=0;int best=1<<30;vector<int> bl;int pick[11];
  auto half=[&](int side,vector<int>&lay)->int{int grp[11][3];
   for(int i=0;i<n;i++){op[i].clear();auto&o=co[i][pick[i]];if(!side)memcpy(grp[i],o.gr,12);else{int z=0;for(int k=0;k<6;k++)if(k!=o.gr[0]&&k!=o.gr[1]&&k!=o.gr[2])grp[i][z++]=k;if(R[i].len==1){grp[i][1]=gm[R[i].w][grp[i][0]];grp[i][2]=gm[R[i].w][grp[i][1]];}}
    if(R[i].len==3){int p[3]={0,1,2};do{op[i].push_back({con[i][grp[i][0]][p[0]]+con[i][grp[i][1]][p[1]]+con[i][grp[i][2]][p[2]],{p[0],p[1],p[2]}});}while(next_permutation(p,p+3));}
    else for(int t=0;t<3;t++)op[i].push_back({con[i][grp[i][0]][t]+con[i][grp[i][1]][(t+1)%3]+con[i][grp[i][2]][(t+2)%3],{t,(t+1)%3,(t+2)%3}});}
   int bst=1<<30;int ch[11];
   auto rec=[&](auto&&self,int i,u128 s)->void{if((s+M1*3)&(M1<<3))return; // more than 4
     if(i==n){if(((s+M1*5)&(M1<<3))!=(M1<<3))return; // fewer than 3
      int e=0;int c1[24][3]={{0}},c4[24][3]={{0}};
      for(int k=0;k<n;k++)for(int q=0;q<3;q++)for(int y:g[R[k].w][grp[k][q]]){int l=op[k][ch[k]].second[q];if(k<6)c1[y][l]++;else for(int j=0;j<R[k].len;j++)c4[pw[j][y]][(l+j)%3]++;}
      for(int y=0;y<24;y++)for(int l=0;l<3;l++)e+=3*abs(c1[y][l]-1)+max(0,c4[y][l]-1);
      if(e<bst){bst=e;lay.clear();for(int k=0;k<n;k++)for(int q=0;q<3;q++){lay.push_back(grp[k][q]);lay.push_back(op[k][ch[k]].second[q]);}}return;}
     for(size_t z=0;z<op[i].size();z++){ch[i]=z;self(self,i+1,s+op[i][z].first);}};
   rec(rec,0,0);return bst;};
  auto rc=[&](auto&&self,int i,u64 s)->void{
   if(i==n){for(int r=0;r<8;r++){int z=s>>(8*r)&255;if(z<11||z>12)return;}coarse++;vector<int> la,lb;int e=half(0,la);if(e==1<<30)return;ha++;int h=half(1,lb);if(h==1<<30)return;both++;if(e+h<best){best=e+h;bl=la;bl.insert(bl.end(),lb.begin(),lb.end());}return;}
   int rem=0;for(int k=i;k<n;k++)rem+=R[k].len;for(int r=0;r<8;r++){int z=s>>(8*r)&255;if(z>12||z+rem<11)return;}
   for(size_t z=0;z<co[i].size();z++){if(i==0&&co[0][z].gr[0]!=0)break;pick[i]=z;self(self,i+1,s+co[i][z].a);}}; // halves can swap: foursome 0 of week 0 in half A
  rc(rc,0,0);
  printf("%s: splits %ld, half fits %ld, with exact season lanes %ld, fewest visits off %d\n",v[a],coarse,ha,both,both?best:-1);
  if(both){int L[23][6];size_t m=bl.size()/2;for(int side=0;side<2;side++)for(int k=0;k<n;k++)for(int q=0;q<3;q++){size_t b=side*m+6*k+2*q;int w=R[k].w,G=bl[b],l=bl[b+1];for(int j=0;j<R[k].len;j++){L[w][3*side+(l+j)%3]=G;G=gm[w][G];w=wm[w];}}
   char fn[300];snprintf(fn,300,"%s.lanes",v[a]);FILE*o=fopen(fn,"w");for(int w=0;w<23;w++){for(int l=0;l<6;l++)for(int y:g[w][L[w][l]])fprintf(o,"%d ",y+1);fputs("\n",o);}fclose(o);}
  fflush(stdout);}}

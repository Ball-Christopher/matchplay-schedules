// Join three base weeks (from sa36) into a 36-bowler round: the mixed differences they leave
// out must be disjoint and cover all 48 non-zero ones (difference 0, after shifting layers,
// is used by all three), so eight transversal weeks finish the design.
// Output per solution: three transformed base weeks (lane of each point), then octs.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
#include <unordered_map>
#include <string>
#include <set>
#include <map>
using namespace std; typedef unsigned long long u64;
int add_(int x,int y){return (x%3+y%3)%3+3*((x/3+y/3)%3);} int neg(int x){return (3-x%3)%3+3*((3-x/3)%3);} int sub_(int x,int y){return add_(x,neg(y));}
int main(int argc,char**argv){ int maxoct=atoi(argv[1]); long maxout=atol(argv[2]); vector<array<int,36>> S; vector<int> oct; set<array<int,36>> seen;
 int b,o; while(scanf("%d %d",&b,&o)==2){array<int,36>L; for(int&x:L)if(scanf("%d",&x)!=1)return 1; if(seen.insert(L).second){S.push_back(L);oct.push_back(o);}}
 int GM[48][9],ng=0; for(int a=0;a<81;a++){int A=a%3,B=a/3%3,C=a/9%3,D=a/27; if((A*D-B*C+9)%3==0)continue; for(int x=0;x<9;x++){int u=x%3,v=x/3;GM[ng][x]=(A*u+B*v)%3+3*((C*u+D*v)%3);}ng++;}
 int PM[24][4],np=0; {int p[4]={0,1,2,3};do{for(int i=0;i<4;i++)PM[np][i]=p[i];np++;}while(next_permutation(p,p+4));}
 int pb[4][4],k=0; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)pb[i][j]=k++;
 struct N{int s;int c[3];}; vector<N> norm; vector<u64> nm; vector<u64> vm; vector<pair<int,int>> vi; 
 auto trans=[&](const array<int,36>&L,const int*c,int g,int q){array<int,36>R; for(int i=0;i<4;i++)for(int x=0;x<9;x++){int y=i?sub_(x,c[i-1]):x; R[9*PM[q][i]+GM[g][y]]=GM[g][L[9*i+x]];}return R;};
 auto mask=[&](const array<int,36>&L)->u64{u64 u=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int x=0;x<9;x++)for(int y=0;y<9;y++)if(L[9*i+x]==L[9*j+y]){int d=sub_(y,x); if(d)u|=1ull<<(8*pb[i][j]+d-1);} return ((1ull<<48)-1)&~u;};

 // one representative per class
 set<vector<int>> keys; map<int,int> cnt; map<vector<int>,int> hits;
 for(int s=0;s<(int)S.size();s++){ if(oct[s]>maxoct)continue; bool use[4][4][9]={}; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int x=0;x<9;x++)for(int y=0;y<9;y++)if(S[s][9*i+x]==S[s][9*j+y])use[i][j][sub_(y,x)]=true;
  u64 bm=~0ull; vector<int> bk; int om0=0; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int d=0;d<9;d++)om0+=!use[i][j][d]; if(om0!=16)return 3;
  for(int c=0;c<729;c++){int C[4]={0,c%9,c/9%9,c/81};bool ok=true;for(int i=0;i<4&&ok;i++)for(int j=i+1;j<4;j++)if(!use[i][j][sub_(C[j],C[i])]){ok=false;break;} if(!ok)continue; int cc[3]={C[1],C[2],C[3]};
   for(int g=0;g<ng;g++)for(int q=0;q<24;q++){ u64 m=0; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){int a=PM[q][i],b=PM[q][j];for(int d=0;d<9;d++)if(!use[i][j][d]){int e=GM[g][sub_(d,sub_(C[j],C[i]))]; if(a<b)m|=1ull<<(8*pb[a][b]+e-1); else m|=1ull<<(8*pb[b][a]+neg(e)-1);}}
    if(m<=bm){auto R=trans(S[s],cc,g,q); if(m<bm){bm=m;bk.clear();} for(int t=0;t<9;t++){vector<int>k(36);for(int i=0;i<4;i++)for(int x=0;x<9;x++)k[9*i+add_(x,t)]=add_(R[9*i+x],t); {int mp[9];for(int&y:mp)y=-1;int nx=0;for(int&x:k){if(mp[x]<0)mp[x]=nx++;x=mp[x];}} if(bk.empty()||k<bk)bk=k;}}}}
  hits[bk]++; if(keys.insert(bk).second){int bad=0;for(int i=0;i<4;i++){int o=0;for(int x=0;x<9;x++)o|=1<<sub_(S[s][9*i+x],x);bad+=o!=511;} cnt[oct[s]]++; printf("%d %d",bad,oct[s]);for(int x:S[s])printf(" %d",x);puts("");}}
 for(auto&k:cnt)fprintf(stderr,"oct %d classes %d; ",k.first,k.second); map<int,int> h;for(auto&k:hits)h[k.second]++; fprintf(stderr,"hits per class:");for(auto&k:h)fprintf(stderr," %dx%d",k.first,k.second);fputs("\n",stderr);}

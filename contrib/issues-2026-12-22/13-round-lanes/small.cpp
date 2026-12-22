/* Fewest visits out of place in one round on 3 to 5 lane pairs, by trying every lane layout (week 1 only up to renaming lane pairs when it has no
   wraps and every group size appears... kept simple: week 1 is fixed only if it fills all lane pairs without wraps). Input: prep.py file.
   usage: small in.txt    prints, per round, the number of layouts by visits out */
#include <cstdio>
#include <vector>
#include <map>
#include <algorithm>
#include <cstdint>
using namespace std;
int v,n,L,len[4];struct G{int s,p[4],l;};vector<vector<G>> W;
int main(int ac,char**av){FILE*f=fopen(av[1],"r");if(fscanf(f,"%d %d %d",&v,&n,&L)!=3)return 1;int tot=0;for(int r=0;r<L;r++)if(fscanf(f,"%d",len+r)!=1)return 1;else tot+=len[r];int x;for(int i=0;i<3;i++)if(fscanf(f,"%d",&x)!=1)return 1;
  for(int w=0;w<tot;w++){int k;if(fscanf(f,"%d",&k)!=1)return 1;W.emplace_back(k);for(auto&g:W[w]){if(fscanf(f,"%d %d",&g.l,&g.s)!=2)return 1;for(int j=0;j<g.s;j++)if(fscanf(f,"%d",g.p+j)!=1)return 1;}}
  int o=0;for(int r=0;r<L;r++){int m=len[r],lo=m/n,hi=(m+n-1)/n;vector<vector<vector<int8_t>>> P(m); /* layouts of each week: lane pair of every bowler */
    for(int w=0;w<m;w++){auto&g=W[o+w];int k=g.size(),used=0;for(auto&a:g)used|=1<<a.l;int wr=k-__builtin_popcount(used);vector<int> c(k,0);long N=1;for(int i=0;i<k;i++)N*=n;
      for(long q=0;q<N;q++){long z=q;vector<int> load(n,0),num(n,0);for(int i=0;i<k;i++){c[i]=z%n;z/=n;load[c[i]]+=g[i].s==2?1:2;num[c[i]]++;}int d=0;bool ok=true;for(int l=0;l<n;l++)ok&=load[l]<=2,d+=num[l]==2;if(!ok||d>wr)continue;
        if(!w&&!wr&&k==n){bool id=true;for(int i=0;i<k;i++)id&=c[i]==i;if(!id)continue;}vector<int8_t> a(v);for(int i=0;i<k;i++)for(int j=0;j<g[i].s;j++)a[g[i].p[j]]=c[i];P[w].push_back(a);}}
    map<int,long> H;vector<vector<int8_t>> cnt(m+1,vector<int8_t>(v*n,0));long tl=0;vector<size_t> it(m,0);int w=0;double tt=1;for(auto&p:P)tt*=p.size();
    while(w>=0){if(it[w]==P[w].size()){it[w]=0;w--;continue;}auto&a=P[w][it[w]++];cnt[w+1]=cnt[w];for(int b=0;b<v;b++)cnt[w+1][b*n+a[b]]++;if(w+1<m){w++;continue;}int e=0;for(int i=0;i<v*n;i++){int y=cnt[m][i];e+=y<lo?lo-y:y>hi?y-hi:0;}H[e]++;tl++;}
    printf("round %d: %ld layouts;",r+1,tl);int k=0;for(auto&h:H)if(k++<8)printf(" %d out: %ld",h.first,h.second);printf("\n");fflush(stdout);o+=m;}}

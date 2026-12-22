/* Exact: fewest visits out within the rounds of a two-round season on 4 lane pairs (4 groups a week, no wraps), every bowler exact over the season.
   Every layout of both rounds, as types (class and visit counts of the bowlers, up to renaming lane pairs), joined by a perfect matching inside
   classes of equal round mix. usage: join2 in.txt maxtotal */
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <cstdint>
using namespace std;
typedef uint32_t V;int v,n,L,len[4];struct G{int s,p[4],l;};vector<vector<G>> W;int P4[24][4],cl[2][40];
static V per(V x,int k){V r=x>>16<<16;for(int l=0;l<4;l++)r|=(x>>(4*l)&15)<<(4*P4[k][l]);return r;}
struct Side{map<vector<V>,int> ty;map<vector<V>,vector<int>> how;int ch[6];set<vector<V>> raw;int lo,hi,mx,o,m,r;long nodes=0,leaves=0;V add[6][24][40];vector<V> st[8];
  void go(int d){nodes++;if(d==m){leaves++;int e=0;for(V x:st[d])for(int l=0;l<4;l++){int y=x>>(4*l)&15;e+=y<lo?lo-y:y>hi?y-hi:0;}if(e>mx)return;vector<V> a=st[d];sort(a.begin(),a.end());if(!raw.insert(a).second)return;vector<V> b;for(int k=0;k<24;k++){vector<V> q(v);for(int i=0;i<v;i++)q[i]=per(a[i],k);sort(q.begin(),q.end());if(b.empty()||q<b)b=q;}ty[b]=e;how[b]=vector<int>(ch,ch+m);return;}
    for(int k=0;k<(d?24:1);k++){int e=0;for(int b=0;b<v;b++){V x=st[d][b]+add[d][k][b];st[d+1][b]=x;for(int l=0;l<4;l++){int y=x>>(4*l)&15;if(y>hi)e+=y-hi;}}ch[d]=k;if(e<=mx)go(d+1);}}
  void run(int R,int mxx){r=R;mx=mxx;o=R?len[0]:0;m=len[R];lo=m/4;hi=(m+3)/4;for(int w=0;w<m;w++)for(int k=0;k<24;k++)for(int i=0;i<4;i++)for(int j=0;j<W[o+w][i].s;j++)add[w][k][W[o+w][i].p[j]]=1u<<(4*P4[k][i]);for(auto&s:st)s.assign(v,0);for(int b=0;b<v;b++)st[0][b]=(V)cl[R][b]<<16;go(0);}};
int main(int ac,char**av){FILE*f=fopen(av[1],"r");int x,T=atoi(av[2]);if(fscanf(f,"%d %d %d",&v,&n,&L)!=3||n!=4||L!=2)return 1;for(int i=0;i<L;i++)if(fscanf(f,"%d",len+i)!=1)return 1;for(int i=0;i<3;i++)if(fscanf(f,"%d",&x)!=1)return 1;
  for(int w=0;w<len[0]+len[1];w++){int k;if(fscanf(f,"%d",&k)!=1||k!=4)return 2;W.emplace_back(4);for(auto&g:W[w]){if(fscanf(f,"%d %d",&g.l,&g.s)!=2)return 1;for(int j=0;j<g.s;j++)if(fscanf(f,"%d",g.p+j)!=1)return 1;}}
  for(int r=0;r<2;r++)for(int b=0;b<v;b++)if(fscanf(f,"%d",&cl[r][b])!=1)return 1;int p[4]={0,1,2,3};for(int k=0;k<24;k++){for(int i=0;i<4;i++)P4[k][i]=p[i];next_permutation(p,p+4);}
  /* a bowler of round-1 class c must take a round-2 role of a class that the file pairs with c */
  bool ok[8][8]={{0}};for(int b=0;b<v;b++)ok[cl[0][b]][cl[1][b]]=true;int S=len[0]+len[1],sl=S/4,sh=(S+3)/4;
  Side a,b;a.run(0,T);if(a.ty.empty()){printf("round 1: none\n");return 0;}int m1=99,m2=99;for(auto&t:a.ty)m1=min(m1,t.second);b.run(1,T-m1);for(auto&t:b.ty)m2=min(m2,t.second);
  printf("round 1: %ld nodes, %ld layouts, %zu types, least %d out; round 2 (up to %d out): %ld nodes, %ld layouts, %zu types, least %d out\n",a.nodes,a.leaves,a.ty.size(),m1,T-m1,b.nodes,b.leaves,b.ty.size(),m2);fflush(stdout);
  map<int,vector<const vector<V>*>> A,B;for(auto&t:a.ty)A[t.second].push_back(&t.first);for(auto&t:b.ty)B[t.second].push_back(&t.first);
  for(int t=m1+m2;t<=T;t++){long js=0,hit=0;for(auto&qa:A){auto z=B.find(t-qa.first);if(z==B.end())continue;for(auto ka:qa.second)for(auto kb:z->second)for(int k=0;k<24;k++){js++;uint64_t adj[40];bool good=true;vector<V> u(v);for(int i=0;i<v;i++)u[i]=per((*kb)[i],k);
          for(int i=0;i<v&&good;i++){adj[i]=0;V x=(*ka)[i];for(int j=0;j<v;j++)if(ok[x>>16][u[j]>>16]){V s=(x&0xffff)+(u[j]&0xffff);bool y=true;for(int l=0;l<4;l++){int c=s>>(4*l)&15;y&=c>=sl&&c<=sh;}if(y)adj[i]|=1ULL<<j;}good=adj[i];}if(!good)continue;
          int own[40];fill(own,own+40,-1);struct K{static bool go(int i,uint64_t*adj,int*own,uint64_t&s){uint64_t m;while((m=adj[i]&~s)){int j=__builtin_ctzll(m);s|=1ULL<<j;if(own[j]<0||go(own[j],adj,own,s)){own[j]=i;return true;}}return false;}};for(int i=0;i<v&&good;i++){uint64_t s=0;good=K::go(i,adj,own,s);}hit+=good;if(good){/* write the season: rows by bowler, lanes of round 2 renamed by any q that lets the bowlers match */
            auto rows=[&](Side&z,const vector<V>*key){auto&h=z.how[*key];vector<V> r(v);for(int i=0;i<v;i++)r[i]=(V)cl[z.r][i]<<16;for(int w=0;w<z.m;w++)for(int i=0;i<v;i++)r[i]+=z.add[w][h[w]][i];return r;};vector<V> ra=rows(a,ka),rb=rows(b,kb);
            for(int q=0;q<24;q++){for(int i=0;i<v;i++){adj[i]=0;for(int j=0;j<v;j++){V y=per(rb[j],q);if(!ok[ra[i]>>16][y>>16])continue;V s=(ra[i]&0xffff)+(y&0xffff);bool g=true;for(int l=0;l<4;l++){int c=s>>(4*l)&15;g&=c>=sl&&c<=sh;}if(g)adj[i]|=1ULL<<j;}}
              fill(own,own+40,-1);bool g=true;for(int i=0;i<v&&g;i++){uint64_t s=0;g=K::go(i,adj,own,s);}if(!g)continue;printf("SOL 0 0 0 0 %d |",t);for(int w=0;w<S;w++)printf(" %d",w);printf(" |");for(int w=0;w<len[0];w++)for(int i=0;i<4;i++)printf(" %d",P4[a.how[*ka][w]][i]);for(int w=0;w<len[1];w++)for(int i=0;i<4;i++)printf(" %d",P4[q][P4[b.how[*kb][w]][i]]);printf(" |");for(int i=0;i<v;i++)printf(" %d",i);for(int j=0;j<v;j++)printf(" %d",own[j]);printf("\n");}}}}
    printf("total %d: %ld joins, %ld exact seasons\n",t,js,hit);fflush(stdout);if(hit)return 0;}}

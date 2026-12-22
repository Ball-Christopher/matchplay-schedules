// Complete search over all renamings of round 2 (groups fixed): early-part couples must be free of round 1's last pattern,
// at most K round-1 groups may repeat. Counts them by (repeats, can week 1 / week j of the early part give everyone the owed position).
//   embed PROBLEM K NODELIMIT [OUTPREFIX] [SEED: random order]
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <map>
#include <string>
#include <cstdint>
using namespace std;static int want_=getenv("WANT")?atoi(getenv("WANT")):40;static bool old_[41][41][41],tl[41][41];int V,L,n,K;long lim_,nodes,sol;vector<int>bl;vector<vector<int>>W;int mis[41],s[41];bool usedn[41];vector<int> ord;vector<vector<int>> fn;vector<vector<pair<int,int>>> grp;map<pair<int,int>,long> H;map<pair<int,int>,int> wr;string pre;vector<vector<int>> ch;mt19937 rg;bool rnd=false;
void leaf(int rep){sol++;int rw=0;for(int i=n;i<2*n&&bl[i]==bl[n];i++){bool ok=true;for(int l=0;l<L&&ok;l++){int*z=&W[i][3*l];int a=mis[s[z[0]]],b=mis[s[z[1]]],c=mis[s[z[2]]];ok=a!=b&&b!=c&&a!=c;}rw|=ok<<(i-n);}
 auto k=make_pair(rep,rw);long c=++H[k];if(pre.size()&&wr[k]<want_){string p=pre+to_string(rep)+"_"+to_string(rw)+"_"+to_string(wr[k]++);FILE*q=fopen(p.c_str(),"w");fputs("[",q);for(int i=0;i<2*n;i++){fputs(i?",[":"[",q);for(int j=0;j<V;j++)fprintf(q,"%s%d",j?",":"",i<n?W[i][j]:s[W[i][j]]);fputs("]",q);}fputs("]\n",q);fclose(q);}}
typedef uint64_t M;static M freem[41],third[41][41],own[3];static vector<vector<int>> rg_;static int R=-1;
// candidates by bitmask: free of every placed early-part partner, not finishing a round-1 group (when K is used up), owed position not yet taken in the first week
void go(int d,int rep,M av){if(nodes>=lim_)return;nodes++;if(d==V){leaf(rep);return;}int x=ord[d];M c=av;for(int y:fn[d])c&=freem[s[y]];
 if(R>=0)for(int y:rg_[d])c&=~own[mis[s[y]]];
 if(rep==K)for(auto&g:grp[d])c&=~third[s[g.first]][s[g.second]];
 while(c){int p;if(rnd){int k=rg()%__builtin_popcountll(c);M e=c;while(k--)e&=e-1;p=__builtin_ctzll(e);}else p=__builtin_ctzll(c);c&=~(1ull<<p);int r=rep;if(rep<K){for(auto&g:grp[d])r+=third[s[g.first]][s[g.second]]>>p&1;if(r>K)continue;}s[x]=p;go(d+1,r,av&~(1ull<<p));}}
int main(int a,char**v){FILE*f=fopen(v[1],"r");auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(1);return x;};V=rd();L=rd();n=rd();bl.resize(2*n);for(int&x:bl)x=rd();W.assign(2*n,vector<int>(V));for(auto&w:W)for(int&x:w)x=rd();K=atoi(v[2]);lim_=atol(v[3]);if(a>4)pre=v[4];if(a>5){rnd=true;rg.seed(atoi(v[5]));}
 int pc[41][3]={{0}};for(int i=0;i<n;i++)for(int l=0;l<L;l++){int*z=&W[i][3*l];int b[3]={z[0],z[1],z[2]};sort(b,b+3);do old_[b[0]][b[1]][b[2]]=1;while(next_permutation(b,b+3));for(int q=0;q<3;q++){pc[z[q]][q]++;for(int r=0;r<3;r++)if(q!=r&&bl[i]==bl[n])tl[z[q]][z[r]]=1;}}
 for(int p=1;p<=V;p++)for(int q=0;q<3;q++)if(pc[p][q]<pc[p][(q+1)%3]||pc[p][q]<pc[p][(q+2)%3])mis[p]=q;
 vector<vector<char>>fe(V+1,vector<char>(V+1,0));for(int i=n;i<2*n;i++)if(bl[i]==bl[n])for(int j=0;j<V;j++)for(int q=j/3*3;q<j/3*3+3;q++)if(q!=j)fe[W[i][j]][W[i][q]]=1;
 // slot order: most early-part neighbours placed, then most groups completed
 vector<char>in(V+1,0);for(int d=0;d<V;d++){int bx=0,bs=-1;for(int x=1;x<=V;x++)if(!in[x]){int e=0,c=0;for(int y=1;y<=V;y++)e+=in[y]&&fe[x][y];for(int i=n;i<2*n;i++)for(int l=0;l<L;l++){int*z=&W[i][3*l];int m=0;bool h=false;for(int q=0;q<3;q++){m+=in[z[q]];h|=z[q]==x;}c+=h&&m==2;}int k=e*100+c;if(k>bs)bs=k,bx=x;}
  ord.push_back(bx);vector<int>nb;for(int y=1;y<=V;y++)if(in[y]&&fe[bx][y])nb.push_back(y);fn.push_back(nb);vector<pair<int,int>>gs;for(int i=n;i<2*n;i++)for(int l=0;l<L;l++){int*z=&W[i][3*l];for(int q=0;q<3;q++)if(z[q]==bx&&in[z[(q+1)%3]]&&in[z[(q+2)%3]])gs.push_back({z[(q+1)%3],z[(q+2)%3]});}grp.push_back(gs);in[bx]=1;vector<int>c;for(int p=1;p<=V;p++)c.push_back(p);if(rnd)shuffle(c.begin(),c.end(),rg);ch.push_back(c);}
 M all=((1ull<<V)-1)<<1;for(int p=1;p<=V;p++){own[mis[p]]|=1ull<<p;for(int q=1;q<=V;q++){if(!tl[p][q]&&p!=q)freem[p]|=1ull<<q;for(int r=1;r<=V;r++)if(old_[p][q][r])third[p][q]|=1ull<<r;}}
 if(getenv("RAIN"))R=atoi(getenv("RAIN"));rg_.assign(V,{});if(R>=0){vector<int>at(V+1);for(int d=0;d<V;d++)at[ord[d]]=d;for(int l=0;l<L;l++)for(int q=0;q<3;q++)for(int r=0;r<3;r++){int x=W[n+R][3*l+q],y=W[n+R][3*l+r];if(at[y]<at[x])rg_[at[x]].push_back(y);}}
 go(0,0,all);printf("%s K=%d nodes %ld %s solutions %ld:",v[1],K,nodes,nodes>=lim_?"LIMIT":"complete",sol);for(auto&h:H)printf(" rep%d/weeks%d:%ld",h.first.first,h.first.second,h.second);puts("");}

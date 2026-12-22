// all weeks (partitions of bowlers) from a season's groups, then all ways to split the groups into weeks (up to limit). in: dump format. args: in limit nodelimit
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;typedef unsigned __int128 U;typedef uint64_t u;
int V,L,R,n;u gm[160];vector<int> by[64];vector<U> W;int cur[16];u FULL;
int maxg;void part(u m,U s,int k){if(m==FULL){W.push_back(s);return;}if(k==maxg)return;int b=__builtin_ctzll(~m);for(int i:by[b])if(!(gm[i]&m))part(m|gm[i],s|(U)1<<i,k+1);}
long sol,nodes,lim,nl;vector<int> wg[160];int ch[20];U ALL;
void rec(int d,U used,vector<int>&L){if(nodes++>nl||sol>=lim)return;if(used==ALL){if(d!=R)return;sol++;printf("S");for(int i=0;i<d;i++)printf(" %d",ch[i]);puts("");return;}if(d==R)return;
 vector<int> c(n,0);for(int x:L){U t=W[x];while(t){int b=(u)t?__builtin_ctzll((u)t):64+__builtin_ctzll((u)(t>>64));c[b]++;t&=t-1;}}int bg=-1;for(int i=0;i<n;i++)if(!(used>>i&1)&&(bg<0||c[i]<c[bg]))bg=i;if(!c[bg])return;
 vector<int> C;for(int x:L)if(W[x]>>bg&1)C.push_back(x);for(int x:C){vector<int> K;for(int y:L)if(!(W[y]&W[x]))K.push_back(y);ch[d]=x;rec(d+1,used|W[x],K);}}
int main(int c,char**v){FILE*f=fopen(v[1],"r");lim=atol(v[2]);nl=atol(v[3]);fscanf(f,"%d%d%d",&V,&L,&R);FULL=(1ull<<V)-1;for(int w=0;w<R;w++){int k;fscanf(f,"%d",&k);while(k--){int s,p;fscanf(f,"%d",&s);while(s--){fscanf(f,"%d",&p);gm[n]|=1ull<<(p-1);}n++;}}
 maxg=c>4?atoi(v[4]):L;for(int i=0;i<n;i++)for(int b=0;b<V;b++)if(gm[i]>>b&1)by[b].push_back(i);
 part(0,0,0);ALL=((U)1<<n)-1;int h[20]={0};for(U w:W)h[__builtin_popcountll((u)w)+__builtin_popcountll((u)(w>>64))]++;fprintf(stderr,"%d groups %zu weeks:",n,W.size());for(int i=0;i<20;i++)if(h[i])fprintf(stderr," %d groups:%d",i,h[i]);
 for(U w:W){printf("W");for(int i=0;i<n;i++)if(w>>i&1)printf(" %d",i);puts("");}
 vector<int> A(W.size());for(int i=0;i<(int)A.size();i++)A[i]=i;rec(0,0,A);fprintf(stderr,"\nsplits %ld nodes %ld\n",sol,nodes);}

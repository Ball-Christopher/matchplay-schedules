// Round 2's bowler names first.  Reads a mk.py problem (round 1 pinned; round 2 on given lanes), and searches for a
// renaming of round 2 with no round-1 group repeated, no couple of round 1's last pattern met again in round 2's first part,
// and every bowler's season lanes floor/ceil.  Prints the renamed problem.
//   names PROBLEM SEED COUNT MAXMOVES OUTPREFIX MOVES_PER_START
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <cmath>
#include <string>
#include <algorithm>
using namespace std;
int main(int a,char**v){FILE*f=fopen(v[1],"r");int N,n,vac,L,W;char id[99];if(fscanf(f,"%d%98s%d%d%d%d",&N,id,&n,&vac,&L,&W)!=6)return 1;vector<int>bl(W),rd(W),pin(W);for(auto*z:{&bl,&rd,&pin})for(int&x:*z)if(fscanf(f,"%d",&x)!=1)return 1;
 vector<vector<vector<int>>> c(W,vector<vector<int>>(L));int k=0;for(auto&w:c)for(auto&g:w){int o;if(fscanf(f,"%d%d",&o,&k)!=2)return 1;g.resize(k);for(int&x:g)if(fscanf(f,"%d",&x)!=1)return 1;}
 int h=W/2;auto key=[&](vector<int> g){sort(g.begin(),g.end());int z=0;for(int x:g)z=z*(n+1)+x;return z;};int S=1;for(int i=0;i<k;i++)S*=n+1;vector<char>old(S,0);
 vector<vector<char>> tail(n+1,vector<char>(n+1,0));vector<vector<int>> cnt(2,vector<int>((n+1)*L,0));
 for(int w=0;w<W;w++)for(int l=0;l<L;l++)for(int x:c[w][l])cnt[w>=h][x*L+l]++;
 for(int w=0;w<h;w++)for(auto&g:c[w]){old[key(g)]=1;if(bl[w]==bl[h])for(int x:g)for(int y:g)tail[x][y]=x!=y;}
 vector<vector<int>> G;vector<char> first;vector<vector<int>> in(n+1);for(int w=h;w<W;w++)for(auto&g:c[w]){for(int x:g)in[x].push_back(G.size());G.push_back(g);first.push_back(bl[w]==bl[h]);}
 mt19937 rg(atoi(v[2]));uniform_real_distribution<double>U(0,1);int want=atoi(v[3]);long mx=atol(v[4]);int found=0;long tot=0;int best=999;
 while(found<want&&tot<mx){vector<int>s(n+1);for(int i=0;i<=n;i++)s[i]=i;shuffle(s.begin()+1,s.end(),rg);
  auto gc=[&](int i){auto&g=G[i];int z=0;vector<int> q;q.reserve(4);for(int x:g)q.push_back(s[x]);z+=old[key(q)];if(first[i])for(int p=0;p<k;p++)for(int r=0;r<p;r++)z+=tail[q[p]][q[r]];return z;};
  auto lc=[&](int x){int z=0;for(int l=0;l<L;l++){int q=cnt[1][x*L+l]+cnt[0][s[x]*L+l];z+=max(0,q-(W+L-1)/L)+max(0,W/L-q);}return z;};int cur=0;for(size_t i=0;i<G.size();i++)cur+=gc(i);for(int x=1;x<=n;x++)cur+=lc(x);
  long M=atol(v[6]);for(long it=0;it<M&&cur;it++){double T=0.9*pow(0.25/0.9,double(it)/M);int x=1+rg()%n,y=1+rg()%n;if(x==y)continue;auto part=[&]{int z=lc(x)+lc(y);for(int i:in[x])z+=gc(i);for(int i:in[y]){bool both=false;for(int q:G[i])both|=q==x;if(!both)z+=gc(i);}return z;};
   int b=part();swap(s[x],s[y]);int d=part()-b;if(d<=0||U(rg)<exp(-d/T))cur+=d;else swap(s[x],s[y]);tot++;best=min(best,cur);}
  if(!cur){string o=string(v[5])+to_string(found++);FILE*q=fopen(o.c_str(),"w");fprintf(q,"1\n%s %d %d %d %d",id,n,vac,L,W);for(auto*z:{&bl,&rd,&pin})for(int x:*z)fprintf(q," %d",x);for(int w=0;w<W;w++)for(auto&g:c[w]){fprintf(q," 1 %d",k);for(int x:g)fprintf(q," %d",w<h?x:s[x]);}fprintf(q,"\n");fclose(q);
   q=fopen((o+".json").c_str(),"w");fputc('[',q);for(int w=0;w<W;w++){fputs(w?",[":"[",q);for(int l=0;l<L;l++){fputs(l?",[":"[",q);for(int i=0;i<k;i++)fprintf(q,"%s%d",i?",":"",w<h?c[w][l][i]:s[c[w][l][i]]);fputc(']',q);}fputc(']',q);}fputs("]\n",q);fclose(q);}
 if(cur)printf("  stuck at %d\n",cur),fflush(stdout);
 }
 printf("%s found %d moves %ld best %d\n",v[1],found,tot,best);}

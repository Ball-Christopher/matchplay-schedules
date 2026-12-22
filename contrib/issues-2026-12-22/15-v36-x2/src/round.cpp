// Join three 11-week runs (lanes following Z3xZ3) and two transversal weeks into a round of 35 weeks with every couple
// meeting three times and exact lanes. usage: round SEED TRIES MAXOFF [layout file] > rounds ; reads classes.txt, lay9.txt
// Output per round: off | v2 (offsets of second short week; the first is 0) | c3 c4 | for each run: 9 groups of 4 with lane, T1 lane c, T2 lane c
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <array>
#include <set>
#include <cstring>
#include <cstdint>
using namespace std; typedef uint64_t u64;
int S[9][9],A[9][9]; vector<array<int,9>> GL;
struct Cl{int b[36],t[2][4];};vector<Cl> cl; struct La{int k,e,l[9],c[2];};vector<La> la;
struct C{signed char n[4][9];int k,li,im,sh;}; // counts by layer and (lane - bowler)
struct Run{int g[9][4],l[9],t[2][4],c[2];};
struct Img{array<int,9> m;int o[4];int b[4];}; // normal layer k -> layer o[k], x -> m x + b[k]
Run embed(const La&a,const Img&I,int sh){Run r;const Cl&c=cl[a.k];for(int g=0;g<9;g++){for(int j=0;j<4;j++){int p=c.b[4*g+j],k=p/9;r.g[g][j]=9*I.o[k]+A[I.m[p%9]][I.b[k]];}r.l[g]=A[I.m[a.l[g]]][sh];}
  for(int z=0;z<2;z++){int q[4];for(int k=0;k<4;k++)q[I.o[k]]=A[I.m[c.t[z][k]]][I.b[k]];int s=q[0];for(int i=0;i<4;i++)r.t[z][i]=S[q[i]][s];r.c[z]=A[A[I.m[a.c[z]]][sh]][S[0][S[0][s]]];
   // group with old index x sits at lane m x + m c + sh; its layer-0 bowler is m x + s, so index (layer-0 bowler) y=mx+s, lane y - s + ...
   r.c[z]=S[A[I.m[a.c[z]]][sh]][s];}
  return r;}
void count(const Run&r,signed char n[4][9]){memset(n,0,36);for(int g=0;g<9;g++)for(int p:r.g[g])n[p/9][S[r.l[g]][p%9]]++;for(int z=0;z<2;z++)for(int i=0;i<4;i++)n[i][S[r.c[z]][r.t[z][i]]]++;}
int main(int ac,char**v){for(int a=0;a<9;a++)for(int b=0;b<9;b++){A[a][b]=((a/3+b/3)%3)*3+(a+b)%3;S[a][b]=((a/3-b/3+3)%3)*3+(a-b+9)%3;}
  for(int p=1;p<9;p++)for(int q=1;q<9;q++){array<int,9> m;set<int> s;for(int x=0;x<9;x++){int z=0;for(int i=0;i<x/3;i++)z=A[z][p];for(int i=0;i<x%3;i++)z=A[z][q];m[x]=z;s.insert(z);}if(s.size()==9)GL.push_back(m);}
  mt19937_64 g(atoi(v[1]));long tries=atol(v[2]);int maxoff=atoi(v[3]);auto R=[&](int m){return int(g()%m);};
  FILE*f=fopen("classes.txt","r");Cl c;for(;;){bool ok=true;for(int&x:c.b)ok&=fscanf(f,"%d",&x)==1;for(auto&t:c.t)for(int&x:t)ok&=fscanf(f,"%d",&x)==1;if(!ok)break;cl.push_back(c);}
  f=fopen(ac>4?v[4]:"lay9.txt","r");La a;for(;;){bool ok=fscanf(f,"%d %d",&a.k,&a.e)==2;for(int&x:a.l)ok&=fscanf(f,"%d",&x)==1;for(int&x:a.c)ok&=fscanf(f,"%d",&x)==1;if(!ok)break;la.push_back(a);}
  int H[3][4]={{0,1,2,3},{0,1,3,2},{0,2,1,3}};long found=0;
  for(long it=0;it<tries;it++){int w[4]={0,1+R(8),1+R(8),1+R(8)};set<int> q(w,w+4);if(q.size()<4)continue;
    // split the two differences on each layer pair between the two cycles through it
    int use[4][4];for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)use[i][j]=-1;int d[3][4];bool ok=true;
    for(int h=0;h<3;h++){int s=0;for(int k=0;k<4;k++){int i=H[h][k],j=H[h][(k+1)%4],a_=min(i,j),b=max(i,j);int wh;if(use[a_][b]<0){wh=R(2);use[a_][b]=wh;}else wh=1-use[a_][b];
        int x=wh?S[w[b]][w[a_]]:0; if(i>j)x=S[0][x]; d[h][k]=x;s=A[s][x];} if(!s)ok=false;}
    if(!ok)continue;
    vector<C> cand[3];vector<Img> im[3];
    for(int h=0;h<3;h++){for(int r=0;r<4;r++)for(int dir=0;dir<2;dir++){int o[4],e[4],s=0;for(int k=0;k<4;k++){o[k]=H[h][(dir?r-k+8:r+k)%4];}
        for(int k=0;k<4;k++){int pos=(dir?r-k+8:r+k)%4;e[k]=dir?S[0][d[h][(pos+3)%4]]:d[h][pos];s=A[s][e[k]];}
        for(auto&m:GL)if(m[1]==s){Img I;I.m=m;memcpy(I.o,o,sizeof o);I.b[0]=0;for(int k=0;k<3;k++)I.b[k+1]=A[I.b[k]][e[k]];im[h].push_back(I);}}
      for(int i=0;i<(int)im[h].size();i++)for(int l=0;l<(int)la.size();l++)for(int sh=0;sh<(h?9:1);sh++){C x;x.k=la[l].k;x.li=l;x.im=i;x.sh=sh;count(embed(la[l],im[h][i],sh),x.n);cand[h].push_back(x);}}
    for(int rep=0;rep<400;rep++){C&a_=cand[0][R(cand[0].size())];C*b=0;for(int z=0;z<3000;z++){C&y=cand[1][R(cand[1].size())];int mx=0;for(int i=0;i<36;i++)mx=max(mx,a_.n[0][i]+y.n[0][i]);if(mx<=3){b=&y;break;}}if(!b)continue;
      signed char t[36];for(int i=0;i<36;i++)t[i]=a_.n[0][i]+b->n[0][i];int e2=la[a_.li].e+la[b->li].e;
      for(auto&y:cand[2]){if(e2+la[y.li].e>maxoff)continue;bool k=true;for(int i=0;i<36&&k;i++){int z=t[i]+y.n[0][i];if(z>4||z<2)k=false;}if(!k)continue;
        for(int c3=0;c3<9;c3++)for(int c4=0;c4<9;c4++){signed char u[4][9];for(int i=0;i<36;i++)u[0][i]=t[i]+y.n[0][i];bool k2=true;for(int i=0;i<4;i++){int p=c3,q=S[c4][w[i]];if(p==q)k2=false;u[i][p]++;u[i][q]++;}
          for(int i=0;i<36&&k2;i++)if(u[0][i]<3||u[0][i]>4)k2=false;if(!k2)continue;
          found++;C*cs[3]={&a_,b,&y};printf("%d | %d %d %d | %d %d |",e2+la[y.li].e,w[1],w[2],w[3],c3,c4);
          for(int h=0;h<3;h++){Run r=embed(la[cs[h]->li],im[h][cs[h]->im],cs[h]->sh);for(int g_=0;g_<9;g_++)printf(" %d %d %d %d %d",r.g[g_][0],r.g[g_][1],r.g[g_][2],r.g[g_][3],r.l[g_]);for(int z=0;z<2;z++)printf(" %d %d %d %d %d",r.t[z][0],r.t[z][1],r.t[z][2],r.t[z][3],r.c[z]);printf(" |");}puts("");}}}
  }
  fprintf(stderr,"rounds %ld\n",found);}

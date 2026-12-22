/* 20 bowlers, 7 weeks, symmetry of order five: four 5-cycles, five weeks moved round, two weeks kept. A kept week is the five images of one
   foursome with one bowler from each cycle. 38 couple orbits; the moved week's 30 couples + 2 x 6 cover them, so surplus is exactly 4.
   Complete search over base weeks: every couple orbit left over must fit two kept foursomes. arg: couple orbits allowed to stay uncovered (control). */
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;static int id[20][20],c[38],cross[4][4][5];static long nodes,weeks,sol;static int sur,mxs;
static void fin(){weeks++;/* mixed orbits i<j, difference d uncovered must be covered by F1,F2 */int un=0;int mp=0;for(int o=0;o<8;o++)mp+=!c[o];if(mp>sur)return;for(int o=8;o<38;o++)un+=!c[o];un+=mp;if(un>12+sur)return;
 static vector<vector<int>> F;if(F.empty())for(int a=0;a<5;a++)for(int b=0;b<5;b++)for(int d=0;d<5;d++){int p[4]={0,5+a,10+b,15+d};vector<int> f;for(int i=0;i<4;i++)for(int j=0;j<i;j++)f.push_back(id[p[i]][p[j]]);F.push_back(f);}
 for(size_t x=0;x<F.size();x++){int n=0;for(int o:F[x])n+=!c[o];if(un-n>6+sur)continue;for(size_t y=x;y<F.size();y++){int k=n;for(int o:F[y])k+=!c[o]&&!count(F[x].begin(),F[x].end(),o);if(k>=un-sur){sol++;return;}}}}
static void rec(unsigned left,int s){nodes++;if(!left){fin();return;}int x=__builtin_ctz(left);unsigned r=left&~(1u<<x);auto add=[&](int a,int b,int d){int&q=c[id[a][b]];if(d>0)return q++?1:0;q--;return 0;};
 for(unsigned A=r;A;A&=A-1){int a=__builtin_ctz(A);int s1=s+add(x,a,1);if(s1<=mxs)for(unsigned B=A&(A-1);B;B&=B-1){int b=__builtin_ctz(B);int s2=s1+add(x,b,1)+add(a,b,1);if(s2<=mxs)for(unsigned D=B&(B-1);D;D&=D-1){int d=__builtin_ctz(D);int s3=s2+add(x,d,1)+add(a,d,1)+add(b,d,1);if(s3<=mxs)rec(r&~(1u<<a|1u<<b|1u<<d),s3);add(x,d,-1);add(a,d,-1);add(b,d,-1);}add(x,b,-1);add(a,b,-1);}add(x,a,-1);}}
int main(int ac,char**v){sur=ac>1?atoi(v[1]):0;mxs=4+sur;int n=0;for(int i=0;i<20;i++)for(int j=0;j<20;j++)id[i][j]=-1;for(int pass=0;pass<2;pass++)for(int i=0;i<20;i++)for(int j=0;j<i;j++)if((i/5==j/5)==(pass==0)&&id[i][j]<0){for(int t=0;t<5;t++){int x=i/5*5+(i+t)%5,y=j/5*5+(j+t)%5;id[x][y]=id[y][x]=n;}n++;}
 printf("orbits %d\n",n);rec((1u<<20)-1,0);printf("surplus up to %d: usable base weeks %ld, nodes %ld, coverings missing at most that many orbits %ld\n",mxs,weeks,nodes,sol);}

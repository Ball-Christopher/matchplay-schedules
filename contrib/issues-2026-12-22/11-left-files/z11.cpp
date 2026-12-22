/* 36 in 12 weeks (0/1/11, uniform weeks) on 12 lane pairs with a symmetry of order 11 acting on bowlers, weeks and lane pairs.
   Bowlers: orbits 0,1,2 of Z_11 (number 11*o+x) and three fixed (33,34,35). Weeks: the trio week {(x,0),(x,1),(x,2)}, {33,34,35} is fixed; the 11
   fours weeks are one orbit. Lane pairs: an orbit of 11 and one fixed. The base week has three groups {fixed, one of each orbit} and six fours.
   45 kinds of couple, each covered once. If the group on the fixed lane pair holds a fixed bowler, the 33 can all be exact; so can the other two.
   Complete. usage: z11 1 0 solved.txt base_weeks.txt */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <ctime>
#include <algorithm>
using namespace std;typedef uint64_t U;static U s;static uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
struct B{U p,d;int q[4],n;};static vector<vector<B>> Q(33);static vector<B> T3;static int tab[33][33];
static long des=0,ex=0,nodes=0;static B ch[9];static FILE*O;static int stop_;static clock_t t0;static double TL;
static bool ld(int k,U u,int used,const U m[8][11],int*l){if(k==8)return true;for(int a=0;a<11;a++)if(!(used>>a&1)&&m[k][a]&&!(m[k][a]&u)){l[k]=a;if(ld(k+1,u|m[k][a],used|1<<a,m,l))return true;}return false;}
static FILE*G_;static void lanes(){des++;for(int i=0;i<9;i++)for(int j=0;j<4;j++)fprintf(G_," %d",j<ch[i].n?ch[i].q[j]:33+i);fputs("\n",G_);for(int f=0;f<3;f++){U m[8][11];int g[8],n=0;for(int i=0;i<9;i++)if(i!=f)g[n++]=i;
  for(int i=0;i<8;i++)for(int a=0;a<11;a++){U z=0;bool ok=true;const B&b=ch[g[i]];for(int j=0;j<b.n;j++){int x=b.q[j]%11,d=(a-x+11)%11;if(!d)ok=false;z|=1ULL<<(b.q[j]/11*11+d);}m[i][a]=ok?z:0;}
  int l[8];if(ld(0,0,0,m,l)){ex++;for(int i=0;i<9;i++){int L=11;for(int j=0;j<8;j++)if(g[j]==i)L=l[j];fprintf(O,"%d",L);for(int j=0;j<ch[i].n;j++)fprintf(O," %d",ch[i].q[j]);if(i<3)fprintf(O," %d",33+i);fprintf(O,i<8?" | ":"\n");}fflush(O);}}}
static vector<B> A_;/* fours still possible after the three groups with a fixed bowler; bit sets of which fours hold each point or kind */
static const int MW=70;static U has[78][MW];static int nw;
static void rec(int k,U p,U d,const U*av){nodes++;if(k==9){lanes();return;}
  int bc=1<<30,bi=-1;for(U z=(~p&((1ULL<<33)-1))|((~d&((1ULL<<45)-1))<<33&~0ULL);z;){int i=__builtin_ctzll(z);z&=z-1;int c=0;for(int w=0;w<nw;w++)c+=__builtin_popcountll(av[w]&has[i][w]);if(c<bc){bc=c;bi=i;if(!c)return;}}
  for(int e=31;e<45;e++)if(!(d>>e&1)){int c=0;for(int w=0;w<nw;w++)c+=__builtin_popcountll(av[w]&has[33+e][w]);if(c<bc){bc=c;bi=33+e;if(!c)return;}}
  U me[MW];memcpy(me,av,nw*8);for(int w=0;w<nw;w++)for(U z=me[w]&has[bi][w];z;z&=z-1){const B&b=A_[w*64+__builtin_ctzll(z)];U nx[MW];memcpy(nx,me,nw*8);
    for(int i=0;i<4;i++)for(int x=0;x<nw;x++)nx[x]&=~has[b.q[i]][x];for(U y=b.d;y;y&=y-1){int e=33+__builtin_ctzll(y);for(int x=0;x<nw;x++)nx[x]&=~has[e][x];}ch[k]=b;rec(k+1,p|b.p,d|b.d,nx);}}
static void start(U p,U d){A_.clear();for(auto&q:Q)for(auto&b:q)if(!(b.p&p)&&!(b.d&d))A_.push_back(b);nw=(A_.size()+63)/64;if(nw>MW){puts("MW");exit(1);}memset(has,0,sizeof has);U av[MW]={0};for(size_t i=0;i<A_.size();i++){av[i/64]|=1ULL<<i%64;for(int j=0;j<4;j++)has[A_[i].q[j]][i/64]|=1ULL<<i%64;for(U y=A_[i].d;y;y&=y-1)has[33+__builtin_ctzll(y)][i/64]|=1ULL<<i%64;}rec(3,p,d,av);}
int main(int c,char**v){s=(atoll(v[1])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);TL=atof(v[2]);O=fopen(v[3],"w");G_=fopen(v[4],"w");
 int n=0;for(int a=0;a<33;a++)for(int b=0;b<33;b++){tab[a][b]=-1;}
 for(int a=0;a<33;a++)for(int b=0;b<a;b++){if(tab[a][b]>=0)continue;if(a/11!=b/11&&a%11==b%11){for(int k=0;k<11;k++){int A=a/11*11+(a+k)%11;(void)A;}int A=a,Bq=b;for(int k=0;k<11;k++){tab[A][Bq]=tab[Bq][A]=63;A=A/11*11+(A%11+1)%11;Bq=Bq/11*11+(Bq%11+1)%11;}continue;}
  int A=a,Bq=b;for(int k=0;k<11;k++){tab[A][Bq]=tab[Bq][A]=n;A=A/11*11+(A%11+1)%11;Bq=Bq/11*11+(Bq%11+1)%11;}n++;}
 if(n!=45)return printf("kinds %d\n",n),1;
 auto mk=[&](vector<int> q,B&b){b.p=b.d=0;b.n=q.size();for(int i=0;i<b.n;i++){b.q[i]=q[i];b.p|=1ULL<<q[i];for(int j=0;j<i;j++){int t=tab[q[i]][q[j]];if(t==63||b.d>>t&1)return false;b.d|=1ULL<<t;}}return true;};
 for(int a=0;a<33;a++)for(int b=a+1;b<33;b++)for(int e=b+1;e<33;e++)for(int f=e+1;f<33;f++){B z;if(mk({a,b,e,f},z))Q[a].push_back(z);}
 for(int a=0;a<11;a++)for(int b=0;b<11;b++)for(int e=0;e<11;e++){B z;if(mk({a,11+b,22+e},z))T3.push_back(z);}
 for(auto&q:Q)for(size_t i=q.size();i>1;i--)swap(q[i-1],q[rn(i)]);t0=clock();long st=0;
 /* every set of three groups with a fixed bowler, once up to the 660 shifts, multipliers and swaps of cycles */
 int ix[11][11][11];memset(ix,-1,sizeof ix);int nt=T3.size();for(int i=0;i<nt;i++)ix[T3[i].q[0]%11][T3[i].q[1]%11][T3[i].q[2]%11]=i;
 vector<vector<int>> im;int pm[3]={0,1,2};do for(int m=1;m<11;m++)for(int t=0;t<11;t++){vector<int> r(nt);for(int i=0;i<nt;i++){int y[3];for(int o=0;o<3;o++)y[pm[o]]=(T3[i].q[o]%11*m+t)%11;r[i]=ix[y[0]][y[1]][y[2]];}im.push_back(r);}while(next_permutation(pm,pm+3));
 long all=0;for(int i=0;i<nt;i++){bool l1=true;for(auto&r:im)if(r[i]<i){l1=false;break;}(void)l1;for(int j=i+1;j<nt;j++){if((T3[i].p&T3[j].p)||(T3[i].d&T3[j].d))continue;if(!l1)continue;for(int k=j+1;k<nt;k++){if((T3[k].p&(T3[i].p|T3[j].p))||(T3[k].d&(T3[i].d|T3[j].d)))continue;all++;
   bool least=true;for(auto&r:im){int z[3]={r[i],r[j],r[k]};sort(z,z+3);if(z[0]<i||(z[0]==i&&(z[1]<j||(z[1]==j&&z[2]<k)))){least=false;break;}}if(!least)continue;st++;ch[0]=T3[i];ch[1]=T3[j];ch[2]=T3[k];start(T3[i].p|T3[j].p|T3[k].p,T3[i].d|T3[j].d|T3[k].d);}}}
 (void)TL;printf("sets with a least first group %ld\n",all);
 printf("starts %ld nodes %ld base weeks %ld exact-but-one %ld in %.0fs\n",st,nodes,des,ex,(clock()-t0)/1e6);}

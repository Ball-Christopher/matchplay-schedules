/* 36 in 12 weeks (0/1/11, uniform weeks) on 12 lane pairs with a symmetry of order 9 on bowlers, weeks and lane pairs.
   Four cycles of 9 bowlers. Weeks: nine that move (9 fours), two fixed weeks (each one four and its images), one fixed trio week
   (a trio from cycles 0,1,2 and its images, plus the three cosets of cycle 3). Lane pairs: nine that move, three that move among themselves.
   70 kinds of couple. The three lane pairs hold 3 trios + 27 fours... = one place too many for exact lanes, so one cycle (9 bowlers) must be off by one
   visit: 27 exact is the best this symmetry can give. Groups by annealing, then lanes by complete search.
   usage: z9u group(0 Z9, 1 Z3xZ3) seed cpu_seconds moves T0 T1 outfile stop */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <ctime>
#include <vector>
#include <algorithm>
using namespace std;typedef uint64_t U;static U s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int AD[9][9],SU[9][9],M3[9],id[36][36],cnt[70];static inline int sg(int x,int k){return x/9*9+AD[x%9][k];}
static int P[47];/* 0-35 the moving week, 36-39 and 40-43 the fixed weeks, 44-46 the trio */
static inline int c2(int c){return (c-1)*(c-1);}static inline void ad(int o,int d,int&e){int&c=cnt[o];e-=c2(c);c+=d;e+=c2(c);}
static inline void ends(int i,int&a,int&b){if(i<44){a=i&~3;b=a+4;}else{a=44;b=47;}}
static int side(int i,int x,int d){int a,b,e=0;ends(i,a,b);for(int j=a;j<b;j++)if(j!=i)ad(id[x][P[j]],d,e);return e;}
static long lt=0,des=0,ex=0,lnodes=0;static int lan[12];static int bestoff=99;
/* lanes */
static U rm[12][9];static int mc[9][3][4];
static bool rot(int k,int*g,int n,U u,int used){lnodes++;if(k==n)return true;int i=g[k];for(int l=0;l<9;l++){if(i<9&&used>>l&1)continue;U m=rm[i][l];if(m&u)continue;lan[i]=l;if(rot(k+1,g,n,u|m,i<9?used|1<<l:used))return true;}return false;}
static bool lanes(){lt++;for(int i=0;i<12;i++){int a=i<11?4*i:44,b=i<11?a+4:47;for(int l=0;l<9;l++){U m=0;for(int j=a;j<b;j++)m|=1ULL<<(P[j]/9*9+SU[l][P[j]%9]);rm[i][l]=m;}}
 for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)for(int c=b+1;c<9;c++){int k[4]={0};int t[3]={a,b,c};for(int i:t)for(int j=0;j<4;j++)k[P[4*i+j]/9]++;int n4=0;bool ok=true;
   /* visits to the three: cycle 0-2 want 3, cycle 3 wants 2; one cycle is one over */
   for(int o=0;o<4;o++){int w=o<3?3:2;if(k[o]==w+1)n4++;else if(k[o]!=w)ok=false;}if(!ok||n4!=1)continue;
   int pr[3]={0,1,2};do{int r[4]={0};bool good=true;for(int i=0;i<3;i++)for(int j=0;j<4;j++){int x=P[4*t[i]+j],z=(pr[i]-M3[x%9]+3)%3;r[x/9]+=1<<(2*z);}
     r[3]+=1;/* the cosets of cycle 3: x+k sits on lane pair (x+k mod 3)+c; c can be renamed to 0 only together with the rest, so try all three */
     for(int c0=0;c0<3&&good;c0++){int r3=r[3]-1+(1<<(2*c0));int over=0;bool g2=true;for(int o=0;o<4;o++){int v=o==3?r3:r[o];for(int z=0;z<3;z++){int q=v>>(2*z)&3;if(q==0)g2=false;if(q==2)over++;if(q==3)g2=false;}}if(!g2||over!=1)continue;
       int g[9],n=0;for(int i=0;i<9;i++)if(i!=a&&i!=b&&i!=c)g[n++]=i;g[n++]=9;g[n++]=10;g[n++]=11;if(rot(1,g,n,rm[g[0]][0],1)){lan[g[0]]=0;for(int i=0;i<3;i++)lan[t[i]]=9+pr[i];fprintf(stderr,"coset lane %d\n",c0);lan[a]|=0;ex++;extern int C0;C0=c0;return true;}}
   }while(next_permutation(pr,pr+3));}return false;}
int C0;
int main(int c,char**v){int GR=atoi(v[1]);for(int i=0;i<9;i++){M3[i]=i%3;for(int j=0;j<9;j++){int k=GR?(i/3+j/3)%3*3+(i+j)%3:(i+j)%9;AD[i][j]=k;SU[k][j]=i;}}/* {0,3,6} is the subgroup kept by the three lane pairs */
 s=(atoll(v[2])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);double TL=atof(v[3]);long N=atol(v[4]);double A0=atof(v[5]),A1=atof(v[6]);FILE*O=fopen(v[7],"w");int stop=atoi(v[8]);
 memset(id,-1,sizeof id);int n=0;for(int i=0;i<36;i++)for(int j=0;j<i;j++)if(id[i][j]<0){for(int k=0;k<9;k++)id[sg(i,k)][sg(j,k)]=id[sg(j,k)][sg(i,k)]=n;n++;}if(n!=70)return 1;
 clock_t t0=clock();long runs=0,tot=0,hs[40]={0};static float lim[4096];
 while((clock()-t0)/1e6<TL&&ex<stop){runs++;for(int i=0;i<36;i++)P[i]=i;for(int i=35;i>0;i--)swap(P[i],P[rn(i+1)]);for(int i=36;i<44;i++)P[i]=i%4*9+rn(9);for(int i=0;i<3;i++)P[44+i]=9*i+rn(9);
  memset(cnt,0,sizeof cnt);cnt[id[27][sg(27,3)]]=1;for(int i=0;i<47;i++){int a,b;ends(i,a,b);for(int j=a;j<i;j++)cnt[id[P[i]][P[j]]]++;}int E=0;for(int x:cnt)E+=c2(x);
  for(long it=0;it<N&&E;it++){if(!(it&4095)){double T=A0*pow(A1/A0,(double)it/N);for(int i=0;i<4096;i++)lim[i]=-T*log((i+.5)/4096);}tot++;int d;
   if(rn(47)<36){int i=rn(36),j=rn(36);if((i&~3)==(j&~3))continue;int x=P[i],y=P[j];d=side(i,x,-1)+side(j,y,-1);P[i]=y;P[j]=x;d+=side(i,y,1)+side(j,x,1);if(d<=lim[rn(4096)])E+=d;else{side(i,y,-1);side(j,x,-1);P[i]=x;P[j]=y;side(i,x,1);side(j,y,1);}}
   else{int i=36+rn(11),x=P[i],y=x/9*9+rn(9);if(x==y)continue;d=side(i,x,-1)+side(i,y,1);if(d<=lim[rn(4096)]){E+=d;P[i]=y;}else{side(i,y,-1);side(i,x,1);}}}
  hs[min(E,39)]++;if(E)continue;des++;
  int P0[36];memcpy(P0,P,sizeof P0);bool ok=false;long bw=0;auto rec=[&](auto&&self,int i,U u)->bool{if(i==9){bw++;return lanes();}for(int k=0;k<(i?9:1);k++){U m=0;for(int j=4*i;j<4*i+4;j++)m|=1ULL<<(P[j]=sg(P0[j],k));if(!(m&u)&&self(self,i+1,u|m))return true;}return false;};ok=rec(rec,0,0);if(!ok)memcpy(P,P0,sizeof P0);
  printf("groups %ld (run %ld, %.0fs): %ld base weeks%s\n",des,runs,(clock()-t0)/1e6,bw,ok?", 27 EXACT":"");fflush(stdout);
  fprintf(O,"%d %d",ok,C0);for(int i=0;i<47;i++)fprintf(O," %d",P[i]);for(int i=0;i<12;i++)fprintf(O," %d",ok?lan[i]:-1);fputs("\n",O);fflush(O);}
 for(int i=0;i<40;i++)if(hs[i])printf("%d:%ld ",i,hs[i]);printf("\nruns %ld groups %ld base weeks %ld lane nodes %ld solved %ld; %.1fM moves/s\n",runs,des,lt,lnodes,ex,tot/((clock()-t0)/1e6)/1e6);}

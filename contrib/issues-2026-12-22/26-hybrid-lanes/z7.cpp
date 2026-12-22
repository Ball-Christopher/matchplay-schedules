/* 36 bowlers in 14 weeks, 0/7/7, with a symmetry of order 7: bowler 35 fixed, five cycles of 7, two cycles of 7 weeks. Two base weeks are
   annealed until every couple orbit (90) is covered once and everyone has 7 trios and 7 fours. Then lanes: one cycle of 7 lane pairs and G-7
   fixed ones; the five cycles must have exact lanes (bowler 35 cannot: he is on the 7 lane pairs twice each and never on the fixed ones).
   usage: z7 G seed cpu_seconds shapeA shapeB   shape = number of fours in the base week (9, 6, 3 or 0) */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <ctime>
#include <algorithm>
using namespace std;static uint64_t s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int id[36][36],cnt[90],P[2][36],gs[2][36],ge[2][36],four[2][36],ng[2],G,tr[6];
static inline int c2(int x){return (x-1)*(x-1);}
static long hs[50];static int side(int w,int i,int x,int skip,int d){int e=0;for(int j=gs[w][i];j<ge[w][i];j++)if(j!=i&&j!=skip){int&c=cnt[id[x][P[w][j]]];e-=c2(c);c+=d;e+=c2(c);}return e;}
static int c[5][12];static inline int pen(int x){return x<1?1-x:x>2?x-2:0;}
static bool lanes(int L[2][12]){ /* L[w][lane]=group or -1 */ int grp[2][12][2];for(int w=0;w<2;w++){int g=0;for(int i=0;i<36;i=ge[w][i])grp[w][g][0]=i,grp[w][g][1]=ge[w][i],g++;}
 for(int rs=0;rs<60;rs++){memset(c,0,sizeof c);for(int w=0;w<2;w++){for(int l=0;l<G;l++)L[w][l]=l<ng[w]?l:-1;for(int l=G-1;l>0;l--)swap(L[w][l],L[w][rn(l+1)]);}
  auto put=[&](int w,int g,int l,int d){if(g<0)return;for(int i=grp[w][g][0];i<grp[w][g][1];i++){int x=P[w][i];if(x<35)c[x/7][l<7?(l-x%7+7)%7:l]+=d;}};for(int w=0;w<2;w++)for(int l=0;l<G;l++)put(w,L[w][l],l,1);auto en=[&]{int e=0;for(int o=0;o<5;o++)for(int l=0;l<G;l++)e+=pen(c[o][l]);return e;};int E=en();
  for(int it=0;it<40000&&E;it++){double T=0.7-0.45*it/40000;int w=rn(2),x=rn(G),y=rn(G);if(x==y)continue;int a=L[w][x],b=L[w][y];put(w,a,x,-1);put(w,b,y,-1);put(w,a,y,1);put(w,b,x,1);int e=en();if(e<=E||rn(1<<30)<(1<<30)*exp((E-e)/T)){E=e;swap(L[w][x],L[w][y]);}else{put(w,a,y,-1);put(w,b,x,-1);put(w,a,x,1);put(w,b,y,1);}}
  if(!E)return true;}return false;}
int main(int ac,char**a){G=atoi(a[1]);s=(atoll(a[2])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);double TL=atof(a[3]);int n=0;memset(id,-1,sizeof id);auto sg=[](int x){return x==35?35:x/7*7+(x+1-x/7*7)%7;};
 for(int i=0;i<36;i++)for(int j=0;j<i;j++)if(id[i][j]<0){int x=i,y=j;for(int t=0;t<7;t++){id[x][y]=id[y][x]=n;x=sg(x);y=sg(y);}n++;}if(n!=90)return 1;
 for(int w=0;w<2;w++){int f=atoi(a[4+w]),i=0;ng[w]=0;while(i<36){int k=ng[w]<f?4:3;for(int j=i;j<i+k;j++)gs[w][j]=i,ge[w][j]=i+k,four[w][j]=k==4;i+=k;ng[w]++;}if(ng[w]>G){puts("too many groups");return 1;}}
 clock_t t0=clock();long runs=0,des=0,ex=0;long tot=0;const int FW=2;auto fe=[&]{int e=0;for(int o=0;o<6;o++){int t=o<5?7:1;e+=FW*(tr[o]-t)*(tr[o]-t);}return e;};
 while((clock()-t0)/1e6<TL){runs++;for(int w=0;w<2;w++){for(int i=0;i<36;i++)P[w][i]=i;for(int i=35;i>0;i--)swap(P[w][i],P[w][rn(i+1)]);}memset(cnt,0,sizeof cnt);memset(tr,0,sizeof tr);for(int w=0;w<2;w++)for(int i=0;i<36;i++){tr[P[w][i]/7]+=!four[w][i];for(int j=gs[w][i];j<i;j++)cnt[id[P[w][i]][P[w][j]]]++;}
  int E=0;for(int x:cnt)E+=c2(x);E+=fe();const long N=ac>6?atol(a[6]):6000000;const double A0=ac>7?atof(a[7]):1.1,A1=ac>8?atof(a[8]):.28;double T=2;for(long it=0;it<N&&E;it++){if(!(it&1023))T=A0*pow(A1/A0,(double)it/N);int w=rn(2),i=rn(36),j=rn(36);if(gs[w][i]==gs[w][j])continue;int x=P[w][i],y=P[w][j];int f0=fe();int d=side(w,i,x,-1,-1)+side(w,j,y,-1,-1)+side(w,i,y,-1,1)+side(w,j,x,-1,1);if(four[w][i]!=four[w][j]){int q=four[w][i]?1:-1;tr[x/7]+=q;tr[y/7]-=q;}d+=fe()-f0;tot++;
   if(d<=0||rn(1<<30)<(1<<30)*exp(-d/T)){E+=d;P[w][i]=y;P[w][j]=x;}else{side(w,i,y,-1,-1);side(w,j,x,-1,-1);side(w,i,x,-1,1);side(w,j,y,-1,1);if(four[w][i]!=four[w][j]){int q=four[w][i]?1:-1;tr[x/7]-=q;tr[y/7]+=q;}}}
  hs[min(E,49)]++;if(E)continue;des++;int L[2][12];bool ok=lanes(L);if(des<4||ok){printf("design %ld (run %ld, %.0fs) lanes %s\n",des,runs,(clock()-t0)/1e6,ok?"EXACT for all but one":"no");fflush(stdout);}
  if(ok){ex++;char nm[99];snprintf(nm,99,"tmp/z7_%d_%s_%ld.txt",G,a[2],ex);FILE*h=fopen(nm,"w"),*q;char n2[110];snprintf(n2,110,"%s.out",nm);q=fopen(n2,"w");fprintf(h,"36 %d 14\n",G);fprintf(q,"1\n");for(int w=0;w<2;w++)for(int t=0;t<7;t++){fprintf(h,"%d",ng[w]);for(int i=0;i<36;i=ge[w][i]){fprintf(h,"  %d",ge[w][i]-gs[w][i]);for(int j=i;j<ge[w][i];j++){int x=P[w][j];for(int k=0;k<t;k++)x=sg(x);fprintf(h," %d",x);}}fprintf(h,"\n");for(int l=0;l<G;l++){int l0=l<7?(l-t+7)%7:l;if(L[w][l0]<0)fprintf(q,"0\n");else fprintf(q,"1 %d\n",L[w][l0]);}}fclose(h);fclose(q);if(ex>=20)break;}}
 for(int i=0;i<50;i++)if(hs[i])printf("%d:%ld ",i,hs[i]);printf("\nruns %ld designs %ld with lanes %ld, %.1fM moves/s\n",runs,des,ex,tot/((clock()-t0)/1e6)/1e6);}

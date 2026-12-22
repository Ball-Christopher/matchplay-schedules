/* 24 bowlers in 10 weeks, 0/7/3, on 8 lane pairs, with a symmetry of order 3 that moves bowlers (8 cycles), weeks (3+3+3+1) and lane pairs
   (3+3+1+1). The fixed week is {0},{1} as whole cycles and the images of (2,3,4),(5,6,7), which loses nothing (renaming). The other nine weeks come
   from two base weeks of trios and one of fours, annealed until each remaining couple orbit is covered once. Then lanes are annealed.
   usage: z3x10 seed cpu_seconds moves T0 T1 */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <ctime>
#include <algorithm>
using namespace std;static uint64_t s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int id[24][24],cnt[92],P[3][24];static long hs[50];static inline int c2(int x){return (x-1)*(x-1);}static inline int sz(int w){return w<2?3:4;}
static int side(int w,int i,int x,int d){int k=sz(w),g=i/k*k,e=0;for(int j=g;j<g+k;j++)if(j!=i){int&c=cnt[id[x][P[w][j]]];e-=c2(c);c+=d;e+=c2(c);}return e;}
static int c[8][8];static inline int pen(int x){return x<1?1-x:x>2?x-2:0;}static inline int ln(int l,int k){return l>5?l:l/3*3+(l%3-k+3)%3;}
static int L[3][8],X0,X1,X2;static int bestE;
static void fx(int d){/* fixed week: cycles 0,1 on lanes 6,7; trio (2,3,4) on cycle X0 rep lane shift X1, (5,6,7) on the other, X2 */c[0][6]+=d;c[1][7]+=d;for(int o=2;o<5;o++)c[o][X0*3+X1]+=d;for(int o=5;o<8;o++)c[o][(1-X0)*3+X2]+=d;}
static bool lanes(int RS){bestE=99;for(int rs=0;rs<RS;rs++){memset(c,0,sizeof c);auto put=[&](int w,int g,int l,int d){if(g<0)return;int k=sz(w);for(int i=g*k;i<g*k+k;i++){int x=P[w][i];c[x/3][ln(l,x%3)]+=d;}};
  for(int w=0;w<3;w++){for(int l=0;l<8;l++)L[w][l]=l<24/sz(w)?l:-1;for(int l=7;l>0;l--)swap(L[w][l],L[w][rn(l+1)]);for(int l=0;l<8;l++)put(w,L[w][l],l,1);}X0=rn(2);X1=rn(3);X2=rn(3);fx(1);auto en=[&]{int e=0;for(int o=0;o<8;o++)for(int l=0;l<8;l++)e+=pen(c[o][l]);return e;};int E=en();
  const int N=60000;for(int it=0;it<N&&E;it++){double T=0.8-0.5*it/N;if(rn(12)==0){int a=X0,b=X1,d=X2;fx(-1);X0=rn(2);X1=rn(3);X2=rn(3);fx(1);int e=en();if(e<=E||rn(1<<30)<(1<<30)*exp((E-e)/T))E=e;else{fx(-1);X0=a;X1=b;X2=d;fx(1);}continue;}
   int w=rn(3),x=rn(8),y=rn(8);if(x==y)continue;int a=L[w][x],b=L[w][y];put(w,a,x,-1);put(w,b,y,-1);put(w,a,y,1);put(w,b,x,1);int e=en();if(e<=E||rn(1<<30)<(1<<30)*exp((E-e)/T)){E=e;swap(L[w][x],L[w][y]);}else{put(w,a,y,-1);put(w,b,x,-1);put(w,a,x,1);put(w,b,y,1);}}
  bestE=min(bestE,E);if(!E)return true;}return false;}
int main(int ac,char**a){s=(atoll(a[1])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);double TL=atof(a[2]);long N=atol(a[3]);double A0=atof(a[4]),A1=atof(a[5]);int n=0;memset(id,-1,sizeof id);auto sg=[](int x){return x/3*3+(x+1)%3;};
 for(int i=0;i<24;i++)for(int j=0;j<i;j++)if(id[i][j]<0){int x=i,y=j;for(int t=0;t<3;t++){id[x][y]=id[y][x]=n;x=sg(x);y=sg(y);}n++;}if(n!=92)return 1;
 static_assert(true,"");clock_t t0=clock();long runs=0,des=0,ex=0,tot=0;long lh[20]={0};
 while((clock()-t0)/1e6<TL){runs++;memset(cnt,0,sizeof cnt);cnt[id[0][1]]++;cnt[id[3][4]]++;for(int b:{6,15})for(int i=0;i<3;i++)for(int j=0;j<i;j++)cnt[id[b+3*i][b+3*j]]++;
  for(int w=0;w<3;w++){for(int i=0;i<24;i++)P[w][i]=i;for(int i=23;i>0;i--)swap(P[w][i],P[w][rn(i+1)]);for(int i=0;i<24;i++)for(int j=i/sz(w)*sz(w);j<i;j++)cnt[id[P[w][i]][P[w][j]]]++;}
  int E=0;for(int x:cnt)E+=c2(x);double T=A0;for(long it=0;it<N&&E;it++){if(!(it&1023))T=A0*pow(A1/A0,(double)it/N);int w=rn(3),i=rn(24),j=rn(24);if(i/sz(w)==j/sz(w))continue;int x=P[w][i],y=P[w][j];int d=side(w,i,x,-1)+side(w,j,y,-1)+side(w,i,y,1)+side(w,j,x,1);tot++;if(d<=0||rn(1<<30)<(1<<30)*exp(-d/T)){E+=d;P[w][i]=y;P[w][j]=x;}else{side(w,i,y,-1);side(w,j,x,-1);side(w,i,x,1);side(w,j,y,1);}}
  hs[min(E,49)]++;if(E)continue;des++;bool ok=lanes(200);lh[min(bestE,19)]++;if(!ok)continue;ex++;printf("EXACT: design %ld, run %ld, %.0fs\n",des,runs,(clock()-t0)/1e6);fflush(stdout);
  char nm[99];snprintf(nm,99,"tmp/z3x10_%s_%ld.txt",a[1],ex);FILE*h=fopen(nm,"w");char n2[110];snprintf(n2,110,"%s.out",nm);FILE*q=fopen(n2,"w");fprintf(h,"24 8 10\n");fprintf(q,"0\n");
  for(int w=0;w<3;w++)for(int t=0;t<3;t++){int k=sz(w);fprintf(h,"%d",24/k);for(int i=0;i<24;i++){int x=P[w][i];x=x/3*3+(x+t)%3;fprintf(h,i%k?" %d":"  %d %d",i%k?x:k,x);}fprintf(h,"\n");for(int l=0;l<8;l++){int g=L[w][ln(l,t)];if(g<0)fprintf(q,"0\n");else fprintf(q,"1 %d\n",g);}}
  fprintf(h,"8  3 0 1 2  3 3 4 5");for(int t=0;t<3;t++)fprintf(h,"  3 %d %d %d",6+t,9+t,12+t);for(int t=0;t<3;t++)fprintf(h,"  3 %d %d %d",15+t,18+t,21+t);fprintf(h,"\n");int g[8];g[6]=0;g[7]=1;for(int t=0;t<3;t++)g[X0*3+(X1+t)%3]=2+t,g[(1-X0)*3+(X2+t)%3]=5+t;for(int l=0;l<8;l++)fprintf(q,"1 %d\n",g[l]);fclose(h);fclose(q);if(ex>=10)break;}
 for(int i=0;i<50;i++)if(hs[i])printf("%d:%ld ",i,hs[i]);printf("\nruns %ld designs %ld exact %ld; lane misses by design:",runs,des,ex);for(int i=0;i<20;i++)if(lh[i])printf(" %d:%ld",i,lh[i]);printf("; %.1fM moves/s\n",tot/((clock()-t0)/1e6)/1e6);}

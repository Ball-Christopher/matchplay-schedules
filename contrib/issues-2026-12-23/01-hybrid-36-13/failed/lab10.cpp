/* Groups for 36 bowlers, 13 weeks, 1/2/10, that fit ten lane pairs: six weeks of 6 fours + 4 trios, six of 9 fours, one of 18 doubles.
   Symmetry of order three that keeps every week: bowler 3p+x is point p (12 of them) with label x in Z3. A group of points with labels stands for three groups (add 1 and 2 to all labels);
   a single point stands for the trio {3p,3p+1,3p+2}. Trios weeks on the points: four times 4+4+3+1, twice 4+4+1+1+1+1.
   Step 1 anneals the weeks on points until every two points are together three times and every point has one single and one triple. Step 2 anneals the labels until the three differences are 0, 1, 2.
   usage: lab10 seed cpu_seconds wanted out_prefix [moves1 moves2 label_tries] */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <ctime>
#include <algorithm>
#include <vector>
using namespace std;typedef uint64_t U;static U s;static inline int rd(int n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int a[13][12],b[13][12],P[13][12],L[13][12],l2[12][12],sg[12],c3[12][12][3];
static inline int cc(int x){return (x-3)*(x-3);}static inline int c1(int x){return (x-1)*(x-1);}
int main(int ac,char**v){long seed=atol(v[1]);s=(seed+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rd(2);double lim=atof(v[2]);int want=atoi(v[3]);long N1=ac>5?atol(v[5]):300000,N2=ac>6?atol(v[6]):400000;int TR=ac>7?atoi(v[7]):20;
 for(int w=0;w<13;w++){vector<int> z=w<4?vector<int>{4,4,3,1}:w<6?vector<int>{4,4,1,1,1,1}:w<12?vector<int>{4,4,4}:vector<int>(6,2);int n=0;for(int k:z){for(int i=0;i<k;i++)a[w][n+i]=n,b[w][n+i]=n+k;n+=k;}}
 double A0=getenv("A0")?atof(getenv("A0")):1.2,A1=getenv("A1")?atof(getenv("A1")):.4;clock_t t0=clock();long q=0,runs=0,hit=0,h1[40]={0},h2[60]={0};
 while((clock()-t0)/1e6<lim){runs++;memset(l2,0,sizeof l2);memset(sg,0,sizeof sg);for(int w=0;w<13;w++){for(int i=0;i<12;i++)P[w][i]=i;for(int i=11;i;i--)swap(P[w][i],P[w][rd(i+1)]);for(int i=0;i<12;i++){if(b[w][i]-a[w][i]==1)sg[P[w][i]]++;for(int j=a[w][i];j<i;j++)l2[P[w][i]][P[w][j]]++,l2[P[w][j]][P[w][i]]++;}}
  int E=0;for(int i=0;i<12;i++){E+=2*c1(sg[i]);for(int j=0;j<i;j++)E+=cc(l2[i][j]);}/* triples follow: every point 2 trios <=> singles+triples; count triples too */static int tp[12];memset(tp,0,sizeof tp);for(int w=0;w<4;w++)for(int i=8;i<11;i++)tp[P[w][i]]++;for(int i=0;i<12;i++)E+=2*c1(tp[i]);
  auto al=[&](int w,int i,int x,int d){int e=0;for(int j=a[w][i];j<b[w][i];j++)if(j!=i){int y=P[w][j];int&c=l2[x][y];e-=cc(c);c+=d;l2[y][x]=c;e+=cc(c);}int k=b[w][i]-a[w][i];if(k==1){e-=2*c1(sg[x]);sg[x]+=d;e+=2*c1(sg[x]);}if(k==3){e-=2*c1(tp[x]);tp[x]+=d;e+=2*c1(tp[x]);}return e;};
  for(long it=0;it<N1&&E;it++){double T=A0*pow(A1/A0,(double)it/N1);int w=rd(13),i=rd(12),j=rd(12);if(a[w][i]==a[w][j])continue;int x=P[w][i],y=P[w][j];int d=al(w,i,x,-1)+al(w,j,y,-1);P[w][i]=y;P[w][j]=x;d+=al(w,i,y,1)+al(w,j,x,1);if(d<=0||rd(1<<30)<(1<<30)*exp(-d/T))E+=d;else{al(w,i,y,-1);al(w,j,x,-1);P[w][i]=x;P[w][j]=y;al(w,i,x,1);al(w,j,y,1);}}
  h1[min(E,39)]++;if(E)continue;q++;
  for(int tr=0;tr<TR;tr++){memset(c3,0,sizeof c3);for(int w=0;w<13;w++)for(int i=0;i<12;i++){L[w][i]=rd(3);for(int j=a[w][i];j<i;j++){int x=P[w][i],y=P[w][j],d=(L[w][i]-L[w][j]+3)%3;c3[x][y][d]++;c3[y][x][(3-d)%3]++;}}
   int F=0;for(int i=0;i<12;i++)for(int j=0;j<i;j++)for(int d=0;d<3;d++)F+=c1(c3[i][j][d]);
   auto lb=[&](int w,int i,int lx,int d){int e=0,x=P[w][i];for(int j=a[w][i];j<b[w][i];j++)if(j!=i){int y=P[w][j],k=(lx-L[w][j]+3)%3;int&c=c3[x][y][k];e-=c1(c);c+=d;e+=c1(c);c3[y][x][(3-k)%3]=c;}return e;};
   int best=F;for(long it=0;it<N2&&F;it++){double T=1.2*pow(.2/1.2,(double)it/N2);int w=rd(13),i=rd(12);if(b[w][i]-a[w][i]==1)continue;int o=L[w][i],n=(o+1+rd(2))%3;int d=lb(w,i,o,-1)+lb(w,i,n,1);if(d<=0||rd(1<<30)<(1<<30)*exp(-d/T)){F+=d;L[w][i]=n;best=min(best,F);}else{lb(w,i,n,-1);lb(w,i,o,1);}}
   h2[min(best,59)]++;if(F)continue;hit++;char nm[200];snprintf(nm,200,"%s_%ld_%ld.txt",v[4],seed,hit);FILE*f=fopen(nm,"w");fprintf(f,"36 10 13\n");for(int w=0;w<13;w++){int g=0;for(int i=0;i<12;i=b[w][i])g+=b[w][i]-i==1?1:3;fprintf(f,"%d",g);for(int i=0;i<12;i=b[w][i]){int k=b[w][i]-i;if(k==1)fprintf(f,"  3 %d %d %d",3*P[w][i],3*P[w][i]+1,3*P[w][i]+2);else for(int t=0;t<3;t++){fprintf(f,"  %d",k);for(int j=i;j<i+k;j++)fprintf(f," %d",3*P[w][j]+(L[w][j]+t)%3);}}fputs("\n",f);}fclose(f);printf("season %ld: run %ld, point design %ld, label try %d, %.0f s\n",hit,runs,q,tr+1,(clock()-t0)/1e6);fflush(stdout);if(hit>=want)goto end;break;}}
end:printf("runs %ld, point designs %ld, seasons %ld, %.0f s; point misses",runs,q,hit,(clock()-t0)/1e6);for(int i=0;i<40;i++)if(h1[i])printf(" %d:%ld",i,h1[i]);printf("; label misses");for(int i=0;i<60;i++)if(h2[i])printf(" %d:%ld",i,h2[i]);puts("");}

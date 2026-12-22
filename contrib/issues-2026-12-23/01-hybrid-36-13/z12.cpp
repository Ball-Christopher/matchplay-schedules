/* Groups for 36 bowlers, 13 weeks, 1/2/10, that fit ten lane pairs: six weeks of 6 fours + 4 trios, six of 9 fours, one of 18 doubles, with a symmetry group G of order 12.
   G has one involution h (GRP=0: Z12, GRP=1: the dicyclic group of order 12). Bowlers are three copies of G, bowler 12*o+g; G acts by left multiplication. The six weeks of each kind are one orbit, so h keeps every week.
   Base week A (fours): {x,hx,y,hy} and four fours with their images under h. Base week B: three fours and two trios with their images under h. Doubles: {x,hx} on copy 0 and one orbit joining copies 1 and 2.
   51 full orbits of couples and 3 short ones {x,hx}, each to be covered once.   usage: z12 seed cpu_seconds wanted moves T0 T1 out_prefix */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <ctime>
#include <algorithm>
using namespace std;typedef uint64_t U;static U s;static inline int rd(int n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int M[12][12],id[36][36],NO,h,cn[80],P[2][18],A[2][18],Bn[2][18],Y,tr[3];static inline int c1(int x){return (x-1)*(x-1);}static inline int mu(int g,int x){return x/12*12+M[g][x%12];}static inline void bump(int k,int d,int&e){int&c=cn[k];e-=c1(c);c+=d;e+=c1(c);}
/* what slot i of week w holding x gives */
static inline int sl(int w,int i,int x,int d){int e=0;if(!w&&i<2){int y=P[0][1-i];bump(id[x][mu(h,x)],d,e);bump(id[x][y],d,e);bump(id[x][mu(h,y)],d,e);return e;}for(int j=A[w][i];j<Bn[w][i];j++)if(j!=i)bump(id[x][P[w][j]],d,e);return e;}
static int full(){memset(cn,0,sizeof cn);memset(tr,0,sizeof tr);cn[id[0][mu(h,0)]]++;cn[id[12][Y]]++;for(int w=0;w<2;w++)for(int i=0;i<18;i++){if(!w&&i<2){int x=P[0][i];cn[id[x][mu(h,x)]]++;if(i){int y=P[0][0];cn[id[x][y]]++;cn[id[x][mu(h,y)]]++;}continue;}for(int j=A[w][i];j<i;j++)cn[id[P[w][i]][P[w][j]]]++;if(w&&i>=12)tr[P[w][i]/12]++;}int e=0;for(int k=0;k<NO;k++)e+=c1(cn[k]);for(int o=0;o<3;o++)e+=2*(tr[o]-2)*(tr[o]-2);return e;}
int main(int ac,char**v){int grp=getenv("GRP")?atoi(getenv("GRP")):0;for(int a=0;a<12;a++)for(int b=0;b<12;b++){if(!grp)M[a][b]=(a+b)%12;else{/* a=x^i y^j, i mod 6, j mod 2; y^2=x^3, y x = x^-1 y */int i=a%6,j=a/6,k=b%6,l=b/6;int e=(i+(j?6-k:k))%6,f=j+l;if(f==2){f=0;e=(e+3)%6;}M[a][b]=f*6+e;}}
 h=grp?3:6;if(M[h][h]!=0)return 1;for(int a=0;a<12;a++)if(M[a][h]!=M[h][a])return 1;
 memset(id,-1,sizeof id);for(int x=0;x<36;x++)for(int y=0;y<x;y++)if(id[x][y]<0){for(int g=0;g<12;g++)id[mu(g,x)][mu(g,y)]=id[mu(g,y)][mu(g,x)]=NO;NO++;}if(NO!=54){printf("orbits %d\n",NO);return 1;}
 long seed=atol(v[1]);s=(seed+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rd(2);double lim=atof(v[2]);int want=atoi(v[3]);long N=atol(v[4]);double T0=atof(v[5]),T1=atof(v[6]);
 int z[2][6]={{2,4,4,4,4,0},{4,4,4,3,3,0}};for(int w=0;w<2;w++)for(int k=0,n=0;z[w][k];k++){for(int i=0;i<z[w][k];i++)A[w][n+i]=n,Bn[w][n+i]=n+z[w][k];n+=z[w][k];}
 int reps[18];{bool u[36]={0};int n=0;for(int x=0;x<36;x++)if(!u[x]){reps[n++]=x;u[x]=u[mu(h,x)]=true;}}
 clock_t t0=clock();long runs=0,hit=0,H[80]={0};
 while((clock()-t0)/1e6<lim){runs++;for(int w=0;w<2;w++){for(int i=0;i<18;i++)P[w][i]=rd(2)?reps[i]:mu(h,reps[i]);for(int i=17;i;i--)swap(P[w][i],P[w][rd(i+1)]);}Y=24+rd(12);int E=full();double T=T0;
  for(long it=0;it<N&&E;it++){if(!(it&1023))T=T0*pow(T1/T0,(double)it/N);int r=rd(37);if(r==36){int y=24+rd(12),e=0;bump(id[12][Y],-1,e);bump(id[12][y],1,e);if(e<=0||rd(1<<30)<(1<<30)*exp(-e/T)){Y=y;E+=e;}else{bump(id[12][y],-1,e);bump(id[12][Y],1,e);}continue;}
   int w=r/18,i=r%18;if(rd(4)==0){int x=P[w][i],y=mu(h,x);if(!w&&i<2)continue;int e=sl(w,i,x,-1)+sl(w,i,y,1);if(e<=0||rd(1<<30)<(1<<30)*exp(-e/T)){P[w][i]=y;E+=e;}else{sl(w,i,y,-1);sl(w,i,x,1);}continue;}
   int j=rd(18);if(A[w][i]==A[w][j])continue;int x=P[w][i],y=P[w][j];int e=sl(w,i,x,-1)+sl(w,j,y,-1);P[w][i]=y;P[w][j]=x;e+=sl(w,i,y,1)+sl(w,j,x,1);int sg=w?(i<12)-(j<12):0;/* sg=1: x moves to a trio */if(sg&&x/12!=y/12){int a=tr[x/12]-2,b=tr[y/12]-2;e+=2*((a+sg)*(a+sg)-a*a+(b-sg)*(b-sg)-b*b);}
   if(e<=0||rd(1<<30)<(1<<30)*exp(-e/T)){E+=e;if(sg){tr[x/12]+=sg;tr[y/12]-=sg;}}else{sl(w,i,y,-1);sl(w,j,x,-1);P[w][i]=x;P[w][j]=y;sl(w,i,x,1);sl(w,j,y,1);}}
  if(full()!=E){puts("DRIFT");return 1;}H[min(E,79)]++;if(E)continue;hit++;char nm[200];snprintf(nm,200,"%s_%d_%ld_%ld.txt",v[7],grp,seed,hit);FILE*f=fopen(nm,"w");fprintf(f,"36 10 13\n");
  int cos[6],nc=0;{bool u[12]={0};for(int g=0;g<12;g++)if(!u[g]){cos[nc++]=g;u[g]=u[M[g][h]]=true;}}
  for(int w=1;w>=0;w--)for(int c=0;c<6;c++){fprintf(f,"%d",w?10:9);for(int i=0;i<18;i=Bn[w][i]){int k=Bn[w][i]-i;if(k==2){int x=P[w][i],y=P[w][i+1];fprintf(f,"  4 %d %d %d %d",mu(cos[c],x),mu(cos[c],mu(h,x)),mu(cos[c],y),mu(cos[c],mu(h,y)));}else for(int t=0;t<2;t++){fprintf(f,"  %d",k);for(int j=i;j<i+k;j++)fprintf(f," %d",mu(cos[c],t?mu(h,P[w][j]):P[w][j]));}}fputs("\n",f);}
  fprintf(f,"18");for(int c=0;c<6;c++)fprintf(f,"  2 %d %d",mu(cos[c],0),mu(cos[c],mu(h,0)));for(int g=0;g<12;g++)fprintf(f,"  2 %d %d",mu(g,12),mu(g,Y));fputs("\n",f);fclose(f);printf("season %ld: run %ld, %.1f s\n",hit,runs,(clock()-t0)/1e6);fflush(stdout);if(hit>=want)break;}
 printf("GRP %d runs %ld seasons %ld %.0f s; misses",grp,runs,hit,(clock()-t0)/1e6);for(int i=0;i<80;i++)if(H[i])printf(" %d:%ld",i,H[i]);puts("");}

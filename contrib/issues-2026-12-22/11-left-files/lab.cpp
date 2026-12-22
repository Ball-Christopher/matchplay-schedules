/* Labels in Z3 for a resolvable (12,4,3) design: every couple's three blocks must have different label differences. Each solution expands to 36 bowlers
   in 11 weeks of fours + 1 of trios (0/1/11). Annealing on the labels. usage: lab designs.txt seed runs moves outprefix G */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
using namespace std;typedef uint64_t U;static U s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");int nd;if(fscanf(f,"%d",&nd)!=1)return 1;static int g[20][11][12];for(int d=0;d<nd;d++)for(auto&w:g[d])for(int&x:w)if(fscanf(f,"%d",&x)!=1)return 1;s=(atoll(v[2])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);int RS=atoi(v[3]);long N=atol(v[4]);int G=atoi(v[6]);
 for(int d=0;d<nd;d++){int found=0;long hs[30]={0};for(int r=0;r<RS;r++){int l[11][12];int cn[12][12][3];memset(cn,0,sizeof cn);for(auto&w:l)for(int&x:w)x=rn(3);
   auto side=[&](int w,int p,int dl){int e=0;for(int q=0;q<12;q++)if(q!=p&&g[d][w][q]==g[d][w][p]){int a=p<q?p:q,b=p<q?q:p;int&k=cn[a][b][(l[w][b]-l[w][a]+3)%3];e-=(k-1)*(k-1);k+=dl;e+=(k-1)*(k-1);}return e;};
   int E=0;for(int w=0;w<11;w++)for(int a=0;a<12;a++)for(int b=a+1;b<12;b++)if(g[d][w][a]==g[d][w][b])cn[a][b][(l[w][b]-l[w][a]+3)%3]++;for(int a=0;a<12;a++)for(int b=a+1;b<12;b++)for(int k:cn[a][b])E+=(k-1)*(k-1);
   for(long it=0;it<N&&E;it++){double T=1.2*pow(.25,(double)it/N);int w=rn(11),p=rn(12),o=l[w][p];int e=side(w,p,-1);l[w][p]=(o+1+rn(2))%3;e+=side(w,p,1);if(e<=0||rn(1<<30)<(1<<30)*exp(-e/T))E+=e;else{side(w,p,-1);l[w][p]=o;side(w,p,1);}}
   hs[E>58?29:E/2]++;if(E)continue;char nm[200];snprintf(nm,200,"%s_%d_%d.txt",v[5],d,found++);FILE*h=fopen(nm,"w");fprintf(h,"36 %d 12\n12",G);for(int a=0;a<12;a++)fprintf(h," 3 %d %d %d",3*a,3*a+1,3*a+2);fputs("\n",h);
   for(int w=0;w<11;w++){fprintf(h,"9");for(int b=0;b<3;b++)for(int k=0;k<3;k++){fprintf(h," 4");for(int a=0;a<12;a++)if(g[d][w][a]==b)fprintf(h," %d",3*a+(l[w][a]+k)%3);}fputs("\n",h);}fclose(h);}
  printf("design %d: %d labelled of %d; score/2:",d,found,RS);for(int i=0;i<30;i++)if(hs[i])printf(" %d:%ld",i,hs[i]);puts("");fflush(stdout);}}

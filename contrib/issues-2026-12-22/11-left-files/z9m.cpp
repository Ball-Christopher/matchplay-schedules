/* 36 in 12 weeks (0/1/11, mixed weeks) on ten lane pairs with the group K x T = Z3 x Z3 on bowlers, weeks and lane pairs.
   Four cycles of 9 bowlers (numbers 9o+3h+r). Nine moving weeks of 9 fours; three weeks of 4 trios + 6 fours, moved by T and each kept by K:
   its trios are the K-cosets with r=0, its fours are two fours and their K-images. Lane pairs 1 + 3 (moved by T only) + 3 + 3 (moved by K, and by T as
   K to a power kA, kB). This differs from the order-nine lanes tried before (9 + 1), where only one trio of a week was a coset.
   Kinds of couple: 70 = 54 + 12 + 4. Exact lanes need only 4 x 10 counts to be one or two.
   usage: z9m seed cpu_seconds moves T0 T1 outfile stop */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <ctime>
#include <vector>
#include <algorithm>
using namespace std;typedef uint64_t U;static U s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int AD[9][9],id[36][36],cnt[70];static inline int sg(int x,int k){return x/9*9+AD[x%9][k];}
static int P[44];static inline int c2(int c){return (c-1)*(c-1);}static inline void ad(int o,int d,int&e){int&c=cnt[o];e-=c2(c);c+=d;e+=c2(c);}
static int side(int i,int x,int d){int a=i&~3,e=0;for(int j=a;j<a+4;j++)if(j!=i)ad(id[x][P[j]],d,e);return e;}
static int8_t c[4][10];static int rem_[10][4],L[15],kA,kB;static long nodes,bud;
static inline int cell(int l,int x){int h=x%9/3,r=x%3;if(l==0)return 0;if(l<4)return 1+(l-1-r+3)%3;if(l<7)return 4+(l-4-h-kA*r+9)%3;return 7+(l-7-h-kB*r+9)%3;}
static bool dfs(int k,int used){if(--bud<0)return false;nodes++;if(k==9)return true;for(int l=0;l<10;l++){if(used>>l&1)continue;int j=0;bool ok=true;for(;j<4;j++){int x=P[4*k+j],z=cell(l,x);if(++c[x/9][z]>2){ok=false;j++;break;}}
   if(ok)for(int o=0;o<4&&ok;o++){int d=0;for(int z=0;z<10;z++)d+=c[o][z]==0;if(d>rem_[k+1][o])ok=false;}
   if(ok){L[k]=l;if(dfs(k+1,used|1<<l))return true;}while(j--){int x=P[4*k+j];c[x/9][cell(l,x)]--;}}return false;}
static long lt=0;static bool lanes(){lt++;memset(rem_,0,sizeof rem_);for(int k=8;k>=0;k--){for(int o=0;o<4;o++)rem_[k][o]=rem_[k+1][o];for(int j=0;j<4;j++)rem_[k][P[4*k+j]/9]++;}
 for(kA=0;kA<3;kA++)for(kB=0;kB<3;kB++)for(int sw=0;sw<2;sw++)for(int b=0;b<3;b++){int t[4]={0,1,2,3};do{memset(c,0,sizeof c);bool ok=true;for(int o=0;o<4;o++){c[o][cell(t[o],9*o)]++;L[9+o]=t[o];}L[13]=sw?7:4;L[14]=(sw?4:7)+b;
   for(int i=36;i<44;i++)if(++c[P[i]/9][cell(L[13+(i-36)/4],P[i])]>2)ok=false;if(!ok)continue;bud=300000;if(dfs(0,0))return true;}while(next_permutation(t,t+4));}return false;}
int main(int ac,char**v){for(int i=0;i<9;i++)for(int j=0;j<9;j++)AD[i][j]=(i/3+j/3)%3*3+(i+j)%3;s=(atoll(v[1])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);double TL=atof(v[2]);long N=atol(v[3]);double A0=atof(v[4]),A1=atof(v[5]);FILE*O=fopen(v[6],"w");int stop=atoi(v[7]);
 memset(id,-1,sizeof id);int n=0;for(int i=0;i<36;i++)for(int j=0;j<i;j++)if(id[i][j]<0){for(int k=0;k<9;k++)id[sg(i,k)][sg(j,k)]=id[sg(j,k)][sg(i,k)]=n;n++;}if(n!=70)return 1;
 clock_t t0=clock();long runs=0,tot=0,des=0,ex=0,hs[40]={0};static float lim[4096];
 while((clock()-t0)/1e6<TL&&ex<stop){runs++;for(int i=0;i<36;i++)P[i]=i;for(int i=35;i>0;i--)swap(P[i],P[rn(i+1)]);for(int i=0;i<8;i++)P[36+i]=9*(i/2)+3*rn(3)+1+i%2;for(int i=7;i>0;i--)swap(P[36+i],P[36+rn(i+1)]);
  memset(cnt,0,sizeof cnt);for(int o=0;o<4;o++)cnt[id[9*o][9*o+3]]=1;for(int i=0;i<44;i++)for(int j=i&~3;j<i;j++)cnt[id[P[i]][P[j]]]++;int E=0;for(int x:cnt)E+=c2(x);
  for(long it=0;it<N&&E;it++){if(!(it&4095)){double T=A0*pow(A1/A0,(double)it/N);for(int i=0;i<4096;i++)lim[i]=-T*log((i+.5)/4096);}tot++;int d,q=rn(48),i,j;
   if(q<44){if(q<36){i=rn(36);j=rn(36);}else{i=36+rn(8);j=36+rn(8);}if((i&~3)==(j&~3))continue;int x=P[i],y=P[j];d=side(i,x,-1)+side(j,y,-1);P[i]=y;P[j]=x;d+=side(i,y,1)+side(j,x,1);if(d<=lim[rn(4096)])E+=d;else{side(i,y,-1);side(j,x,-1);P[i]=x;P[j]=y;side(i,x,1);side(j,y,1);}}
   else{i=36+rn(8);int x=P[i],y=sg(x,3+3*rn(2));d=side(i,x,-1)+side(i,y,1);if(d<=lim[rn(4096)]){E+=d;P[i]=y;}else{side(i,y,-1);side(i,x,1);}}}
  hs[min(E,39)]++;if(E)continue;des++;int P0[36];memcpy(P0,P,sizeof P0);long bw=0;auto rec=[&](auto&&self,int i,U u)->bool{if(i==9){bw++;return lanes();}for(int k=0;k<(i?9:1);k++){U m=0;for(int j=4*i;j<4*i+4;j++)m|=1ULL<<(P[j]=sg(P0[j],k));if(!(m&u)&&self(self,i+1,u|m))return true;}return false;};
  bool ok=rec(rec,0,0);if(!ok)memcpy(P,P0,sizeof P0);ex+=ok;printf("groups %ld (run %ld, %.0fs): %ld base weeks%s\n",des,runs,(clock()-t0)/1e6,bw,ok?", EXACT LANES":"");fflush(stdout);
  fprintf(O,"%d %d %d",ok,kA,kB);for(int i=0;i<44;i++)fprintf(O," %d",P[i]);for(int i=0;i<15;i++)fprintf(O," %d",ok?L[i]:-1);fputs("\n",O);fflush(O);}
 for(int i=0;i<40;i++)if(hs[i])printf("%d:%ld ",i,hs[i]);printf("\nruns %ld groups %ld lane tries %ld nodes %ld solved %ld; %.1fM moves/s\n",runs,des,lt,nodes,ex,tot/((clock()-t0)/1e6)/1e6);}

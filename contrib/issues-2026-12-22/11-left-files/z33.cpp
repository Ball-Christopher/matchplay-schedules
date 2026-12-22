/* Groups for one-meeting seasons of 36 with a symmetry S x A = Z3 x Z3 (bowler 9o+3h+r; S moves h, A moves r; four regular cycles).
   Nine weeks of fours, each kept by S and moved in threes by A: three base weeks of three fours and their S-images. Rest of the season:
     U  0/1/11 uniform: two weeks of one four and its nine images, one week of the 12 S-cosets as trios
     M  0/1/11 mixed (10 lane pairs): three weeks moved by A and kept by S, each 4 S-cosets + two fours and their S-images
     N  the same, but the three weeks are moved by S and kept by A: 4 A-cosets + two fours and their A-images
     O  as N with one A-coset, one trio and its A-images, two fours and their A-images
     B  1/2/10 mixed (11 lane pairs): three weeks moved by S and kept by A: two A-cosets, two trios and one four with their A-images; one week of doubles
   70 kinds of couple, each to be covered once; annealing. In N, O, B the S-kind of couple must be covered by the last weeks.
   usage: z33 type seed cpu_seconds moves T0 T1 outprefix max */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <ctime>
#include <vector>
#include <algorithm>
using namespace std;typedef uint64_t U;static U s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int AD[9][9],id[36][36],cnt[70],P[64],np;static inline int sg(int x,int k){return x/9*9+AD[x%9][k];}static inline int c2(int c){return (c-1)*(c-1);}static inline void ad(int o,int d,int&e){int&c=cnt[o];e-=c2(c);c+=d;e+=c2(c);}
struct Bl{int a,b;};static vector<Bl> bl;static int of[64],pool[64];static vector<vector<int>> pl;static vector<int> pk;/* 0 shifts by S, 1 shifts by A, 2 any */
static int side(int i,int x,int d){const Bl&z=bl[of[i]];int e=0;for(int j=z.a;j<z.b;j++)if(j!=i)ad(id[x][P[j]],d,e);return e;}
int main(int ac,char**v){char Y=v[1][0];for(int i=0;i<9;i++)for(int j=0;j<9;j++)AD[i][j]=(i/3+j/3)%3*3+(i+j)%3;s=(atoll(v[2])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);double TL=atof(v[3]);long N=atol(v[4]);double A0=atof(v[5]),A1=atof(v[6]);int mx=atoi(v[8]);
 memset(id,-1,sizeof id);int n=0;for(int i=0;i<36;i++)for(int j=0;j<i;j++)if(id[i][j]<0){for(int k=0;k<9;k++)id[sg(i,k)][sg(j,k)]=id[sg(j,k)][sg(i,k)]=n;n++;}
 vector<int> init;auto add=[&](vector<int> sz,vector<int> pts,int kind){pl.push_back({});pk.push_back(kind);for(int k:sz){bl.push_back({np,np+k});for(int i=0;i<k;i++){of[np]=bl.size()-1;pool[np]=pl.size()-1;pl.back().push_back(np);np++;}}for(int x:pts)init.push_back(x);if((int)init.size()!=np)exit(3);};
 vector<int> c12;for(int o=0;o<4;o++)for(int r=0;r<3;r++)c12.push_back(9*o+r);for(int w=0;w<3;w++)add({4,4,4},c12,0);vector<vector<int>> cos;vector<int> one={0,9,18,27};
 if(Y=='U'){add({4},one,2);add({4},one,2);for(int o=0;o<4;o++)for(int r=0;r<3;r++)cos.push_back({9*o+r,9*o+r+3,9*o+r+6});}
 if(Y=='M'){vector<int> q;for(int o=0;o<4;o++)for(int r=1;r<3;r++)q.push_back(9*o+r);add({4,4},q,0);for(int o=0;o<4;o++)cos.push_back({9*o,9*o+3,9*o+6});}
 auto rowp=[&](int no){vector<int> q;for(int o=0;o<4;o++)for(int h=o<4-no?0:1;h<3;h++)q.push_back(9*o+3*h);for(int o=4-no;o<4;o++)cos.push_back({9*o,9*o+1,9*o+2});return q;};
 if(Y=='N')add({4,4},rowp(4),1);if(Y=='O')add({3,4,4},rowp(1),1);if(Y=='B'){add({3,3,4},rowp(2),1);add({2,2},one,2);}
 clock_t t0=clock();long runs=0,hs[60]={0},tot=0;int des=0;static float lim[4096];
 while((clock()-t0)/1e6<TL&&des<mx){runs++;for(int i=0;i<np;i++)P[i]=init[i];for(size_t k=0;k<pl.size();k++){auto&p=pl[k];for(int i=p.size()-1;i>0;i--)swap(P[p[i]],P[p[rn(i+1)]]);for(int i:p)P[i]=sg(P[i],pk[k]==0?3*rn(3):pk[k]==1?rn(3):rn(9));}
  memset(cnt,0,sizeof cnt);if(Y=='U'||Y=='M')for(int o=0;o<4;o++)cnt[id[9*o][9*o+3]]=1;else for(auto&c:cos)cnt[id[c[0]][c[1]]]=1;for(auto&z:bl)for(int i=z.a;i<z.b;i++)for(int j=z.a;j<i;j++)cnt[id[P[i]][P[j]]]++;int E=0;for(int x:cnt)E+=c2(x);
  for(long it=0;it<N&&E;it++){if(!(it&4095)){double T=A0*pow(A1/A0,(double)it/N);for(int i=0;i<4096;i++)lim[i]=-T*log((i+.5)/4096);}int d,i=rn(np);tot++;
   if(rn(2)){auto&p=pl[pool[i]];int j=p[rn(p.size())];if(of[i]==of[j])continue;int x=P[i],y=P[j];d=side(i,x,-1)+side(j,y,-1);P[i]=y;P[j]=x;d+=side(i,y,1)+side(j,x,1);if(d<=lim[rn(4096)])E+=d;else{side(i,y,-1);side(j,x,-1);P[i]=x;P[j]=y;side(i,x,1);side(j,y,1);}}
   else{int k=pk[pool[i]],x=P[i],y=sg(x,k==0?3+3*rn(2):k==1?1+rn(2):1+rn(8));d=side(i,x,-1)+side(i,y,1);if(d<=lim[rn(4096)]){E+=d;P[i]=y;}else{side(i,y,-1);side(i,x,1);}}}
  hs[min(E,59)]++;if(E)continue;char nm[200];snprintf(nm,200,"%s%d.txt",v[7],des++);FILE*h=fopen(nm,"w");fprintf(h,"36 %d %d\n",Y=='U'?12:Y=='B'?11:10,Y=='B'?13:12);
  auto pr=[&](const Bl&z,int k){fprintf(h," %d",z.b-z.a);for(int j=z.a;j<z.b;j++)fprintf(h," %d",sg(P[j],k));};auto pc=[&](vector<int>&c,int k){fprintf(h," 3");for(int x:c)fprintf(h," %d",sg(x,k));};
  for(int w=0;w<3;w++)for(int r=0;r<3;r++){fprintf(h,"9");for(int b=0;b<3;b++)for(int k=0;k<3;k++)pr(bl[3*w+b],3*k+r);fputs("\n",h);}
  if(Y=='U'){for(int q=9;q<11;q++){fprintf(h,"9");for(int k=0;k<9;k++)pr(bl[q],k);fputs("\n",h);}fprintf(h,"12");for(auto&c:cos)pc(c,0);fputs("\n",h);}
  else{size_t e=Y=='B'?12:bl.size();int st=Y=='M'?3:1,mvv=Y=='M'?1:3;for(int w=0;w<3;w++){fprintf(h,"%zu",cos.size()+3*(e-9));for(auto&c:cos)pc(c,mvv*w);for(size_t q=9;q<e;q++)for(int k=0;k<3;k++)pr(bl[q],mvv*w+st*k);fputs("\n",h);}if(Y=='B'){fprintf(h,"18");for(int q=12;q<14;q++)for(int k=0;k<9;k++)pr(bl[q],k);fputs("\n",h);}}fclose(h);}
 printf("%c ",Y);for(int i=0;i<60;i++)if(hs[i])printf("%d:%ld ",i,hs[i]);printf("\nruns %ld groups %d in %.0fs, %.1fM moves/s\n",runs,des,(clock()-t0)/1e6,tot/((clock()-t0)/1e6)/1e6);}

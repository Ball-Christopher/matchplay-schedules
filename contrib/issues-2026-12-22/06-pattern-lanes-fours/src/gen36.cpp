// Sample clean base weeks (no lane condition), then anneal unrestricted lanes for the 9-week pattern
// they develop into. Prints lane excess and the base week (group index of each point).
// usage: gen36 seed count wl startermoves lanemoves keep
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <algorithm>
#include <map>
using namespace std; typedef unsigned long long u64; static u64 s[2]; static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;} static inline double ru(){return (rn()>>11)*0x1.0p-53;} static inline int rk(int n){return (int)(((rn()>>32)*(u64)n)>>32);}
int S[9][9],A[9][9];unsigned char cls[36][36];bool isp[72];
int main(int c,char**v){s[0]=atol(v[1])*0x9E3779B97F4A7C15ull+1;s[1]=7;for(int i=0;i<30;i++)rn();long cnt=atol(v[2]);double WL=atof(v[3]);long IT=atol(v[4]),LM=atol(v[5]);int keep=atoi(v[6]);
 for(int a=0;a<9;a++)for(int b=0;b<9;b++){A[a][b]=(a%3+b%3)%3+3*((a/3+b/3)%3);S[a][b]=(a%3-b%3+3)%3+3*((a/3-b/3+3)%3);}
 int id=0,pid[9],mx[4][4];for(int x=1;x<9;x++){int n=S[0][x];if(x<n)pid[x]=pid[n]=id++;}for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)mx[i][j]=id++;
 for(int p=0;p<36;p++)for(int q=0;q<36;q++)if(p!=q){int i=p/9,j=q/9,x=p%9,y=q%9;int k;if(i==j)k=4*i+pid[S[x][y]];else if(i<j)k=16+9*(mx[i][j]-4)+S[y][x];else k=16+9*(mx[j][i]-4)+S[x][y];cls[p][q]=k;}for(int k=0;k<16;k++)isp[k]=true;
 map<int,int>H;double Tm[1000],TL[1000];for(int i=0;i<1000;i++){Tm[i]=0.6*pow(0.2/0.6,i/999.);TL[i]=1.5*pow(0.2/1.5,i/999.);} long clean=0;
 for(long r=0;clean<cnt;r++){int L[36],P[36],sl[36],g[9][4];for(int i=0;i<36;i++)P[i]=i;for(int i=35;i;i--)swap(P[i],P[rk(i+1)]);int cc[72]={0},oc[4][9]={{0}};for(int i=0;i<36;i++){L[P[i]]=i/4;sl[P[i]]=i%4;g[i/4][i%4]=P[i];}int bad=0;double cost=0;
  for(int l=0;l<9;l++)for(int a=0;a<4;a++)for(int b=0;b<a;b++)if(cc[cls[g[l][a]][g[l][b]]]++)bad++;for(int k=0;k<16;k++)bad+=!cc[k];for(int p=0;p<36;p++)if(oc[p/9][S[L[p]][p%9]]++)cost+=WL;
  for(long it=0;it<IT&&bad;it++){double T=Tm[it*1000/IT];int p=rk(36),q=rk(36);int lp=L[p],lq=L[q];if(lp==lq)continue;int sp=sl[p],sq=sl[q],d=0;double e=0;
   auto ad=[&](int k){if(cc[k]++)d++;else if(k<16)d--;};auto rm=[&](int k){if(--cc[k])d--;else if(k<16)d++;};
   for(int a=0;a<4;a++){if(a!=sp)rm(cls[p][g[lp][a]]);if(a!=sq)rm(cls[q][g[lq][a]]);}for(int a=0;a<4;a++){if(a!=sp)ad(cls[q][g[lp][a]]);if(a!=sq)ad(cls[p][g[lq][a]]);}
   if(WL>0){auto o=[&](int x,int l,int z){int&k=oc[x/9][S[l][x%9]];if(z>0){if(k++)e+=WL;}else if(--k)e-=WL;};o(p,lp,-1);o(q,lq,-1);o(p,lq,1);o(q,lp,1);
    if(!(d+e<=0||ru()<exp(-(d+e)/T))){o(p,lq,-1);o(q,lp,-1);o(p,lp,1);o(q,lq,1);goto rej;}}else if(!(d<=0||ru()<exp(-d/T)))goto rej;
   bad+=d;cost+=e;L[p]=lq;L[q]=lp;g[lp][sp]=q;g[lq][sq]=p;sl[p]=sq;sl[q]=sp;continue;
   rej:{int dd=d;for(int a=0;a<4;a++){if(a!=sp)rm(cls[q][g[lp][a]]);if(a!=sq)rm(cls[p][g[lq][a]]);}for(int a=0;a<4;a++){if(a!=sp)ad(cls[p][g[lp][a]]);if(a!=sq)ad(cls[q][g[lq][a]]);}(void)dd;}}
  if(bad)continue;clean++;
  // lanes
  static int G[9][9][4];int cb[36][9];memset(cb,0,sizeof cb);for(int h=0;h<9;h++)for(int l=0;l<9;l++)for(int a=0;a<4;a++){int p=g[l][a];int x=p/9*9+A[p%9][h];G[h][A[l][h]][a]=x;cb[x][A[l][h]]++;}
  int co=0;for(int x=0;x<36;x++)for(int l=0;l<9;l++)co+=abs(cb[x][l]-1);int best=co;static int f[40];for(int i=0;i<40;i++)f[i]=i?i-1:1;
  for(long it=0;it<LM;it++){int h=rk(9),l=rk(9),m=rk(8);if(m>=l)m++;int d=0;for(int a=0;a<4;a++){int*x=cb[G[h][l][a]],*y=cb[G[h][m][a]];d+=(x[l]>1?-1:1)+(x[m]?1:-1)+(y[m]>1?-1:1)+(y[l]?1:-1);} 
   if(d<=0||ru()<exp(-d/TL[it*1000/LM])){co+=d;for(int a=0;a<4;a++){int*x=cb[G[h][l][a]],*y=cb[G[h][m][a]];x[l]--;x[m]++;y[m]--;y[l]++;swap(G[h][l][a],G[h][m][a]);}if(co<best){best=co;if(!best)break;}}}
  H[best]++;if(best<=keep){printf("9 %d",best);for(int i=0;i<36;i++)printf(" %d",L[i]);puts("");fflush(stdout);}}
 fprintf(stderr,"clean %ld lanes:",clean);for(auto&h:H)fprintf(stderr," %d:%d",h.first,h.second);fputs("\n",stderr);}

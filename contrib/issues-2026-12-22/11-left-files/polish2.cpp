/* Copy of ../26-hybrid-lanes/polish.cpp that allows some bowlers off: two more arguments, the most visits out and bowlers off.
   From a season with exact lanes: fewer wraps, then fewer same-lane moves, lanes kept exact in what is saved. Groups and their weeks stay.
   Moves: swap two lane pairs in a week; swap or shift single 2-way matches; swap two weeks' places. usage: polish season.txt lan.out seed restarts moves WD WW T0 T1 out */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;static int v,G,R,at[34][64],cnt[64][16],ord[34],pos_[34],lo,hi;static vector<vector<vector<int>>> g;static vector<vector<int>> L,L0;static int use[32][16];static uint64_t s;
static uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}static int pen(int x){return x<lo?lo-x:x>hi?x-hi:0;}static int Dv,Sm,Wr,Of,dp[64];static int LD,LO;/* allowed visits out and bowlers off */
static void mv(int w,int i,int b){int a=L[w][i],t=pos_[w]+1;for(int p:g[w][i]){int*c=cnt[p];int e=pen(c[a]-1)-pen(c[a])+pen(c[b]+1)-pen(c[b]);Dv+=e;Of-=dp[p]>0;dp[p]+=e;Of+=dp[p]>0;c[a]--;c[b]++;Sm+=(at[t-1][p]==b)+(at[t+1][p]==b)-(at[t-1][p]==a)-(at[t+1][p]==a);at[t][p]=b;}L[w][i]=b;}
static void full(){memset(cnt,0,sizeof cnt);memset(at,-1,sizeof at);Dv=Sm=Wr=Of=0;memset(use,0,sizeof use);for(int w=0;w<R;w++)for(size_t i=0;i<g[w].size();i++){int l=L[w][i];use[w][l]++;for(int p:g[w][i])cnt[p][l]++,at[pos_[w]+1][p]=l;}for(int x=0;x<v;x++)at[0][x]=-2,at[R+1][x]=-3;for(int p=0;p<v;p++){dp[p]=0;for(int l=0;l<G;l++)dp[p]+=pen(cnt[p][l]);Dv+=dp[p];Of+=dp[p]>0;}for(int t=1;t<R;t++)for(int p=0;p<v;p++)Sm+=at[t][p]==at[t+1][p];for(int w=0;w<R;w++)for(int l=0;l<G;l++)Wr+=use[w][l]==2;}
int main(int c,char**a){FILE*f=fopen(a[1],"r");if(fscanf(f,"%d %d %d",&v,&G,&R)!=3)return 1;g.resize(R);L.resize(R);for(auto&w:g){int n;if(fscanf(f,"%d",&n)!=1)return 1;w.resize(n);for(auto&q:w){int k;if(fscanf(f,"%d",&k)!=1)return 1;q.resize(k);for(int&p:q)if(fscanf(f,"%d",&p)!=1)return 1;}}f=fopen(a[2],"r");int x;if(fscanf(f,"%d",&x)!=1)return 1;for(int w=0;w<R;w++){L[w].resize(g[w].size());for(int l=0;l<G;l++){int k;if(fscanf(f,"%d",&k)!=1)return 1;while(k--){if(fscanf(f,"%d",&x)!=1)return 1;L[w][x]=l;}}}L0=L;
 lo=R/G;hi=(R+G-1)/G;s=(atoll(a[3])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);int RS=atoi(a[4]);long N=atol(a[5]);double WD=atof(a[6]),WW=atof(a[7]),T0=atof(a[8]),T1=atof(a[9]);double best=1e9;LD=atoi(a[11]);LO=atoi(a[12]);
 for(int r=0;r<RS;r++){L=L0;for(int i=0;i<R;i++)ord[i]=i;for(int i=R-1;i>0;i--)swap(ord[i],ord[rn(i+1)]);for(int i=0;i<R;i++)pos_[ord[i]]=i;full();if(!r)printf("start: out %d wraps %d\n",Dv,Wr);auto C=[&]{return WD*max(0,Dv-LD)+2*WD*max(0,Of-LO)+WW*Wr+Sm;};double E=C(),T=T0;
  for(long it=0;it<N;it++){if(!(it&1023))T=T0*pow(T1/T0,(double)it/N);auto ok=[&](double e){return e<=E||rn(1<<30)<(1<<30)*exp((E-e)/T);};int q=rn(10);
   if(q==0){int i=rn(R),j=rn(R);if(i==j)continue;auto sw=[&]{int u=ord[i],w=ord[j];for(int t:{i+1,j+1}){(void)t;}auto pr=[&](int t){int m=0;for(int p=0;p<v;p++)m+=at[t][p]==at[t+1][p];return m;};int ts[4]={i,i+1,j,j+1};sort(ts,ts+4);int n=unique(ts,ts+4)-ts;for(int k=0;k<n;k++)Sm-=pr(ts[k]);for(int p=0;p<v;p++)swap(at[i+1][p],at[j+1][p]);for(int k=0;k<n;k++)Sm+=pr(ts[k]);ord[i]=w;ord[j]=u;pos_[w]=i;pos_[u]=j;};sw();double e=C();if(ok(e))E=e;else sw();}
   else{int w=rn(R),n=g[w].size();if(n>G&&q<6){int i=rn(n);if(g[w][i].size()!=2)continue;int l=L[w][i];if(rn(2)){int b=rn(G);if(b==l||use[w][b]>1)continue;auto go=[&](int b){int o=L[w][i];Wr-=(use[w][o]==2)+(use[w][b]==2);use[w][o]--;use[w][b]++;Wr+=(use[w][o]==2)+(use[w][b]==2);mv(w,i,b);};go(b);double e=C();if(ok(e))E=e;else go(l);}
      else{int j=rn(n);if(g[w][j].size()!=2||L[w][j]==l)continue;int m=L[w][j];mv(w,i,m);mv(w,j,l);double e=C();if(ok(e))E=e;else{mv(w,i,l);mv(w,j,m);}}}
    else{int x=rn(G),y=rn(G);if(x==y)continue;auto go=[&]{for(int i=0;i<n;i++){if(L[w][i]==x)mv(w,i,y);else if(L[w][i]==y)mv(w,i,x);}swap(use[w][x],use[w][y]);};go();double e=C();if(ok(e))E=e;else go();}}
   if(Dv<=LD&&Of<=LO&&WW*Wr+Sm<best-1e-9){best=WW*Wr+Sm;printf("off %d out %d wraps %d same-lane %d\n",Of,Dv,Wr,Sm);fflush(stdout);FILE*h=fopen(a[10],"w");fprintf(h,"0\n");for(int w=0;w<R;w++)for(int l=0;l<G;l++){fprintf(h,"%d",use[w][l]);for(int i=0;i<(int)g[w].size();i++)if(L[w][i]==l)fprintf(h," %d",i);fprintf(h,"\n");}fclose(h);}}
  int d=Dv,m=Sm,z=Wr;full();if(d!=Dv||m!=Sm||z!=Wr){puts("DRIFT");return 1;}}}

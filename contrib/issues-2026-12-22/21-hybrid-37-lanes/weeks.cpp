// Complete repair over a few weeks: keep the lanes of the other weeks, free k weeks, and decide by exact search whether they can be
// re-laned so that every bowler is on every lane pair once or twice. Bitmasks for lanes; each week is a perfect matching.
// usage: weeks groups.txt k tries(0 = every choice of k weeks) nodelimit seed [scramble] < SOL lines
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <algorithm>
using namespace std; typedef uint16_t M;
static int v,n,R,K,k[20][16],g[20][16][4],at[20][16],wk[20],who[20][64];static M ALL;static long nodes,lim;
struct S{M dom[14][16],Z[64],D[64];int8_t left[64];M set[14];/* groups already fixed, by free week */};
static int bestlane[14][16];
static bool cut(S&s,int w,int b,M keep);
static bool fix(S&s,int w,int b){ // dom is a single lane: commit it
 if(s.set[w]>>b&1)return true;s.set[w]|=1<<b;M L=s.dom[w][b];int W=wk[w];
 for(int c=0;c<n;c++)if(c!=b&&(s.dom[w][c]&L)&&!cut(s,w,c,~L))return false;
 for(int i=0;i<k[W][b];i++){int p=g[W][b][i];if(s.D[p]&L)return false;if(s.Z[p]&L)s.Z[p]&=~L;else s.D[p]|=L;s.left[p]--;}
 for(int i=0;i<k[W][b];i++){int p=g[W][b][i];int z=__builtin_popcount(s.Z[p]);if(z>s.left[p])return false;M ok=z==s.left[p]?s.Z[p]:(M)~s.D[p];
  for(int u=0;u<K;u++){int c=who[wk[u]][p];if(!(s.set[u]>>c&1)&&!cut(s,u,c,ok))return false;}}
 return true;}
static bool cut(S&s,int w,int b,M keep){M o=s.dom[w][b],q=o&keep;if(q==o)return true;if(!q)return false;s.dom[w][b]=q;if(s.set[w]>>b&1)return true;return q&(q-1)?true:fix(s,w,b);}
static bool full(S&s){for(bool ch=true;ch;){ch=false; // hidden singles: a lane of a week, and a lane a bowler still needs
  for(int w=0;w<K;w++)for(int l=0;l<n;l++){int c=0,x=0;for(int b=0;b<n;b++)if(s.dom[w][b]>>l&1){c++;x=b;}if(!c)return false;if(c==1&&!(s.set[w]>>x&1)){if(!cut(s,w,x,1<<l))return false;ch=true;}}
  for(int p=1;p<=v;p++)for(M z=s.Z[p];z;z&=z-1){M L=z&-z;if(!(s.Z[p]&L))continue;int c=0,x=0;for(int u=0;u<K;u++){int b=who[wk[u]][p];if(!(s.set[u]>>b&1)&&(s.dom[u][b]&L)){c++;x=u;}}
   if(!c)return false;if(c==1){if(!cut(s,x,who[wk[x]][p],L))return false;ch=true;}}}
 return true;}
static int go(S&s){if(++nodes>lim)return -1;if(!full(s))return 0;int bw=-1,bb=0,bc=99;
 for(int w=0;w<K;w++)for(int b=0;b<n;b++)if(!(s.set[w]>>b&1)){int c=__builtin_popcount(s.dom[w][b])*4-k[wk[w]][b];if(c<bc)bc=c,bw=w,bb=b;}
 if(bw<0){for(int w=0;w<K;w++)for(int b=0;b<n;b++)bestlane[w][b]=__builtin_ctz(s.dom[w][b]);return 1;}
 for(M d=s.dom[bw][bb];d;d&=d-1){S t=s;if(cut(t,bw,bb,d&-d)){int r=go(t);if(r)return r;}}return 0;}
static uint64_t rs;static uint64_t rn(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static long T0,T1,T2,TN;static bool attempt(){ // wk[0..K) chosen
 S s;memset(&s,0,sizeof s);bool fr[20]={};for(int i=0;i<K;i++)fr[wk[i]]=true;for(int p=1;p<=v;p++){s.Z[p]=ALL;s.left[p]=K;}
 int r=0;bool ok=true;for(int w=0;w<R&&ok;w++)if(!fr[w])for(int l=0;l<n;l++){int b=at[w][l];for(int i=0;i<k[w][b];i++){int p=g[w][b][i];M L=1<<l;if(s.Z[p]&L)s.Z[p]&=~L;else if(s.D[p]&L)ok=false;else s.D[p]|=L;}}
 for(int w=0;w<K;w++)for(int b=0;b<n;b++)s.dom[w][b]=ALL;nodes=0;
 for(int p=1;p<=v&&ok;p++){int z=__builtin_popcount(s.Z[p]);if(z>K)ok=false;for(int u=0;u<K&&ok;u++)ok=cut(s,u,who[wk[u]][p],z==s.left[p]?s.Z[p]:(M)~s.D[p]);}
 if(ok)r=go(s);TN+=nodes;(r==1?T1:r==0?T0:T2)++;return r==1;}
int main(int c,char**a){FILE*f=fopen(a[1],"r");K=atoi(a[2]);long tries=atol(a[3]);lim=atol(a[4]);rs=atol(a[5])*0x9E3779B97F4A7C15ULL+3;bool scr=c>6;fscanf(f,"%d%d%d",&v,&n,&R);ALL=(1<<n)-1;for(int i=0;i<20;i++)rn();
 for(int w=0;w<R;w++)for(int b=0;b<n;b++){fscanf(f,"%d",&k[w][b]);for(int i=0;i<k[w][b];i++){fscanf(f,"%d",&g[w][b][i]);who[w][g[w][b][i]]=b;}}
 char ln[8192];int st=0;while(fgets(ln,sizeof ln,stdin)){if(strncmp(ln,"SOL",3))continue;char*p=ln+3;for(int w=0;w<R;w++){p=strchr(p,'|')+1;for(int l=0;l<n;l++)at[w][l]=strtol(p,&p,10);}
  T0=T1=T2=TN=0;bool done=false;auto out=[&]{for(int w=0;w<K;w++)for(int b=0;b<n;b++)at[wk[w]][bestlane[w][b]]=b;printf("SOL");for(int w=0;w<R;w++){printf(" |");for(int l=0;l<n;l++)printf(" %d",at[w][l]);}puts("");fflush(stdout);done=!scr;};
  if(tries)for(long t=0;t<tries&&!done;t++){for(int i=0;i<K;){wk[i]=rn()%R;bool ok=true;for(int j=0;j<i;j++)ok&=wk[j]!=wk[i];i+=ok;}if(attempt())out();}
  else for(int m=0;m<1<<R&&!done;m++)if(__builtin_popcount(m)==K){int x=0;for(int w=0;w<R;w++)if(m>>w&1)wk[x++]=w;if(attempt())out();}
  fprintf(stderr,"state %d, %d weeks freed: %ld impossible, %ld solved, %ld at the node limit, %.3g nodes\n",++st,K,T0,T1,T2,(double)TN);if(done)break;}}

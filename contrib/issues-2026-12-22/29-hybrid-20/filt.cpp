/* Complete exact-lane test for 20-bowler groupings on 7 lane pairs, no wraps.
   stdin: one grouping a line, 8 weeks '|', 20 group digits. A lane season = at most one group a week (a week of 7 groups can't be skipped,
   one of 5 or 6 can), every bowler seen once or twice. Exact cover of the groups by lane seasons (a 7-group week forces exactly 7).
   Skips groupings already seen under a relabelling-invariant hash. usage: filt out.txt [nohash]
   Prints: read, distinct hashes, histogram of depth reached, solved. Solved groupings go to out.txt with the 7 lane seasons. */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <unordered_set>
#include <algorithm>
#include <ctime>
using namespace std;typedef uint64_t u;
static const uint32_t FULL=(1u<<20)-1;
static int ng,gn[8],id[8][7],ord[8];static uint32_t gm[56];static vector<u> col;
static void rec(int d,uint32_t o,uint32_t t,u s){int left=0;for(int i=d;i<8;i++)left+=4;if(__builtin_popcount(FULL&~o)>left)return;
  if(d==8){col.push_back(s);return;}int w=ord[d];
  for(int i=0;i<gn[w];i++){uint32_t m=gm[id[w][i]];if(m&t)continue;rec(d+1,o|m,t|(o&m),s|1ull<<id[w][i]);}
  if(gn[w]<7)rec(d+1,o,t,s);}
static int maxd;static u ch[8];static long nodes;static bool cov(int d,u unc,const u*L,int n){nodes++;if(d>maxd)maxd=d;if(!unc)return true;
  int c[56]={0};for(int i=0;i<n;i++)for(u m=L[i];m;m&=m-1)c[__builtin_ctzll(m)]++;int b=-1;for(u m=unc;m;m&=m-1){int g=__builtin_ctzll(m);if(b<0||c[g]<c[b])b=g;}
  if(!c[b])return false;vector<u> K;K.reserve(n);for(int i=0;i<n;i++)if(L[i]>>b&1){K.clear();for(int j=0;j<n;j++)if(!(L[j]&L[i]))K.push_back(L[j]);ch[d]=L[i];if(cov(d+1,unc&~L[i],K.data(),K.size()))return true;}
  return false;}
static inline u mix(u x){x^=x>>31;x*=0x7fb5d329728ea185ULL;x^=x>>27;x*=0x81dadef4bc2dd44dULL;x^=x>>33;return x;}
static u inv(int at[8][20]){/* colour refinement on bowlers, groups, weeks, then hash with each bowler singled out */
  u tot=0;for(int s=-1;s<20;s++){u b[20],g[56],w[8];for(int p=0;p<20;p++)b[p]=p==s?77:5;
    for(int r=0;r<5;r++){for(int i=0;i<ng;i++){u x=0;for(uint32_t m=gm[i];m;m&=m-1)x+=mix(b[__builtin_ctz(m)]+11);g[i]=mix(x+__builtin_popcount(gm[i]));}
      for(int k=0;k<8;k++){u x=0;for(int i=0;i<gn[k];i++)x+=mix(g[id[k][i]]+3);w[k]=mix(x);}
      u nb[20]={0};for(int k=0;k<8;k++)for(int p=0;p<20;p++)nb[p]+=mix(g[id[k][at[k][p]]]*3+w[k]);for(int p=0;p<20;p++)b[p]=mix(nb[p]+b[p]*7);}
    u h=0;for(int p=0;p<20;p++)h+=mix(b[p]);tot+=mix(h+(s<0));}return tot;}
int main(int c,char**v){char ln[400];long rd=0,dis=0,sol=0,hd[9]={0};unordered_set<u> H;double sc=0;long mx=0;clock_t t0=clock();bool nh=c>2;int minc=1<<30;
  while(fgets(ln,400,stdin)){if(strlen(ln)<167)continue;rd++;int at[8][20];ng=0;memset(gm,0,sizeof gm);bool bad=false;
    for(int w=0;w<8;w++){int mp[8];memset(mp,-1,sizeof mp);gn[w]=0;for(int p=0;p<20;p++){int g=ln[w*21+p]-'0';if(mp[g]<0){if(gn[w]==7){bad=true;break;}mp[g]=gn[w];id[w][gn[w]++]=ng++;}at[w][p]=mp[g];gm[id[w][mp[g]]]|=1u<<p;}if(bad)break;}
    if(bad||ng!=50){puts("BAD LINE");continue;}
    if(!nh&&!H.insert(inv(at)).second)continue;dis++;
    for(int i=0;i<8;i++)ord[i]=i;sort(ord,ord+8,[](int a,int b){return gn[a]<gn[b];});
    col.clear();rec(0,0,0,0);sc+=col.size();mx=max(mx,(long)col.size());minc=min(minc,(int)col.size());maxd=0;
    if(cov(0,(1ull<<50)-1,col.data(),col.size())){sol++;FILE*f=fopen(v[1],"a");ln[167]=0;fprintf(f,"%s",ln);for(int d=0;d<7;d++){fprintf(f," %llx",(unsigned long long)ch[d]);}fprintf(f,"\n");fclose(f);}
    hd[maxd]++;}
  printf("read %ld distinct %ld SOLVED %ld | lane seasons mean %.0f min %d max %ld | depth reached",rd,dis,sol,sc/(dis?dis:1),minc,mx);for(int i=0;i<=7;i++)printf(" %d:%ld",i,hd[i]);printf(" | nodes %ld cpu %.0fs\n",nodes,(clock()-t0)/(double)CLOCKS_PER_SEC);}

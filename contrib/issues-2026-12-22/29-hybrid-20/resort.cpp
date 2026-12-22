/* All ways to sort a grouping's 50 groups into 8 weeks (each bowler once a week). stdin: groupings. stdout: groupings (same format), stderr: counts. */
#include <cstdio>
#include <cstring>
#include <vector>
#include <algorithm>
#include <cstdint>
using namespace std;typedef uint64_t u;enum{I=5};
#include "lanes.h"
static vector<u> pc;static long nsol;static u st[8];
static void par(uint32_t un,u s,int n){if(!un){pc.push_back(s);return;}if(n==8)return;int p=__builtin_ctz(un);for(int g=0;g<ng;g++)if(gm[g]>>p&1&&!(gm[g]&~un))par(un&~gm[g],s|1ull<<g,n+1);}
static void go(int d,u un,const vector<u>&L){if(!un){if(d!=8)return;nsol++;for(int w=0;w<8;w++){char r[21]={0};int k=0;for(u m=st[w];m;m&=m-1,k++)for(uint32_t t=gm[__builtin_ctzll(m)];t;t&=t-1)r[__builtin_ctz(t)]='0'+k;printf("%s%c",r,w<7?'|':'\n');}return;}
  if(d==8)return;int c[64]={0};for(u x:L)for(u m=x;m;m&=m-1)c[__builtin_ctzll(m)]++;int b=-1;for(u m=un;m;m&=m-1){int g=__builtin_ctzll(m);if(b<0||c[g]<c[b])b=g;}if(!c[b])return;
  for(u x:L)if(x>>b&1){vector<u>K;for(u y:L)if(!(x&y))K.push_back(y);st[d]=x;go(d+1,un&~x,K);}}
int main(){char ln[1000];while(fgets(ln,1000,stdin)){int at[8][20];for(int w=0;w<8;w++)for(int p=0;p<20;p++)at[w][p]=ln[w*21+p]-'0';load(at);pc.clear();nsol=0;par(FULL,0,0);go(0,(1ull<<ng)-1,pc);fprintf(stderr,"parallel classes %zu sortings %ld\n",pc.size(),nsol);}}

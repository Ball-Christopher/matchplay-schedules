// Lanes for a fixed Z7 design of 32 bowlers that move with the design (lane l->l+1 on 0..6, lane 7 fixed):
// one permutation per base week and one shift per invariant week. Exact season lanes, least excess (counted per orbit of 7).
// in: "base" 4x32 points (groups of 4), then 3x4 shifts of the invariant transversals. usage: lanes32 seed restarts moves WS out
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <algorithm>
#include <map>
using namespace std; typedef unsigned long long u64; static u64 s[2]; static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;} static inline double ru(){return (rn()>>11)*0x1.0p-53;} static inline int rk(int n){return (int)(((rn()>>32)*(u64)n)>>32);}
int G[4][8][4],tr[3][4],cc[3],of[4][4][8],ot[4][8],sea,exc;
static inline int fs(int x){return x>4?x-4:x<3?3-x:0;}
static inline void ofs(int p,int i,int o,int d){int&c=of[p][i][o],&t=ot[i][o];auto e=[&](int x){return p<3?abs(x-1):max(0,x-1);};exc+=e(c+d)-e(c);sea+=fs(t+d)-fs(t);c+=d;t+=d;}
static void grp(int p,int l,int d){for(int x:G[p][l])if(x<28)ofs(p,x/7,l==7?7:(l-x%7+7)%7,d);else if(l==7)sea+=20*d;}
static void inv(int p,int d){for(int i=0;i<4;i++)ofs(p,i,(cc[p]-tr[p][i]+7)%7,d);}
int main(int c,char**v){s[0]=atol(v[1])*0x9E3779B97F4A7C15ull+1;s[1]=5;for(int i=0;i<30;i++)rn();int RS=atoi(v[2]);long M=atol(v[3]);int WS=atoi(v[4]);int gb=1e9,inst=0;double TT[1000];for(int i=0;i<1000;i++)TT[i]=5*pow(.4/5,i/999.);
 while(scanf("%d",&G[0][0][0])==1){for(int k=1;k<128;k++)if(scanf("%d",&G[0][0][0]+k)!=1)return 1;for(auto&q:tr)for(int&x:q)if(scanf("%d",&x)!=1)return 1;
  int ib=1e9,lm=1e9;for(int r=0;r<RS;r++){memset(of,0,sizeof of);memset(ot,0,sizeof ot);exc=96;sea=96;for(int p=0;p<4;p++){for(int i=7;i;i--){int j=rk(i+1);if(j!=i)for(int a=0;a<4;a++)swap(G[p][i][a],G[p][j][a]);}for(int l=0;l<8;l++)grp(p,l,1);if(p<3){cc[p]=rk(7);inv(p,1);}}
   for(long it=0;it<M;it++){double T=TT[it*1000/M];int s0=sea,x0=exc,p=rk(4);if(p<3&&(rn()&7)==0){int o=cc[p];inv(p,-1);cc[p]=rk(7);inv(p,1);int d=WS*(sea-s0)+exc-x0;if(!(d<=0||ru()<exp(-d/T))){inv(p,-1);cc[p]=o;inv(p,1);}}
    else{int l=rk(8),m=rk(7);if(m>=l)m++;auto sw=[&]{grp(p,l,-1);grp(p,m,-1);for(int a=0;a<4;a++)swap(G[p][l][a],G[p][m][a]);grp(p,l,1);grp(p,m,1);};sw();int d=WS*(sea-s0)+exc-x0;if(!(d<=0||ru()<exp(-d/T)))sw();}
    lm=min((long)lm,(long)WS*sea+exc);
    if(!sea&&exc<ib){ib=exc;if(exc<gb){gb=exc;FILE*o=fopen(v[5],"w");fprintf(o,"32 31 4 8 7 8 8\n");int od[4]={0,3,1,2};for(int p:od){if(p<3){for(int l=0;l<7;l++)for(int i=0;i<4;i++)fprintf(o,"%d ",7*i+(l-cc[p]+7+tr[p][i])%7+1);fprintf(o,"29 30 31 32\n");}for(int h=0;h<7;h++){for(int l=0;l<8;l++){int m=l==7?7:(l-h+7)%7;for(int x:G[p][m])fprintf(o,"%d ",(x<28?x/7*7+(x%7+h)%7:x)+1);}fputs("\n",o);}}fclose(o);}}}}
  printf("%d exact excess %d (least cost %d)\n",inst++,ib>999999?-1:7*ib,lm);fflush(stdout);}
}

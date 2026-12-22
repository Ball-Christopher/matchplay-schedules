static const uint32_t FULL=(1u<<20)-1;
static int ng,gn[8],id[8][10],ord[8];static uint32_t gm[64];static vector<u> col;
static void lrec(int d,uint32_t o,uint32_t t,u s){int left=0;for(int i=d;i<8;i++)left+=4;if(__builtin_popcount(FULL&~o)>left)return;
  if(d==8){col.push_back(s);return;}int w=ord[d];
  for(int i=0;i<gn[w];i++){uint32_t m=gm[id[w][i]];if(m&t)continue;lrec(d+1,o|m,t|(o&m),s|1ull<<id[w][i]);}
  if(gn[w]<7)lrec(d+1,o,t,s);}
static int maxd;static u ch[8];static long nodes_l;static bool cov(int d,u unc,const u*L,int n){nodes_l++;if(d>maxd)maxd=d;if(!unc)return true;
  int c[56]={0};for(int i=0;i<n;i++)for(u m=L[i];m;m&=m-1)c[__builtin_ctzll(m)]++;int b=-1;for(u m=unc;m;m&=m-1){int g=__builtin_ctzll(m);if(b<0||c[g]<c[b])b=g;}
  if(!c[b])return false;vector<u> K;K.reserve(n);for(int i=0;i<n;i++)if(L[i]>>b&1){K.clear();for(int j=0;j<n;j++)if(!(L[j]&L[i]))K.push_back(L[j]);ch[d]=L[i];if(cov(d+1,unc&~L[i],K.data(),K.size()))return true;}
  return false;}
static inline u mix(u x){x^=x>>31;x*=0x7fb5d329728ea185ULL;x^=x>>27;x*=0x81dadef4bc2dd44dULL;x^=x>>33;return x;}
static u inv(const int at[8][20]){/* colour refinement on bowlers, groups, weeks, then hash with each bowler singled out */
  u tot=0;for(int s=-1;s<20;s++){u b[20],g[56],w[8];for(int p=0;p<20;p++)b[p]=p==s?77:5;
    for(int r=0;r<5;r++){for(int i=0;i<ng;i++){u x=0;for(uint32_t m=gm[i];m;m&=m-1)x+=mix(b[__builtin_ctz(m)]+11);g[i]=mix(x+__builtin_popcount(gm[i]));}
      for(int k=0;k<8;k++){u x=0;for(int i=0;i<gn[k];i++)x+=mix(g[id[k][i]]+3);w[k]=mix(x);}
      u nb[20]={0};for(int k=0;k<8;k++)for(int p=0;p<20;p++)nb[p]+=mix(g[id[k][at[k][p]]]*3+w[k]);for(int p=0;p<20;p++)b[p]=mix(nb[p]+b[p]*7);}
    u h=0;for(int p=0;p<20;p++)h+=mix(b[p]);tot+=mix(h+(s<0));}return tot;}
static void load(const int at[8][20]){ng=0;memset(gm,0,sizeof gm);for(int w=0;w<8;w++){gn[w]=0;for(int p=0;p<20;p++){int g=at[w][p];if(g>=gn[w])gn[w]=g+1;}for(int i=0;i<gn[w];i++)id[w][i]=ng++;for(int p=0;p<20;p++)gm[id[w][at[w][p]]]|=1u<<p;}}
static bool lanes(){for(int i=0;i<8;i++)ord[i]=i;sort(ord,ord+8,[](int a,int b){return gn[a]<gn[b];});col.clear();lrec(0,0,0,0);maxd=0;nodes_l=0;return cov(0,(1ull<<ng)-1,col.data(),col.size());}

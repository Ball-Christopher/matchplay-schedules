// Parallel tempering for lanes + week order, lanes respecting an involution t (bowlers x -> x^i, lane pairs (3 4)(5 6)).  usage: pt designs var sym seed sweeps_M(total moves) nT Tlo Thi WG WS out from to
#include <cstdio>
#include <ctime>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <vector>
#include <algorithm>
#include <arm_neon.h>
using namespace std;typedef uint8_t u8;typedef uint32_t G;typedef u8 Fr[6][24];
static uint64_t s_[2];static inline uint64_t rn(){uint64_t a=s_[0],b=s_[1];s_[0]=b;a^=a<<23;s_[1]=a^b^(a>>17)^(b>>26);return s_[1]+b;}static inline double ru(){return (rn()>>11)*0x1.0p-53;}static inline int rk(int n){return (int)(((rn()>>32)*(uint64_t)n)>>32);}
static int sg[24],PI[6]={0,1,3,2,5,4};static G W[23][6];static int bs[5]={0,6,12,18,23};
static G ap(G g){G r=0;while(g){r|=1u<<sg[__builtin_ctz(g)];g&=g-1;}return r;}
static u8 one[23][6][24];
static inline int gapc(const Fr&f){int s=0;{uint8x16_t a=vld1q_u8(f[0]),b=a;for(int l=1;l<6;l++){uint8x16_t c=vld1q_u8(f[l]);a=vmaxq_u8(a,c);b=vminq_u8(b,c);}s+=vaddvq_u8(vqsubq_u8(vsubq_u8(a,b),vdupq_n_u8(2)));}{uint8x8_t a=vld1_u8(f[0]+16),b=a;for(int l=1;l<6;l++){uint8x8_t c=vld1_u8(f[l]+16);a=vmax_u8(a,c);b=vmin_u8(b,c);}s+=vaddv_u8(vqsub_u8(vsub_u8(a,b),vdup_n_u8(2)));}return s;}
static inline int seac(const Fr&f){int s=0;for(int l=0;l<6;l++){uint8x16_t c=vld1q_u8(f[l]);s+=vaddvq_u8(vqsubq_u8(c,vdupq_n_u8(4)))+vaddvq_u8(vqsubq_u8(vdupq_n_u8(3),c));uint8x8_t d=vld1_u8(f[l]+16);s+=vaddv_u8(vqsub_u8(d,vdup_n_u8(4)))+vaddv_u8(vqsub_u8(vdup_n_u8(3),d));}return s;}
static inline void addl(u8*f,const u8*a,const u8*b){vst1q_u8(f,vsubq_u8(vaddq_u8(vld1q_u8(f),vld1q_u8(a)),vld1q_u8(b)));vst1_u8(f+16,vsub_u8(vadd_u8(vld1_u8(f+16),vld1_u8(a+16)),vld1_u8(b+16)));}
static int gi[23][6],img[23],sym,WG,WS;static vector<vector<int>> O;
struct St{int L[23][6],ord[23],pos[23],gc[23],se,C;Fr F[23];
 void init(){int bo[4]={0,1,2,3};for(int i=3;i;i--)swap(bo[i],bo[rk(i+1)]);{int k=0;for(int b:bo){int s=k;for(int w=bs[b];w<bs[b+1];w++)ord[k++]=w;for(int i=k-1;i>s;i--)swap(ord[i],ord[s+rk(i-s+1)]);}}for(int t=0;t<23;t++)pos[ord[t]]=t;
  for(auto&o:O){if(!sym||o.size()==2){int p[6]={0,1,2,3,4,5};for(int i=5;i;i--)swap(p[i],p[rk(i+1)]);memcpy(L[o[0]],p,sizeof p);for(size_t j=1;j<o.size();j++)for(int l=0;l<6;l++)L[o[j]][PI[l]]=gi[o[j-1]][L[o[j-1]][l]];}
   else{int w=o[0],fx[2],nf=0,sw[2],ns=0;for(int g=0;g<6;g++){if(gi[w][g]==g)fx[nf++]=g;else if(gi[w][g]>g)sw[ns++]=g;}if(rk(2))swap(fx[0],fx[1]);if(rk(2))swap(sw[0],sw[1]);L[w][0]=fx[0];L[w][1]=fx[1];for(int j=0;j<2;j++){int g=sw[j];if(rk(2))g=gi[w][g];L[w][2+2*j]=g;L[w][3+2*j]=gi[w][g];}}}
  memset(F,0,sizeof F);C=0;for(int t=0;t<23;t++){if(t)memcpy(F[t],F[t-1],sizeof(Fr));int w=ord[t];for(int l=0;l<6;l++)for(int x=0;x<24;x++)F[t][l][x]+=one[w][L[w][l]][x];gc[t]=gapc(F[t]);C+=WG*gc[t];}se=seac(F[22]);C+=WS*se/(sym?2:1);}
 void run(long n,const int*TH,long*acc,St&best,int&bc){static Fr N[23];int ng[23];int nO=O.size();for(long it=0;it<n;it++){
  if(rk(4)==0){int p=rk(23),q=rk(23);if(p==q||min(ord[p]/6,3)!=min(ord[q]/6,3))continue;if(p>q)swap(p,q);int a=ord[p],b=ord[q],d=0,thr=TH[rn()&65535];{int g=0;for(int t=p;t<q;t++)g+=gc[t];d=-WG*g;}
   for(int t=p;t<q&&d<=thr;t++){memcpy(N[t],F[t],sizeof(Fr));for(int l=0;l<6;l++)addl(N[t][l],one[b][L[b][l]],one[a][L[a][l]]);ng[t]=gapc(N[t]);d+=WG*ng[t];}
   if(d<=thr){C+=d;for(int t=p;t<q;t++){memcpy(F[t],N[t],sizeof(Fr));gc[t]=ng[t];}swap(ord[p],ord[q]);pos[a]=q;pos[b]=p;(*acc)++;if(C<bc){bc=C;best=*this;if(!C)return;}}continue;}
  auto&o=O[rk(nO)];int nl[3][6];
  if(!sym||o.size()==2){memcpy(nl[0],L[o[0]],24);int a=rk(6),b=rk(5);b+=b>=a;swap(nl[0][a],nl[0][b]);for(size_t j=1;j<o.size();j++)for(int l=0;l<6;l++)nl[j][PI[l]]=gi[o[j-1]][nl[j-1][l]];}
  else{memcpy(nl[0],L[o[0]],24);int*q=nl[0];int z=rk(4);if(z<3)swap(q[2*z],q[2*z+1]);else{swap(q[2],q[4]);swap(q[3],q[5]);}}
  int s=23,thr=TH[rn()&65535];int no_=o.size();const u8*pa[2][6],*pb[2][6];int pl[2][6],np[2]={0,0};
  for(int j=0;j<no_;j++){int w=o[j];s=min(s,pos[w]);for(int l=0;l<6;l++)if(nl[j][l]!=L[w][l]){pa[j][np[j]]=one[w][nl[j][l]];pb[j][np[j]]=one[w][L[w][l]];pl[j][np[j]++]=l;}}
  int d=0;for(int t=s;t<23;t++)d-=WG*gc[t];int ns=se;
  auto fr=[&](int t){memcpy(N[t],F[t],sizeof(Fr));for(int j=0;j<no_;j++)if(pos[o[j]]<=t)for(int k=0;k<np[j];k++)addl(N[t][pl[j][k]],pa[j][k],pb[j][k]);ng[t]=gapc(N[t]);d+=WG*ng[t];};
  fr(22);ns=seac(N[22]);d+=WS*(ns-se)/(sym?2:1);
  for(int t=s;t<22&&d<=thr;t++)fr(t);
  if(d<=thr){C+=d;memcpy(F[s],N[s],sizeof(Fr)*(23-s));memcpy(gc+s,ng+s,sizeof(int)*(23-s));se=ns;for(size_t j=0;j<o.size();j++)memcpy(L[o[j]],nl[j],24);(*acc)++;if(C<bc){bc=C;best=*this;if(!C)return;}}}}
};
int main(int c,char**v){FILE*f=fopen(v[1],"r");int var=atoi(v[2]);sym=atoi(v[3]);uint64_t seed=atol(v[4]);double M=atof(v[5])*1e6;int nT=atoi(v[6]);double Tl=atof(v[7]),Th=atof(v[8]);WG=atoi(v[9]);WS=atoi(v[10]);int fr=atoi(v[12]),to=atoi(v[13]);
 s_[0]=seed*0x9E3779B97F4A7C15ull+1;s_[1]=seed^0xD1B54A32D192ED03ull;for(int i=0;i<20;i++)rn();
 int sa[6]={1,2,0,4,5,3},ph[4]={0,1,2,3};if(var==1){ph[1]=2;ph[2]=3;ph[3]=1;}for(int x=0;x<24;x++)sg[x]=4*sa[x/4]+ph[x&3];
 int rep,inv;
 int m_,ii,kk;for(int id=0;fscanf(f,"%d %d %d %d %d",&m_,&ii,&kk,&rep,&inv)==5;id++){for(int x=0;x<24;x++)sg[x]=x^ii;for(int w=0;w<23;w++)for(int g=0;g<6;g++)if(fscanf(f,"%u",&W[w][g])!=1)return 1;if(id<fr||id>=to||0)continue;
  for(int w=0;w<23;w++)for(int g=0;g<6;g++)for(int x=0;x<24;x++)one[w][g][x]=W[w][g]>>x&1;
  for(int w=0;w<23;w++){img[w]=sym?-1:w;for(int g=0;g<6;g++)gi[w][g]=g;if(sym)for(int u=w>=18?18:0;u<23;u++){int k=0;for(int g=0;g<6;g++){G q=ap(W[w][g]);for(int h=0;h<6;h++)if(W[u][h]==q){gi[w][g]=h;k++;}}if(k==6){img[w]=u;break;}}}
  O.clear();bool dn[23]={};for(int w=0;w<23;w++)if(!dn[w]){vector<int>o{w};dn[w]=1;for(int u=img[w];u!=w;u=img[u]){o.push_back(u);dn[u]=1;}O.push_back(o);}
  vector<St> S(nT);vector<vector<int>> E(nT,vector<int>(65536));vector<double> T(nT);vector<long> ac(nT,0);vector<int> ix(nT);for(int i=0;i<nT;i++){T[i]=WG*Tl*pow(Th/Tl,(double)i/(nT-1));for(int d=0;d<65536;d++)E[i][d]=(int)floor(-T[i]*log((d+.5)/65536));S[i].init();ix[i]=i;}
  St B=S[0];int bc=1e9;long chunk=4000,done=0;vector<long> sw(nT,0),st(nT,0);double nx=M/8;vector<double> mE(nT,0);long cnt=0;
  while(done<M&&bc){for(int i=0;i<nT&&bc;i++){S[ix[i]].run(chunk,E[i].data(),&ac[i],B,bc);done+=chunk;mE[i]+=S[ix[i]].C;}cnt++;for(int i=0;i+1<nT;i++){double d=(S[ix[i]].C-S[ix[i+1]].C)*(1/T[i]-1/T[i+1]);st[i]++;if(d>=0||ru()<exp(d)){swap(ix[i],ix[i+1]);sw[i]++;}}
   if(done>=nx){nx+=M/8;fprintf(stderr,"  d%d %.0fM best %d cpu %.0f\n",id,done/1e6,bc,clock()/1e6);}}
  fprintf(stderr,"   T/meanE/acc/swap:");for(int i=0;i<nT;i++)fprintf(stderr," %.2f/%.0f/%.3f/%.2f",T[i],mE[i]/cnt,(double)ac[i]/cnt/chunk,(double)sw[i]/max(1l,st[i]));fputs("\n",stderr);
  int g=0;for(int t=0;t<23;t++)g+=B.gc[t];printf("design %d best %d gap %d season %d mean %.2f %.2f\n",id,bc,g,B.se,mE[0]/cnt,mE[1]/cnt);fflush(stdout);
  {FILE*q=fopen(v[11],"a");fprintf(q,"%d %d %d |",g,B.se,id);for(int t=0;t<23;t++){int w=B.ord[t];fprintf(q," %d",min(w/6,3));for(int l=0;l<6;l++)fprintf(q," %u",W[w][B.L[w][l]]);}fputs("\n",q);fclose(q);}}
}

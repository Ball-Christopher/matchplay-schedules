// Parallel tempering for lanes + week order.  free lanes, started from saved states.  usage: refine states dummy 0 var sym seed sweeps_M(total moves) nT Tlo Thi WG WS out from to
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
static int sg[24],PI[6]={1,2,0,4,5,3};static G W[23][6];static int bs[5]={0,6,12,18,23};
static G ap(G g){G r=0;while(g){r|=1u<<sg[__builtin_ctz(g)];g&=g-1;}return r;}
static u8 one[23][6][24];
static inline int gapc(const Fr&f){int s=0;{uint8x16_t a=vld1q_u8(f[0]),b=a;for(int l=1;l<6;l++){uint8x16_t c=vld1q_u8(f[l]);a=vmaxq_u8(a,c);b=vminq_u8(b,c);}s+=vaddvq_u8(vqsubq_u8(vsubq_u8(a,b),vdupq_n_u8(2)));}{uint8x8_t a=vld1_u8(f[0]+16),b=a;for(int l=1;l<6;l++){uint8x8_t c=vld1_u8(f[l]+16);a=vmax_u8(a,c);b=vmin_u8(b,c);}s+=vaddv_u8(vqsub_u8(vsub_u8(a,b),vdup_n_u8(2)));}return s;}
static inline int seac(const Fr&f){int s=0;for(int l=0;l<6;l++){uint8x16_t c=vld1q_u8(f[l]);s+=vaddvq_u8(vqsubq_u8(c,vdupq_n_u8(4)))+vaddvq_u8(vqsubq_u8(vdupq_n_u8(3),c));uint8x8_t d=vld1_u8(f[l]+16);s+=vaddv_u8(vqsub_u8(d,vdup_n_u8(4)))+vaddv_u8(vqsub_u8(vdup_n_u8(3),d));}return s;}
static inline void addl(u8*f,const u8*a,const u8*b){vst1q_u8(f,vsubq_u8(vaddq_u8(vld1q_u8(f),vld1q_u8(a)),vld1q_u8(b)));vst1_u8(f+16,vsub_u8(vadd_u8(vld1_u8(f+16),vld1_u8(a+16)),vld1_u8(b+16)));}
static int gi[23][6],img[23],sym,WG,WS;static vector<vector<int>> O;
struct St{int L[23][6],ord[23],pos[23],gc[23],se,C;Fr F[23];
 void load(int A[23][7]){int c0[4]={0,6,12,18};for(int t=0;t<23;t++){int w=c0[A[t][0]]++;ord[t]=w;pos[w]=t;for(int l=0;l<6;l++){L[w][l]=l;}}
  memset(F,0,sizeof F);C=0;for(int t=0;t<23;t++){if(t)memcpy(F[t],F[t-1],sizeof(Fr));int w=ord[t];for(int l=0;l<6;l++)for(int x=0;x<24;x++)F[t][l][x]+=one[w][L[w][l]][x];gc[t]=gapc(F[t]);C+=WG*gc[t];}se=seac(F[22]);C+=WS*se;}
 void init(){int bo[4]={0,1,2,3};for(int i=3;i;i--)swap(bo[i],bo[rk(i+1)]);{int k=0;for(int b:bo){int s=k;for(int w=bs[b];w<bs[b+1];w++)ord[k++]=w;for(int i=k-1;i>s;i--)swap(ord[i],ord[s+rk(i-s+1)]);}}for(int t=0;t<23;t++)pos[ord[t]]=t;
  for(auto&o:O){if(!sym||o.size()==3){int p[6]={0,1,2,3,4,5};for(int i=5;i;i--)swap(p[i],p[rk(i+1)]);memcpy(L[o[0]],p,sizeof p);for(size_t j=1;j<o.size();j++)for(int l=0;l<6;l++)L[o[j]][PI[l]]=gi[o[j-1]][L[o[j-1]][l]];}
   else{int w=o[0],g=0,h=0;while(h==g||h==gi[w][g]||h==gi[w][gi[w][g]])h++;int a=rk(3),b=rk(3),t=rk(2);for(int j=0;j<3;j++){L[w][3*t+(a+j)%3]=g;L[w][3*(1-t)+(b+j)%3]=h;g=gi[w][g];h=gi[w][h];}}}
  memset(F,0,sizeof F);C=0;for(int t=0;t<23;t++){if(t)memcpy(F[t],F[t-1],sizeof(Fr));int w=ord[t];for(int l=0;l<6;l++)for(int x=0;x<24;x++)F[t][l][x]+=one[w][L[w][l]][x];gc[t]=gapc(F[t]);C+=WG*gc[t];}se=seac(F[22]);C+=WS*se/(sym?3:1);}
 void run(long n,const double*E,long*acc,St&best,int&bc){static Fr N[23];int ng[23];int nO=O.size();for(long it=0;it<n;it++){
  if(rk(4)==0){int p=rk(23),q=rk(23);if(p==q||min(ord[p]/6,3)!=min(ord[q]/6,3))continue;if(p>q)swap(p,q);int a=ord[p],b=ord[q],d=0;
   for(int t=p;t<q;t++){memcpy(N[t],F[t],sizeof(Fr));for(int l=0;l<6;l++)addl(N[t][l],one[b][L[b][l]],one[a][L[a][l]]);ng[t]=gapc(N[t]);d+=ng[t]-gc[t];}d*=WG;
   if(d<=0||(d<128&&ru()<E[d])){C+=d;for(int t=p;t<q;t++){memcpy(F[t],N[t],sizeof(Fr));gc[t]=ng[t];}swap(ord[p],ord[q]);pos[a]=q;pos[b]=p;(*acc)++;if(C<bc){bc=C;best=*this;if(!C)return;}}continue;}
  auto&o=O[rk(nO)];int nl[3][6];
  if(!sym||o.size()==3){memcpy(nl[0],L[o[0]],24);int a=rk(6),b=rk(5);b+=b>=a;swap(nl[0][a],nl[0][b]);for(size_t j=1;j<o.size();j++)for(int l=0;l<6;l++)nl[j][PI[l]]=gi[o[j-1]][nl[j-1][l]];}
  else{int*q=L[o[0]];int z=rk(5);for(int l=0;l<6;l++)nl[0][l]=z==4?q[(l+3)%6]:z<2?(l<3?q[(l+1+z)%3]:q[l]):(l>=3?q[3+(l+z-1)%3]:q[l]);}
  int s=23;for(int w:o)s=min(s,pos[w]);memcpy(N[s],F[s],sizeof(Fr)*(23-s));
  for(size_t j=0;j<o.size();j++){int w=o[j];for(int l=0;l<6;l++)if(nl[j][l]!=L[w][l]){const u8*A=one[w][nl[j][l]],*B=one[w][L[w][l]];for(int t=pos[w];t<23;t++)addl(N[t][l],A,B);}}
  int d=0;for(int t=s;t<23;t++){ng[t]=gapc(N[t]);d+=ng[t]-gc[t];}d*=WG;int ns=seac(N[22]);d+=WS*(ns-se)/(sym?3:1);
  if(d<=0||(d<128&&ru()<E[d])){C+=d;memcpy(F[s],N[s],sizeof(Fr)*(23-s));memcpy(gc+s,ng+s,sizeof(int)*(23-s));se=ns;for(size_t j=0;j<o.size();j++)memcpy(L[o[j]],nl[j],24);(*acc)++;if(C<bc){bc=C;best=*this;if(!C)return;}}}}
};
int main(int c,char**v){FILE*f=fopen(v[1],"r");int var=atoi(v[2]);sym=atoi(v[3]);uint64_t seed=atol(v[4]);double M=atof(v[5])*1e6;int nT=atoi(v[6]);double Tl=atof(v[7]),Th=atof(v[8]);WG=atoi(v[9]);WS=atoi(v[10]);int fr=atoi(v[12]),to=atoi(v[13]);
 s_[0]=seed*0x9E3779B97F4A7C15ull+1;s_[1]=seed^0xD1B54A32D192ED03ull;for(int i=0;i<20;i++)rn();
 int sa[6]={1,2,0,4,5,3},ph[4]={0,1,2,3};if(var==1){ph[1]=2;ph[2]=3;ph[3]=1;}for(int x=0;x<24;x++)sg[x]=4*sa[x/4]+ph[x&3];
 int g0,s0,idd,A[23][7];for(int id=0;fscanf(f,"%d %d %d |",&g0,&s0,&idd)==3;id++){for(int t=0;t<23;t++)for(int j=0;j<7;j++)if(fscanf(f,"%d",&A[t][j])!=1)return 1;if(id<fr||id>=to)continue;
  {int c0[4]={0,6,12,18};for(int t=0;t<23;t++){int w=c0[A[t][0]]++;for(int l=0;l<6;l++)W[w][l]=A[t][l+1];}}
  for(int w=0;w<23;w++)for(int g=0;g<6;g++)for(int x=0;x<24;x++)one[w][g][x]=W[w][g]>>x&1;
  O.clear();for(int w=0;w<23;w++)O.push_back({w});for(int w=0;w<23;w++)for(int g=0;g<6;g++)gi[w][g]=g;
  vector<St> S(nT);vector<vector<double>> E(nT,vector<double>(128));vector<double> T(nT);vector<long> ac(nT,0);vector<int> ix(nT);for(int i=0;i<nT;i++){T[i]=WG*Tl*pow(Th/Tl,(double)i/(nT-1));for(int d=0;d<128;d++)E[i][d]=exp(-d/T[i]);S[i].load(A);ix[i]=i;}
  St B=S[0];int bc=1e9;long chunk=4000,done=0;vector<long> sw(nT,0),st(nT,0);double nx=M/8;vector<double> mE(nT,0);long cnt=0;
  while(done<M&&bc){for(int i=0;i<nT&&bc;i++){S[ix[i]].run(chunk,E[i].data(),&ac[i],B,bc);done+=chunk;mE[i]+=S[ix[i]].C;}cnt++;for(int i=0;i+1<nT;i++){double d=(S[ix[i]].C-S[ix[i+1]].C)*(1/T[i]-1/T[i+1]);st[i]++;if(d>=0||ru()<exp(d)){swap(ix[i],ix[i+1]);sw[i]++;}}
   if(done>=nx){nx+=M/8;fprintf(stderr,"  d%d %.0fM best %d cpu %.0f\n",id,done/1e6,bc,clock()/1e6);}}
  fprintf(stderr,"   T/meanE/acc/swap:");for(int i=0;i<nT;i++)fprintf(stderr," %.2f/%.0f/%.3f/%.2f",T[i],mE[i]/cnt,(double)ac[i]/cnt/chunk,(double)sw[i]/max(1l,st[i]));fputs("\n",stderr);
  int g=0;for(int t=0;t<23;t++)g+=B.gc[t];printf("start %d:%d design %d best %d gap %d season %d\n",g0,s0,idd,bc,g,B.se);fflush(stdout);
  {FILE*q=fopen(v[11],"a");fprintf(q,"%d %d %d |",g,B.se,idd);for(int t=0;t<23;t++){int w=B.ord[t];fprintf(q," %d",min(w/6,3));for(int l=0;l<6;l++)fprintf(q," %u",W[w][B.L[w][l]]);}fputs("\n",q);fclose(q);}}
}

// Exact season lanes only (nobody more than 4 times on a lane pair), no symmetry, for fixed groups.  Week order as in the design.
// usage: season designs seed Mmoves T0 T1 restarts out from to
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <map>
#include <ctime>
#include <algorithm>
using namespace std;static uint64_t s_[2];static inline uint64_t rn(){uint64_t a=s_[0],b=s_[1];s_[0]=b;a^=a<<23;s_[1]=a^b^(a>>17)^(b>>26);return s_[1]+b;}static inline int rk(int n){return (int)(((rn()>>32)*(uint64_t)n)>>32);}
int main(int c,char**v){FILE*f=fopen(v[1],"r");s_[0]=atol(v[2])*0x9E3779B97F4A7C15ull+1;s_[1]=3;for(int i=0;i<20;i++)rn();long M=atof(v[3])*1e6;double T0=atof(v[4]),T1=atof(v[5]);int RS=atoi(v[6]);int fr=atoi(v[8]),to=atoi(v[9]);
 int rep,inv;for(int id=0;fscanf(f,"%d %d",&rep,&inv)==2;id++){unsigned W[23][6];int g[23][6][4];for(auto&w:W)for(unsigned&x:w)if(fscanf(f,"%u",&x)!=1)return 1;if(id<fr||id>=to)continue;for(int w=0;w<23;w++)for(int a=0;a<6;a++){int k=0;for(int x=0;x<24;x++)if(W[w][a]>>x&1)g[w][a][k++]=x;}
  map<int,int> H;for(int r=0;r<RS;r++){int L[23][6],n[24][8]={};for(int w=0;w<23;w++){for(int l=0;l<6;l++)L[w][l]=l;for(int l=5;l;l--)swap(L[w][l],L[w][rk(l+1)]);for(int l=0;l<6;l++)for(int x:g[w][L[w][l]])n[x][l]++;}
   // cost = sum of squares of (count over 4) style penalty: over(c)=max(0,c-4)
   static const int up[24]={0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1};int C=0;for(int x=0;x<24;x++)for(int l=0;l<6;l++)C+=max(0,n[x][l]-4);int mc=C;static uint32_t E[16];
   for(long it=0;it<M&&C;it++){if(!(it&4095)){double t=T0*pow(T1/T0,(double)it/M);for(int i=0;i<16;i++)E[i]=(uint32_t)min(4294967295.0,exp(-i/t)*4294967296.0);}
    uint64_t q=rn();int w=((q&0xffff)*23)>>16,a=((q>>16&0xffff)*6)>>16,b=((q>>32&0xffff)*5)>>16;b+=b>=a;int*ga=g[w][L[w][a]],*gb=g[w][L[w][b]];int d=0;for(int i=0;i<4;i++){d+=up[n[ga[i]][b]]-up[n[ga[i]][a]-1]+up[n[gb[i]][a]]-up[n[gb[i]][b]-1];}
    if(d<=0||(uint32_t)(rn()>>20)<E[d]){C+=d;mc=min(mc,C);for(int i=0;i<4;i++){n[ga[i]][b]++;n[ga[i]][a]--;n[gb[i]][a]++;n[gb[i]][b]--;}swap(L[w][a],L[w][b]);}}
   H[mc]++;if(!C){FILE*o=fopen(v[7],"a");fprintf(o,"0 0 %d |",id);for(int w=0;w<23;w++){fprintf(o," %d",min(w/6,3));for(int l=0;l<6;l++)fprintf(o," %u",W[w][L[w][l]]);}fputs("\n",o);fclose(o);}}
  printf("design %d cpu %.0f best over:",id,clock()/1e6);for(auto&h:H)printf(" %d:%d",h.first,h.second);puts("");fflush(stdout);}
}

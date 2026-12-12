// Enumerate all third weeks for base pair type t; keep canonical representatives of unordered triples.
#include "common.h"
#include <string>
int T; FILE*out; u64 total=0, L[4][4]; u64 classes=0; std::map<std::array<int,3>,std::array<u64,2>> cls; // multiset -> classes
std::vector<u32> byMin[24]; Week w; std::vector<Perm> Ginv;
std::map<std::array<int,3>,double> mass;
// compare image of z under g (given inverse gi) with ref: -1 smaller,0 equal,1 larger
static inline int cmpImg(const Week&z,const Perm&gi,const Week&ref){ uint8_t m[8]; memset(m,255,8); int n=0; for(int p=0;p<24;p++){int l=z[gi[p]]; if(m[l]==255)m[l]=n++; if(m[l]!=ref[p]) return m[l]<ref[p]?-1:1;} return 0; }
void leaf(){
  total++; const Base&B=BASE[T]; Week z=w; // already in first-occurrence order
  int a=pairType(B.A,z),b=pairType(B.B,z); REQ(a>=0&&b>=0); L[std::min(a,b)][std::max(a,b)]++;
  if(a<T||b<T) return; int aut=0;
  for(auto&gi:Ginv){int c=cmpImg(z,gi,z); if(c<0)return; if(!c)aut++;}
  for(int k=0;k<2;k++){ if((k?b:a)!=T)continue; Perm f; const Week&X=k?B.B:B.A; const Week&other=k?B.A:B.B; REQ(isoToBase(X,z,f)==T);
    Week im; for(int p=0;p<24;p++)im[f[p]]=other[p];
    for(auto&gi:Ginv){int c=cmpImg(im,gi,z); if(c<0)return; if(!c)aut++;} }
  classes++; std::array<int,3> key={T,std::min(a,b),std::max(a,b)}; cls[key][0]++; mass[key]+=1.0/aut;
  fprintf(out,"%d %d %d %d ",T,std::min(a,b),std::max(a,b),aut); for(int p=0;p<24;p++)fputc('0'+z[p],out); fputc('\n',out);
}
void rec(u32 free,int k){ if(!free){leaf();return;} int p=__builtin_ctz(free); for(u32 b:byMin[p]) if((b&free)==b){ for(u32 x=b;x;x&=x-1)w[__builtin_ctz(x)]=k; rec(free&~b,k+1);} }
int main(int c,char**v){ T=atoi(v[1]); initBases(); const Base&B=BASE[T];
  for(auto&g:B.G){Perm gi;for(int p=0;p<24;p++)gi[g[p]]=p;Ginv.push_back(gi);}
  auto ok=[&](int x,int y){return B.A[x]!=B.A[y]&&B.B[x]!=B.B[y];};
  for(int i=0;i<24;i++)for(int j=i+1;j<24;j++)if(ok(i,j))for(int k=j+1;k<24;k++)if(ok(i,k)&&ok(j,k))for(int l=k+1;l<24;l++)if(ok(i,l)&&ok(j,l)&&ok(k,l))byMin[i].push_back(1u<<i|1u<<j|1u<<k|1u<<l);
  out=fopen((std::string("out/triples_")+TN[T]+".txt").c_str(),"w"); rec((1u<<24)-1,0); fclose(out);
  printf("base %s |G|=%zu thirdweeks=%llu classes=%llu\n",TN[T],B.G.size(),total,classes);
  for(int a=0;a<4;a++)for(int b=a;b<4;b++)printf("L %d %d %d %llu\n",T,a,b,L[a][b]);
  for(auto&x:cls)printf("C %d %d %d %llu mass %.9f\n",x.first[0],x.first[1],x.first[2],x.second[0],mass[x.first]);
}

// Shared definitions. A week is lab[24]: block index (0..5) of each point.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
#include <cmath>
typedef std::array<uint8_t,24> Week;
typedef std::array<uint8_t,24> Perm;
typedef uint32_t u32; typedef uint64_t u64;
#define REQ(c) do{ if(!(c)){ fprintf(stderr,"CHECK FAILED %s:%d %s\n",__FILE__,__LINE__,#c); exit(2);} }while(0)
// type ids: 0 = 4+4+4, 1 = 6+6, 2 = 8+4, 3 = 12
static const char* TN[4]={"444","66","84","12"};
static const int CYC[4][4]={{2,2,2,0},{3,3,0,0},{4,2,0,0},{6,0,0,0}}; // cycle half-lengths
// holes of the pair (X,Y); returns type or -1 if two points meet twice.
static inline int holes(const Week&X,const Week&Y,uint8_t occ[6]){
  for(int i=0;i<6;i++)occ[i]=0;
  for(int p=0;p<24;p++){ uint8_t b=1u<<Y[p]; if(occ[X[p]]&b) return -1; occ[X[p]]|=b; }
  return 0;
}
// walk hole cycles, longest first; gives row/col relabelling onto base of that type
static int pairType(const Week&X,const Week&Y,uint8_t*rowOut=nullptr,uint8_t*colOut=nullptr){
  uint8_t occ[6]; if(holes(X,Y,occ)<0) return -1;
  int rh[6][2],ch[6][2],cn[6]={0};
  for(int i=0;i<6;i++){int k=0;for(int j=0;j<6;j++)if(!(occ[i]>>j&1)){ if(k<2)rh[i][k]=j; k++; if(cn[j]<2)ch[j][cn[j]]=i; cn[j]++; } REQ(k==2);}
  int cyc[3][12],len[3],nc=0; bool seen[6]={0};
  for(int s=0;s<6;s++) if(!seen[s]){
    int r=s,c=rh[s][0],n=0;
    while(1){ seen[r]=1; cyc[nc][n++]=r; cyc[nc][n++]=c; int r2=ch[c][0]==r?ch[c][1]:ch[c][0]; if(r2==s)break; r=r2; c=rh[r][0]==c?rh[r][1]:rh[r][0]; }
    len[nc++]=n;
  }
  int o[3]={0,1,2};
  for(int a=0;a<nc;a++)for(int b=a+1;b<nc;b++)if(len[o[b]]>len[o[a]])std::swap(o[a],o[b]);
  int t= nc==3?0: nc==1?3: len[o[0]]==6?1:2;
  if(rowOut){int k=0;for(int a=0;a<nc;a++)for(int i=0;i<len[o[a]];i+=2){rowOut[cyc[o[a]][i]]=k;colOut[cyc[o[a]][i+1]]=k;k++;}}
  return t;
}
struct Base{ bool hole[6][6]; int pt[6][6]; Week A,B; std::vector<Perm> G; };
static Base BASE[4];
static void initBases(){
  for(int t=0;t<4;t++){ Base&b=BASE[t]; memset(b.hole,0,sizeof b.hole); int s=0;
    for(int c=0;c<4&&CYC[t][c];c++){int k=CYC[t][c];for(int i=0;i<k;i++){b.hole[s+i][s+i]=1;b.hole[s+(i+1)%k][s+i]=1;}s+=k;}
    int n=0; for(int i=0;i<6;i++)for(int j=0;j<6;j++){b.pt[i][j]=-1; if(!b.hole[i][j]){b.pt[i][j]=n;b.A[n]=i;b.B[n]=j;n++;}} REQ(n==24);
    REQ(pairType(b.A,b.B)==t);
    int r[6]={0,1,2,3,4,5}; // brute force over all row/column permutations and the swap
    do{int c[6]={0,1,2,3,4,5}; do{ for(int sw=0;sw<2;sw++){ bool ok=1; for(int i=0;i<6&&ok;i++)for(int j=0;j<6;j++){bool h=sw?b.hole[c[j]][r[i]]:b.hole[r[i]][c[j]]; if(h!=b.hole[i][j]){ok=0;break;}}
        if(ok){Perm g; for(int p=0;p<24;p++){int i=b.A[p],j=b.B[p]; g[p]=sw?b.pt[c[j]][r[i]]:b.pt[r[i]][c[j]];} b.G.push_back(g);} }
      }while(std::next_permutation(c,c+6)); }while(std::next_permutation(r,r+6));
  }
}
// isomorphism (point map) from pair (X,Y) to base of its type
static int isoToBase(const Week&X,const Week&Y,Perm&f){
  uint8_t ro[6],co[6]; int t=pairType(X,Y,ro,co); if(t<0)return t;
  for(int p=0;p<24;p++){int q=BASE[t].pt[ro[X[p]]][co[Y[p]]]; REQ(q>=0); f[p]=q;}
  return t;
}
static inline Week normal(const Week&w){ uint8_t m[6]; memset(m,255,6); int n=0; Week r; for(int p=0;p<24;p++){ if(m[w[p]]==255)m[w[p]]=n++; r[p]=m[w[p]]; } return r; }

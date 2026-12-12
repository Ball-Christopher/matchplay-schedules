// Extend each triple (base A,B + third week) to all 6- and 7-week packings.
// usage: extend <triplefile> <shard> <nshards> <outprefix> <S: comma list like 000,011> [limit] [stride]
#include "common.h"
#include <string>
#include <chrono>
typedef std::array<u64,3> EM;
static bool inS[4][4][4];
static int eid[24][24]; static u32 nb[24];
struct Blk{u32 m; EM e;};
static std::vector<Blk> blk; static std::vector<int> byMin[24];
struct WK{ uint16_t b[6]; EM e; };
static std::vector<WK> wk; static std::vector<u64> BAD,HASE; static int NW;
static uint16_t cur[6];
static u32 LM[6][1024]; static uint16_t LI[6][1024];
// Exact cover on the lowest free point. Level k holds exactly the blocks inside the free set, in global order,
// so the blocks through the lowest free point are a prefix of the list.
static void rec(u32 fr,int k,int n){
  u32 low=fr&-fr; const u32*M=LM[k]; const uint16_t*I=LI[k]; int np=0; while(np<n&&(M[np]&low))np++;
  if(k==4){ for(int i=0;i<np;i++){u32 rest=fr&~M[i]; for(int j=np;j<n;j++)if(M[j]==rest){ cur[4]=I[i];cur[5]=I[j];
      WK w; w.e={0,0,0}; for(int x=0;x<6;x++){w.b[x]=cur[x];for(int y=0;y<3;y++)w.e[y]|=blk[cur[x]].e[y];} wk.push_back(w); break;}} return; }
  for(int i=0;i<np;i++){ u32 b=M[i]; u32*O=LM[k+1]; uint16_t*J=LI[k+1]; int m=0; u32 cov=0; for(int j=np;j<n;j++){bool z=!(M[j]&b);O[m]=M[j];J[m]=I[j];m+=z;cov|=z?M[j]:0;} cur[k]=I[i]; if(cov==(fr&~b))rec(fr&~b,k+1,m); }
}
static Week toWeek(const WK&w){Week r; for(int i=0;i<6;i++)for(u32 x=blk[w.b[i]].m;x;x&=x-1)r[__builtin_ctz(x)]=i; return r;}
static inline bool dis(const EM&a,const EM&b){return !((a[0]&b[0])|(a[1]&b[1])|(a[2]&b[2]));}
// two edge-disjoint triangle partitions of a graph (adjacency masks)?
static bool triPart(u32*g,u32 fr,int stage){
  if(!fr){ if(stage==1)return true; return triPart(g,(1u<<24)-1,1);}
  int p=__builtin_ctz(fr); u32 n=g[p]&fr; for(u32 x=n;x;x&=x-1){int q=__builtin_ctz(x); for(u32 y=n&g[q]&~((2u<<q)-1);y;y&=y-1){int r=__builtin_ctz(y);
    u32 P=1u<<p,Q=1u<<q,R=1u<<r; g[p]^=Q|R;g[q]^=P|R;g[r]^=P|Q; bool ok=triPart(g,fr&~(P|Q|R),stage); g[p]^=Q|R;g[q]^=P|R;g[r]^=P|Q; if(ok)return true;}}
  return false; }
static bool oneTri(const u32*g,u32 fr){ if(!fr)return true; int p=__builtin_ctz(fr); u32 n=g[p]&fr; for(u32 x=n;x;x&=x-1){int q=__builtin_ctz(x); for(u32 y=n&g[q]&~((2u<<q)-1);y;y&=y-1){int r=__builtin_ctz(y); if(oneTri(g,fr&~(1u<<p|1u<<q|1u<<r)))return true;}} return false; }
static bool k4fac(const u32*g,u32 fr){ if(!fr)return true; int p=__builtin_ctz(fr); u32 n=g[p]&fr; for(u32 x=n;x;x&=x-1){int q=__builtin_ctz(x); u32 m=n&g[q]&~((2u<<q)-1); for(u32 y=m;y;y&=y-1){int r=__builtin_ctz(y); for(u32 z=m&g[r]&~((2u<<r)-1);z;z&=z-1){ if(k4fac(g,fr&~(1u<<p|1u<<q|1u<<r|1u<<__builtin_ctz(z))))return true;}}} return false; }
int main(int c,char**v){
  REQ(c>=6); int sh=atoi(v[2]),ns=atoi(v[3]); std::string pre=v[4]; std::string s=v[5]; long limit=c>6?atol(v[6]):-1; int stride=c>7?atoi(v[7]):1;
  for(size_t i=0;i+3<=s.size();i+=4){int a[3]={s[i]-'0',s[i+1]-'0',s[i+2]-'0'}; std::sort(a,a+3); do inS[a[0]][a[1]][a[2]]=1; while(std::next_permutation(a,a+3));}
  initBases(); FILE*f=fopen(v[1],"r"); REQ(f);
  // resume: count of lines in the results file
  std::string rn=pre+".res"; long done=0; if(FILE*q=fopen(rn.c_str(),"r")){int ch,last=0;while((ch=fgetc(q))!=EOF){if(ch=='\n')done++;last=ch;} REQ(done==0||last=='\n'); fclose(q);}
  FILE*res=fopen(rn.c_str(),"a"); FILE*sev=fopen((pre+".p7").c_str(),"a"); FILE*p6=fopen((pre+".p6").c_str(),"a"); FILE*cl2=fopen((pre+".claim2").c_str(),"a");
  auto t0=std::chrono::steady_clock::now(); int t,a,b,aut; char z[64]; long idx=-1,mine=-1,proc=0;
  std::vector<u64> pre_[6];
  while(fscanf(f,"%d %d %d %d %63s",&t,&a,&b,&aut,z)==5){
    idx++; if(!inS[t][a][b])continue; mine++; if(mine%((long)ns*stride)!=(long)sh*stride)continue; if(proc++<done)continue; if(limit>=0&&proc>limit)break;
    Week R[3]={BASE[t].A,BASE[t].B,Week()}; for(int p=0;p<24;p++)R[2][p]=z[p]-'0';
    int ne=0; for(int p=0;p<24;p++)nb[p]=0; for(int p=0;p<24;p++)for(int q=p+1;q<24;q++){bool ok=R[0][p]!=R[0][q]&&R[1][p]!=R[1][q]&&R[2][p]!=R[2][q]; eid[p][q]=eid[q][p]=ok?ne++:-1; if(ok){nb[p]|=1u<<q;nb[q]|=1u<<p;}} REQ(ne==168);
    blk.clear(); for(int p=0;p<24;p++){byMin[p].clear(); u32 hi=nb[p]&~((2u<<p)-1); for(u32 x=hi;x;x&=x-1){int q=__builtin_ctz(x);u32 m=hi&nb[q]&~((2u<<q)-1);for(u32 y=m;y;y&=y-1){int r=__builtin_ctz(y);for(u32 w=m&nb[r]&~((2u<<r)-1);w;w&=w-1){int u=__builtin_ctz(w);
      Blk B; B.m=1u<<p|1u<<q|1u<<r|1u<<u; B.e={0,0,0}; int pt[4]={p,q,r,u}; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){int e=eid[pt[i]][pt[j]];B.e[e>>6]|=1ull<<(e&63);} byMin[p].push_back(blk.size()); blk.push_back(B);}}}}
    wk.clear(); REQ(blk.size()<=1024); for(size_t i=0;i<blk.size();i++){LM[0][i]=blk[i].m;LI[0][i]=i;} rec((1u<<24)-1,0,blk.size()); int n=wk.size(); NW=(n+63)/64; int nbk=blk.size();
    HASE.assign((size_t)168*NW,0); for(int i=0;i<n;i++)for(int j=0;j<3;j++)for(u64 x=wk[i].e[j];x;x&=x-1)HASE[(size_t)(j*64+__builtin_ctzll(x))*NW+(i>>6)]|=1ull<<(i&63);
    BAD.assign((size_t)nbk*NW,0); for(int k=0;k<nbk;k++){u64*d=&BAD[(size_t)k*NW]; for(int j=0;j<3;j++)for(u64 x=blk[k].e[j];x;x&=x-1){const u64*h=&HASE[(size_t)(j*64+__builtin_ctzll(x))*NW];for(int i=0;i<NW;i++)d[i]|=h[i];}}
    for(auto&x:pre_)x.assign(NW,0);
    u64 n5=0,n6=0,n7=0,nt1=0,nt2=0,nk=0; std::vector<int> sv; int last[6]={-1,-1,-1,-1,-1,-1};
    for(int i=0;i<n;i++){ const WK&W=wk[i]; int d=0; while(d<4&&last[d]==W.b[d])d++; int w0=i>>6; // later weeks only
      // (prefix buffers valid from the start index of the first week with that prefix, which is <= i)
      for(int k=d;k<4;k++){ const u64*bd=&BAD[(size_t)W.b[k]*NW]; u64*o=pre_[k].data(); if(k==0)for(int j=w0;j<NW;j++)o[j]=bd[j]; else{const u64*q=pre_[k-1].data();for(int j=w0;j<NW;j++)o[j]=q[j]|bd[j];} last[k]=W.b[k]; }
      const u64*q=pre_[3].data(),*x1=&BAD[(size_t)W.b[4]*NW],*x2=&BAD[(size_t)W.b[5]*NW]; sv.clear();
      u64 tail=n&63?(1ull<<(n&63))-1:~0ull;
      for(int j=w0;j<NW;){ if(j>w0&&j+8<NW){ u64 all=~0ull; for(int h=0;h<8;h++)all&=q[j+h]|x1[j+h]|x2[j+h]; if(all==~0ull){j+=8;continue;} 
          for(int h=0;h<8;h++){u64 g=~(q[j+h]|x1[j+h]|x2[j+h]); while(g){sv.push_back((j+h)*64+__builtin_ctzll(g));g&=g-1;}} j+=8; continue; }
        u64 g=~(q[j]|x1[j]|x2[j]); if(j==w0)g&=~((2ull<<(i&63))-1); if(j==NW-1)g&=tail; while(g){sv.push_back(j*64+__builtin_ctzll(g));g&=g-1;} j++; }
      n5+=sv.size();
      for(size_t x=0;x<sv.size();x++)for(size_t y=x+1;y<sv.size();y++)if(dis(wk[sv[x]].e,wk[sv[y]].e)){
        n6++; Week P[6]={R[0],R[1],R[2],toWeek(wk[i]),toWeek(wk[sv[x]]),toWeek(wk[sv[y]])};
        u32 g[24]; for(int p=0;p<24;p++)g[p]=0; for(int p=0;p<24;p++)for(int r=p+1;r<24;r++){bool m=0;for(int k=0;k<6;k++)m|=P[k][p]==P[k][r]; if(!m){g[p]|=1u<<r;g[r]|=1u<<p;}} for(int p=0;p<24;p++)REQ(__builtin_popcount(g[p])==5);
        bool o3=oneTri(g,(1u<<24)-1); if(o3){nt1++; if(triPart(g,(1u<<24)-1,0)){nt2++; fprintf(cl2,"%ld",idx);for(auto&w:P){fputc(' ',cl2);for(int p=0;p<24;p++)fputc('0'+w[p],cl2);}fputc('\n',cl2);fflush(cl2);}}
        bool k4=k4fac(g,(1u<<24)-1); nk+=k4; fprintf(p6,"%ld %d %d %d",idx,aut,o3,k4); for(int k=3;k<6;k++){fputc(' ',p6);for(int p=0;p<24;p++)fputc('0'+P[k][p],p6);}fputc('\n',p6);
        for(size_t u=y+1;u<sv.size();u++)if(dis(wk[sv[x]].e,wk[sv[u]].e)&&dis(wk[sv[y]].e,wk[sv[u]].e)){ REQ(k4); n7++; Week W7=toWeek(wk[sv[u]]); fprintf(sev,"%ld %d",idx,aut);for(auto&w:P){fputc(' ',sev);for(int p=0;p<24;p++)fputc('0'+w[p],sev);}fputc(' ',sev);for(int p=0;p<24;p++)fputc('0'+W7[p],sev);fputc('\n',sev);}
      } }
    // each 7-packing over R contains 4 six-week packings over R whose leave has a K4-factor
    // (a six-week packing may extend to more than one, so nk<=4*n7, and nk>0 iff n7>0)
    REQ((nk>0)==(n7>0) && nk<=4*n7);
    fflush(sev);
    fprintf(res,"%ld %d %d%d%d %d %llu %llu %llu %llu %llu %llu",idx,aut,t,a,b,n,n5,n6,n7,nt1,nt2,nk); fputc('\n',res); if(proc%50==0){fflush(p6);fflush(res);}
  }
  fprintf(stderr,"shard %d done; %ld triples %.1fs\n",sh,proc,std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count());
  fclose(res);fclose(sev);fclose(cl2);fclose(p6);
}

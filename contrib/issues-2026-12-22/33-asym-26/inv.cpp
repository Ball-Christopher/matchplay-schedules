// Completes the starting cases of seeds.py: all foursome sets (4-GDDs of type 2^(v/2)) with a symmetry of order two.
// An option is an orbit {B, B'} of foursomes; each couple orbit must be covered once. Exact cover on bitmasks, fewest options first.
// Live options are a bitset; clash tables are built once per case. inv_slow.cpp is the plain version it was checked against.
// usage: inv cases.txt out.txt [part parts] | inv cases.txt est probes      out: one line of foursomes per solution
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <chrono>
#include <arm_neon.h>
using namespace std;
typedef uint64_t u64;
struct O{u64 w[3];u64 id;};
struct B4{uint8_t p[4];};
static int V,F,n,NI,orb[40][40];static vector<B4> bl;static u64 ALL[3];static long nodes=0,sols=0;static FILE*out;
static inline int sw(int p){return p<2*n?p^1:p;}
static inline void set1(u64*m,int i){m[i>>6]|=1ULL<<(i&63);}
static O mk(const int*b,int k){O o{};for(int i=0;i<k;i++)for(int j=0;j<i;j++)set1(o.w,orb[b[i]][b[j]]);return o;}
static inline int pick(const O*L,int k,const u64*u,int&cnt){
  u64 p[5][3]={},ov[3]={};
  for(int i=0;i<k;i++)for(int t=0;t<3;t++){u64 c=L[i].w[t],d;for(int b=0;b<5;b++){d=p[b][t]&c;p[b][t]^=c;c=d;}ov[t]|=c;}
  u64 c[3],any=0;for(int t=0;t<3;t++){c[t]=ALL[t]&~u[t]&~ov[t];any|=c[t];}
  if(!any)for(int t=0;t<3;t++)c[t]=ALL[t]&~u[t];          // every open item has 32 or more options; any choice is sound
  int val=0;for(int b=4;b>=0;b--){u64 z[3],a=0;for(int t=0;t<3;t++){z[t]=c[t]&~p[b][t];a|=z[t];}if(a)memcpy(c,z,24);else val|=1<<b;}
  cnt=any?val:32;for(int t=0;t<3;t++)if(c[t])return 64*t+__builtin_ctzll(c[t]);return -1;}
static vector<int> pre,cho;
static void emit(){sols++;for(int x:pre)fprintf(out,"%d ",x);for(int i:cho){auto&b=bl[i].p;for(int x:b)fprintf(out,"%d ",x);}fputc('\n',out);}
typedef uint64x2_t Q2;typedef vector<u64> BV;
static int BW;static vector<O> OP;static BV CM,CL;           // CM[i]: options that don't clash with option i; CL[t]: options covering item t
static u64 lv[40][128];
static void dfs(int d,const u64*u){nodes++;const u64*X=lv[d];
  if(u[0]==ALL[0]&&u[1]==ALL[1]&&u[2]==ALL[2]){emit();return;}
  Q2 z=vdupq_n_u64(0),p0=z,p1=z,p2=z,p3=z,p4=z,ov=z,q0=z,q1=z,q2=z,q3=z,q4=z,ow=z;const O*L=OP.data();
  for(int t=0;t<BW;t++)for(u64 m=X[t];m;m&=m-1){const O&o=L[64*t+__builtin_ctzll(m)];Q2 x=vld1q_u64(o.w),y=vld1q_u64(o.w+2),c;
    c=vandq_u64(p0,x);p0=veorq_u64(p0,x);x=vandq_u64(p1,c);p1=veorq_u64(p1,c);c=vandq_u64(p2,x);p2=veorq_u64(p2,x);x=vandq_u64(p3,c);p3=veorq_u64(p3,c);c=vandq_u64(p4,x);p4=veorq_u64(p4,x);ov=vorrq_u64(ov,c);
    c=vandq_u64(q0,y);q0=veorq_u64(q0,y);y=vandq_u64(q1,c);q1=veorq_u64(q1,c);c=vandq_u64(q2,y);q2=veorq_u64(q2,y);y=vandq_u64(q3,c);q3=veorq_u64(q3,c);c=vandq_u64(q4,y);q4=veorq_u64(q4,y);ow=vorrq_u64(ow,c);}
  u64 p[5][4],o[4];vst1q_u64(p[0],p0);vst1q_u64(p[1],p1);vst1q_u64(p[2],p2);vst1q_u64(p[3],p3);vst1q_u64(p[4],p4);vst1q_u64(p[0]+2,q0);vst1q_u64(p[1]+2,q1);vst1q_u64(p[2]+2,q2);vst1q_u64(p[3]+2,q3);vst1q_u64(p[4]+2,q4);vst1q_u64(o,ov);vst1q_u64(o+2,ow);
  u64 c[3],any=0;for(int t=0;t<3;t++){c[t]=ALL[t]&~u[t]&~o[t];any|=c[t];}
  if(!any)for(int t=0;t<3;t++)c[t]=ALL[t]&~u[t];             // every open item has 32 or more options; any choice is sound
  int val=0;for(int b=4;b>=0;b--){u64 y0=c[0]&~p[b][0],y1=c[1]&~p[b][1],y2=c[2]&~p[b][2];if(y0|y1|y2){c[0]=y0;c[1]=y1;c[2]=y2;}else val|=1<<b;}
  if(any&&!val)return;u64*K=lv[d+1];
  if(any&&val==1){                                            // take every forced orbit at once; two that clash end the branch
    u64 x[3]={u[0],u[1],u[2]};size_t base=cho.size();memcpy(K,X,8*BW);
    for(int t=0;t<3;t++)for(u64 y=c[t];y;y&=y-1){int it=64*t+__builtin_ctzll(y);if(x[t]>>(it&63)&1)continue;
      const u64*C=&CL[it*BW];int f=-1;for(int w=0;w<BW;w++)if(u64 m=K[w]&C[w]){f=64*w+__builtin_ctzll(m);break;}
      if(f<0){cho.resize(base);return;}const O&q=L[f];for(int w=0;w<3;w++)x[w]|=q.w[w];cho.push_back(q.id);const u64*M=&CM[f*BW];for(int w=0;w<BW;w++)K[w]&=M[w];}
    dfs(d+1,x);cho.resize(base);return;}
  int it=c[0]?__builtin_ctzll(c[0]):c[1]?64+__builtin_ctzll(c[1]):128+__builtin_ctzll(c[2]);const u64*C=&CL[it*BW];
  for(int t=0;t<BW;t++)for(u64 m=X[t]&C[t];m;m&=m-1){int f=64*t+__builtin_ctzll(m);const O&q=L[f];const u64*M=&CM[f*BW];for(int w=0;w<BW;w++)K[w]=X[w]&M[w];
    u64 x[3]={u[0]|q.w[0],u[1]|q.w[1],u[2]|q.w[2]};cho.push_back(q.id);dfs(d+1,x);cho.pop_back();}}
static void solve(const vector<O>&A,const u64*u){int k=A.size();BW=(k+63)/64;if(BW>128)exit(6);OP=A;CM.assign((size_t)k*BW,0);CL.assign((size_t)NI*BW,0);
  for(int i=0;i<k;i++){Q2 a=vld1q_u64(A[i].w),b=vcombine_u64(vcreate_u64(A[i].w[2]),vcreate_u64(0));for(int j=0;j<k;j++){Q2 h=vorrq_u64(vandq_u64(vld1q_u64(A[j].w),a),vandq_u64(vld1q_u64(A[j].w+2),b));CM[(size_t)i*BW+(j>>6)]|=(u64)(vmaxvq_u32(vreinterpretq_u32_u64(h))==0)<<(j&63);}
    for(int t=0;t<3;t++)for(u64 y=A[i].w[t];y;y&=y-1)CL[(size_t)(64*t+__builtin_ctzll(y))*BW+(i>>6)]|=1ULL<<(i&63);}
  memset(lv[0],0,sizeof lv[0]);for(int i=0;i<k;i++)lv[0][i>>6]|=1ULL<<(i&63);dfs(0,u);}
static u64 rs=88172645463325252ULL;static u64 rn(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static double probe(vector<O> A,const u64*u0){u64 u[3];memcpy(u,u0,24);double w=1,t=0;vector<O>B;for(;;){t+=w;if(!memcmp(u,ALL,24))return t;int c,it=pick(A.data(),A.size(),u,c);if(!c)return t;
  int r=0;for(auto&o:A)r+=o.w[it>>6]>>(it&63)&1;w*=r;int k=rn()%r;O o{};for(auto&x:A)if(x.w[it>>6]>>(it&63)&1&&!k--){o=x;break;}for(int t=0;t<3;t++)u[t]|=o.w[t];B.clear();for(auto&x:A)if(!((x.w[0]&o.w[0])|(x.w[1]&o.w[1])|(x.w[2]&o.w[2])))B.push_back(x);swap(A,B);}}
int main(int ac,char**av){FILE*f=fopen(av[1],"r");int N;auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(3);return x;};V=rd();F=rd();N=rd();n=(V-F)/2;
  bool es=!strcmp(av[2],"est");int part=0,parts=1;if(!es){out=fopen(av[2],"w");if(ac>4){part=atoi(av[3]);parts=atoi(av[4]);}}
  memset(orb,-1,sizeof orb);for(int a=0;a<V;a++)for(int b=0;b<a;b++)if(orb[a][b]<0){int c=sw(a),d=sw(b);orb[a][b]=orb[b][a]=orb[c][d]=orb[d][c]=NI++;}
  if(NI>192)return 4;for(int i=0;i<NI;i++)set1(ALL,i);vector<O>L;auto add=[&](int a,int b,int c,int d){int q[4]={a,b,c,d};O o=mk(q,4);o.id=bl.size();bl.push_back({{(uint8_t)a,(uint8_t)b,(uint8_t)c,(uint8_t)d}});L.push_back(o);};
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int s=0;s<4;s++){int B=2*b+(s&1),C=2*c+(s>>1);for(int x=2*n;x<V;x++)add(2*a,B,C,x);for(int d=c+1;d<n;d++)for(int e=0;e<2;e++)add(2*a,B,C,2*d+e);}
  auto t0=chrono::steady_clock::now();double tot=0;for(int s=0;s<N;s++){u64 u[3]={};pre.clear();for(int g=0;g<2;g++){int k=rd(),z=g?2:4;for(int i=0;i<k;i++){int b[4];for(int j=0;j<z;j++)b[j]=rd();O o=mk(b,z);for(int t=0;t<3;t++){if(u[t]&o.w[t]){puts("bad case");return 5;}u[t]|=o.w[t];}if(!g)pre.insert(pre.end(),b,b+4);}}
    if(s%parts!=part)continue;vector<O>A;for(auto&o:L)if(!((u[0]&o.w[0])|(u[1]&o.w[1])|(u[2]&o.w[2])))A.push_back(o);if(A.size()>8192)return 6;
    if(es){double z=0;int P=atoi(av[3]);for(int i=0;i<P;i++)z+=probe(A,u);tot+=z/P;}else solve(A,u);}
  double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
  if(es)printf("%s estimated nodes %.3g\n",av[1],tot);else printf("%s part %d/%d cases %d nodes %ld solutions %ld %.0fs COMPLETE\n",av[1],part,parts,N,nodes,sols,el);}

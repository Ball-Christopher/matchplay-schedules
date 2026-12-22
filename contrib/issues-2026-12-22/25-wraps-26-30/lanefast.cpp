// Fast lane annealer for fixed weekly groups. Two doubles may share a lane pair (a wrap); the number of wraps is the minimum the weeks allow.
// Every count change is a table look-up; a swap of two lane pairs touches at most eight bowlers. Reads problems from stdin until it ends:
//   v R n, then per week: count, then groups "k p1..pk" (1-based).
// usage: lanefast T0 T1 steps restarts seed [target [focus 0-256]]   focus = share of moves aimed at a cell that is off   prints one line per problem: index, wraps, best cost, then the lanes (R lines) when best <= target
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <algorithm>
static uint64_t s0,s1;static inline uint64_t rn(){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
static inline int ri(int n){return (int)(((rn()>>32)*(uint64_t)n)>>32);}
int v,R,n,lo,hi,gn[24],gs[24][24],gp[24][24][4];
struct Slot{int8_t g0,g1;uint8_t k;uint8_t p[4];bool dbl;};   // up to four bowlers standing on a lane pair (k = 0: empty)
Slot S[24][16],BS[24][16];static int FOC=0;static int vl[1024],nv;static int16_t vp[64][16];static uint8_t at[24][64];static inline void chk(int p,int L,int c0,int c1){bool a=c0<lo||c0>hi,b=c1<lo||c1>hi;if(a==b)return;if(b){vp[p][L]=nv;vl[nv++]=p<<4|L;}else{int i=vp[p][L],q=vl[--nv];vl[i]=q;vp[q>>4][q&15]=i;}}
alignas(64) int8_t up[64][16],dn[64][16];int8_t cnt[64][16],U[24],D[24];
static inline int moveOut(const Slot&a,int L,int M){int e=0;for(int i=0;i<a.k;i++)e+=dn[a.p[i]][L]+up[a.p[i]][M];return e;}
static inline void shift(int w,const Slot&a,int L,int M){for(int i=0;i<a.k;i++){int p=a.p[i];at[w][p]=M;int c=--cnt[p][L];chk(p,L,c+1,c);chk(p,M,cnt[p][M],cnt[p][M]+1);up[p][L]=U[c];dn[p][L]=D[c];c=++cnt[p][M];up[p][M]=U[c];dn[p][M]=D[c];}}
static void fill(Slot&a,int w){a.k=0;a.dbl=true;if(a.g0<0&&a.g1>=0){a.g0=a.g1;a.g1=-1;}for(int g:{a.g0,a.g1})if(g>=0){for(int i=0;i<gs[w][g];i++)a.p[a.k++]=gp[w][g][i];if(gs[w][g]>2)a.dbl=false;}}
int main(int c,char**a){double T0=atof(a[1]),T1=atof(a[2]);long N=(long)atof(a[3]);int RS=atoi(a[4]);uint64_t seed=atol(a[5]);int tgt=c>6?atoi(a[6]):0;FOC=c>7?atoi(a[7]):0;
  s0=seed*0x9E3779B97F4A7C15ULL+3;s1=s0^88172645463325252ULL;for(int i=0;i<30;i++)rn();
  for(int pb=0;scanf("%d%d%d",&v,&R,&n)==3;pb++){
    for(int w=0;w<R;w++){scanf("%d",&gn[w]);for(int g=0;g<gn[w];g++){scanf("%d",&gs[w][g]);for(int i=0;i<gs[w][g];i++){scanf("%d",&gp[w][g][i]);gp[w][g][i]--;}}}
    lo=R/n;hi=(R+n-1)/n;auto pen=[&](int x){return x<lo?lo-x:x>hi?x-hi:0;};for(int x=0;x<24;x++){U[x]=pen(x+1)-pen(x);D[x]=x?pen(x-1)-pen(x):99;}
    int wr=0,best=9999;double sum=0;int nr=0;bool ok=true;bool two[24];
    for(int r=0;r<RS&&best>0&&ok;r++){memset(cnt,0,sizeof cnt);wr=0;
      for(int w=0;w<R;w++){int ex=std::max(0,gn[w]-n),L=0,h=-1,nd=0;wr+=ex;int o[24];for(int i=0;i<gn[w];i++)o[i]=i;for(int i=gn[w]-1;i>0;i--)std::swap(o[i],o[ri(i+1)]);
        for(int x=0;x<n;x++)S[w][x]={-1,-1,0,{0},true};
        for(int i=0;i<gn[w];i++)if(gs[w][o[i]]>2&&L<n)S[w][L++].g0=o[i];
        for(int i=0;i<gn[w];i++)if(gs[w][o[i]]==2){nd++;if(h>=0){S[w][h].g1=o[i];h=-1;continue;}if(L>=n){ok=false;break;}S[w][L].g0=o[i];if(ex){ex--;h=L;}L++;}
        if(h>=0||ex)ok=false;two[w]=nd>2&&gn[w]>n;for(int x=0;x<n;x++){fill(S[w][x],w);for(int i=0;i<S[w][x].k;i++)cnt[S[w][x].p[i]][x]++;}
        for(int x=n-1;x>0;x--){int y=ri(x+1);if(x!=y){Slot A=S[w][x],B=S[w][y];for(int i=0;i<A.k;i++)cnt[A.p[i]][x]--,cnt[A.p[i]][y]++;for(int i=0;i<B.k;i++)cnt[B.p[i]][y]--,cnt[B.p[i]][x]++;std::swap(S[w][x],S[w][y]);}}}
      if(!ok)break;int E=0;nv=0;for(int w=0;w<R;w++)for(int x=0;x<n;x++)for(int i=0;i<S[w][x].k;i++)at[w][S[w][x].p[i]]=x;for(int p=0;p<v;p++)for(int L=0;L<n;L++){chk(p,L,lo,cnt[p][L]);E+=pen(cnt[p][L]);up[p][L]=U[cnt[p][L]];dn[p][L]=D[cnt[p][L]];}
      int rb=E;double T=T0,al=pow(T1/T0,2000./N);uint64_t th[12];
      for(long it=0;it<N;it++){if(it%2000==0){for(int d=0;d<12;d++)th[d]=(uint64_t)(exp(-d/T)*4294967295.);T*=al;}
        uint64_t z=rn();int w=(z&0xffff)*R>>16,L=(z>>16&0xffff)*n>>16,M=(z>>32&0xffff)*n>>16;
        if((z>>50&255)<FOC&&nv){int q=vl[ri(nv)],p=q>>4;L=q&15;if(cnt[p][L]<lo){M=at[w][p];}else{int k=0;while(at[w][p]!=L&&k++<40)w=ri(R);if(at[w][p]!=L)continue;}}
        if(L==M)continue;Slot&A=S[w][L],&B=S[w][M];
        if(two[w]&&(z>>48&1)&&A.dbl&&B.dbl&&A.g0>=0&&B.g0>=0&&(A.g1>=0)!=(B.g1>=0)){ // exchange one double of a wrapped pair with the single double
          Slot P=A,Q=B;bool sw=B.g1>=0;Slot&F=sw?Q:P,&H=sw?P:Q;(z>>49&1?std::swap(F.g1,H.g0):std::swap(F.g0,H.g0));fill(P,w);fill(Q,w);
          int e0=0;auto rm=[&](const Slot&x,int l,int d){int e=0;for(int i=0;i<x.k;i++){int p=x.p[i];if(d>0)at[w][p]=l;chk(p,l,cnt[p][l],cnt[p][l]+d);e-=pen(cnt[p][l]);cnt[p][l]+=d;e+=pen(cnt[p][l]);up[p][l]=U[cnt[p][l]];dn[p][l]=D[cnt[p][l]];}return e;};
          e0=rm(A,L,-1)+rm(B,M,-1)+rm(P,L,1)+rm(Q,M,1);
          if(e0<=0||(e0<12&&(rn()>>32)<th[e0])){E+=e0;A=P;B=Q;}else{rm(P,L,-1);rm(Q,M,-1);rm(A,L,1);rm(B,M,1);}}
        else{int e=moveOut(A,L,M)+moveOut(B,M,L);if(e>0&&(e>11||(rn()>>32)>=th[e]))continue;shift(w,A,L,M);shift(w,B,M,L);std::swap(A,B);E+=e;}
        if(E<rb)rb=E;if(E<best){best=E;memcpy(BS,S,sizeof S);if(!E)break;}}sum+=rb;nr++;}
    printf("%d wraps %d best %d mean %.2f\n",pb,ok?wr:-1,ok?best:99,nr?sum/nr:99.);
    if(ok&&best<=tgt)for(int w=0;w<R;w++){for(int g=0;g<gn[w];g++)for(int L=0;L<n;L++)if(BS[w][L].g0==g||BS[w][L].g1==g)printf("%d ",L);puts("");}
    fflush(stdout);}
}

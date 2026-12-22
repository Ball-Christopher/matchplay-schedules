// Complete search of a job from jobs.py: seat the swapped couples one at a time, each by its whole season ("route").
// Two couples must score exactly twice, once in each of the two ways their members can face each other: an equation mod 2
// in one unknown per couple and week. route JOBINDEX|-1 [seconds a job] ; EST=n : n random dives instead (size of the tree)
#include "routes37.h"
#include <random>
Job J;vector<Opt>O[16];int nP,nB,nW,NS;vector<char>ok_[17];int S1;           // ok_[w][state]: weeks w.. can still complete the state
struct Rt{u8 p[16];u128 S,D;}; // places; places used, places used twice
size_t MAXLIST=12000000; // routes held at once: 48 bytes each
double secs=1e18,T0;u64 nodes,leaves,lv[24],tests;bool stop_;int cap_[128];u8 occ[24][128];const Rt*sel[24];u128 A1[24],A2[24];int prevSame[128],PW[128],PB[128];bool samew_[16];
static inline int meet(int j,const Rt&r){return pc(A1[j]&r.S)+pc(A2[j]&r.S)+pc(A1[j]&r.D)+pc(A2[j]&r.D);}
static void nbr(const Rt&r,u128&a,u128&b){a=b=0;for(int i=0;i<NS;i++){int p=r.p[i];b|=J.N2[p]|(a&J.N1[p]);a|=J.N1[p];}}
struct Lin{int n;u64 q[256][3];u8 rh[256];short pv[256];};
static void lcp(Lin&d,const Lin&s){d.n=s.n;memcpy(d.q,s.q,24*s.n);memcpy(d.rh,s.rh,s.n);memcpy(d.pv,s.pv,2*s.n);}
static bool addrow(Lin&L,u64*a,int r){for(int i=0;i<L.n;i++){int p=L.pv[i];if(a[p>>6]>>(p&63)&1){a[0]^=L.q[i][0];a[1]^=L.q[i][1];a[2]^=L.q[i][2];r^=L.rh[i];}}
  for(int t=0;t<3;t++)if(a[t]){int p=64*t+__builtin_ctzll(a[t]);memcpy(L.q[L.n],a,24);L.rh[L.n]=r;L.pv[L.n++]=p;return true;}return !r;}
int slotw[16],slotx[16]; // week and side of each slot
static bool addcouple(Lin&L,int k){const Rt&r=*sel[k];for(int j=0;j<k;j++){const Rt&s=*sel[j];int c=0,x=0;u64 a[3]={0,0,0};bool two=false;
    for(int i=0;i<NS;i++){u128 n=J.N1[r.p[i]];if(!(n&s.S))continue;int w=slotw[i];for(int z=i-slotx[i];z<NS&&slotw[z]==w;z++){int v=J.X[r.p[i]][s.p[z]];if(v==2)two=true;if(v==1){c++;x^=slotx[i]^slotx[z];int e=k*nW+w;a[e>>6]^=1ull<<(e&63);e=j*nW+w;a[e>>6]^=1ull<<(e&63);}}}
    if(two)continue;if(c!=2){puts("internal error");exit(4);}if(!addrow(L,a,1^x))return false;}return true;}
static inline bool fits(const Rt&r){for(int i=0;i<NS;i++)if(!cap_[r.p[i]])return false;if(r.D)for(int i=1;i<NS;i++)if(r.p[i]==r.p[i-1]&&cap_[r.p[i]]<2)return false;return true;}
static inline void put(int k,const Rt&r,int s){sel[k]=&r;for(int i=0;i<NS;i++){cap_[r.p[i]]-=s;occ[k][r.p[i]]+=s;}if(s>0)nbr(r,A1[k],A2[k]);}
// blocks alike so far in a week: a route must use the first of them first. The block being filled (fb) is left out of the order.
static bool canon(const Rt&r,int k,int fb){for(int i=0;i<NS;i++){int b=PB[r.p[i]];if(b==fb||prevSame[b]<0)continue;int c=prevSame[b];if(c==fb)c=prevSame[c];if(c<0)continue;
    int o=J.b0[b]-J.b0[c],n=J.b1[b]-J.b0[b];bool eq=true;for(int j=0;j<k&&eq;j++)for(int z=0;z<n;z++)if(occ[j][J.b0[c]+z]!=occ[j][J.b0[c]+z+o]){eq=false;break;}if(!eq)continue;
    int uc[4]={0},ub[4]={0};for(int z=0;z<NS;z++){if(PB[r.p[z]]==c)uc[r.p[z]-J.b0[c]]++;if(PB[r.p[z]]==b)ub[r.p[z]-J.b0[b]]++;}for(int z=0;z<n;z++){if(uc[z]>ub[z])break;if(uc[z]<ub[z])return false;}}return true;}
static bool canonw(const Rt&r,int fw){int last=-1;for(int w=0;w<nW;w++){if(w==fw)continue;if(last>=0&&J.samew(last,w)){int o=J.b0[J.wb0[w]]-J.b0[J.wb0[last]];int i=0,j=0;while(slotw[i]!=last)i++;while(slotw[j]!=w)j++;
      for(int z=0;z<(J.fix[w]?1:2);z++){int x=r.p[i+z]+o,y=r.p[j+z];if(x<y)break;if(x>y)return false;}}last=w;}return true;}
// all routes that agree with the k couples seated; sink returns false to stop
template<class T>struct Gen{int k;T&sink;u64 vis=0;Rt r;int m[24];void go(int w,int s,int slot){if((++vis&0xfffff)==0&&(clock()-T0)/CLOCKS_PER_SEC>secs)stop_=true;if(stop_)return;if(w==nW){for(int j=0;j<k;j++)if(m[j]!=2)return;r.S=r.D=0;for(int i=0;i<NS;i++){u128 b=(u128)1<<r.p[i];r.D|=r.S&b;r.S|=b;}sink(r);return;}
    for(auto&x:O[w]){if((x.st&s)||!ok_[w+1][s|x.st]||!cap_[x.p])continue;if(x.q!=255&&(!cap_[x.q]||(x.p==x.q&&cap_[x.p]<2)))continue;int d[24];bool good=true;int left=nW-w-1;
      for(int j=0;j<k;j++){d[j]=(A1[j]>>x.p&1)+(A2[j]>>x.p&1);if(x.q!=255)d[j]+=(A1[j]>>x.q&1)+(A2[j]>>x.q&1);if(m[j]+d[j]>2||m[j]+d[j]+2*left<2){good=false;break;}}if(!good)continue;
      for(int j=0;j<k;j++)m[j]+=d[j];r.p[slot]=x.p;if(x.q!=255)r.p[slot+1]=x.q;go(w+1,s|x.st,slot+(x.q!=255?2:1));for(int j=0;j<k;j++)m[j]-=d[j];}}};
template<class T>void generate(int k,T&&sink){Gen<T>g{k,sink};memset(g.m,0,sizeof g.m);memset(g.r.p,0,16);g.go(0,0,0);}
void leaf(){leaves++;if(leaves<=20){printf("LEAF %s",J.id);for(int i=0;i<J.s;i++){printf(" |");for(int z=0;z<NS;z++)printf(" %d",sel[i]->p[z]);}puts("");fflush(stdout);}}
static inline bool late(){if((clock()-T0)/CLOCKS_PER_SEC>secs)stop_=true;return stop_;}
struct Loc{int n,W;vector<Rt>r;vector<u64>g,bk;};int MATRIX=4096;
void ldfs(int k,Loc&L,const u64*cand,const Lin&lin){nodes++;lv[k]++;if((nodes&0xfff)==0)late();if(stop_)return;if(k==J.s){leaf();return;}
  int W=L.W,bp=-1,bc=1<<30;for(int p=0;p<nP;p++)if(cap_[p]>0){int c=0;const u64*q=&L.bk[(size_t)p*W];for(int w=0;w<W;w++)c+=__builtin_popcountll(cand[w]&q[w]);if(c<bc){bc=c;bp=p;if(!c)return;}}
  u64 cur[W],n[W];memcpy(cur,cand,8*W);const u64*bq=&L.bk[(size_t)bp*W];
  for(int w=0;w<W;w++){u64 m=cand[w]&bq[w];while(m){int j=w*64+__builtin_ctzll(m);m&=m-1;const Rt&r=L.r[j];if(!canon(r,k,PB[bp]))continue;cur[w]&=~(1ull<<(j&63));Lin l2;lcp(l2,lin);put(k,r,1);
      if(addcouple(l2,k)){const u64*gq=&L.g[(size_t)j*W];for(int z=0;z<W;z++)n[z]=cur[z]&gq[z];
        for(int i=0;i<NS;i++){int p=r.p[i];if(!cap_[p]){const u64*q=&L.bk[(size_t)p*W];for(int z=0;z<W;z++)n[z]&=~q[z];}else if(cap_[p]==1&&J.P[p].inv==0&&!J.fix[PW[p]]&&!(J.N1[p]>>p&1))for(int z=0;z<W;z++)for(u64 y=n[z];y;y&=y-1){int t=z*64+__builtin_ctzll(y);if(L.r[t].D>>p&1)n[z]&=~(1ull<<(t&63));}}
        ldfs(k+1,L,n,l2);}
      put(k,r,-1);if(stop_)return;}}}
int pick(const vector<Rt>&c,vector<int>&ct){ct.assign(nP,0);for(auto&r:c)for(int i=0;i<NS;i++)if(!i||r.p[i]!=r.p[i-1])ct[r.p[i]]++;int b=-1;for(int p=0;p<nP;p++)if(cap_[p]>0&&(b<0||ct[p]<ct[b]))b=p;return b;}
u64 maxl=0;const size_t SHORT=2000000;
void enter(int k,vector<Rt>&c,const Lin&lin){maxl=max(maxl,(u64)c.size());if((int)c.size()<=MATRIX||k>=J.s){Loc L;L.n=c.size();if(!L.n&&k<J.s){nodes++;lv[k]++;return;}L.W=max(1,(L.n+63)/64);L.r.swap(c);int W=L.W;L.g.assign((size_t)L.n*W,0);L.bk.assign((size_t)nP*W,0);
    for(int i=0;i<L.n;i++){for(int z=0;z<NS;z++)L.bk[(size_t)L.r[i].p[z]*W+(i>>6)]|=1ull<<(i&63);u128 a,b;nbr(L.r[i],a,b);for(int j=0;j<=i;j++){const Rt&r=L.r[j];if(pc(a&r.S)+pc(b&r.S)+pc(a&r.D)+pc(b&r.D)==2){L.g[(size_t)i*W+(j>>6)]|=1ull<<(j&63);L.g[(size_t)j*W+(i>>6)]|=1ull<<(i&63);}}}
    vector<u64>all(W,~0ull);if(L.n%64)all[W-1]=(1ull<<(L.n%64))-1;ldfs(k,L,all.data(),lin);return;}
  nodes++;lv[k]++;if(late())return;vector<int>ct;int bp=pick(c,ct);if(!ct[bp])return;vector<char>gone(c.size(),0);vector<Rt>n;
  for(size_t i=0;i<c.size();i++){const Rt r=c[i];if(!(r.S>>bp&1)||!canon(r,k,PB[bp])||(k==0&&!canonw(r,PW[bp])))continue;gone[i]=1;Lin l2;lcp(l2,lin);put(k,r,1);if(addcouple(l2,k)){n.clear();for(size_t j=0;j<c.size();j++)if(!gone[j]&&meet(k,c[j])==2&&fits(c[j]))n.push_back(c[j]);enter(k+1,n,l2);}put(k,r,-1);if(stop_)return;}}
void setup(){nP=J.P.size();nB=J.b0.size();nW=J.nw;options(J,O);int S=1<<(J.f+3);ok_[nW].assign(S,0);ok_[nW][J.all]=1;for(int w=nW-1;w>=0;w--){ok_[w].assign(S,0);for(int s=0;s<S;s++)for(auto&x:O[w])if(!(x.st&s)&&ok_[w+1][s|x.st]){ok_[w][s]=1;break;}}
  NS=0;for(int w=0;w<nW;w++)for(int x=0;x<(J.fix[w]?1:2);x++){slotw[NS]=w;slotx[NS++]=x;}for(int p=0;p<nP;p++){PW[p]=J.P[p].w;PB[p]=J.P[p].b;cap_[p]=J.P[p].cap;}memset(occ,0,sizeof occ);
  for(int b=0;b<nB;b++){prevSame[b]=-1;for(int a=b-1;a>=0&&prevSame[b]<0;a--)if(J.sameb(a,b))prevSame[b]=a;}nodes=leaves=maxl=0;stop_=false;memset(lv,0,sizeof lv);T0=clock();}
int main(int c,char**v){int want=atoi(v[1]);if(c>2)secs=atof(v[2]);if(getenv("MATRIX"))MATRIX=atoi(getenv("MATRIX"));int est=getenv("EST")?atoi(getenv("EST")):0,ix=0;mt19937_64 rng(getenv("SEED")?atoi(getenv("SEED")):1);
  while(J.read(stdin)){if(ix++!=want&&want>=0)continue;setup();
    if(!est){Lin L;L.n=0;vector<Rt>l;size_t n0=0;int K=0;static Rt kr[24];
      if(getenv("KNOWN")){FILE*q=fopen(getenv("KNOWN"),"r");K=atoi(getenv("K"));for(int a=0;a<K;a++){Rt&r=kr[a];memset(r.p,0,16);for(int i=0;i<NS;i++){int y;if(fscanf(q,"%d",&y)!=1)return 1;r.p[i]=y;}
          // the known route must be one that the options allow, then it is seated before anything is generated
          int st=0;bool in=true;for(int w=0,i=0;w<nW;w++){bool f=false;for(auto&x:O[w])if(x.p==r.p[i]&&(J.fix[w]||x.q==r.p[i+1])&&!(x.st&st)){st|=x.st;f=true;break;}in&=f;i+=J.fix[w]?1:2;}if(!in||st!=J.all){puts("KNOWN route not generated");return 1;}
          r.S=r.D=0;for(int i=0;i<NS;i++){u128 b=(u128)1<<r.p[i];r.D|=r.S&b;r.S|=b;}for(int j=0;j<a;j++)if(meet(j,r)!=2){puts("KNOWN meetings differ");return 1;}if(!fits(r)){puts("KNOWN capacity");return 1;}put(a,r,1);if(!addcouple(L,a)){puts("KNOWN equations");return 1;}}}
      generate(K,[&](const Rt&){n0++;}); // count before storing anything
      if(stop_||n0>MAXLIST){printf("job %d %s NOT RUN: %s%zu routes, at most %zu can be held\n",ix-1,J.id,stop_?"time ran out after ":"",n0,MAXLIST);fflush(stdout);continue;}
      l.reserve(n0);generate(K,[&](const Rt&r){l.push_back(r);});if(K)printf("  %d couples from the known draw, %zu routes left\n",K,n0);
      enter(K,l,L);
      printf("job %d %s %s routes %zu nodes %llu leaves %llu maxlist %llu sec %.1f levels",ix-1,J.id,stop_?"STOPPED":"COMPLETE",n0,nodes,leaves,maxl,(clock()-T0)/CLOCKS_PER_SEC);for(int i=0;i<=J.s;i++)printf(" %llu",lv[i]);puts("");fflush(stdout);continue;}
    // random dives (Knuth). First couple: through the place with fewest routes, found by counting
    size_t n0=0;vector<int>ct(nP,0);generate(0,[&](const Rt&r){n0++;for(int i=0;i<NS;i++)if(!i||r.p[i]!=r.p[i-1])ct[r.p[i]]++;});int bp=0;for(int p=0;p<nP;p++)if(ct[p]<ct[bp])bp=p;
    vector<Rt>first;generate(0,[&](const Rt&r){if((r.S>>bp&1)&&canon(r,0,PB[bp])&&canonw(r,PW[bp]))first.push_back(r);});printf("job %d %s routes %zu first %zu",ix-1,J.id,n0,first.size());fflush(stdout);
    vector<double>sum(J.s+1,0),sq(J.s+1,0);vector<double>list(J.s+1,0);vector<int>rch(J.s+1,0);
    for(int t=0;t<est;t++){double w=first.size();vector<Rt>cur;Rt chosen[24];Lin L;L.n=0;int k=0;chosen[0]=first[rng()%first.size()];put(0,chosen[0],1);sum[1]+=w;sq[1]+=w*w;rch[1]++;bool ok=addcouple(L,0);k=1;
      // long lists are never stored: count, sample and go one couple deeper until what is left is short
      vector<pair<int,Rt>>ex;auto allowed=[&](const Rt&r){for(size_t e=0;e<ex.size();e++)if((r.S>>ex[e].first&1)&&memcmp(r.p,ex[e].second.p,16)<=0&&canon(r,e+1,PB[ex[e].first]))return false;return true;};
      while(ok&&k<J.s){size_t n=0;vector<int>ct(nP,0);generate(k,[&](const Rt&r){if(!allowed(r))return;n++;for(int i=0;i<NS;i++)if(!i||r.p[i]!=r.p[i-1])ct[r.p[i]]++;});if(n<=SHORT){cur.reserve(n);generate(k,[&](const Rt&r){if(allowed(r))cur.push_back(r);});break;}
        list[k]+=n;int bp=-1;for(int p=0;p<nP;p++)if(cap_[p]>0&&(bp<0||ct[p]<ct[bp]))bp=p;if(!ct[bp]){ok=false;break;}
        size_t m=0;vector<Rt>smp;generate(k,[&](const Rt&r){if(!(r.S>>bp&1)||!canon(r,k,PB[bp])||!allowed(r))return;m++;if(smp.size()<200)smp.push_back(r);else{size_t z=rng()%m;if(z<200)smp[z]=r;}});
        shuffle(smp.begin(),smp.end(),rng);int good=-1,ng=0;for(size_t z=0;z<smp.size();z++){Lin l2;lcp(l2,L);put(k,smp[z],1);bool g=addcouple(l2,k);put(k,smp[z],-1);if(g){ng++;if(good<0)good=z;}}
        if(good<0){ok=false;break;}w*=(double)m*ng/smp.size();chosen[k]=smp[good];put(k,chosen[k],1);addcouple(L,k);ex.push_back({bp,chosen[k]});k++;sum[k]+=w;sq[k]+=w*w;rch[k]++;}
      while(ok&&k<J.s&&cur.size()){list[k]+=cur.size();vector<int>ct;int bp=pick(cur,ct);if(!ct[bp])break;vector<int>id;for(size_t i=0;i<cur.size();i++)if((cur[i].S>>bp&1)&&canon(cur[i],k,PB[bp]))id.push_back(i);if(id.empty())break;
        // couples earlier in the order are dropped as in the real search
        // children that fail the equations are leaves of the tree: sample only among the good ones, by trying in random order
        shuffle(id.begin(),id.end(),rng);int tries=0,good=-1;int lim=min((int)id.size(),200);int ng=0;for(int z=0;z<lim;z++){Lin l2;lcp(l2,L);chosen[k]=cur[id[z]];put(k,chosen[k],1);bool g=addcouple(l2,k);put(k,chosen[k],-1);tries++;if(g){ng++;if(good<0)good=z;}}
        if(good<0)break;w*=(double)id.size()*ng/lim;int gi=id[good];chosen[k]=cur[gi];Rt ch=chosen[k];put(k,chosen[k],1);addcouple(L,k);vector<Rt>n;for(size_t i=0;i<cur.size();i++){if((cur[i].S>>bp&1)&&(int)i<=gi&&canon(cur[i],k,PB[bp]))continue;if(meet(k,cur[i])==2&&fits(cur[i]))n.push_back(cur[i]);}cur.swap(n);k++;sum[k]+=w;sq[k]+=w*w;rch[k]++;}
      while(k>0){k--;put(k,chosen[k],-1);}}
    printf(" sec %.0f\n",(clock()-T0)/CLOCKS_PER_SEC);for(int k=1;k<=J.s;k++)if(rch[k])printf("  %2d couples: nodes %.2e (+- %.0f%%), reached %d of %d, routes left %.0f\n",k,sum[k]/est,100*sqrt(max(0.,sq[k]/est-pow(sum[k]/est,2))/est)/(sum[k]/est),rch[k],est,rch[k]?list[k]/rch[k]:0);fflush(stdout);}}

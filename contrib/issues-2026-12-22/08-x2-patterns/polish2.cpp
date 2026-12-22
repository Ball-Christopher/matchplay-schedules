// General schedule polisher. Moves: swap cells within a week, swap weeks inside a block (same round), optionally relabel bowlers within a round.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <array>
#include <string>
#include <random>
#include <thread>
#include <mutex>
#include <chrono>
#include <map>
#include <algorithm>
using namespace std; typedef vector<int> V;
struct P{char id[80];int n,vac,L,W;V bl,rd,pin;vector<vector<vector<V>>> c;}; // c[w][l][g] = members
struct M{int fin,pat,stay,clash,rep,spread,gap,opp,walk;};
static double wF=40,wP=10,wS=6,wC=80,wR=8,wD=60,wG=15,wO=1.0,wK=0.02; int relabel=0;
struct S{ const P*p; vector<vector<vector<V>>> c; vector<vector<signed char>> at; vector<V> oc; V ow; vector<V> sig; int s0,g0,o0=0; V blen; int nb; vector<double> fc; double glob; 
  void build(){at.assign(p->W,vector<signed char>(p->n+1,-1));for(int w=0;w<p->W;w++)for(int l=0;l<p->L;l++)for(auto&g:c[w][l])for(int x:g)if(x!=p->vac)at[w][x]=l;}
  double lane(int x,M*m=nullptr)const{ int W=p->W,L=p->L;int t[16]={0},q[16]={0};int fin=0,pat=0,st=0,gap=0,wk=0,prev=-1,a=0;
    for(int w=0;w<W;w++){ if(w&&p->bl[w]!=p->bl[w-1]){pat+=ex(q,w-a,L);memset(q,0,sizeof q);a=w;} int l=at[w][x]; if(l>=0){t[l]++;q[l]++;if(prev>=0){if(l==prev)st++;wk+=abs(l-prev);}} prev=l; int lo=99,hi=0;for(int i=0;i<L;i++){lo=min(lo,t[i]);hi=max(hi,t[i]);}gap=max(gap,hi-lo);}
    if(nb>1)pat+=ex(q,W-a,L);else pat=0; fin=ex(t,W,L);
    if(m){m->fin+=fin;m->pat+=pat;m->stay+=st;m->gap=max(m->gap,gap);m->walk+=wk;} return wF*fin+(fin&&wF>0?70:0)+wP*pat+wS*st+wG*max(0,gap-g0)+wK*wk;}
  static int ex(const int*q,int b,int L){int lo=b/L,hi=(b+L-1)/L,e=0,f=0;for(int i=0;i<L;i++){e+=max(0,q[i]-hi);f+=max(0,lo-q[i]);}return e+f;}
  double global(M*m=nullptr)const{ int n=p->n,W=p->W; static thread_local short mt[41][41],ls[41][41],lb[41][41];memset(mt,0,sizeof mt);memset(lb,-1,sizeof lb);for(auto&r:ls)for(short&x:r)x=-9;int clash=0,opp=0,sp=0;vector<unsigned long long> keys;int np=n*(n-1)/2; V hist(W+2,0);hist[0]=0;int lo=0,hi=0; int real=n-(p->vac>0); hist[0]=real*(real-1)/2;
    for(int w=0;w<W;w++){for(auto&cell:c[w])for(auto&g:cell){unsigned long long k=0;int sz=0;for(size_t i=0;i<g.size();i++){if(g[i]==p->vac)continue;k|=1ULL<<g[i];sz++;for(size_t j=i+1;j<g.size();j++){if(g[j]==p->vac)continue;int a=min(g[i],g[j]),b=max(g[i],g[j]);int v=mt[a][b]++;hist[v]--;hist[v+1]++;hi=max(hi,v+1);if(lb[a][b]==p->bl[w])clash++;lb[a][b]=p->bl[w];if(ls[a][b]==w-1)opp++;ls[a][b]=w;}}if(sz>2)keys.push_back(k);}
      while(hist[lo]==0)lo++;sp=max(sp,hi-lo);}
    sort(keys.begin(),keys.end());int rep=0;for(size_t i=1;i<keys.size();i++)rep+=keys[i]==keys[i-1]; (void)np;
    if(m){m->clash=clash;m->rep=rep;m->spread=sp;m->opp=opp;} return (nb>1?wC*clash:0)+wR*rep+wD*max(0,sp-s0)+wO*opp+5.0*max(0,opp-o0);}
  M metrics(){M m;memset(&m,0,sizeof m);for(int x=1;x<=p->n;x++)if(x!=p->vac)lane(x,&m);global(&m);return m;}
  double full(){fc.assign(p->n+1,0);double s=0;for(int x=1;x<=p->n;x++)if(x!=p->vac)s+=fc[x]=lane(x);glob=global();return s+glob;}
};
int main(int a,char**v){ // opt problems seconds_per_problem [relabel] [walkweight] [filter]
  double secs=atof(v[2]); if(a>3)relabel=atoi(v[3]); if(a>4)wK=atof(v[4]); const char*flt=a>5?v[5]:nullptr; if(getenv("WP"))wP=atof(getenv("WP")); if(getenv("WS"))wS=atof(getenv("WS")); if(getenv("WO"))wO=atof(getenv("WO")); if(getenv("WC"))wC=atof(getenv("WC")); if(getenv("WR"))wR=atof(getenv("WR")); if(getenv("WF"))wF=atof(getenv("WF")); int O0=getenv("O0")?atoi(getenv("O0")):-1,SEED=getenv("SEED")?atoi(getenv("SEED")):0; double T0=getenv("T0")?atof(getenv("T0")):12,T1=getenv("T1")?atof(getenv("T1")):0.8; int S0=getenv("S0")?atoi(getenv("S0")):-1,G0=getenv("G0")?atoi(getenv("G0")):-1; bool scr=getenv("SCRAMBLE");
  FILE*f=fopen(v[1],"r");int N;fscanf(f,"%d",&N);
  for(int q=0;q<N;q++){P p;fscanf(f,"%79s%d%d%d%d",p.id,&p.n,&p.vac,&p.L,&p.W);for(V*z:{&p.bl,&p.rd,&p.pin}){z->resize(p.W);for(int&x:*z)fscanf(f,"%d",&x);}p.c.assign(p.W,vector<vector<V>>(p.L));for(auto&w:p.c)for(auto&c:w){int k;fscanf(f,"%d",&k);c.resize(k);for(auto&g:c){int m;fscanf(f,"%d",&m);g.resize(m);for(int&x:g)fscanf(f,"%d",&x);}}
    if(flt){string s=string(",")+flt+",";if(s.find(string(",")+p.id+",")==string::npos)continue;}
    S base;base.p=&p;base.c=p.c;base.nb=p.bl.back()+1;base.ow.resize(p.W);base.oc.assign(p.W,V(p.L));for(int w=0;w<p.W;w++){base.ow[w]=w;for(int l=0;l<p.L;l++)base.oc[w][l]=l;}base.sig.assign(p.rd.back()+1,V(p.n+1));for(auto&z:base.sig)for(int x=0;x<=p.n;x++)z[x]=x; V sg(p.W);{map<V,int> ids;for(int w=0;w<p.W;w++){V k;for(auto&c:p.c[w])for(auto&g:c)k.push_back(g.size());sort(k.begin(),k.end());sg[w]=ids.emplace(k,(int)ids.size()).first->second;}}base.s0=99;base.g0=99;base.build();M m0=base.metrics();base.s0=S0>=0?S0:m0.spread;base.g0=G0>=0?G0:m0.gap;base.o0=O0>=0?O0:m0.opp;double c0=base.full();
    S best=base;double bc=c0;mutex mu;vector<thread> T;auto t0=chrono::steady_clock::now();
    for(int th=0;th<(getenv("NT")?atoi(getenv("NT")):4);th++)T.emplace_back([&,th]{mt19937 g(th*77+q+1000*SEED);uniform_real_distribution<double>U(0,1);int run=0;auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
      vector<V> fw;V freew;for(int w=0;w<p.W;w++)if(!p.pin[w])freew.push_back(w);if(freew.empty())return; V bow;for(int x=1;x<=p.n;x++)bow.push_back(x); int R=p.rd.back()+1;
      double slice=secs/3; while(el()<secs-0.01){S s;{lock_guard<mutex> l(mu);s=(th%4==0||run==0)?base:best;}if(scr&&run==0&&th%2)for(int w:freew)for(int i=p.L-1;i>0;i--){int j=g()%(i+1);swap(s.c[w][i],s.c[w][j]);swap(s.oc[w][i],s.oc[w][j]);}s.build();double cur=s.full();double start=el(),end=min(secs,start+slice);double hot=T0*(run==0?1:0.4)*(0.5+(th%4)*0.4),T=hot;S lb=s;double lc=cur;vector<double> nf(p.n+1);
        for(long it=0;;it++){if(it%256==0){double e=el();if(e>=end)break;T=hot*pow(T1/hot,(e-start)/(end-start));}
          double r=U(g);
          if(r<0.80||p.W<2){int w=freew[g()%freew.size()],l=g()%p.L,m=g()%p.L;if(l==m)continue;auto&A=s.c[w][l];auto&B=s.c[w][m];double d=0;for(int z=0;z<2;z++)for(auto&gr:z?B:A)for(int x:gr)if(x!=p.vac)s.at[w][x]=z?l:m;for(auto*C:{&A,&B})for(auto&gr:*C)for(int x:gr)if(x!=p.vac){nf[x]=s.lane(x);d+=nf[x]-s.fc[x];}
            if(d<=0||U(g)<exp(-d/T)){for(auto*C:{&A,&B})for(auto&gr:*C)for(int x:gr)if(x!=p.vac)s.fc[x]=nf[x];swap(A,B);swap(s.oc[w][l],s.oc[w][m]);cur+=d;}else for(int z=0;z<2;z++)for(auto&gr:z?B:A)for(int x:gr)if(x!=p.vac)s.at[w][x]=z?m:l;}
          else if(r<0.90||!relabel){int w=freew[g()%freew.size()],u=freew[g()%freew.size()];if(w==u||p.bl[w]!=p.bl[u]||p.rd[w]!=p.rd[u]||sg[w]!=sg[u])continue;swap(s.c[w],s.c[u]);swap(s.at[w],s.at[u]);double ng=s.global(),d=ng-s.glob;for(int x:bow)if(x!=p.vac){nf[x]=s.lane(x);d+=nf[x]-s.fc[x];}
            if(d<=0||U(g)<exp(-d/T)){s.fc=nf;s.fc[0]=0;s.glob=ng;cur+=d;swap(s.ow[w],s.ow[u]);swap(s.oc[w],s.oc[u]);}else{swap(s.c[w],s.c[u]);swap(s.at[w],s.at[u]);}}
          else {int x=1+g()%p.n,y=1+g()%p.n;if(x==y||x==p.vac||y==p.vac)continue;int rr=p.rd[freew[g()%freew.size()]];auto sw=[&]{for(int w=0;w<p.W;w++)if(p.rd[w]==rr&&!p.pin[w]){for(auto&c:s.c[w])for(auto&gr:c)for(int&z:gr){if(z==x)z=y;else if(z==y)z=x;}swap(s.at[w][x],s.at[w][y]);}};sw();double ng=s.global(),d=ng-s.glob;nf[x]=s.lane(x);nf[y]=s.lane(y);d+=nf[x]+nf[y]-s.fc[x]-s.fc[y];if(d<=0||U(g)<exp(-d/T)){s.fc[x]=nf[x];s.fc[y]=nf[y];s.glob=ng;cur+=d;for(int&z:s.sig[rr])z=z==x?y:z==y?x:z;}else sw();}
          if(cur<lc-1e-7){lc=cur;if(T<hot*0.5||it%16==0){lb=s;}}
        }
        // recompute best of run end (s) too
        for(S*z:{&lb,&s}){double c=z->full();lock_guard<mutex> l(mu);if(c<bc-1e-9){bc=c;best=*z;}} run++; }});
    for(auto&t:T)t.join(); M m=best.metrics(); auto pr=[&](M&m){printf(" fin=%d pat=%d stay=%d clash=%d rep=%d spread=%d gap=%d opp=%d walk=%d",m.fin,m.pat,m.stay,m.clash,m.rep,m.spread,m.gap,m.opp,m.walk);};
    printf("%s W%d L%d |",p.id,p.W,p.L);pr(m0);printf(" ->");pr(m);puts("");fflush(stdout);
    fprintf(stderr,"{\"id\":\"%s\",\"before\":[%d,%d,%d,%d,%d,%d,%d,%d,%d],\"after\":[%d,%d,%d,%d,%d,%d,%d,%d,%d],\"ow\":[",p.id,m0.fin,m0.pat,m0.stay,m0.clash,m0.rep,m0.spread,m0.gap,m0.opp,m0.walk,m.fin,m.pat,m.stay,m.clash,m.rep,m.spread,m.gap,m.opp,m.walk);
    for(int w=0;w<p.W;w++)fprintf(stderr,"%s%d",w?",":"",best.ow[w]);fputs("],\"oc\":[",stderr);for(int w=0;w<p.W;w++){fputs(w?",[":"[",stderr);for(int l=0;l<p.L;l++)fprintf(stderr,"%s%d",l?",":"",best.oc[w][l]);fputs("]",stderr);}fputs("],\"sig\":[",stderr);for(size_t r=0;r<best.sig.size();r++){fputs(r?",[":"[",stderr);for(int x=0;x<=p.n;x++)fprintf(stderr,"%s%d",x?",":"",best.sig[r][x]);fputs("]",stderr);}fputs("]}\n",stderr);
  }}

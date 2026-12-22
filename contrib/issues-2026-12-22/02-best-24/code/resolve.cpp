// Keep two patterns of a round and search every way to redo the other two from weeks kept by N in which t1 keeps two groups
// (or, with pool 0, from all weeks and pairs kept by N).  usage: resolve designs skip line keep1 keep2 pool seconds maxrep out
#include "fam.hpp"
#include <chrono>
struct C3{uint64_t a,b;int id;};typedef vector<C3> V;static u128 ALL;static inline u128 M(const C3&c){return (u128)c.a|(u128)c.b<<64;}
static void filt(const V&L,u128 bad,V&Q){uint64_t x=(uint64_t)bad,y=(uint64_t)(bad>>64);Q.resize(L.size());size_t k=0;for(auto&c:L){Q[k]=c;k+=!((c.a&x)|(c.b&y));}Q.resize(k);}
static void cnt(const V&L,int*cn){memset(cn,0,78*sizeof(int));for(auto&c:L){uint64_t x=c.a;while(x){cn[__builtin_ctzll(x)]++;x&=x-1;}x=c.b;while(x){cn[64+__builtin_ctzll(x)]++;x&=x-1;}}}
static inline int wgt(u128 m){return 4*pc(m&(((u128)1<<60)-1))+2*pc(m>>60);}
static vector<int> wt;static double tend;static double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}static bool cut;
// every set of pieces of weight w, no class twice, containing 'must'
template<class F>static void cov(const V&L,u128 C,u128 must,int w,vector<int>&st,F&&f){u128 nd=must&~C;if(!w){if(!nd)f(C);return;}if(wgt(nd)>36*w||L.empty())return;if(now()>tend){cut=true;return;}
 int cn[78];cnt(L,cn);int y=-1,b=1<<30;for(u128 t=nd;t;t&=t-1){int k=low(t);if(cn[k]<b){b=cn[k];y=k;}}if(!b)return;if(y<0){ // nothing left to force: any order, avoid doubles by taking increasing ids
   for(auto&p:L)if((st.empty()||true)&&wt[p.id]<=w){V Q;filt(L,M(p),Q);V R;for(auto&q:Q)if(q.id>p.id)R.push_back(q);st.push_back(p.id);cov(R,C|M(p),must,w-wt[p.id],st,f);st.pop_back();}return;}
 V ch;for(auto&p:L)if((M(p)>>y&1)&&wt[p.id]<=w){int in=wgt(M(p)&nd);if(wgt(nd)-in<=36*(w-wt[p.id]))ch.push_back(p);}if(w>=5)fprintf(stderr,"root choices %zu\n",ch.size());long ct=0;for(auto&p:ch){if(w>=5&&++ct%500==0)fprintf(stderr,"%ld ",ct);if(now()>tend){cut=true;return;}V Q;if(w>wt[p.id])filt(L,M(p),Q);st.push_back(p.id);cov(Q,C|M(p),must,w-wt[p.id],st,f);st.pop_back();}}
int main(int c,char**v){FILE*f=fopen(v[1],"r");int skip=atoi(v[2]),ln=atoi(v[3]),k1=atoi(v[4]),k2=atoi(v[5]),pool=atoi(v[6]);tend=now()+atof(v[7]);int mr=atoi(v[8]);FILE*o=fopen(v[9],"a");
 static char buf[4000];for(int i=0;i<=ln;i++)if(!fgets(buf,4000,f))return 1;vector<unsigned> r;for(char*p=strtok(buf," \n");p;p=strtok(0," \n"))r.push_back(strtoul(p,0,10));r.erase(r.begin(),r.begin()+skip);build();ALL=((u128)1<<78)-1;
 vector<Wk> B[4];for(int w=0;w<23;w++){Wk k;for(int g=0;g<6;g++)k[g]=r[6*w+g];B[min(w/6,3)].push_back(k);}auto cs=[&](const vector<Wk>&b){u128 m=0;for(auto&k:b)for(G g:k)m|=clsG(g);return m;};
 V P;for(auto&I:items)wt.push_back(I.w);for(size_t i=0;i<items.size();i++){auto&I=items[i];if(pool){auto&k=I.g[0];if(shiftW(k,1)==k){int q=0;for(G g:k)q+=shiftG(g,1)==g;if(q!=2)continue;}}P.push_back({(uint64_t)I.m,(uint64_t)(I.m>>64),(int)i});}
 u128 Q=(ALL&~cs(B[k1]))|(ALL&~cs(B[k2]));int u[2],n=0;for(int i=3;i>=0;i--)if(i!=k1&&i!=k2)u[n++]=i;int w1=u[0]==3?5:6;double t0=now();long nx=0,nd=0;map<int,long> HR;
 auto wks=[&](const vector<int>&s){vector<Wk> W;for(int i:s)for(auto&k:weeksOf(items[i].w,items[i].g[0]))W.push_back(k);return W;};
 vector<int> st;cov(P,(u128)0,Q,w1,st,[&](u128 C){nx++;u128 need=ALL&~(C&~Q);V R;filt(P,ALL&~need,R);vector<int> s2;auto X=wks(st);cov(R,(u128)0,need,6,s2,[&](u128){nd++;auto Y=wks(s2);vector<Wk> Z[4];Z[k1]=B[k1];Z[k2]=B[k2];Z[u[0]]=X;Z[u[1]]=Y;set<G> s;int rp=0;for(auto&z:Z)for(auto&k:z)for(G g:k)rp+=!s.insert(g).second;HR[rp]++;if(rp<=mr){fprintf(o,"%d 0",rp);for(auto&z:Z)for(auto&k:z)for(G g:k)fprintf(o," %u",g);fputs("\n",o);fflush(o);}});});
 printf("line %d keep %d %d: first patterns %ld rounds %ld %s sec %.0f | repeats",ln,k1,k2,nx,nd,cut?"CUT":"complete",now()-t0);for(auto&h:HR)printf(" %d:%ld",h.first,h.second);puts("");}

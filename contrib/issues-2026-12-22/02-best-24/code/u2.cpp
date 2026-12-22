// Rounds whose patterns are kept by N, with t1 keeping exactly two groups of every week it keeps, and an involution u that
// swaps patterns 1 and 2 (6 weeks each) and keeps patterns 3 (6) and 4 (5).  Random (pattern 3, pattern 4), then every pattern 1.
// usage: u2 utype seed seconds out
#include "fam.hpp"
#include <chrono>
struct C3{uint64_t a,b;int id;};typedef vector<C3> V;static u128 ALL;static inline u128 M(const C3&c){return (u128)c.a|(u128)c.b<<64;}
static uint64_t s_[2];static inline uint64_t rn(){uint64_t a=s_[0],b=s_[1];s_[0]=b;a^=a<<23;s_[1]=a^b^(a>>17)^(b>>26);return s_[1]+b;}
static void filt(const V&L,u128 bad,V&Q){uint64_t x=(uint64_t)bad,y=(uint64_t)(bad>>64);Q.resize(L.size());size_t k=0;for(auto&c:L){Q[k]=c;k+=!((c.a&x)|(c.b&y));}Q.resize(k);}
static void cnt(const V&L,int*cn){memset(cn,0,78*sizeof(int));for(auto&c:L){uint64_t x=c.a;while(x){cn[__builtin_ctzll(x)]++;x&=x-1;}x=c.b;while(x){cn[64+__builtin_ctzll(x)]++;x&=x-1;}}}
static double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
int main(int c,char**v){int ut=atoi(v[1]);s_[0]=atol(v[2])*0x9E3779B97F4A7C15ull+1;s_[1]=5;for(int i=0;i<20;i++)rn();double secs=atof(v[3]);FILE*o=fopen(v[4],"a");build();ALL=((u128)1<<78)-1;
 int sa[6]={1,0,3,2,5,4},ph[4]={0,1,2,3},z[6]={};if(ut==1){z[4]=0;sa[4]=4;sa[5]=5;}if(ut==2){for(int i=0;i<6;i++)sa[i]=i;z[3]=z[4]=z[5]=1;}if(ut==3){for(int i=0;i<6;i++)sa[i]=i;z[3]=z[4]=z[5]=2;}if(ut==4){ph[2]=3;ph[3]=2;}if(ut==5){sa[4]=4;sa[5]=5;z[4]=z[5]=1;}if(ut==6){sa[4]=4;sa[5]=5;z[5]=2;}
 Perm U=mk(sa,ph,z);u128 orb[78];int no=0;for(int i=0;i<78;i++)if(U.c[i]>i)orb[no++]=(u128)1<<i|(u128)1<<U.c[i];
 V P;vector<int> wt;for(auto&I:items)wt.push_back(I.w);for(size_t i=0;i<items.size();i++){auto&I=items[i];auto&k=I.g[0];if(shiftW(k,1)==k){int f=0;for(G g:k)f+=shiftG(g,1)==g;if(f!=2)continue;}P.push_back({(uint64_t)I.m,(uint64_t)(I.m>>64),(int)i});}
 struct Pc{u128 m;int w,a,b;};vector<Pc> pc_;V L;for(auto&p:P){u128 m=M(p),q=apC(U,m);if(q==m)pc_.push_back({m,wt[p.id],p.id,-1});else if(!(q&m)&&m<q&&wt[p.id]*2<=6)pc_.push_back({m|q,2*wt[p.id],p.id,idx[q]});}for(size_t i=0;i<pc_.size();i++)L.push_back({(uint64_t)pc_[i].m,(uint64_t)(pc_[i].m>>64),(int)i});
 map<int,int> hw;for(auto&p:pc_)hw[p.w]++;fprintf(stderr,"u %d pool %zu pieces",ut,P.size());for(auto&h:hw)fprintf(stderr," w%d:%d",h.first,h.second);fputs("\n",stderr);
 auto wgt=[&](u128 m){return 4*pc(m&(((u128)1<<60)-1))+2*pc(m>>60);};double t0=now();long nD=0,nB=0,nA=0,n0=0;map<int,int> HR;
 // cover 'must' with pieces of total weight w; collects up to lim solutions
 struct Sol{u128 m;vector<int> p;};
 auto cov=[&](auto&&f,const V&L,u128 C,u128 must,int w,vector<int>&st,vector<Sol>&S,size_t lim,long&bud)->void{if(!w){if(!(must&~C))S.push_back({C,st});return;}if(S.size()>=lim||--bud<0)return;u128 nd=must&~C;if(wgt(nd)>36*w)return;if(L.empty())return;
   int y=-1;V ch;if(nd){int cn[78];cnt(L,cn);int b=1<<30;for(u128 t=nd;t;t&=t-1){int k=low(t);if(cn[k]<b){b=cn[k];y=k;}}if(!b)return;for(auto&p:L)if(M(p)>>y&1)ch.push_back(p);}else ch=L;
   size_t n=ch.size();for(size_t i=0;i<n&&S.size()<lim&&bud>0;i++){swap(ch[i],ch[i+rn()%(n-i)]);auto&p=ch[i];int r=w-pc_[p.id].w;if(r<0)continue;V Q;if(r)filt(L,M(p),Q);st.push_back(p.id);f(f,Q,C|M(p),must,r,st,S,lim,bud);st.pop_back();}};
 // every pattern 4 and pattern 3 made of u-kept pieces, by class set
 unordered_map<u128,vector<int>,H> LD,LB;auto en=[&](auto&&f,size_t s,int w,int W,u128 m,vector<int>&st,unordered_map<u128,vector<int>,H>&R)->void{if(w==W){R.emplace(m,st);return;}if(R.size()>3000000||now()-t0>secs*.4)return;for(size_t t=s;t<pc_.size();t++)if(w+pc_[t].w<=W&&!(pc_[t].m&m)){st.push_back(t);f(f,t+1,w+pc_[t].w,W,m|pc_[t].m,st,R);st.pop_back();}};
 vector<int> st0;for(size_t i=pc_.size()-1;i;i--)swap(pc_[i],pc_[rn()%(i+1)]);en(en,0,0,5,0,st0,LD);fprintf(stderr,"patterns 4: %zu sec %.0f\n",LD.size(),now()-t0);en(en,0,0,6,0,st0,LB);fprintf(stderr,"patterns 3: %zu sec %.0f\n",LB.size(),now()-t0);
 u128 fx=0;for(int i=0;i<78;i++)if(U.c[i]==i)fx|=(u128)1<<i;vector<pair<u128,u128>> pr;
 // D contains the complement of B3 and meets it in no u-fixed class: index D by its part of the fixed classes
 unordered_map<u128,vector<u128>,H> ix;for(auto&d:LD)ix[d.first&fx].push_back(d.first);long np=0;for(auto&b:LB){auto it=ix.find(fx&~b.first);if(it==ix.end())continue;for(u128 d:it->second)if((d|b.first)==ALL){np++;pr.push_back({d,b.first});}}
 fprintf(stderr,"pairs (3,4): %zu sec %.0f\n",pr.size(),now()-t0);for(size_t i=pr.size();i>1;i--)swap(pr[i-1],pr[rn()%i]);
 for(auto&q:pr){if(now()-t0>secs)break;struct{u128 m;vector<int> p;} D[1]={{q.first,LD[q.first]}},B[1]={{q.second,LB[q.second]}};nD++;nB++;u128 d=q.first;u128 X=d&q.second,must=ALL&~X;bool ok=true;for(int i=0;i<no;i++)if((X&orb[i])&&(X&orb[i])!=orb[i])ok=false;if(X&fx)continue;if(!ok)continue;
  V A0;for(auto&p:P){bool g=true;u128 m=M(p)&X;for(int i=0;i<no&&g;i++)g=(m&orb[i])!=orb[i]||!(X&orb[i]);if(g)A0.push_back(p);}
  vector<vector<int>> As;vector<int> sa_;auto rec=[&](auto&&f,const V&L,u128 C,u128 ban,int w)->void{if(!w){if(must&~C)return;for(int i=0;i<no;i++)if((X&orb[i])&&!(C&orb[i]))return;As.push_back(sa_);return;}
    int cn[78];cnt(L,cn);int b=1<<30;u128 cs=0;for(u128 t=must&~C;t;t&=t-1){int k=low(t);if(cn[k]<b){b=cn[k];cs=(u128)1<<k;}}for(int i=0;i<no;i++)if((X&orb[i])&&!(C&orb[i])){int s=0;for(u128 t=orb[i];t;t&=t-1)s+=cn[low(t)];if(s<b){b=s;cs=orb[i];}}if(!b||!cs)return;
    for(auto&p:L)if(M(p)&cs){int r=w-wt[p.id];if(r<0)continue;u128 nb=ban;for(int i=0;i<no;i++)if((X&orb[i])&&(M(p)&orb[i]))nb|=orb[i];V Q;if(r)filt(L,C|M(p)|nb,Q);sa_.push_back(p.id);f(f,Q,C|M(p),nb,r);sa_.pop_back();if(now()-t0>secs)return;}};
  rec(rec,A0,0,0,6);nA+=As.size();
  auto wks=[&](const vector<int>&ps){vector<Wk> W;auto one=[&](int id){for(auto&k:weeksOf(items[id].w,items[id].g[0]))W.push_back(k);};for(int i:ps){one(pc_[i].a);if(pc_[i].b>=0)one(pc_[i].b);}return W;};
  auto W3=wks(B[0].p),W4=wks(D[0].p);for(auto&a:As){vector<Wk> W;for(int id:a)for(auto&k:weeksOf(items[id].w,items[id].g[0]))W.push_back(k);for(int k=0;k<6;k++)W.push_back(apW(U,W[k]));for(auto&k:W3)W.push_back(k);for(auto&k:W4)W.push_back(k);set<G> s;int r=0;for(auto&k:W)for(G g:k)r+=!s.insert(g).second;HR[r]++;if(r<=3){fprintf(o,"2 1 0 %d 0",r);for(auto&k:W)for(G g:k)fprintf(o," %u",g);fputs("\n",o);fflush(o);}}
  fprintf(stderr,"%.0f s: D %ld D+B3 %ld B1 %ld |",now()-t0,nD,nB,nA);for(auto&h:HR)fprintf(stderr," %d:%d",h.first,h.second);fputs("\n",stderr);}
}

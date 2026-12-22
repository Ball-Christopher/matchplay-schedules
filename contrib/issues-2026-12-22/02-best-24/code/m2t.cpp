// As m2.cpp, for S that also turns t1 -> t2 -> t3: every week kept by some t_i must have exactly two groups kept by it.
// Original: patterns kept by N, S cycles A -> SA -> S2A, and the involution t1 keeps exactly two groups of every week it keeps
// (needed for lanes that respect t1).  A = two swapped pairs + 2 kept weeks, D = one swapped pair + 3 kept weeks.
// usage: m2 var out
#include "fam.hpp"
#include <chrono>
struct C3{uint64_t a,b;int id;};static u128 ALL;static u128 orb[78];static int no;static inline u128 M(const C3&c){return (u128)c.a|(u128)c.b<<64;}
static void filt(const vector<C3>&L,u128 bad,vector<C3>&Q){uint64_t x=(uint64_t)bad,y=(uint64_t)(bad>>64);Q.resize(L.size());size_t k=0;for(auto&c:L){Q[k]=c;k+=!((c.a&x)|(c.b&y));}Q.resize(k);}
int main(int c,char**v){int var=atoi(v[1]);FILE*o=fopen(v[2],"w");build();ALL=((u128)1<<78)-1;int sa[6]={1,2,0,4,5,3},ph[4]={0,1,2,3},z[6]={};
 if(var&1){ph[1]=2;ph[2]=3;ph[3]=1;}if(var&2){sa[3]=3;sa[4]=4;sa[5]=5;}if(var&4)for(int i=0;i<6;i++)sa[i]=i;Perm S=mk(sa,ph,z);for(int i=0;i<78;i++){int a=S.c[i],b=S.c[a];if(i<=a&&i<=b)orb[no++]=(u128)1<<i|(u128)1<<a|(u128)1<<b;}
 vector<C3> F,P;int n1=0;for(size_t i=0;i<items.size();i++){auto&I=items[i];auto&k=I.g[0];C3 e{(uint64_t)I.m,(uint64_t)(I.m>>64),(int)i};bool okk=true;for(int n=1;n<4;n++)if(shiftW(k,n)==k){int f=0;for(G g:k)f+=shiftG(g,n)==g;okk&=f==2;}if(okk){if(I.w==1){F.push_back(e);n1++;}else P.push_back(e);}}
 fprintf(stderr,"kept with two groups kept: %d single %zu double; swapped pairs %zu\n",n1,F.size()-n1,P.size());
 vector<Perm> NZ;int q[6]={0,1,2,3,4,5};int phs[6][4]={{0,1,2,3},{0,1,3,2},{0,2,1,3},{0,2,3,1},{0,3,1,2},{0,3,2,1}};
 do for(auto&p:phs)for(int t=0;t<1024;t++){int sh[6]={0};for(int i=1;i<6;i++)sh[i]=t>>(2*i-2)&3;Perm Q=mk(q,p,sh);bool ok=false;for(int inv=0;inv<2&&!ok;inv++)for(int n=0;n<4&&!ok;n++){bool g=true;for(int x=0;x<24&&g;x++){int l=Q.p[S.p[x]],r=S.p[Q.p[x]];if(inv)r=S.p[r];r=(r&~3)|((r&3)^n);g=l==r;}ok=g;}if(ok)NZ.push_back(Q);}while(next_permutation(q,q+6));
 unordered_map<u128,int,H> on;vector<int> rep;for(size_t i=0;i<P.size();i++){u128 m=M(P[i]);if(on.count(m))continue;for(auto&Q:NZ)on.emplace(apC(Q,m),(int)rep.size());rep.push_back(i);}
 fprintf(stderr,"normaliser %zu, first pairs %zu\n",NZ.size(),rep.size());auto t0=chrono::steady_clock::now();long na=0,nd=0,n2=0;map<int,long> HR;
 vector<C3> P1,F1,F2,F3;for(size_t r=0;r<rep.size();r++){u128 a=M(P[rep[r]]);bool skip=false;for(int i=0;i<no;i++);if(skip)continue;filt(P,a,P1);filt(F,a,F1);
  for(auto&p:P1){u128 b=M(p);if(on[b]<(int)r)continue;u128 C=a|b;int need=0;for(int i=0;i<no;i++){int k=pc(orb[i]&C),s=pc(orb[i]);int w=s==1?1:2;if(k<w)need+=(w-k);}if(need>28)continue;n2++;filt(F1,b,F2);
   // weight 2 from F2: one double or two singles, every S-orbit covered at least twice
   auto good=[&](u128 X){for(int i=0;i<no;i++)if(pc(orb[i]&X)<(pc(orb[i])==1?1:2))return false;return true;};
   auto fin=[&](u128 A,vector<int> ids){na++;u128 A1=apC(S,A),A2=apC(S,A1),X=ALL&~(A&A1&A2);
     vector<C3> GG,Gs;filt(P,~X&ALL,GG);filt(F,~X&ALL,Gs);GG.insert(GG.end(),Gs.begin(),Gs.end());if(GG.empty())return;{vector<int> st;
      auto rec=[&](auto&&fn,u128 R,int w)->void{if(!w){if(R)return;nd++;
         vector<vector<Wk>> all{{}};auto ad=[&](int id){auto&I=items[id];vector<vector<Wk>> N;for(auto&u:all)for(auto&g:I.g){auto y=u;for(auto&k:weeksOf(I.w,g))y.push_back(k);N.push_back(y);}all=N;};for(int i:ids)ad(i);size_t dummy=0;(void)dummy;
         vector<vector<Wk>> As=all;all={{}};for(int i:st)ad(i);for(auto&A_:As)for(auto&D_:all){vector<Wk> W=A_;for(int k=0;k<12;k++)W.push_back(apW(S,W[k]));for(auto&k:D_)W.push_back(k);set<G> g;int rp=0;for(auto&k:W)for(G x:k)rp+=!g.insert(x).second;HR[rp]++;set<Wk> s1(D_.begin(),D_.end()),s2;for(auto&k:D_)s2.insert(apW(S,k));fprintf(o,"%d %d",rp,s1==s2);for(auto&k:W)for(G x:k)fprintf(o," %u",x);fputs("\n",o);}fflush(o);return;}
        if(!R)return;u128 y=(u128)1<<low(R);for(auto&f:GG){u128 m=M(f);if((m&y)&&!(m&~R)&&items[f.id].w<=w){st.push_back(f.id);fn(fn,R&~m,w-items[f.id].w);st.pop_back();}}};
      // cover by kept weeks: the lowest open class first
      rec(rec,X,5);}};
   int id1=P[rep[r]].id;for(auto&f:F2){u128 m=M(f);if(need>14+pc(m))continue;for(auto&g:F2)if(g.id>f.id&&!(M(g)&m)&&good(C|m|M(g)))fin(C|m|M(g),{id1,p.id,f.id,g.id});}
   filt(P1,b,F3);for(auto&f:F3)if(f.id>p.id&&on[M(f)]>=(int)r&&good(C|M(f)))fin(C|M(f),{id1,p.id,f.id});}
  if(r%20==0){fprintf(stderr,"%zu/%zu sec %.0f second pairs %ld A blocks %ld designs %ld",r,rep.size(),chrono::duration<double>(chrono::steady_clock::now()-t0).count(),n2,na,nd);for(auto&h:HR)fprintf(stderr," %d:%ld",h.first,h.second);fputs("\n",stderr);}}
 printf("done: first pairs %zu second pairs %ld A blocks %ld designs %ld | repeats",rep.size(),n2,na,nd);for(auto&h:HR)printf(" %d:%ld",h.first,h.second);puts("");}

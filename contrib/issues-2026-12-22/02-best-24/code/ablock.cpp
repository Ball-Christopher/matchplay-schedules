// Complete search for the 6-week block A, given the class set X of the fourth block, with A, sA, s2A the other blocks.
// A covers every class outside X and exactly two classes of every s-orbit inside X.  Exact cover, most constrained class first.
// usage: ablock var lo hi part nparts  -> one line of item numbers per block
#include "fam.hpp"
#include <chrono>
struct C2{uint64_t a,b;int id;};static u128 X,ALL;static int om[78];static u128 orb[78];static int no;static long nodes,found;static int st[8],ns;static vector<C2> buf[8];static vector<int> wt;static int part,np;static FILE*out;
static inline u128 M(const C2&c){return (u128)c.a|(u128)c.b<<64;}
static void rec(u128 C,u128 ban,int rem,int d){nodes++;
  if(!rem){for(int i=0;i<ns;i++)fprintf(out,"%d ",st[i]);fputs("\n",out);fflush(out);found++;return;}
  auto&L=buf[d];int cn[78]={0};for(auto&c:L){uint64_t x=c.a;while(x){cn[__builtin_ctzll(x)]++;x&=x-1;}x=c.b;while(x){cn[64+__builtin_ctzll(x)]++;x&=x-1;}}
  int bc=1<<30;u128 ch=0;for(u128 t=ALL&~X&~C;t;t&=t-1){int y=low(t);if(cn[y]<bc){bc=cn[y];ch=(u128)1<<y;}}
  for(int o=0;o<no;o++){int k=pc(orb[o]&C);if(k==1){int s=0;u128 u=orb[o]&~C&~ban;for(u128 t=u;t;t&=t-1)s+=cn[low(t)];if(s<bc){bc=s;ch=u;}}}
  if(!bc)return;
  if(!ch){for(int o=0;o<no;o++)if(!(orb[o]&C)){fprintf(stderr,"open orbit only\n");exit(3);}return;}
  // copy of choices
  vector<C2> pick;for(auto&c:L)if(M(c)&ch)pick.push_back(c);
  int ix=0;for(auto&p:pick){if(d==0&&(ix++)%np!=part)continue;u128 nC=C|M(p),nb=ban;int r=rem-wt[p.id];if(r<0)continue;bool ov=false;for(int o=0;o<no;o++)ov|=pc(orb[o]&nC)>2;if(ov)continue;
    for(int o=0;o<no;o++){int k=pc(orb[o]&nC);if(k==2)nb|=orb[o]&~nC;}
    st[ns++]=p.id;if(!r){rec(nC,nb,0,d+1);ns--;continue;}
    u128 bad=nC|nb;uint64_t ba=(uint64_t)bad,bb=(uint64_t)(bad>>64);auto&Q=buf[d+1];Q.resize(L.size());size_t k=0;for(auto&c:L){Q[k]=c;k+=!((c.a&ba)|(c.b&bb));}
    size_t j=0;for(size_t i=0;i<k;i++)if(wt[Q[i].id]<=r)Q[j++]=Q[i];Q.resize(j);if(j)rec(nC,nb,r,d+1);ns--;}
}
int main(int c,char**v){int var=atoi(v[1]);X=(u128)strtoull(v[2],0,10)|(u128)strtoull(v[3],0,10)<<64;part=atoi(v[4]);np=atoi(v[5]);out=stdout;build();
 int sa[6]={1,2,0,4,5,3},ph[4]={0,1,2,3},z[6]={};if(var==1){ph[1]=2;ph[2]=3;ph[3]=1;}Perm S=mk(sa,ph,z);ALL=((u128)1<<78)-1;
 for(int i=0;i<78;i++){int a=S.c[i],b=S.c[a];if(X>>i&1){if(a==i){puts("fixed class in X");return 0;}if(i<a&&i<b)orb[no++]=(u128)1<<i|(u128)1<<a|(u128)1<<b;}}
 for(auto&I:items)wt.push_back(I.w);for(size_t i=0;i<items.size();i++){bool ok=true;for(int o=0;o<no&&ok;o++)ok=pc(orb[o]&items[i].m)<3;if(ok)buf[0].push_back({(uint64_t)items[i].m,(uint64_t)(items[i].m>>64),(int)i});}
 auto t=chrono::steady_clock::now();rec(0,0,6,0);fprintf(stderr,"X %s %s root %zu nodes %ld blocks %ld sec %.0f\n",v[2],v[3],buf[0].size(),nodes,found,chrono::duration<double>(chrono::steady_clock::now()-t).count());}

// Rounds whose four patterns are each kept by N x <s>, s of order 3 (complete search over class sets).
#include "fam.hpp"
int main(int c,char**v){build();for(int var=0;var<2;var++){int sa[6]={1,2,0,4,5,3},ph[4]={0,1,2,3},z[6]={};if(var==1){ph[1]=2;ph[2]=3;ph[3]=1;}Perm S=mk(sa,ph,z);u128 ALL=((u128)1<<78)-1;
 struct It{int w;u128 m;};vector<It> L;set<pair<u128,int>> seen;map<int,int> cnt;
 for(auto&I:items){u128 a=apC(S,I.m),b=apC(S,a);if(a==I.m){L.push_back({I.w,I.m});cnt[I.w]++;}else if(!(a&I.m)&&!(b&I.m)&&!(a&b)&&I.m<a&&I.m<b){L.push_back({3*I.w,I.m|a|b});cnt[10*I.w+3]++;}}
 printf("var %d items:",var);for(auto&x:cnt)printf(" %d:%d",x.first,x.second);puts("");
 set<u128> B[8];auto rec=[&](auto&&f,size_t s,int w,u128 m)->void{if(w>=4)B[w].insert(m);if(w==7)return;for(size_t t=s;t<L.size();t++)if(w+L[t].w<=7&&!(L[t].m&m))f(f,t+1,w+L[t].w,m|L[t].m);};rec(rec,0,0,0);
 for(int w=4;w<8;w++)printf(" weight %d: %zu class sets\n",w,B[w].size());
 int sp[4][4]={{5,6,6,6},{7,5,5,6},{7,4,6,6},{7,7,4,5}};
 for(auto&q:sp){long n=0;set<u128> last;for(u128 x:B[q[3]])last.insert(ALL&~x);for(u128 a:B[q[0]]){u128 A=ALL&~a;for(u128 b:B[q[1]]){u128 b1=ALL&~b;if(A&b1)continue;for(u128 d:B[q[2]]){u128 e=ALL&~d;if(e&(A|b1))continue;if(last.count(ALL&~(A|b1|e)))n++;}}}printf(" split %d %d %d %d: %ld\n",q[0],q[1],q[2],q[3],n);}}
}

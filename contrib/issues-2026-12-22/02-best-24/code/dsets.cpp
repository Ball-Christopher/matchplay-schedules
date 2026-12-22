// Fourth blocks D (5 weeks) made of sigma-invariant pieces, as class sets X, up to the normaliser of N x <sigma>.
#include "fam.hpp"
int main(int c,char**v){int var=atoi(v[1]);build();int sa[6]={1,2,0,4,5,3},ph[4]={0,1,2,3},z[6]={};if(var==1){ph[1]=2;ph[2]=3;ph[3]=1;}Perm S=mk(sa,ph,z);
 struct It{int w;u128 m;};vector<It> L;for(auto&I:items){if(apC(S,I.m)==I.m)L.push_back({I.w,I.m});}
 size_t ni=L.size();for(auto&I:items)if(I.w==1){u128 a=apC(S,I.m),b=apC(S,a);if(a==I.m||(a&I.m)||(b&I.m)||(a&b)||I.m>a||I.m>b)continue;L.push_back({3,I.m|a|b});}
 set<u128> X;auto rec=[&](auto&&f,size_t s,int w,u128 m)->void{if(w==5){X.insert(m);return;}for(size_t t=s;t<L.size();t++)if(w+L[t].w<=5&&!(L[t].m&m))f(f,t+1,w+L[t].w,m|L[t].m);};rec(rec,0,0,0);
 // normaliser: all super-point perms, phi, shifts that normalise <N,sigma>
 vector<Perm> NZ;int q[6]={0,1,2,3,4,5};int phs[6][4];{int k=0,r[3]={1,2,3};do{phs[k][0]=0;for(int i=0;i<3;i++)phs[k][i+1]=r[i];k++;}while(next_permutation(r,r+3));}
 do for(auto&p:phs)for(int t=0;t<1024;t++){int sh[6]={0};for(int i=1;i<6;i++)sh[i]=t>>(2*i-2)&3;Perm P=mk(q,p,sh);
   // P S P^-1 in N S or N S^-1 : check on points
   bool ok=false;for(int inv=0;inv<2&&!ok;inv++)for(int n=0;n<4&&!ok;n++){bool g=true;for(int x=0;x<24&&g;x++){int l=P.p[S.p[x]],y=P.p[x];int r=S.p[y];if(inv)r=S.p[r];r=(r&~3)|((r&3)^n);g=l==r;}ok=g;}
   if(ok)NZ.push_back(P);}while(next_permutation(q,q+6));
 fprintf(stderr,"invariant items %zu orbit items %zu; class sets X %zu; normaliser/N %zu\n",ni,L.size()-ni,X.size(),NZ.size());
 set<u128> done;for(u128 x:X)if(!done.count(x)){int k=0;for(auto&P:NZ){u128 y=apC(P,x);if(done.insert(y).second)k++;}printf("%llu %llu %d\n",(unsigned long long)x,(unsigned long long)(x>>64),k);}
}

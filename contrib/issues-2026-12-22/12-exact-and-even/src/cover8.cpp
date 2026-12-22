// For each cover (48 couple classes): every way to split it into 8 foursome types, and which of these make 8 weeks
// (transversal weeks, or three types in a week kept by a subgroup of order 3). usage: cover8 < covers
#include "pool.hpp"
struct K{u128 m;int p[4];}; vector<K> all; long line_=0; long nodes,sols,weeks; int ch[8]; vector<K> st[9];
int Hs[4][3]={{0,1,2},{0,3,6},{0,4,8},{0,5,7}}; int cosm[4][36];
bool Tq(const K&k){return k.p[0]/9==0&&k.p[1]/9==1&&k.p[2]/9==2&&k.p[3]/9==3;}
K sel[8];
bool hweek(const K&a,const K&b,const K&c,int h,int*sh){auto cm=[&](const K&k,int t){int m=0;for(int p:k.p){int b=cosm[h][p/9*9+A(p%9,t)];if(m&b)return 0;m|=b;}return m;};int ma=cm(a,0);if(!ma)return 0;for(int t=0;t<9;t++){int mb=cm(b,t);if(!mb||mb&ma)continue;for(int u=0;u<9;u++){int mc=cm(c,u);if(mc&&!(mc&(ma|mb))){sh[0]=t;sh[1]=u;return 1;}}}return 0;}
void test(){sols++; if(getenv("DUMP")){for(int i=0;i<8;i++)for(int p:sel[i].p)fprintf(stderr,"%d ",p);fprintf(stderr,"%ld\n",line_);} // choose which types are single weeks
 for(int s=0;s<256;s++){int q=__builtin_popcount(s);if(q!=3&&q!=6&&q!=0)continue;bool ok=1;for(int i=0;i<8;i++)if(!(s>>i&1)&&!Tq(sel[i]))ok=0;if(!ok)continue;int v[8],n=0;for(int i=0;i<8;i++)if(s>>i&1)v[n++]=i;int sh[2];
  auto any=[&](int a,int b,int c){for(int h=0;h<4;h++)if(hweek(sel[a],sel[b],sel[c],h,sh))return 1;return 0;};
  if(q==0)weeks++;else if(q==3){if(any(v[0],v[1],v[2]))weeks++;}else for(int i=1;i<6;i++)for(int j=i+1;j<6;j++){int r[3],k=0;for(int t=1;t<6;t++)if(t!=i&&t!=j)r[k++]=v[t];if(any(v[0],v[i],v[j])&&any(r[0],r[1],r[2]))weeks++;}
  }}
void rec(int d,u128 C){nodes++;if(!C){test();return;}auto&V=st[d];int n[70]={0};for(auto&k:V){u128 x=k.m;while(x){n[ctz(x)]++;x&=x-1;}}int b=1<<30,bi=0;for(u128 x=C;x;x&=x-1){int o=ctz(x);if(n[o]<b){b=n[o];bi=o;}}if(!b)return;
 for(size_t s=0;s<V.size();s++){K q=V[s];if(!(q.m>>bi&1))continue;sel[d]=q;auto&M=st[d+1];M.clear();for(auto&k:V)if(!(k.m&q.m))M.push_back(k);rec(d+1,C&~q.m);}}
int main(){init();for(int h=0;h<4;h++)for(int p=0;p<36;p++){int m=9;for(int t:Hs[h])m=min(m,A(p%9,t));int r=0;for(int x=0;x<m;x++){int mm=9;for(int t:Hs[h])mm=min(mm,A(x,t));r+=mm==x;}cosm[h][p]=1<<(3*(p/9)+r);}
 unordered_set<u128,H128> seen;for(int a=0;a<36;a++)for(int b=a+1;b<36;b++)for(int d=b+1;d<36;d++)for(int e=d+1;e<36;e++){if(a%9)continue;int p[4]={a,b,d,e};u128 m=0;bool ok=1;for(int i=0;i<4;i++)for(int j=0;j<i;j++){u128 z=bit(idp[p[i]][p[j]]);if(m&z)ok=0;m|=z;}if(ok&&seen.insert(m).second)all.push_back({m,{a,b,d,e}});}
 fprintf(stderr,"types %zu\n",all.size()); u64 v[8];while(scanf("%llu %llu %llu %llu %llu %llu %llu %llu",v,v+1,v+2,v+3,v+4,v+5,v+6,v+7)==8){u128 C=((u128)v[0]<<64)|v[1];st[0].clear();for(auto&k:all)if(!(k.m&~C))st[0].push_back(k);nodes=sols=weeks=0;line_++;rec(0,C);printf("size %d candidates %zu nodes %ld splits %ld as weeks %ld | pure %d pairs",pc(C),st[0].size(),nodes,sols,weeks,pc(C&65535));for(int i=0;i<6;i++)printf(" %d",pc(C>>(16+9*i)&511));puts("");}}

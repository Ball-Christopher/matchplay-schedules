// OBJ=1: anneal instead of walking: repeats with round 1 (tail of round 1 respected) + inside repeats, temperature TEMP; writes each new best.
// Random walk over round 2's groups: take q weeks out, rebuild q weeks from exactly the same couples (every part stays clash-free,
// every couple total stays the same).  trade PROBLEM SEED STEPS QMAX OUTPREFIX WANT [MAXREP inside round 2]
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <set>
#include <map>
#include <string>
#include <cstdint>
#include <cmath>
using namespace std;typedef vector<int> Wk;int V,L,n;
struct Tr{int a,b,c,part;};
int cnt[41][41];bool rest_[5][41][41];int need[5];vector<vector<vector<Tr>>> dummy;
vector<pair<int,vector<Tr>>> out;vector<vector<Tr>> found;long bud;mt19937 rg;
// build week by week: week t belongs to part pt[t]; cover the bowlers in order of fewest options
vector<int> pt;vector<vector<Tr>> cur;int wu[41];
typedef uint64_t M;M ALL;
// adj[p][x]: partners bowler x can still take in part p (couple left to place, not yet met in that part)
M cm[41],rm[5][41];inline M adj(int P,int x){return cm[x]&~rm[P][x];}
void rec(int t,M fr){if(bud--<0||found.size()>=60)return;int P=pt[t];if(!fr){if(t+1==(int)pt.size()){found.push_back({});for(auto&w:cur)for(auto&x:w)found.back().push_back(x);return;}cur.push_back({});rec(t+1,ALL);cur.pop_back();return;}
 int bx=0,bc=1<<30;for(M f=fr;f;f&=f-1){int x=__builtin_ctzll(f),c=0;M ax=adj(P,x)&fr;for(M y=ax;y;y&=y-1)c+=__builtin_popcountll(adj(P,__builtin_ctzll(y))&ax);if(c<bc){bc=c;bx=x;if(!c)return;if(c==2)break;}}
 int o[200][2],k=0;M ax=adj(P,bx)&fr;for(M y=ax;y;y&=y-1){int u=__builtin_ctzll(y);for(M z=adj(P,u)&ax&~((2ull<<u)-1);z&&k<200;z&=z-1){o[k][0]=u;o[k++][1]=__builtin_ctzll(z);}}
 for(int i=k-1;i>0;i--){int j=rg()%(i+1);swap(o[i][0],o[j][0]);swap(o[i][1],o[j][1]);}
 for(int i=0;i<k;i++){int z[3]={bx,o[i][0],o[i][1]};auto put=[&](int sg){for(int q=0;q<3;q++){int x=z[q],y=z[(q+1)%3];cnt[x][y]+=sg;cnt[y][x]+=sg;bool on=cnt[x][y]>0;for(int r=0;r<2;r++){if(on)cm[x]|=1ull<<y;else cm[x]&=~(1ull<<y);rm[P][x]^=1ull<<y;swap(x,y);}}};
  put(-1);cur.back().push_back({z[0],z[1],z[2],P});rec(t,fr&~(1ull<<z[0]|1ull<<z[1]|1ull<<z[2]));cur.back().pop_back();put(1);}}
int main(int a,char**v){FILE*f=fopen(v[1],"r");auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(1);return x;};V=rd();L=rd();n=rd();vector<int>bl(2*n);for(int&x:bl)x=rd();vector<Wk>W(2*n,Wk(V));for(auto&w:W)for(int&x:w)x=rd();rg.seed(atoi(v[2]));int steps=atoi(v[3]),Q=atoi(v[4]),want=atoi(v[6]);long BUD=getenv("BUD")?atol(getenv("BUD")):3000;int every=getenv("EVERY")?atoi(getenv("EVERY")):1;int maxrep=a>7?atoi(v[7]):99;
 auto keys=[&](const Wk&w){vector<int>k;for(int l=0;l<L;l++){int b[3]={w[3*l],w[3*l+1],w[3*l+2]};sort(b,b+3);k.push_back(b[0]*4096+b[1]*64+b[2]);}sort(k.begin(),k.end());return k;};
 auto inrep=[&]{vector<int>k;for(int i=n;i<2*n;i++){auto z=keys(W[i]);k.insert(k.end(),z.begin(),z.end());}sort(k.begin(),k.end());int r=0;for(size_t i=1;i<k.size();i++)r+=k[i]==k[i-1];return r;};
  bool obj=getenv("OBJ");double temp=getenv("TEMP")?atof(getenv("TEMP")):0.4,wi=getenv("WI")?atof(getenv("WI")):0.5;static bool old_[64*64*64];for(int i=0;i<n;i++)for(int k:keys(W[i]))old_[k]=1;
 double wrn=getenv("WRAIN")?atof(getenv("WRAIN")):0;int mis[41]={0};{int pc[41][3]={{0}};for(int i=0;i<n;i++)for(int j=0;j<V;j++)pc[W[i][j]][j%3]++;for(int p=1;p<=V;p++)for(int q=0;q<3;q++)if(pc[p][q]<pc[p][(q+1)%3]||pc[p][q]<pc[p][(q+2)%3])mis[p]=q;}
 auto rain=[&]{int b=99;for(int i=n;i<2*n&&bl[i]==bl[n];i++){int c=0;for(int l=0;l<L;l++){int x=mis[W[i][3*l]],y=mis[W[i][3*l+1]],z=mis[W[i][3*l+2]];c+=(x==y)+(x==z)+(y==z);}b=min(b,c);}return b;};
 auto across=[&]{int r=0;for(int i=n;i<2*n;i++)for(int k:keys(W[i]))r+=old_[k];return r;};double oc=obj?across()+wi*inrep()+wrn*rain():0,ob=oc;if(obj)printf("start across %d inside %d\n",across(),inrep());
 set<vector<vector<int>>> seen;auto canon=[&]{vector<vector<int>>c;for(int i=n;i<2*n;i++){auto z=keys(W[i]);z.push_back(bl[i]);c.push_back(z);}sort(c.begin(),c.end());return c;};seen.insert(canon());int nout=0,ntr=0;long tried=0;int base=inrep();printf("start inside repeats %d\n",base);int curr=base;int succ[9]={0};
 for(int s=0;s<steps&&nout<want;s++){tried++;int q=2+rg()%(Q-1);vector<int>id(n);for(int i=0;i<n;i++)id[i]=n+i;shuffle(id.begin(),id.end(),rg);if(obj&&rg()%4){vector<int>h;map<int,int>c;for(int i=n;i<2*n;i++)for(int k:keys(W[i]))c[k]++;for(int i=n;i<2*n;i++){bool z=false;for(int k:keys(W[i]))z|=old_[k]||(wi>0&&c[k]>1);if(z)h.push_back(i);}if(h.size()){int z=h[rg()%h.size()];swap(*find(id.begin(),id.end(),z),id[0]);}}if(rg()%2){ // one part only
    int b=bl[id[0]];vector<int>z;for(int i:id)if(bl[i]==b)z.push_back(i);id=z;}if((int)id.size()<q)continue;id.resize(q);for(auto&r:cnt)for(int&x:r)x=0;for(auto&p:rest_)for(auto&r:p)for(bool&x:r)x=0;
  for(int i=n;i<2*n;i++){bool in=find(id.begin(),id.end(),i)!=id.end();for(int l=0;l<L;l++)for(int x=0;x<3;x++)for(int y=0;y<3;y++)if(x!=y){int p=W[i][3*l+x],r=W[i][3*l+y];if(in)cnt[p][r]++;else rest_[bl[i]][p][r]=1;}}if(obj)for(int i=0;i<n;i++)if(bl[i]==bl[n])for(int l=0;l<L;l++)for(int x=0;x<3;x++)for(int y=0;y<3;y++)if(x!=y)rest_[bl[n]][W[i][3*l+x]][W[i][3*l+y]]=1;
  pt.clear();for(int i:id)pt.push_back(bl[i]);found.clear();cur.assign(1,{});bud=BUD;ALL=((1ull<<V)-1)<<1;for(int x=1;x<=V;x++){cm[x]=0;for(int p=0;p<5;p++)rm[p][x]=0;for(int y=1;y<=V;y++){if(cnt[x][y])cm[x]|=1ull<<y;for(int p=0;p<5;p++)if(rest_[p][x][y])rm[p][x]|=1ull<<y;}}rec(0,ALL);if(found.empty())continue;
  if(obj){auto save=W;double bv=1e9;vector<Wk> bw;for(auto&F:found){for(int j=0;j<q;j++)for(int l=0;l<L;l++){auto&x=F[j*L+l];W[id[j]][3*l]=x.a;W[id[j]][3*l+1]=x.b;W[id[j]][3*l+2]=x.c;}bool same=true;for(int j:id)if(keys(W[j])!=keys(save[j]))same=false;if(same)continue;double tie=0;double o=across()+wi*inrep()+wrn*rain()+1e-3*(rg()%100);if(o<bv)bv=o,bw=W;}
   W=save;if(bv>1e8)continue;uniform_real_distribution<double>U(0,1);if(bv<=oc||U(rg)<exp((oc-bv)/temp)){W=bw;oc=bv;ntr++;if(oc<ob-0.15){ob=oc;FILE*o=fopen(v[5],"w");fprintf(o,"%d %d %d",V,L,n);for(int x:bl)fprintf(o," %d",x);fputs("\n",o);for(auto&w:W){for(int x:w)fprintf(o,"%d ",x);fputs("\n",o);}fclose(o);printf(" step %d trades %d across %d inside %d owed %d\n",s,ntr,across(),inrep(),rain());fflush(stdout);if(!across()&&!rain()&&(wi==0||!inrep()))break;}}continue;}
  auto save=W;auto&F=found[rg()%found.size()];for(int j=0;j<q;j++)for(int l=0;l<L;l++){auto&x=F[j*L+l];W[id[j]][3*l]=x.a;W[id[j]][3*l+1]=x.b;W[id[j]][3*l+2]=x.c;}
  auto c=canon();int r=inrep();if(r>max(maxrep,curr)){W=save;continue;}if(!seen.insert(c).second){if(rg()%2)W=save;else curr=r;continue;}curr=r;ntr++;succ[q]++;
  if(r<=maxrep&&ntr%every==0){string p=string(v[5])+to_string(nout++);FILE*o=fopen(p.c_str(),"w");fprintf(o,"%d %d %d",V,L,n);for(int x:bl)fprintf(o," %d",x);fputs("\n",o);for(auto&w:W){for(int x:w)fprintf(o,"%d ",x);fputs("\n",o);}fclose(o);if(nout%50==0)printf(" out %d inside repeats %d\n",nout,r);}}
 printf("%s tried %ld new designs %d written %d; by weeks rebuilt:",v[1],tried,ntr,nout);for(int q=2;q<=Q;q++)printf(" %d:%d",q,succ[q]);printf("; inside repeats now %d\n",curr);}

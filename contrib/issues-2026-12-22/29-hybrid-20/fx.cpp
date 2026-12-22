// Fast exact cover enumeration (bit masks, recompressed as the live option list shrinks). stdin: nItems nOpt ; each option: k items..
// args: cpu_seconds [maxsol]. prints every solution and "COMPLETE nodes N sols S cpu T" or TIMEOUT.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstring>
#include <ctime>
#include <type_traits>
using namespace std;
#ifndef TH
#define TH 4
#endif
 typedef unsigned long long u;
static long nodes=0,sols=0,maxsol=1L<<60;static double lim;static bool to=false;static int stk[256];static int sp=0;
template<int W> struct P{int no,ni;vector<int> id;vector<u> im,ok,om;int IW;}; // im[ni*W], ok[no*W], om[no*3] over items
template<int W> void build(P<W>&p,const vector<vector<int>>&opts,const vector<int>&ids,int ni){
 p.no=opts.size();p.ni=ni;p.id=ids;p.im.assign(ni*W,0);p.ok.assign(p.no*W,0);p.om.assign(p.no*3,0);
 for(int o=0;o<p.no;o++)for(int x:opts[o]){p.im[x*W+o/64]|=1ull<<(o%64);p.om[o*3+x/64]|=1ull<<(x%64);}
 for(int a=0;a<p.no;a++){u h[W]={};for(int x:opts[a])for(int i=0;i<W;i++)h[i]|=p.im[x*W+i];
  for(int b=0;b<p.no;b++)if(!(h[b/64]>>(b%64)&1))p.ok[a*W+b/64]|=1ull<<(b%64);}
}
template<int W> void rec(const P<W>&p,const u*live,const u*unc);
template<int W,int V> void shrink(const P<W>&p,const u*live,const u*unc){
 vector<int> mp(p.ni,-1);int ni=0;for(int x=0;x<p.ni;x++)if(unc[x/64]>>(x%64)&1)mp[x]=ni++;
 vector<vector<int>> o;vector<int> ids;for(int i=0;i<W;i++)for(u m=live[i];m;m&=m-1){int a=i*64+__builtin_ctzll(m);ids.push_back(p.id[a]);vector<int> v;
  for(int j=0;j<3;j++)for(u t=p.om[a*3+j];t;t&=t-1)v.push_back(mp[j*64+__builtin_ctzll(t)]);o.push_back(v);}
 P<V> q;build<V>(q,o,ids,ni);u L[V]={},U[3]={};for(int i=0;i<(int)o.size();i++)L[i/64]|=1ull<<(i%64);for(int i=0;i<ni;i++)U[i/64]|=1ull<<(i%64);
 rec<V>(q,L,U);
}
template<int W> void rec(const P<W>&p,const u*live,const u*unc){
 nodes++;if((nodes&0xffff)==0&&clock()/(double)CLOCKS_PER_SEC>lim){to=true;return;}
 if(!(unc[0]|unc[1]|unc[2])){sols++;printf("SOL");for(int i=0;i<sp;i++)printf(" %d",stk[i]);puts("");fflush(stdout);if(sols>=maxsol)to=true;return;}
 if constexpr(W>TH){constexpr int V=W>32?32:TH;int c=0;for(int i=0;i<W;i++)c+=__builtin_popcountll(live[i]); if(c<=64*TH){shrink<W,TH>(p,live,unc);return;} if(V>TH&&c<=64*V){shrink<W,V>(p,live,unc);return;}}
 int b=-1,bc=1<<30;
 for(int j=0;j<3;j++)for(u m=unc[j];m;m&=m-1){int x=j*64+__builtin_ctzll(m);const u*q=&p.im[x*W];int c=0;for(int i=0;i<W;i++)c+=__builtin_popcountll(q[i]&live[i]);
  if(c<bc){bc=c;b=x;if(c==0)return;if(c==1)goto done;}}
 done:
 for(int i=0;i<W;i++)for(u m=p.im[b*W+i]&live[i];m;m&=m-1){int o=i*64+__builtin_ctzll(m);u L[W],U[3];
  for(int k=0;k<W;k++)L[k]=live[k]&p.ok[o*W+k];for(int k=0;k<3;k++)U[k]=unc[k]&~p.om[o*3+k];
  stk[sp++]=p.id[o];rec<W>(p,L,U);sp--;if(to)return;}
}
int main(int c,char**v){lim=atof(v[1]);if(c>2)maxsol=atol(v[2]);int ni,no;if(scanf("%d %d",&ni,&no)!=2)return 1;vector<vector<int>> o(no);vector<int> id(no);
 for(int i=0;i<no;i++){int k;if(scanf("%d",&k)!=1)return 1;o[i].resize(k);for(int&x:o[i])if(scanf("%d",&x)!=1)return 1;id[i]=i;}
 if(ni>192||no>64*192){puts("BAD nodes 0");return 1;}
 auto go=[&](auto w){constexpr int W=decltype(w)::value;P<W> p;build<W>(p,o,id,ni);vector<u> L(W,0);u U[3]={};for(int i=0;i<no;i++)L[i/64]|=1ull<<(i%64);for(int i=0;i<ni;i++)U[i/64]|=1ull<<(i%64);rec<W>(p,L.data(),U);};
 if(no<=1024)go(integral_constant<int,16>{});else go(integral_constant<int,192>{});
 printf("%s nodes %ld sols %ld cpu %.1f\n",to?"TIMEOUT":"COMPLETE",nodes,sols,clock()/(double)CLOCKS_PER_SEC);}

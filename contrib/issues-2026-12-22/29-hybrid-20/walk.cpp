/* Neighbourhood walk on 20-bowler 1/3/4 groupings: take out k weeks, list every way to fill them again (exact cover, no symmetry assumed),
   test each new class for exact lanes on 7 lane pairs. Weeks may have up to 8 groups while walking; the lane test needs at most 7.
   usage: walk seeds.txt k cpu_per_hole total_seconds seed prefix [maxout]   -> prefix.cls (new classes), prefix.sol (lane-exact) */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <string>
#include <unordered_set>
#include <algorithm>
#include <random>
#include <ctime>
using namespace std;typedef uint64_t u;enum{I=5};
#include "lanes.h"
struct G{int at[8][20];};
static string str(const G&g){string s;for(int w=0;w<8;w++){for(int p=0;p<20;p++)s+=char('0'+g.at[w][p]);if(w<7)s+='|';}return s;}
static G parse(const char*l){G g;for(int w=0;w<8;w++)for(int p=0;p<20;p++)g.at[w][p]=l[w*21+p]-'0';return g;}
struct Op{u it[I];uint32_t m;int w;};
static vector<Op> ops;static long nodes,lim;static bool to;static int st[64],sp;static vector<vector<int>> sols;static size_t maxs;
static void rec(const vector<int>&L,const u*unc,int ni){
  if(++nodes>lim||sols.size()>=maxs){to=true;return;}
  bool e=true;for(int i=0;i<I;i++)if(unc[i])e=false;if(e){sols.push_back(vector<int>(st,st+sp));return;}
  static thread_local int c[I*64];memset(c,0,sizeof(int)*ni);for(int o:L)for(int i=0;i<I;i++)for(u m=ops[o].it[i];m;m&=m-1)c[i*64+__builtin_ctzll(m)]++;
  int b=-1;for(int i=0;i<I;i++)for(u m=unc[i];m;m&=m-1){int x=i*64+__builtin_ctzll(m);if(b<0||c[x]<c[b])b=x;}
  if(!c[b])return;vector<int>K;K.reserve(L.size());
  for(int o:L)if(ops[o].it[b/64]>>(b%64)&1){const Op&a=ops[o];K.clear();for(int q:L){const Op&z=ops[q];if(!((a.it[0]&z.it[0])|(a.it[1]&z.it[1])|(a.it[2]&z.it[2])|(a.it[3]&z.it[3])|(a.it[4]&z.it[4])))K.push_back(q);}
    u U[I];for(int i=0;i<I;i++)U[i]=unc[i]&~a.it[i];st[sp++]=o;rec(K,U,ni);sp--;if(to)return;}}
int main(int c,char**v){int k=atoi(v[2]);lim=atof(v[3])*1e6;double T=atof(v[4]);mt19937_64 R(atol(v[5]));string pre=v[6];maxs=c>7?atol(v[7]):200000;
  vector<G> Q;unordered_set<u> H;char ln[1000];FILE*f=fopen(v[1],"r");long nl=0,solved=0,holes=0,full=0,hd[9]={0};
  auto add=[&](const G&g,bool wr){load(g.at);u h=inv(g.at);if(!H.insert(h).second)return;Q.push_back(g);if(wr){FILE*o=fopen((pre+".cls").c_str(),"a");fprintf(o,"%s\n",str(g).c_str());fclose(o);}
    bool ok=true;for(int w=0;w<8;w++)if(gn[w]>7)ok=false;if(!ok)return;nl++;bool s=lanes();hd[maxd]++;if(s){solved++;FILE*o=fopen((pre+".sol").c_str(),"a");fprintf(o,"%s",str(g).c_str());for(int d=0;d<7;d++)fprintf(o," %llx",(unsigned long long)ch[d]);fprintf(o,"\n");fclose(o);printf("SOLVED\n");fflush(stdout);}};
  while(fgets(ln,1000,f))if(strlen(ln)>=167)add(parse(ln),false);fclose(f);printf("seeds %zu\n",Q.size());
  vector<vector<int>> subs;for(int m=0;m<256;m++)if(__builtin_popcount(m)==k){vector<int>s;for(int w=0;w<8;w++)if(m>>w&1)s.push_back(w);subs.push_back(s);}
  time_t t0=time(0),tp=t0;long dup=0;
  /* go through (class, hole) pairs: classes in order, holes shuffled; every class gets all its holes once */
  for(size_t qi=0;qi<Q.size()&&time(0)-t0<T;qi++){
    /* newest-first would dive, oldest-first spreads: alternate at random */
    size_t j=qi+R()%(Q.size()-qi);swap(Q[qi],Q[j]);G g=Q[qi];shuffle(subs.begin(),subs.end(),R);
    for(auto&s:subs){if(time(0)-t0>=T)break;holes++;bool rem[8]={0};for(int w:s)rem[w]=true;
      static int pid[20][20];memset(pid,-1,sizeof pid);int ni=0;bool met[20][20]={{0}};int need[20][5];for(int p=0;p<20;p++){need[p][2]=1;need[p][3]=3;need[p][4]=4;}
      for(int w=0;w<8;w++)if(!rem[w])for(int p=0;p<20;p++){int z=0;for(int q=0;q<20;q++)if(g.at[w][q]==g.at[w][p]){z++;met[p][q]=true;}need[p][z]--;}
      vector<int> perm(20);for(int i=0;i<20;i++)perm[i]=i;
      for(int p=0;p<20;p++)for(int q=0;q<p;q++)if(!met[p][q])pid[p][q]=pid[q][p]=ni++;
      int bw=ni;ni+=20*k;int dd[20];for(int p=0;p<20;p++)dd[p]=need[p][2]?ni++:-1;if(ni>I*64){puts("too many items");return 1;}
      int q1=-1;for(int q=1;q<20&&q1<0;q++)if(!met[0][q])q1=q;
      ops.clear();vector<uint32_t> bl;uint32_t adj[20]={0};for(int p=0;p<20;p++)for(int q=0;q<20;q++)if(p!=q&&!met[p][q])adj[p]|=1u<<q;
      for(int a=0;a<20;a++)for(int b=a+1;b<20;b++)if(adj[a]>>b&1){if(need[a][2]&&need[b][2])bl.push_back(1u<<a|1u<<b);
        for(int x=b+1;x<20;x++)if((adj[a]&adj[b])>>x&1){if(need[a][3]&&need[b][3]&&need[x][3])bl.push_back(1u<<a|1u<<b|1u<<x);
          for(int y=x+1;y<20;y++)if((adj[a]&adj[b]&adj[x])>>y&1&&need[a][4]&&need[b][4]&&need[x][4]&&need[y][4])bl.push_back(1u<<a|1u<<b|1u<<x|1u<<y);}}
      for(uint32_t m:bl)for(int w=0;w<k;w++){if((m&1)&&(m>>q1&1)&&w)continue;Op o;memset(&o,0,sizeof o);o.m=m;o.w=w;auto S=[&](int x){o.it[x/64]|=1ull<<(x%64);};
        for(uint32_t t=m;t;t&=t-1){int p=__builtin_ctz(t);S(bw+20*w+p);if(__builtin_popcount(m)==2)S(dd[p]);for(uint32_t r=t&(t-1);r;r&=r-1)S(pid[p][__builtin_ctz(r)]);}ops.push_back(o);}
      shuffle(ops.begin(),ops.end(),R);vector<int>L(ops.size());for(size_t i=0;i<L.size();i++)L[i]=i;u U[I]={0};for(int i=0;i<ni;i++)U[i/64]|=1ull<<(i%64);
      nodes=0;to=false;sp=0;sols.clear();rec(L,U,ni);if(!to)full++;
      for(auto&x:sols){G n=g;int cnt[8]={0};for(int o:x){int w=s[ops[o].w];for(uint32_t t=ops[o].m;t;t&=t-1)n.at[w][__builtin_ctz(t)]=cnt[w];cnt[w]++;}bool bad=false;for(int w=0;w<k;w++)if(cnt[s[w]]>8)bad=true;if(!bad)add(n,true);}
      if(time(0)-tp>=20){tp=time(0);printf("%lds classes %zu done %zu holes %ld complete %ld | lane-tested %ld solved %ld depth",(long)(tp-t0),Q.size(),qi,holes,full,nl,solved);for(int i=0;i<8;i++)printf(" %ld",hd[i]);puts("");fflush(stdout);}
    }}
  printf("END classes %zu holes %ld complete %ld lane-tested %ld solved %ld depth",Q.size(),holes,full,nl,solved);for(int i=0;i<8;i++)printf(" %ld",hd[i]);puts("");}

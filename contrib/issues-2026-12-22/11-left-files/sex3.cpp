/* Uniform 36 in 12 on 12 lane pairs (every bowler wants each lane pair once) under a symmetry of order 3: which sets of bowlers can all be exact. Complete.
   For each set of m cycles and k kept bowlers: every way a fixed lane pair, or a cycle of three, can show the set exactly; then disjoint ways covering all groups.
   usage: sex3 season perm F m k out [layout prefix: also every full layout, keeping those with the fewest visits out]   (m cycles of three bowlers, k kept bowlers) */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <ctime>
#include <vector>
#include <algorithm>
#include <map>
#include <array>
using namespace std;typedef uint64_t U;static U s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int v,G,R,q,F,g[64],cls[64],sh[64],nc;static vector<vector<vector<int>>> W;
struct Gp{vector<pair<int,int>> m;int w,i;bool fx;};static vector<Gp> gp;static int wt[64];/* bowlers in each cycle: q, or 1 for a bowler who is kept *//* representatives: (cycle, shift) of each member that counts */
struct Wk{bool fx;vector<int> at;int w;};/* moving: at[lane]=group or -1. fixed: at[slot]: slot<F fixed lanes, then F+j = lane cycle j; off[] = start in the cycle */
static vector<Wk> wk;static int lam[16][8];static int cnt[64][16],dev[64],D[64],pen[40];static int st[256];
static inline int L(int l,int a){return lam[l][a];}
static int put(int x,int l,int d){int e=0;for(auto&[c,a]:gp[x].m){int z=lam[l][a];int&k=cnt[c][z];int p=pen[k+d]-pen[k];k+=d;if(p){e+=wt[c]*(D[dev[c]+p]-D[dev[c]]);dev[c]+=p;}}return e;}
static vector<U> colv[8];static long nodes=0,ncol=0,sols=0;static int NB,NL,C_;static vector<int> bwk,bfix,kept;static U msk[80][2][3];/* [block][0 fixed lane pair, 1 cycle][start] */
struct Op{int b,z;};static vector<Op> op[2][42];static int wused[16];
static void cdfs(int t,int ty,U un,U used){nodes++;if(!un){colv[t].push_back(used);ncol++;return;}
  int b=-1,bc=1<<30;auto bad=[&](const Op&o){U M=msk[o.b][ty][o.z];int bit=(ty==0||bfix[o.b])?7:1<<o.z;return (M&~un)||(wused[bwk[o.b]]&bit)||(used>>o.b&1);};
  for(U z=un;z;z&=z-1){int i=__builtin_ctzll(z),c=0;for(auto&o:op[ty][i])c+=!bad(o);if(c<bc){bc=c;b=i;if(!c)return;}}
  for(auto&o:op[ty][b]){if(bad(o))continue;int bit=(ty==0||bfix[o.b])?7:1<<o.z;wused[bwk[o.b]]|=bit;cdfs(t,ty,un&~msk[o.b][ty][o.z],used|1ULL<<o.b);wused[bwk[o.b]]^=bit;}}
static U pick[8];static vector<array<U,8>> found;
static void join(int d,U u,U need,vector<U>*A){if(d==NL){if(u==need){sols++;if(found.size()<1000){array<U,8> f{};for(int i=0;i<NL;i++)f[i]=pick[i];found.push_back(f);}}return;}
  int b=-1;for(int i=0;i<NL;i++)if(!pick[i]&&(b<0||A[i].size()<A[b].size()))b=i;for(U c:A[b]){pick[b]=c;vector<U> N[8];U can=u|c;bool ok=true;for(int i=0;i<NL&&ok;i++)if(!pick[i]){for(U x:A[i])if(!(x&c)){N[i].push_back(x);can|=x;}ok=!N[i].empty();}if(ok&&(can&need)==need)join(d+1,u|c,need,N);pick[b]=0;}}
/* turning a cover into full layouts: starts for each lane pair or cycle, then the groups that hold nobody of the set in every free place */
static int capv=getenv("MAXV")?atoi(getenv("MAXV")):99;/* most visits allowed to one lane pair */static int pt[80],pz[80],bestout=1<<30;static long full=0;static vector<int> fre;static vector<vector<int>> lay;/* block -> lane pair F..: start lane */
static void evalu(int nb){static int cn[64][16];full++;memset(cn,0,sizeof cn);for(int x=0;x<nb;x++){int l=pt[x]<F?pt[x]:F+(pt[x]-F)*3+pz[x];for(auto&[c,k]:gp[x].m)cn[c][lam[l][k]]++;}int o=0;for(int c=0;c<nc;c++)for(int l=0;l<G;l++){if(cn[c][l]>capv)return;o+=wt[c]*abs(cn[c][l]-1);}if(o<bestout){bestout=o;lay.clear();}if(o==bestout&&lay.size()<300){vector<int> v2;for(int x=0;x<nb;x++)v2.push_back(pt[x]<F?pt[x]:F+(pt[x]-F)*3+pz[x]);lay.push_back(v2);}}
static int occ[16][8];
static void place(size_t i){if(i==fre.size()){evalu(gp.size());return;}int x=fre[i],w=bwk[x];for(int t=0;t<NL;t++){if(t<F){if(bfix[x]!=kept[x]||occ[w][t])continue;occ[w][t]=7;pt[x]=t;pz[x]=0;place(i+1);occ[w][t]=0;}else if(!kept[x])for(int z=0;z<3;z++){int bit=bfix[x]?7:1<<z;if(occ[w][t]&bit)continue;occ[w][t]|=bit;pt[x]=t;pz[x]=z;place(i+1);occ[w][t]^=bit;}}}
static void starts(int t,const array<U,8>&f,const vector<U>&un0,int S){if(t==NL){place(0);return;}vector<int> bs;for(int x=0;x<NB;x++)if(f[t]>>x&1)bs.push_back(x);int ty=t>=F;auto r=[&](auto&&self,size_t i,U un)->void{if(i==bs.size()){if(!un)starts(t+1,f,un0,S);return;}int x=bs[i],w=bwk[x];for(int z=0;z<(ty&&un0[t]!=~0ULL?3:1);z++){bool trio=(int)i<0;(void)trio;U M=msk[x][ty][z];if(M&~un)continue;int bit=(!ty||bfix[x])?7:1<<z;if(occ[w][t]&bit)continue;occ[w][t]|=bit;pt[x]=t;pz[x]=z;self(self,i+1,un&~M);occ[w][t]^=bit;}};r(r,0,un0[t]);}
int main(int ac,char**a){FILE*f=fopen(a[1],"r");if(fscanf(f,"%d %d %d",&v,&G,&R)!=3)return 1;W.resize(R);map<vector<int>,pair<int,int>> ix;for(int w=0;w<R;w++){int n;if(fscanf(f,"%d",&n)!=1)return 1;W[w].resize(n);for(int i=0;i<n;i++){int k;if(fscanf(f,"%d",&k)!=1)return 1;W[w][i].resize(k);for(int&x:W[w][i])if(fscanf(f,"%d",&x)!=1)return 1;auto t=W[w][i];sort(t.begin(),t.end());ix[t]={w,i};}}
 f=fopen(a[2],"r");for(int i=0;i<v;i++)if(fscanf(f,"%d",&g[i])!=1)return 1;F=atoi(a[3]);int B=0;
 memset(cls,-1,sizeof cls);for(int i=0;i<v;i++)if(cls[i]<0){int x=i,k=0;do{cls[x]=nc;sh[x]=k++;x=g[x];}while(x!=i);if(k>1)q=k;wt[nc]=k;nc++;}
 if((G-F)%q){puts("lanes");return 1;}for(int l=0;l<G;l++)for(int k=0;k<q;k++)lam[l][k]=l<F?l:F+(l-F)/q*q+((l-F)%q-k+q)%q;
 auto img=[&](pair<int,int> p){auto t=W[p.first][p.second];for(int&x:t)x=g[x];sort(t.begin(),t.end());auto it=ix.find(t);if(it==ix.end()){puts("not a symmetry");exit(1);}return it->second;};
 vector<int> dw(R,0);for(int w=0;w<R;w++)if(!dw[w]){int w2=img({w,0}).first;for(size_t i=0;i<W[w].size();i++)if(img({w,(int)i}).first!=w2){puts("weeks not kept");return 1;}Wk k;k.w=w;k.fx=w2==w;for(int x=w;!dw[x];x=img({x,0}).first)dw[x]=1;
   vector<int> dg(W[w].size(),0);vector<int> fx,mv;for(size_t i=0;i<W[w].size();i++)if(!dg[i]){Gp z;z.w=w;z.i=i;z.fx=false;if(k.fx){auto j=img({w,(int)i});z.fx=j.second==(int)i;for(auto p=j;p.second!=(int)i;p=img(p))dg[p.second]=1;}for(int x:W[w][i]){if(z.fx){if(sh[x]==0)z.m.push_back({cls[x],0});}else if(wt[cls[x]]==1)for(int k2=0;k2<q;k2++)z.m.push_back({cls[x],k2});else z.m.push_back({cls[x],sh[x]});}(z.fx?fx:mv).push_back(gp.size());gp.push_back(z);}
   if(!k.fx){for(int x:fx)mv.push_back(x);k.at.assign(G,-1);if((int)mv.size()>G){puts("groups");return 1;}for(size_t i=0;i<mv.size();i++)k.at[i]=mv[i];}else{int C=(G-F)/q;if((int)fx.size()>F||(int)mv.size()>C){printf("does not fit: week %d has %zu kept groups and %zu cycles\n",w+1,fx.size(),mv.size());return 1;}k.at.assign(F+C,-1);for(size_t i=0;i<fx.size();i++)k.at[i]=fx[i];for(size_t i=0;i<mv.size();i++)k.at[F+i]=mv[i];}wk.push_back(k);}
 int lo=R/G,hi=(R+G-1)/G;for(int x=0;x<40;x++)pen[x]=x<lo?lo-x:x>hi?x-hi:0;for(int x=0;x<64;x++)D[x]=10*x+(x?B:0);printf("order %d, cycles %d, base weeks %zu, group cycles %zu\n",q,nc,wk.size(),gp.size());

 (void)lo;(void)hi;int m=atoi(a[4]),sg1=atoi(a[5]);if(R!=G){puts("one visit each only");return 1;}C_=(G-F)/q;NL=F+C_;NB=gp.size();int tw=-1;bwk.resize(NB);bfix.resize(NB);kept.resize(NB);
 for(size_t w=0;w<wk.size();w++){int n=0;for(int x:wk[w].at)if(x>=0){bwk[x]=w;bfix[x]=wk[w].fx;kept[x]=gp[x].fx;n+=gp[x].fx?1:3;}if(wk[w].fx&&n==G)tw=w;}if(tw<0){puts("needs a full kept week");return 1;}
 vector<int> tr;for(int x:wk[tw].at)if(x>=0&&kept[x])tr.push_back(x);if((int)tr.size()!=F)return 1;for(int x:wk[tw].at)if(x>=0&&!kept[x])tr.push_back(x);if((int)tr.size()!=NL)return 1;
 vector<int> big,one;for(int c=0;c<nc;c++)(wt[c]>1?big:one).push_back(c);FILE*O=fopen(a[6],"w");long tried=0,good=0;
 for(int S=0;S<1<<nc;S++){int b1=0,s1=0;for(int c:big)b1+=S>>c&1;for(int c:one)s1+=S>>c&1;if(b1!=m||s1!=sg1)continue;tried++;U X=0,X0=0;for(int c=0;c<nc;c++)if(S>>c&1)X|=7ULL<<(3*c),X0|=1ULL<<(3*c);for(auto&y:op)for(auto&o:y)o.clear();U need=0;
  for(int x=0;x<NB;x++){for(int ty=0;ty<2;ty++)for(int z=0;z<(ty?3:1);z++){U M=0;bool ok=ty?!kept[x]:!(bfix[x]&&!kept[x]);for(auto&[c,k]:gp[x].m)if(S>>c&1){U b=1ULL<<(3*c+(ty?(z-k+3)%3:0));if(M&b)ok=false;M|=b;}msk[x][ty][z]=ok?M:0;if(M)need|=1ULL<<x;if(ok&&M&&bwk[x]!=tw)for(U y=M;y;y&=y-1)op[ty][__builtin_ctzll(y)].push_back({x,z});}}
  bool ok=true;for(int t=0;t<NL&&ok;t++){colv[t].clear();memset(wused,0,sizeof wused);wused[tw]=7;U M=0;int ty=t>=F;for(auto&[c,k]:gp[tr[t]].m)if(S>>c&1)M|=1ULL<<(3*c+(ty?(3-k)%3:0));cdfs(t,ty,(ty?X:X0)&~M,1ULL<<tr[t]);ok=!colv[t].empty();}if(!ok)continue;
  for(int t:tr)need|=1ULL<<t;long s0=sols;memset(pick,0,sizeof pick);found.clear();join(0,0,need,colv);if(sols>s0){good++;for(auto&f:found){if(ac>7){fre.clear();U al=0;for(int i=0;i<NL;i++)al|=f[i];for(int x=0;x<NB;x++)if(!(al>>x&1))fre.push_back(x);memset(occ,0,sizeof occ);vector<U> un0(NL);for(int i=0;i<NL;i++)un0[i]=i<F?X0:X;starts(0,f,un0,S);}fprintf(O,"%d",S);for(int i=0;i<NL;i++)fprintf(O," %llu",(unsigned long long)f[i]);fputs("\n",O);}fflush(O);}}
 printf("%d cycles of 3 + %d kept bowlers exact (%d off): %ld sets tried, %ld possible; lane seasons %ld, covers %ld, nodes %ld, %.1fs\n",m,sg1,v-3*m-sg1,tried,good,ncol,sols,nodes,clock()/1e6); if(ac>7&&!lay.empty()){printf("layouts %ld, fewest visits out %d, kept %zu\n",full,bestout,lay.size());for(size_t n=0;n<lay.size();n++){char nm[200];snprintf(nm,200,"%s_%zu.lan",a[7],n);FILE*h=fopen(nm,"w");fprintf(h,"%d\n",v-3*m-sg1);vector<vector<int>> o(R,vector<int>(G,-1));for(int i=0;i<NB;i++){pair<int,int> p={gp[i].w,gp[i].i};for(int k=0;k<q;k++){int l=lay[n][i]<F?lay[n][i]:F+(lay[n][i]-F)/q*q+((lay[n][i]-F)%q+k)%q;if(gp[i].fx&&k)break;o[p.first][l]=p.second;p=img(p);}}for(auto&w:o)for(int x:w)if(x<0)fprintf(h,"0\n");else fprintf(h,"1 %d\n",x);fclose(h);}}}

/* Coverings by foursomes (every couple shares a group at least once, everyone bowls every week) with a prescribed symmetry group,
   found by annealing. Each new one is rearranged into weeks in every possible way, and lanes are settled completely with col.h.
   usage: sym cfg seed cpu_seconds moves T0 T1 Kmax outfile
   cfg: v R nG ; per element: point images, week images ; nb ; per base week: week number, then v points (foursomes in order).
   Temperatures are in units of one full orbit of couples. */
#include "col.h"
#include <cmath>
#include <set>
#include <map>
static uint64_t s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int v,R,nG,nb,G;static vector<vector<int>> gp,gw;static int id[32][32],osz[500],no;static int tab[500][64],inc[500];
struct BW{int w,mult;vector<int> H;int P[32],pos[32],P0[32];};static BW B[12];static int dum=0;/* DUMMY=n: the last n points are empty seats (n=1: 23 bowlers; n=4: an extra lane pair, four empty seats sitting together or one in each of four trios) */
static bool pure(uint32_t b){return (b>>(v-dum))==0||(b&((1u<<(v-dum))-1));}
static uint64_t mix64(uint64_t x){x^=x>>31;x*=0x9E3779B97F4A7C15ULL;x^=x>>29;x*=0xBF58476D1CE4E5B9ULL;return x^x>>32;}
typedef vector<vector<uint32_t>> Weeks;
static uint64_t inv1(const vector<uint32_t>&bl,int P1,int P2){vector<vector<int>> m(v,vector<int>(v));for(auto b:bl)for(int i=0;i<v;i++)if(b>>i&1)for(int j=0;j<v;j++)if(b>>j&1)m[i][j]++;
 vector<uint64_t> c(v,1);if(P1>=0)c[P1]=777,c[P2]=778;for(int q=v-dum;q<v;q++)c[q]=12345;for(int r=0;r<(P1<0?6:4);r++){vector<uint64_t> d(v),bh(bl.size());for(size_t k=0;k<bl.size();k++){uint64_t h=0;for(int i=0;i<v;i++)if(bl[k]>>i&1)h+=mix64(c[i]+77);bh[k]=mix64(h);}
   vector<uint64_t> bn(bl.size());for(size_t k=0;k<bl.size();k++){uint64_t h=0;for(size_t l=0;l<bl.size();l++)if(l!=k)h+=mix64(bh[l]*31+__builtin_popcount(bl[k]&bl[l]));bn[k]=mix64(bh[k]+3*h);}bh=bn;
   for(int i=0;i<v;i++){uint64_t h=0;for(size_t k=0;k<bl.size();k++)if(bl[k]>>i&1)h+=mix64(bh[k]+5);for(int j=0;j<v;j++)if(j!=i&&m[i][j]>1)h+=mix64(c[j]+99*m[i][j]);d[i]=mix64(c[i]*7+h);}
   c=d;}
 uint64_t h=0;for(auto x:c)h+=mix64(x);return h;}
/* single out every ordered couple in turn; two different 24-bowler coverings agree without this */
static uint64_t inv(const vector<uint32_t>&bl){uint64_t h=inv1(bl,-1,-1);for(int i=0;i<v-dum;i++)for(int j=0;j<v-dum;j++)if(i!=j)h+=mix64(inv1(bl,i,j)+13);return h;}
/* all ways to sort the blocks into weeks */
struct Reso{const uint32_t RM=(1u<<(v-dum))-1;vector<uint32_t> bl;vector<vector<int>> cls;vector<vector<vector<int>>> out;size_t lim;long nodes=0;vector<vector<int>> cur;
 void pc(uint32_t left,vector<int>&c,uint64_t used){if(!left){cls.push_back(c);return;}if(cls.size()>200000)return;int x=__builtin_ctz(left);for(size_t k=0;k<bl.size();k++)if((bl[k]>>x&1)&&(bl[k]&RM&~left)==0){c.push_back(k);pc(left&~bl[k],c,used);c.pop_back();}}
 void rec(uint64_t used,const vector<uint64_t>&cm,const vector<int>&ci){if(out.size()>=lim||nodes>2000000)return;nodes++;uint64_t all=(1ULL<<bl.size())-1;if(used==all){if((int)cur.size()==R)out.push_back(cur);return;}
  /* block with fewest classes */int cnt[64]={0};for(auto m:cm)for(uint64_t t=m;t;t&=t-1)cnt[__builtin_ctzll(t)]++;int b=-1;for(size_t k=0;k<bl.size();k++)if(!(used>>k&1)&&(b<0||cnt[k]<cnt[b]))b=k;if(!cnt[b])return;
  for(size_t i=0;i<cm.size();i++)if(cm[i]>>b&1){vector<uint64_t> n;vector<int> ni;for(size_t j=0;j<cm.size();j++)if(!(cm[j]&cm[i]))n.push_back(cm[j]),ni.push_back(ci[j]);cur.push_back(cls[ci[i]]);rec(used|cm[i],n,ni);cur.pop_back();}}
 void go(const vector<uint32_t>&b,size_t L){bl=b;lim=L;vector<int> c;pc(RM,c,0);vector<uint64_t> cm;vector<int> ci;for(size_t i=0;i<cls.size();i++){uint64_t m=0;for(int k:cls[i])m|=1ULL<<k;cm.push_back(m);ci.push_back(i);}rec(0,cm,ci);}};
/* scoring 0/2/x: every surplus sharing goes unscored on a night of its own for both bowlers; a night in a trio is a lost night already */
static bool score2(const vector<vector<uint32_t>>&W){int n=v-dum;vector<vector<int>> occ(1024);vector<int> lost(32);for(size_t w=0;w<W.size();w++)for(auto b:W[w]){for(int i=0;i<n;i++)if(b>>i&1){if(dum&&(b>>(v-dum)))lost[i]|=1<<w;for(int j=0;j<i;j++)if(b>>j&1)occ[i*32+j].push_back(w);}}
 vector<int> E;for(int e=0;e<1024;e++)if(occ[e].size()>1)E.push_back(e);
 struct F{vector<vector<int>>&o;vector<int>&E,&l;long n;bool r(size_t k){if(k==E.size())return true;if(++n>200000)return false;int a=E[k]/32,b=E[k]%32;auto&q=o[E[k]];for(size_t t=0;t<q.size();t++){int m=0;for(size_t u=0;u<q.size();u++)if(u!=t)m|=1<<q[u];if(m&(l[a]|l[b]))continue;l[a]|=m;l[b]|=m;if(r(k+1))return true;l[a]&=~m;l[b]&=~m;}return false;}}f{occ,E,lost,0};return f.r(0);}
int main(int ac,char**a){FILE*f=fopen(a[1],"r");auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(9);return x;};v=rd();R=rd();nG=rd();G=v/4;gp.assign(nG,vector<int>(v));gw.assign(nG,vector<int>(R));for(int g=0;g<nG;g++){for(int&x:gp[g])x=rd();for(int&x:gw[g])x=rd();}
 nb=rd();for(int b=0;b<nb;b++){B[b].w=rd();for(int i=0;i<v;i++)B[b].P0[i]=rd();for(int g=0;g<nG;g++)if(gw[g][B[b].w]==B[b].w)B[b].H.push_back(g);B[b].mult=nG/B[b].H.size();}
 memset(id,-1,sizeof id);for(int i=0;i<v;i++)for(int j=0;j<i;j++)if(id[i][j]<0){set<pair<int,int>> S;for(auto&g:gp)S.insert({max(g[i],g[j]),min(g[i],g[j])});for(auto&p:S)id[p.first][p.second]=id[p.second][p.first]=no;osz[no++]=S.size();}
 if(getenv("DUMMY"))dum=atoi(getenv("DUMMY"));int maxm=(v==24&&!dum)||v==28?2:3;for(int o=0;o<no;o++)for(int c=0;c<64;c++){int m=c/osz[o];double mm=(double)c/osz[o];(void)m;tab[o][c]=mm<1?(int)lround(osz[o]*(1-mm)):mm>maxm?(int)lround(osz[o]*(mm-maxm)):0;if([&]{for(int q=v-dum;q<v;q++)for(int j=0;j<v;j++)if(j!=q&&id[q][j]==o)return true;return false;}())tab[o][c]=0;}
 s=(atoll(a[2])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);double TL=atof(a[3]);long N=atol(a[4]);double A0=atof(a[5])*nG,A1=atof(a[6])*nG;int K=atoi(a[7]);const char*of=a[8];
 clock_t t0=clock();long runs=0,des=0,tot=0,acc=0,neu=0,resol=0,skipped=0;map<int,long> hs;map<int,long> bestk;set<uint64_t> seen;
 while((clock()-t0)/1e6<TL){runs++;memset(inc,0,sizeof inc);
  for(int b=0;b<nb;b++){BW&W=B[b];memcpy(W.P,W.P0,sizeof W.P);for(int i=0;i<v;i++)W.pos[W.P[i]]=i;}
  auto pi=[&](BW&W,int x,int y,int*xs,int*ys){/* map hx->hy, hy->hx (or hx->hkx when y=kx) */int n=0;bool same=false;for(int h:W.H)if(gp[h][x]==y)same=true;for(int h:W.H){int p=gp[h][x],q=gp[h][y];bool d=false;for(int k=0;k<n;k++)d|=xs[k]==p;if(!d)xs[n]=p,ys[n++]=q;}if(!same){int m=n;for(int k=0;k<m;k++)xs[n]=ys[k],ys[n++]=xs[k];}return n;};
  auto valid=[&](BW&W,int x,int y){int cx=0,cy=0;for(int h:W.H)cx+=gp[h][x]==x,cy+=gp[h][y]==y;return cx==cy&&(x>=v-dum)==(y>=v-dum);};
  auto app=[&](BW&W,int n,int*xs,int*ys){int ps[64];for(int k=0;k<n;k++)ps[k]=W.pos[xs[k]];for(int k=0;k<n;k++)W.P[ps[k]]=ys[k],W.pos[ys[k]]=ps[k];};
  for(int b=0;b<nb;b++)for(int k=0;k<200;k++){int x=rn(v),y=rn(v);if(x==y||!valid(B[b],x,y))continue;int xs[64],ys[64];int n=pi(B[b],x,y,xs,ys);app(B[b],n,xs,ys);}
  for(int b=0;b<nb;b++)for(int i=0;i<v;i++)for(int j=i/4*4;j<i;j++)inc[id[B[b].P[i]][B[b].P[j]]]+=B[b].mult;
  long E=0;for(int o=0;o<no;o++)E+=tab[o][inc[o]];long best=E;double T=A0;
  for(long it=0;it<N&&E;it++){if(!(it&1023))T=A0*pow(A1/A0,(double)it/N);BW&W=B[rn(nb)];int i=rn(v),j=rn(v);if(i/4==j/4)continue;tot++;int x=W.P[i],y=W.P[j];if(dum>1&&(x>=v-dum)!=(y>=v-dum))continue;int d=0;
   auto ch=[&](int o,int c){d-=tab[o][inc[o]];inc[o]+=c;d+=tab[o][inc[o]];};
   if(W.H.size()==1){int c=W.mult;int gi=i/4*4,gj=j/4*4;for(int k=gi;k<gi+4;k++)if(k!=i){ch(id[x][W.P[k]],-c);ch(id[y][W.P[k]],c);}for(int k=gj;k<gj+4;k++)if(k!=j){ch(id[y][W.P[k]],-c);ch(id[x][W.P[k]],c);}
    if(d<=0||rn(1u<<30)<(1u<<30)*exp(-d/T)){acc++;E+=d;W.P[i]=y;W.P[j]=x;W.pos[y]=i;W.pos[x]=j;}
    else{for(int k=gi;k<gi+4;k++)if(k!=i){inc[id[x][W.P[k]]]+=c;inc[id[y][W.P[k]]]-=c;}for(int k=gj;k<gj+4;k++)if(k!=j){inc[id[y][W.P[k]]]+=c;inc[id[x][W.P[k]]]-=c;}}
   }else{if(!valid(W,x,y))continue;int xs[64],ys[64];int n=pi(W,x,y,xs,ys);int gm=0;for(int k=0;k<n;k++)gm|=1<<(W.pos[xs[k]]/4);auto al=[&](int c){for(int g=0;g<G;g++)if(gm>>g&1)for(int p=4*g+1;p<4*g+4;p++)for(int q=4*g;q<p;q++)ch(id[W.P[p]][W.P[q]],c);};
    al(-W.mult);app(W,n,xs,ys);al(W.mult);if(d<=0||rn(1u<<30)<(1u<<30)*exp(-d/T)){acc++;E+=d;}else{al(-W.mult);app(W,n,ys,xs);al(W.mult);}}
   if(E<best)best=E;}
  hs[best]++;if(E)continue;des++;
  vector<uint32_t> bl;for(int b=0;b<nb;b++){set<uint32_t> done;set<int> wk;for(int g=0;g<nG;g++){if(!wk.insert(gw[g][B[b].w]).second)continue;for(int k=0;k<G;k++){uint32_t m=0;for(int q=0;q<4;q++)m|=1u<<gp[g][B[b].P[4*k+q]];if(pure(m))bl.push_back(m);}}}
  /* recheck from scratch */{int m[32][32]={{0}};if(dum<4&&(int)bl.size()!=G*R){puts("bad block count");return 1;}for(auto x:bl)for(int i=0;i<v;i++)if(x>>i&1)for(int j=0;j<v;j++)if(x>>j&1)m[i][j]++;for(int i=0;i<v-dum;i++)for(int j=0;j<v-dum;j++)if(!m[i][j]){puts("MISCOUNT");return 1;}}
  uint64_t h=inv(bl);if(!seen.insert(h).second)continue;neu++;
  Reso Q;Q.go(bl,v==20?2000:3000);if(Q.out.size()>=Q.lim||Q.nodes>2000000||Q.cls.size()>200000)skipped++;int bk=99;
  FILE*o=fopen(of,"a");fprintf(o,"D %016llx classes %zu ways %zu",(unsigned long long)h,Q.cls.size(),Q.out.size());
  Season bs;for(auto&W:Q.out){resol++;vector<vector<uint32_t>> ww;Season S;S.v=v-dum;S.G=G;S.R=R;for(auto&c:W){vector<uint32_t> q;vector<vector<int>> gs;for(int k:c){q.push_back(bl[k]);vector<int> p;for(int i=0;i<v-dum;i++)if(bl[k]>>i&1)p.push_back(i);gs.push_back(p);}ww.push_back(q);S.w.push_back(gs);}
   bool two=v==20||dum;if(two&&!score2(ww))continue;if(two&&bk==99)bk=50;
   for(int k=0;k<=min(K,bk-1);k++){ColSolver C;int r=C.solve(S,k,200000);if(r<0){fprintf(o," undecided%d",k);continue;}if(r==1){bk=k;fprintf(o,"\nSOLVED %d ",k);auto L=C.lanes();for(int w=0;w<R;w++)for(int g=0,GG=S.w[w].size();g<GG;g++){fprintf(o,"%d",L[w][g]);for(int p:S.w[w][g])fprintf(o," %d",p);fprintf(o,g+1<GG?",":w+1<R?"|":"\n");}
     printf("%s seed %s: %d off, design %ld (%016llx) %.0fs\n",a[1],a[2],k,neu,(unsigned long long)h,(clock()-t0)/1e6);fflush(stdout);break;}}
   if(!bk)break;}
  bestk[bk]++;fprintf(o," best %d\nB",bk);for(auto x:bl)fprintf(o," %x",x);fprintf(o,"\n");fclose(o);}
 double sec=(clock()-t0)/1e6;printf("%s seed %s: runs %ld, solved %ld, new %ld, arrangements %ld, capped %ld, %.1fM moves/s, accept %.3f; least left:",a[1],a[2],runs,des,neu,resol,skipped,tot/sec/1e6,(double)acc/tot);int c=0;for(auto&p:hs)if(c++<6)printf(" %d:%ld",p.first,p.second);printf("; best off:");for(auto&p:bestk)printf(" %d:%ld",p.first,p.second);puts("");}

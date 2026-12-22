/* Copy of ../26-hybrid-lanes/z9.cpp that saves every set of groups it finds, for lanes with less symmetry (slan.cpp).
   36 bowlers, one meeting, with a symmetry of order 9: four cycles of 9 bowlers, weeks 9 + 3 + (fixed), lane pairs 9 + (G-9 fixed).
   Parts of a season (each is a base week, the symmetry makes the rest):
     F   nine weeks: f fours and t trios
     T   three weeks, each kept by the cube of the symmetry. A: 4 trios + 6 fours (one trio is a whole coset {x,x+3,x+6}); B: 8 trios + 3 fours (two are)
     D   one week of 18 doubles, two orbits      Q   fixed weeks of 9 fours, one orbit each
   seasons: 0/1/11 = F(9,0) A;  1/2/10 = F(9,0) B D;  1/5/8 = F(6,4) B D Q;  0/7/7 = F(3,8) A Q Q.   Couple orbits: 70, each to be covered once.
   After the groups are found, lanes are annealed with one count per bowler cycle and lane pair; 0 misses = exact lanes for all 36.
   usage: z9 G f t A|B D Q seed cpu_seconds moves T0 T1 outprefix [stop after] */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <ctime>
#include <algorithm>
#include <vector>
using namespace std;static uint64_t s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int id[36][36],cnt[70],G,f,t,D,Q;static char TT;static long hs[60];
static inline int c2(int x){return (x-1)*(x-1);}static int AD[9][9],SU[9][9];/* the group of order 9: Z9, or Z3xZ3 when GRP=1 (element 3h+r; {0,3,6} is the subgroup used by T in both) */
static inline int sg(int x,int k){return x/9*9+AD[x%9][k];}
/* one flat list of places; groups are ranges. part: 0 F, 1 T, 2 D, 3.. Q */
struct Gr{int a,b,part,coset;};static vector<Gr> gr;static int P[80],go[80],np,tr[4],need;static vector<int> mv;
static inline void ad(int o,int d,int&e){int&c=cnt[o];e-=c2(c);c+=d;e+=c2(c);}
static int side(int i,int x,int d){const Gr&g=gr[go[i]];int e=0;if(g.coset){ad(id[x][sg(x,3)],d,e);return e;}for(int j=g.a;j<g.b;j++)if(j!=i)ad(id[x][P[j]],d,e);return e;}
static int c[4][12];static inline int pen(int x){return x<1?1-x:x>2?x-2:0;}
static vector<int> Fg,Tg,Cg,Dg;static int LF[12],LC[12],LT[3],LD[4],mis;
static inline void put(int g,int l,int d){for(int i=gr[g].a;i<gr[g].b;i++){int x=P[i];c[x/9][l<9?SU[l][x%9]:l]+=d;}}
static bool lanes(int RS,long N){mis=99;for(int rs=0;rs<RS;rs++){memset(c,0,sizeof c);for(int l=0;l<G;l++)LF[l]=l<(int)Fg.size()?Fg[l]:-1;for(int l=G-1;l>0;l--)swap(LF[l],LF[rn(l+1)]);for(int l=0;l<G;l++)if(LF[l]>=0)put(LF[l],l,1);
  for(int l=9;l<G;l++)LC[l]=l-9<(int)Cg.size()?Cg[l-9]:-1;if(G>10&&rn(2))swap(LC[9],LC[10]);for(int l=9;l<G;l++)if(LC[l]>=0)put(LC[l],l,1);int o[3]={0,1,2};for(int i=2;i>0;i--)swap(o[i],o[rn(i+1)]);for(int i=0;i<3;i++)put(Tg[i],LT[i]=o[i]+3*rn(3),1);for(size_t i=0;i<Dg.size();i++)put(Dg[i],LD[i]=rn(9),1);
  auto en=[&]{int e=0;for(int o=0;o<4;o++)for(int l=0;l<G;l++)e+=pen(c[o][l]);return e;};int E=en();
  for(long it=0;it<N&&E;it++){double T=0.9-0.6*it/N;auto ok=[&](int e){return e<=E||rn(1<<30)<(1<<30)*exp((E-e)/T);};int q=rn(10);
   if(q<6){int x=rn(G),y=rn(G);if(x==y)continue;int a=LF[x],b=LF[y];auto z=[&](int a,int b,int d){if(a>=0)put(a,x,d);if(b>=0)put(b,y,d);};z(a,b,-1);z(b,a,1);int e=en();if(ok(e)){E=e;swap(LF[x],LF[y]);}else{z(b,a,-1);z(a,b,1);}}
   else if(q<8||Dg.empty()){int i=rn(3),j=rn(3),li=LT[i],lj=LT[j],ni=lj%3+3*rn(3),nj=li%3+3*rn(3);put(Tg[i],li,-1);if(i!=j)put(Tg[j],lj,-1);put(Tg[i],ni,1);if(i!=j)put(Tg[j],nj,1);int e=en();if(ok(e)){E=e;LT[i]=ni;if(i!=j)LT[j]=nj;}else{put(Tg[i],ni,-1);if(i!=j)put(Tg[j],nj,-1);put(Tg[i],li,1);if(i!=j)put(Tg[j],lj,1);}}
   else if(q<9||Cg.empty()||G<11){int i=rn(Dg.size()),l=rn(9);put(Dg[i],LD[i],-1);put(Dg[i],l,1);int e=en();if(ok(e)){E=e;LD[i]=l;}else{put(Dg[i],l,-1);put(Dg[i],LD[i],1);}}
   else{auto z=[&](int d){for(int l=9;l<11;l++)if(LC[l]>=0)put(LC[l],l,d);};z(-1);swap(LC[9],LC[10]);z(1);int e=en();if(ok(e))E=e;else{z(-1);swap(LC[9],LC[10]);z(1);}}}
  mis=min(mis,E);if(!E)return true;}return false;}
int main(int ac,char**a){if(ac<13)return 1;{bool z=getenv("GRP")&&atoi(getenv("GRP"));for(int i=0;i<9;i++)for(int j=0;j<9;j++){int k=z?(i/3+j/3)%3*3+(i+j)%3:(i+j)%9;AD[i][j]=k;SU[k][j]=i;}}G=atoi(a[1]);f=atoi(a[2]);t=atoi(a[3]);TT=a[4][0];D=atoi(a[5]);Q=atoi(a[6]);s=(atoll(a[7])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);double TL=atof(a[8]);long N=atol(a[9]);double A0=atof(a[10]),A1=atof(a[11]);/* environment MANY=k: also save k more lane layouts of each set of groups */int stop=ac>13?atoi(a[13]):5;
 int n=0;memset(id,-1,sizeof id);for(int i=0;i<36;i++)for(int j=0;j<i;j++)if(id[i][j]<0){for(int k=0;k<9;k++)id[sg(i,k)][sg(j,k)]=id[sg(j,k)][sg(i,k)]=n;n++;}if(n!=70)return 1;need=3*t/4;
 auto add=[&](int k,int part,int cs){gr.push_back({np,np+k,part,cs});for(int i=0;i<k;i++)go[np++]=gr.size()-1;return (int)gr.size()-1;};for(int i=0;i<f;i++)Fg.push_back(add(4,0,0));for(int i=0;i<t;i++)Fg.push_back(add(3,0,0));int T0=np;
 if(TT=='A'){Cg={add(1,1,1)};Tg.push_back(add(3,1,0));Tg.push_back(add(4,1,0));Tg.push_back(add(4,1,0));}else{Cg.push_back(add(1,1,1));Cg.push_back(add(1,1,1));for(int k:{3,3,4})Tg.push_back(add(k,1,0));}int D0=np;if(D){Dg.push_back(add(2,2,0));Dg.push_back(add(2,2,0));}int Q0=np;for(int i=0;i<Q;i++)Dg.push_back(add(4,3+i,0));
 int m0=TT=='A'?T0+4:T0,m1=TT=='A'?T0+12:T0+8;clock_t t0=clock();long runs=0,des=0,ex=0,tot=0,lh[30]={0};
 while((clock()-t0)/1e6<TL){runs++;for(int i=0;i<36;i++)P[i]=i;for(int i=35;i>0;i--)swap(P[i],P[rn(i+1)]);
  if(TT=='A'){for(int o=0;o<4;o++)P[T0+o]=9*o;for(int i=0;i<8;i++)P[T0+4+i]=i/2*9+1+i%2+3*rn(3);}else{for(int o=0;o<4;o++)P[T0+8+o]=9*o;for(int i=0;i<8;i++)P[T0+i]=i/2*9+1+i%2+3*rn(3);}for(int i=m1-m0-1;i>0;i--)swap(P[m0+i],P[m0+rn(i+1)]);
  if(D){for(int i=0;i<4;i++)P[D0+i]=9*i+rn(9);for(int i=3;i>0;i--)swap(P[D0+i],P[D0+rn(i+1)]);}for(int i=0;i<4*Q;i++)P[Q0+i]=i%4*9+rn(9);
  memset(cnt,0,sizeof cnt);memset(tr,0,sizeof tr);for(int i=0;i<36;i++)tr[P[i]/9]+=gr[go[i]].b-gr[go[i]].a==3;for(auto&g:gr){if(g.coset)cnt[id[P[g.a]][sg(P[g.a],3)]]++;else for(int i=g.a;i<g.b;i++)for(int j=g.a;j<i;j++)if(P[i]!=P[j])cnt[id[P[i]][P[j]]]++;}
  int E=0;for(int x:cnt)E+=c2(x);auto fe=[&]{int e=0;for(int o=0;o<4;o++)e+=2*(tr[o]-need)*(tr[o]-need);return e;};E+=fe();double T=A0;int om=np-36;
  for(long it=0;it<N&&E;it++){if(!(it&1023))T=A0*pow(A1/A0,(double)it/N);tot++;int i,j=-1,x,y=-1,nx,ny=-1;if(rn(100)<70){i=rn(36);j=rn(36);if(go[i]==go[j])continue;nx=P[j];ny=P[i];}else{i=36+rn(om);if(i<D0){if(i<m0||i>=m1)continue;if(rn(3)){j=m0+rn(m1-m0);if(go[i]==go[j])continue;nx=P[j];ny=P[i];}else nx=sg(P[i],3+3*rn(2));}else if(i<Q0&&rn(2)){j=D0+rn(4);if(go[i]==go[j])continue;nx=P[j];ny=P[i];}else nx=sg(P[i],1+rn(8));}
   x=P[i];if(j>=0)y=P[j];int d=side(i,x,-1);if(j>=0)d+=side(j,y,-1);bool ff=i<36&&(go[i]<f)!=(go[j]<f);int f0=0;if(ff)f0=fe();P[i]=nx;if(j>=0)P[j]=ny;d+=side(i,nx,1);if(j>=0)d+=side(j,ny,1);int q=go[i]<f?1:-1;if(ff){tr[x/9]+=q;tr[y/9]-=q;d+=fe()-f0;}
   if(d<=0||rn(1<<30)<(1<<30)*exp(-d/T))E+=d;else{side(i,nx,-1);if(j>=0)side(j,ny,-1);P[i]=x;if(j>=0)P[j]=y;side(i,x,1);if(j>=0)side(j,y,1);if(ff){tr[x/9]-=q;tr[y/9]+=q;}}}
  hs[min(E,59)]++;if(E)continue;des++;bool ok=lanes(10,100000);int alt=0;if(!ok){/* same groups, other base weeks: slide each orbit of F so that the base week still holds everyone once */
   int P0[36];memcpy(P0,P,sizeof P0);int bm=mis;auto rec=[&](auto&&self,size_t i,uint64_t u)->bool{if(i==Fg.size()){alt++;bool y=lanes(5,100000);bm=min(bm,mis);return y;}const Gr&g=gr[Fg[i]];for(int k=0;k<(i?9:1);k++){uint64_t m=0;for(int j=g.a;j<g.b;j++)m|=1ULL<<(P[j]=sg(P0[j],k));if(!(m&u)&&self(self,i+1,u|m))return true;}return false;};ok=rec(rec,0,0);mis=bm;if(!ok)memcpy(P,P0,sizeof P0);printf("group set %ld: %d base weeks, lane misses %d\n",des,alt,bm);fflush(stdout);}
  lh[min(mis,29)]++;ex++;/* 11-left-files: every set of groups is saved, lanes or not */printf("%s: design %ld, run %ld, %.0fs\n",ok?"EXACT":"groups only",des,runs,(clock()-t0)/1e6);fflush(stdout);
  int many=getenv("MANY")?atoi(getenv("MANY")):0;for(int m=0;m<=many;m++){if(m&&!lanes(30,60000))continue;
  char nm[150],n2[160];if(m)snprintf(nm,150,"%s_%s_%ld_m%d.txt",a[12],a[7],ex,m);else snprintf(nm,150,"%s_%s_%ld.txt",a[12],a[7],ex);snprintf(n2,160,"%s.out",nm);FILE*h=fopen(nm,"w"),*o=fopen(n2,"w");int R=12+D+Q;fprintf(h,"36 %d %d\n",G,R);fprintf(o,"0\n");
  auto week=[&](vector<pair<int,vector<int>>> w){fprintf(h,"%zu",w.size());vector<vector<int>> at(G);int k=0;for(auto&z:w){at[z.first].push_back(k++);fprintf(h,"  %zu",z.second.size());for(int x:z.second)fprintf(h," %d",x);}fprintf(h,"\n");for(auto&z:at){fprintf(o,"%zu",z.size());for(int x:z)fprintf(o," %d",x);fprintf(o,"\n");}};
  auto im=[&](int g,int l,int k){vector<int> v;for(int i=gr[g].a;i<gr[g].b;i++)v.push_back(sg(P[i],k));if(gr[g].coset){v.push_back(sg(v[0],3));v.push_back(sg(v[0],6));}return make_pair(l<9?AD[l][k]:l,v);};
  for(int k=0;k<9;k++){vector<pair<int,vector<int>>> w;for(int l=0;l<G;l++)if(LF[l]>=0)w.push_back(im(LF[l],l,k));week(w);}for(int k=0;k<3;k++){vector<pair<int,vector<int>>> w;for(int l=9;l<G;l++)if(LC[l]>=0)w.push_back(im(LC[l],l,k));for(int i=0;i<3;i++)for(int j=0;j<9;j+=3)w.push_back(im(Tg[i],LT[i],AD[k][j]));week(w);}
  size_t di=0;if(D){vector<pair<int,vector<int>>> w;for(;di<2;di++)for(int k=0;k<9;k++)w.push_back(im(Dg[di],LD[di],k));week(w);}for(;di<Dg.size();di++){vector<pair<int,vector<int>>> w;for(int k=0;k<9;k++)w.push_back(im(Dg[di],LD[di],k));week(w);}fclose(h);fclose(o);}if(ex>=stop)break;}
 for(int i=0;i<60;i++)if(hs[i])printf("%d:%ld ",i,hs[i]);printf("\nruns %ld group sets %ld exact %ld; lane misses:",runs,des,ex);for(int i=0;i<30;i++)if(lh[i])printf(" %d:%ld",i,lh[i]);printf("; %.1fM moves/s\n",tot/((clock()-t0)/1e6)/1e6);}

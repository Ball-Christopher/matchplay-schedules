/* Lanes for fixed weeks (wraps only in a kept week of doubles) under a symmetry g of prime order q moving bowlers, weeks and lane pairs. g is given on the bowlers (cycles of q, or kept bowlers);
   lane pairs: F fixed, the rest in cycles of q. Only one bowler per cycle and one week per cycle of weeks are kept.    usage: slan season.txt perm.txt F seed restarts moves T0 T1 B out     (B = extra cost of a bowler being off, in tenths of a visit) */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <ctime>
#include <vector>
#include <algorithm>
#include <map>
using namespace std;typedef uint64_t U;static U s;static inline uint32_t rn(uint32_t n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int v,G,R,q,F,g[64],cls[64],sh[64],nc;static vector<vector<vector<int>>> W;
struct Gp{vector<pair<int,int>> m;int w,i;bool fx;};static vector<Gp> gp;static int wt[64];/* bowlers in each cycle: q, or 1 for a bowler who is kept *//* representatives: (cycle, shift) of each member that counts */
struct Wk{bool fx;vector<int> at;int w;};/* moving: at[lane]=group or -1. fixed: at[slot]: slot<F fixed lanes, then F+j = lane cycle j; off[] = start in the cycle */
static vector<Wk> wk;static int lam[16][8];static int cnt[64][16],dev[64],D[64],pen[40];static int st[256];
static inline int L(int l,int a){return lam[l][a];}
static int put(int x,int l,int d){int e=0;for(auto&[c,a]:gp[x].m){int z=lam[l][a];int&k=cnt[c][z];int p=pen[k+d]-pen[k];k+=d;if(p){e+=wt[c]*(D[dev[c]+p]-D[dev[c]]);dev[c]+=p;}}return e;}
int main(int ac,char**a){FILE*f=fopen(a[1],"r");if(fscanf(f,"%d %d %d",&v,&G,&R)!=3)return 1;W.resize(R);map<vector<int>,pair<int,int>> ix;for(int w=0;w<R;w++){int n;if(fscanf(f,"%d",&n)!=1)return 1;W[w].resize(n);for(int i=0;i<n;i++){int k;if(fscanf(f,"%d",&k)!=1)return 1;W[w][i].resize(k);for(int&x:W[w][i])if(fscanf(f,"%d",&x)!=1)return 1;auto t=W[w][i];sort(t.begin(),t.end());ix[t]={w,i};}}
 f=fopen(a[2],"r");for(int i=0;i<v;i++)if(fscanf(f,"%d",&g[i])!=1)return 1;F=atoi(a[3]);s=(atoll(a[4])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);int RS=atoi(a[5]);long N=atol(a[6]);double T0=atof(a[7]),T1=atof(a[8]);int B=atoi(a[9]);
 memset(cls,-1,sizeof cls);for(int i=0;i<v;i++)if(cls[i]<0){int x=i,k=0;do{cls[x]=nc;sh[x]=k++;x=g[x];}while(x!=i);if(k>1)q=k;wt[nc]=k;nc++;}
 if((G-F)%q){puts("lanes");return 1;}for(int l=0;l<G;l++)for(int k=0;k<q;k++)lam[l][k]=l<F?l:F+(l-F)/q*q+((l-F)%q-k+q)%q;
 auto img=[&](pair<int,int> p){auto t=W[p.first][p.second];for(int&x:t)x=g[x];sort(t.begin(),t.end());auto it=ix.find(t);if(it==ix.end()){puts("not a symmetry");exit(1);}return it->second;};
 vector<int> dw(R,0);for(int w=0;w<R;w++)if(!dw[w]){int w2=img({w,0}).first;for(size_t i=0;i<W[w].size();i++)if(img({w,(int)i}).first!=w2){puts("weeks not kept");return 1;}Wk k;k.w=w;k.fx=w2==w;for(int x=w;!dw[x];x=img({x,0}).first)dw[x]=1;
   vector<int> dg(W[w].size(),0);vector<int> fx,mv;for(size_t i=0;i<W[w].size();i++)if(!dg[i]){Gp z;z.w=w;z.i=i;z.fx=false;if(k.fx){auto j=img({w,(int)i});z.fx=j.second==(int)i;for(auto p=j;p.second!=(int)i;p=img(p))dg[p.second]=1;}for(int x:W[w][i]){if(z.fx){if(sh[x]==0)z.m.push_back({cls[x],0});}else if(wt[cls[x]]==1)for(int k2=0;k2<q;k2++)z.m.push_back({cls[x],k2});else z.m.push_back({cls[x],sh[x]});}(z.fx?fx:mv).push_back(gp.size());gp.push_back(z);}
   if(!k.fx){for(int x:fx)mv.push_back(x);k.at.assign(G,-1);if((int)mv.size()>G){puts("groups");return 1;}for(size_t i=0;i<mv.size();i++)k.at[i]=mv[i];}else{int C=(G-F)/q,cp=W[w][0].size()==2?2:1;/* a week of doubles: two matches to a lane pair */if((int)fx.size()>F||(int)mv.size()>C*cp){printf("does not fit: week %d has %zu kept groups and %zu cycles\n",w+1,fx.size(),mv.size());return 1;}k.at.assign(F+C*cp,-1);for(size_t i=0;i<fx.size();i++)k.at[i]=fx[i];for(size_t i=0;i<mv.size();i++)k.at[F+i]=mv[i];}wk.push_back(k);}
 int lo=R/G,hi=(R+G-1)/G;for(int x=0;x<40;x++)pen[x]=x<lo?lo-x:x>hi?x-hi:0;for(int x=0;x<64;x++)D[x]=10*x+(x?B:0);printf("order %d, cycles %d, base weeks %zu, group cycles %zu\n",q,nc,wk.size(),gp.size());
 int bo=99,be=1<<30;vector<int> bst;long hs[64]={0},tot=0;clock_t t0=clock();static int lim[4096];
 for(int r=0;r<RS;r++){memset(cnt,0,sizeof cnt);for(int c=0;c<nc;c++)dev[c]=lo*G;int E=0;for(int c=0;c<nc;c++)E+=wt[c]*D[dev[c]];
  for(auto&k:wk){int n=k.at.size();if(!k.fx){for(int i=n-1;i>0;i--)swap(k.at[i],k.at[rn(i+1)]);for(int l=0;l<n;l++)if(k.at[l]>=0)E+=put(k.at[l],st[k.at[l]]=l,1);}else{for(int i=F-1;i>0;i--)swap(k.at[i],k.at[rn(i+1)]);for(int i=n-1;i>F;i--)swap(k.at[i],k.at[F+rn(i-F+1)]);for(int i=0;i<n;i++)if(k.at[i]>=0)E+=put(k.at[i],st[k.at[i]]=i<F?i:F+(i-F)%((G-F)/q)*q+rn(q),1);}}
  int rb=99;double T=T0;for(long it=0;it<N;it++){if(!(it&4095)){T=T0*pow(T1/T0,(double)it/N);for(int i=0;i<4096;i++)lim[i]=(int)min(1e6,-10*T*log((i+.5)/4096));}
   Wk&k=wk[rn(wk.size())];int x,y,nx=-1,ny=-1;int n=k.at.size();if(!k.fx){x=rn(n);y=rn(n);if(x==y)continue;nx=y;ny=x;}else{bool lowr=F&&rn(n)<(uint32_t)F;int C=n-F;if(lowr){x=rn(F);y=rn(F);if(x==y)continue;nx=y;ny=x;}else{x=F+rn(C);y=F+rn(C);nx=F+(y-F)%((G-F)/q)*q+rn(q);ny=F+(x-F)%((G-F)/q)*q+rn(q);if(x==y&&k.at[x]<0)continue;}}
   int A=k.at[x],Bb=k.at[y];if(A<0&&Bb<0)continue;tot++;int d=0,oa=A>=0?st[A]:0,ob=Bb>=0?st[Bb]:0;if(x==y){d+=put(A,oa,-1);d+=put(A,nx,1);if(d<=lim[rn(4096)]){E+=d;st[A]=nx;}else{put(A,nx,-1);put(A,oa,1);continue;}}
   else{if(A>=0)d+=put(A,oa,-1);if(Bb>=0)d+=put(Bb,ob,-1);if(A>=0)d+=put(A,nx,1);if(Bb>=0)d+=put(Bb,ny,1);if(d<=lim[rn(4096)]){E+=d;swap(k.at[x],k.at[y]);if(A>=0)st[A]=nx;if(Bb>=0)st[Bb]=ny;}else{if(Bb>=0)put(Bb,ny,-1);if(A>=0)put(A,nx,-1);if(Bb>=0)put(Bb,ob,1);if(A>=0)put(A,oa,1);continue;}}
   if(d<0){int o=0;for(int c=0;c<nc;c++)o+=dev[c]>0?wt[c]:0;rb=min(rb,o);if(o<bo||(o==bo&&E<be)){bo=o;be=E;bst.assign(st,st+gp.size());if(!E)break;}}}
  {int save[64][16];memcpy(save,cnt,sizeof cnt);memset(cnt,0,sizeof cnt);for(size_t i=0;i<gp.size();i++)put(i,st[i],1);if(memcmp(save,cnt,sizeof cnt)){puts("DRIFT");return 1;}}hs[min(rb,63)]++;if(!bo)break;}
 printf("best: %d bowlers off, visits out %d; %.1fM moves/s;",bo,(be-B*bo)/10,tot/((clock()-t0)/1e6)/1e6);for(int i=0;i<64;i++)if(hs[i])printf(" %d:%ld",i,hs[i]);puts("");
 FILE*h=fopen(a[10],"w");fprintf(h,"%d\n",bo);vector<vector<vector<int>>> o(R,vector<vector<int>>(G));for(size_t i=0;i<gp.size();i++){pair<int,int> p={gp[i].w,gp[i].i};for(int k=0;k<q;k++){int l=bst[i]<F?bst[i]:F+(bst[i]-F)/q*q+((bst[i]-F)%q+k)%q;if(gp[i].fx&&k)break;o[p.first][l].push_back(p.second);p=img(p);}}
 for(auto&w:o)for(auto&x:w){fprintf(h,"%zu",x.size());for(int y:x)fprintf(h," %d",y);fputs("\n",h);}fclose(h);}

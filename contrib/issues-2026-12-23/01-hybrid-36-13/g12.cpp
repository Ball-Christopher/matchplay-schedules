/* 36 bowlers, 13 weeks, 1/2/10 on eleven lane pairs, with a group G of order 12 moving bowlers, weeks and lane pairs together (GRP=0: Z12, GRP=1: dicyclic; both have one involution h).
   Bowlers: three copies of G, bowler 12*o+g, G acts by left multiplication. Twelve weeks are one orbit: base week of 7 fours, 2 trios and a double (10 groups).
   Kept week: 6 fours {x,hx,y,hy} on copies 1 and 2, and 6 doubles {x,hx} on copy 0. Every couple orbit is covered once: 49 by the base week, 5 by the kept week.
   Lane pairs: orbits 6+3+2 or 6+3+1+1. The kept week's fours fill the orbit of 6, its doubles share the orbit of 3 (three wrapped lane pairs, no others in the season).
   A counter (copy, lane pair) says how often bowler e of that copy visits it. 13 visits with nothing over 2 and at most two 2s means exact.
   For every set of groups, all base weeks that give the same groups are tried, and all lanes for each (complete search), on eleven lane pairs (6+3+2, 6+3+1+1) and on ten (6+3+1; at most three 2s).
   usage: g12 seed cpu_seconds wanted moves T0 T1 out_prefix [layouts saved per set and kind, default 40]     READ=file with base weeks (36 numbers each, lines "BASE ...") skips the search for groups */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
#include <ctime>
#include <algorithm>
#include <vector>
using namespace std;typedef uint64_t U;static U s;static inline int rd(int n){s^=s<<13;s^=s>>7;s^=s<<17;return ((s>>32)*n)>>32;}
static int M[12][12],inv[12],id[36][36],NO,h,cn[80],P[36],A[36],B[36],tr[3],db[3],gi[36];static int TWO;static const int sz[10]={4,4,4,4,4,4,4,3,3,2};
static inline int c1(int x){return (x-1)*(x-1);}static inline int mu(int g,int x){return x/12*12+M[g][x%12];}static inline void bump(int k,int d,int&e){int&c=cn[k];e-=c1(c);c+=d;e+=c1(c);}
static inline int sl(int i,int x,int d){int e=0;for(int j=A[i];j<B[i];j++)if(j!=i)bump(id[x][P[j]],d,e);return e;}
static int bal(){int e=0;for(int o=0;o<3;o++)e+=(tr[o]-2)*(tr[o]-2)+2*(db[o]-(o>0))*(db[o]-(o>0));return 2*e;}
static int full(){memset(cn,0,sizeof cn);memset(tr,0,sizeof tr);memset(db,0,sizeof db);for(int o=0;o<3;o++)cn[id[12*o][mu(h,12*o)]]++;cn[id[12][24]]++;cn[id[12][mu(h,24)]]++;for(int i=0;i<36;i++){for(int j=A[i];j<i;j++)cn[id[P[i]][P[j]]]++;if(gi[i]==7||gi[i]==8)tr[P[i]/12]++;if(gi[i]==9)db[P[i]/12]++;}int e=0;for(int k=0;k<NO;k++)e+=c1(cn[k]);return e+bal();}
/* lanes */
static int LS,act[12][11],bs[4];static U con[10][11][3],K0[3],TW=0x22222222222ULL,FV=0x55555555555ULL,EI=0x88888888888ULL;static int bk[10],LA[11],Bl[10][4];static long nodes;static int sF,sD;
static inline bool ok(U x){return !((x+FV)&EI)&&__builtin_popcountll(x&TW)<=TWO;}
static int LN,E0;static long found;static void hitf();
static void dfs(int l,U a,U b,U c,int used,int e){nodes++;if(l==LN){found++;hitf();return;}for(int g=0;g<10;g++)if(!(used>>g&1)){U x=a+con[g][l][0],y=b+con[g][l][1],z=c+con[g][l][2];if(ok(x)&&ok(y)&&ok(z)){LA[l]=g;dfs(l+1,x,y,z,used|1<<g,e);}}if(e<E0){LA[l]=-1;dfs(l+1,a,b,c,used,e+1);}}
static vector<vector<int>> lsets;static void lanes_setup(int which){/* coset actions for subgroups of order 2, 4, 6 (and 12) */auto sub=[&](vector<int> gen){vector<int> S={0};bool u[12]={1};for(size_t i=0;i<S.size();i++)for(int g:gen){int x=M[S[i]][g];if(!u[x])u[x]=1,S.push_back(x);}return S;};
 int e4=-1,e6=-1;for(int g=0;g<12;g++){int n=1,x=g;while(x)x=M[x][g],n++;if(n==4&&e4<0)e4=g;if(n==6&&e6<0)e6=g;}vector<vector<int>> K={sub({h}),sub({e4})};if(which==2)K.push_back(sub({e4,e6}));else if(which==0)K.push_back(sub({e6}));else{K.push_back(sub({e4,e6}));K.push_back(sub({e4,e6}));}
 int L=0;for(size_t q=0;q<K.size();q++){bs[q]=L;auto&S=K[q];int cid[12];memset(cid,-1,sizeof cid);vector<int> rep;for(int g=0;g<12;g++)if(cid[g]<0){for(int k:S)cid[M[g][k]]=rep.size();rep.push_back(g);}for(size_t i=0;i<rep.size();i++)for(int g=0;g<12;g++)act[g][L+i]=L+cid[M[g][rep[i]]];L+=rep.size();}LN=which==2?10:11;TWO=13-LN;E0=LN-10;if(L!=LN){printf("lanes %d\n",L);exit(1);}}
static void lanes(){for(int g=0;g<10;g++)for(int l=0;l<LN;l++){con[g][l][0]=con[g][l][1]=con[g][l][2]=0;for(int j=0;j<sz[g];j++){int x=Bl[g][j];con[g][l][x/12]+=1ULL<<4*act[inv[x%12]][l];}}
 for(sD=0;sD<3;sD++){sF=0;K0[0]=1ULL<<4*(bs[1]+sD);/* bowler e of copy 0 is in the double {e,h} on lane sD of the 3-orbit */K0[1]=K0[2]=1ULL<<4*(bs[0]+sF);dfs(0,K0[0],K0[1],K0[2],0,0);}}

static int des,grp,keepn=40;static long seed;static const char*pre;static long tot[3];static int WK;
static void hitf(){if(tot[WK]+found>keepn)return;char nm[200];snprintf(nm,200,"%s_%dL%d_%ld_%d_%ld.lan",pre,LN,grp,seed,des,tot[WK]+found+(WK==1?1000:0));FILE*f=fopen(nm,"w");fprintf(f,"36 %d 13\n",LN);
  for(int g=0;g<12;g++){vector<int> at[11];for(int l=0;l<LN;l++)if(LA[l]>=0)for(int j=0;j<sz[LA[l]];j++)at[act[g][l]].push_back(mu(g,Bl[LA[l]][j]));for(int l=0;l<LN;l++){fprintf(f,"%zu",at[l].size());for(int x:at[l])fprintf(f," %d",x);fputs("\n",f);}}
  vector<int> at[11];bool u[12]={0};for(int g=0;g<12;g++)if(!u[g]){u[g]=u[M[g][h]]=true;for(int x:{12,12+h,24,24+h})at[act[g][bs[0]+sF]].push_back(mu(g,x));for(int x:{0,h})at[act[g][bs[1]+sD]].push_back(mu(g,x));}
  for(int l=0;l<LN;l++){if(l>=bs[1]&&l<bs[1]+3)fprintf(f,"2 %d %d 2 %d %d\n",at[l][0],at[l][1],at[l][2],at[l][3]);else{fprintf(f,"%zu",at[l].size());for(int x:at[l])fprintf(f," %d",x);fputs("\n",f);}}fclose(f);}
/* every base week with the same groups: slide the groups by elements of G */
static void tryall(){U ms[10][12];int bc=0,st[10],ch[10];memset(tot,0,sizeof tot);for(int g=0,n=0;g<10;n+=sz[g++]){st[g]=n;for(int k=0;k<12;k++){ms[g][k]=0;for(int j=0;j<sz[g];j++)ms[g][k]|=1ULL<<mu(k,P[n+j]);}}
  auto rec=[&](auto&&self,int g,U u)->void{if(g==10){bc++;for(int q=0;q<10;q++)for(int j=0;j<sz[q];j++)Bl[q][j]=mu(ch[q],P[st[q]+j]);for(WK=0;WK<3;WK++){lanes_setup(WK);found=0;lanes();tot[WK]+=found;}return;}for(int k=0;k<(g?12:1);k++)if(!(ms[g][k]&u)){ch[g]=k;self(self,g+1,u|ms[g][k]);}};rec(rec,0,0);
  printf("set %d: base weeks %d, exact layouts: eleven 6+3+2 %ld, eleven 6+3+1+1 %ld, ten 6+3+1 %ld\n",des,bc,tot[0],tot[1],tot[2]);}
int main(int ac,char**v){grp=getenv("GRP")?atoi(getenv("GRP")):0;for(int a=0;a<12;a++)for(int b=0;b<12;b++){if(!grp)M[a][b]=(a+b)%12;else{int i=a%6,j=a/6,k=b%6,l=b/6;int e=(i+(j?6-k:k))%6,f=j+l;if(f==2){f=0;e=(e+3)%6;}M[a][b]=f*6+e;}}for(int a=0;a<12;a++)for(int b=0;b<12;b++)if(!M[a][b])inv[a]=b;
 h=grp?3:6;memset(id,-1,sizeof id);for(int x=0;x<36;x++)for(int y=0;y<x;y++)if(id[x][y]<0){for(int g=0;g<12;g++)id[mu(g,x)][mu(g,y)]=id[mu(g,y)][mu(g,x)]=NO;NO++;}if(NO!=54)return 1;
 seed=atol(v[1]);pre=v[7];if(ac>8)keepn=atoi(v[8]);s=(seed+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rd(2);double lim=atof(v[2]);int want=atoi(v[3]);long N=atol(v[4]);double T0=atof(v[5]),T1=atof(v[6]);for(int g=0,n=0;g<10;n+=sz[g++])for(int i=0;i<sz[g];i++)A[n+i]=n,B[n+i]=n+sz[g],gi[n+i]=g;
 clock_t t0=clock();long runs=0,H[80]={0};if(getenv("READ")){FILE*f=fopen(getenv("READ"),"r");char w[99];while(fscanf(f,"%98s",w)==1)if(!strcmp(w,"BASE")){for(int i=0;i<36;i++)if(fscanf(f,"%d",P+i)!=1)return 1;des++;printf("cost %d, ",full());tryall();}return 0;}
 while((clock()-t0)/1e6<lim){runs++;for(int i=0;i<36;i++)P[i]=i;for(int i=35;i;i--)swap(P[i],P[rd(i+1)]);int E=full();double T=T0;
  for(long it=0;it<N&&E;it++){if(!(it&1023))T=T0*pow(T1/T0,(double)it/N);int i=rd(36),j=rd(36);if(gi[i]==gi[j])continue;int x=P[i],y=P[j];int e=sl(i,x,-1)+sl(j,y,-1);P[i]=y;P[j]=x;e+=sl(i,y,1)+sl(j,x,1);bool f=(gi[i]>6||gi[j]>6)&&x/12!=y/12;auto mv=[&](int k,int o,int d){if(gi[k]==9)db[o]+=d;else if(gi[k]>6)tr[o]+=d;};if(f){e-=bal();mv(i,x/12,-1);mv(j,y/12,-1);mv(i,y/12,1);mv(j,x/12,1);e+=bal();}
   if(e<=0||rd(1<<30)<(1<<30)*exp(-e/T))E+=e;else{sl(i,y,-1);sl(j,x,-1);P[i]=x;P[j]=y;sl(i,x,1);sl(j,y,1);if(f){mv(i,x/12,1);mv(j,y/12,1);mv(i,y/12,-1);mv(j,x/12,-1);}}}
  if(full()!=E){puts("DRIFT");return 1;}H[min(E,79)]++;if(E)continue;des++;
  printf("BASE");for(int i=0;i<36;i++)printf(" %d",P[i]);puts("");tryall();fflush(stdout);if(des>=want)break;}
 printf("GRP %d runs %ld sets of groups %ld, %.0f s, %.2g lane nodes; misses",grp,runs,des,(clock()-t0)/1e6,(double)nodes);for(int i=0;i<80;i++)if(H[i])printf(" %d:%ld",i,H[i]);puts("");}

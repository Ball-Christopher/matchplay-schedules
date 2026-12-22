/* Complete search of one layout (cfg from actions.py) as an exact cover.
   Row = a group in a base week with all its images. Items, each covered exactly once: couple orbits; bowler orbits of each
   base week under the week's stabiliser; one doubles week per bowler orbit. Trios and fours per bowler are capped by packed counters.
   Branch on the item with fewest rows. Symmetry: untouched weeks with the same stabiliser are interchangeable, and near the
   root the bowler permutations commuting with the group (those fixing every row chosen so far) leave one row per class.
   usage: exact cfg seconds [out] [nosym] [all: every solution, appended to out]   ends with INFEASIBLE / FOUND / TIMEOUT / COUNT n and the node count */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <ctime>
#include <vector>
#include <map>
#include <array>
#include <algorithm>
using namespace std;
#ifndef NW
#define NW 4 /* 64-bit words of items */
#endif
 typedef uint64_t u64; typedef unsigned __int128 u128; /* packed 5-bit counters, up to 25 bowler orbits */
int N,G,P[24][40],tgt[5],nK,pid[40][40],gk[900],nO,oid[40],osz[40],nw,nS[24],S[24][24],wit[24][40],cls[24],nit,itw[NW*64];
struct Row{u64 m[NW];u128 c3,c4;int id,w;};
static inline bool clash(const Row&x,const Row&r){u64 t=0;for(int q=0;q<NW;q++)t|=x.m[q]&r.m[q];return t;}
struct Full{int w,n;int b[4];u64 set;}; vector<Row> R0;vector<Full> F;map<pair<int,u64>,int> ix;
vector<vector<signed char>> C;
double frac; /* share of the tree finished, each node split evenly among its children */
long cap=1L<<62;
bool sym=true,all_=false;double lim;clock_t t0;long nodes,sols;bool stop_;const char*outf;vector<int> ch;u128 HI; /* top bit of each field */
u64 canon(int w,u64 s,int*st){u64 b=s;int c=0;for(int k=0;k<nS[w];k++){u64 t=0;for(u64 x=s;x;x&=x-1)t|=1ULL<<P[S[w][k]][__builtin_ctzll(x)];if(t==s)c++;if(t<b)b=t;}if(st)*st=c;return b;}
int img(int r,int c){u64 t=0;for(int i=0;i<F[r].n;i++)t|=1ULL<<C[c][F[r].b[i]];auto it=ix.find({F[r].w,canon(F[r].w,t,0)});return it==ix.end()?-1:it->second;}
void addrow(int w,u64 s,int n){int st;if(canon(w,s,&st)!=s)return;
  for(int k=0;k<nS[w];k++){u64 t=0;for(u64 x=s;x;x&=x-1)t|=1ULL<<P[S[w][k]][__builtin_ctzll(x)];if(t!=s&&(t&s))return;}
  Row r;memset(&r,0,sizeof r);Full f;f.w=w;f.n=n;f.set=s;int j=0;for(u64 x=s;x;x&=x-1)f.b[j++]=__builtin_ctzll(x);
  static int cv[900],cc[40];for(int a=0;a<n;a++)for(int b=0;b<a;b++)cv[pid[f.b[a]][f.b[b]]]=0;for(int a=0;a<n;a++)cc[oid[f.b[a]]]=0;
  for(int a=0;a<n;a++)for(int b=0;b<a;b++)cv[pid[f.b[a]][f.b[b]]]+=gk[pid[f.b[a]][f.b[b]]];
  for(int a=0;a<n;a++)for(int b=0;b<a;b++){int k=pid[f.b[a]][f.b[b]];if(cv[k]!=st)return;r.m[k>>6]|=1ULL<<(k&63);}
  for(int a=0;a<n;a++){cc[oid[f.b[a]]]+=G/osz[oid[f.b[a]]];int q=wit[w][f.b[a]];r.m[q>>6]|=1ULL<<(q&63);}
  for(int a=0;a<n;a++){int o=oid[f.b[a]];if(!cc[o])continue;int c=cc[o]/st;cc[o]=0;
    if(c>tgt[n])return;if(n==2&&tgt[2]>1)r.c3+=(u128)c<<5*o;else if(n==2){int q=nit-nO+o;r.m[q>>6]|=1ULL<<(q&63);}else if(n==3)r.c3+=(u128)c<<5*o;else r.c4+=(u128)c<<5*o;}
  r.id=F.size();r.w=w;ix[{w,s}]=r.id;F.push_back(f);R0.push_back(r);}
void rec(const vector<Row>&A,const u64*need,u128 r3,u128 r4,unsigned touched,const vector<int>&stb,int dep,double wt){
  nodes++;if(nodes>cap){stop_=true;return;}if((nodes&63)==0&&(double)(clock()-t0)/CLOCKS_PER_SEC>lim){stop_=true;return;}
  u64 nn=0;for(int q=0;q<NW;q++)nn|=need[q];if(!nn){sols++;{if(!all_||sols>=20000)stop_=true;FILE*f=fopen(outf,(all_&&sols>1)||getenv("MORE")?"a":"w");for(int w=0;w<nw;w++){for(int r:ch)if(F[r].w==w){for(int i=0;i<F[r].n;i++)fprintf(f,"%d ",F[r].b[i]);fprintf(f,"| ");}fprintf(f,"\n");}fclose(f);}return;}
  unsigned dis=0;if(sym)for(int w=1;w<nw;w++)if(!(touched>>w&1))for(int u=0;u<w;u++)if(cls[u]==cls[w]&&!(touched>>u&1))dis|=1u<<w;
  int cnt[NW*64]={0};for(const Row&r:A)if(!(dis>>r.w&1))for(int q=0;q<NW;q++)for(u64 x=r.m[q];x;x&=x-1)cnt[q*64+__builtin_ctzll(x)]++;
  int bi=-1,bc=1<<30;for(int q=0;q<NW;q++)for(u64 x=need[q];x;x&=x-1){int i=q*64+__builtin_ctzll(x);if(itw[i]>=0&&(dis>>itw[i]&1))continue;if(cnt[i]<bc){bc=cnt[i];bi=i;}}
  if(!bc){frac+=wt;return;}
  vector<int> cand;for(int i=0;i<(int)A.size();i++)if(!(dis>>A[i].w&1)&&(A[i].m[bi>>6]>>(bi&63)&1))cand.push_back(i);
  vector<char> dead(cand.size(),0);
  if(stb.size()>1){map<int,int> pos;for(int i=0;i<(int)cand.size();i++)pos[A[cand[i]].id]=i;
    for(int i=0;i<(int)cand.size();i++)if(!dead[i])for(int c:stb){int t=img(A[cand[i]].id,c);auto it=pos.find(t);if(it!=pos.end()&&it->second>i)dead[it->second]=1;}}
  int live=0;for(char x:dead)live+=!x;
  vector<Row> B;B.reserve(A.size());
  for(int i=0;i<(int)cand.size()&&!stop_;i++){if(dead[i])continue;const Row r=A[cand[i]];u64 nd[NW];u128 a3=r3-r.c3,a4=r4-r.c4;for(int q=0;q<NW;q++)nd[q]=need[q]&~r.m[q];
    B.clear();for(const Row&x:A)if(!clash(x,r)&&(((a3|HI)-x.c3)&HI)==HI&&(((a4|HI)-x.c4)&HI)==HI)B.push_back(x);
    vector<int> s2;if(stb.size()>1)for(int c:stb)if(img(r.id,c)==r.id)s2.push_back(c);
    ch.push_back(r.id);rec(B,nd,a3,a4,touched|1u<<r.w,s2,dep+1,wt/live);ch.pop_back();
    if(dep==0&&getenv("V")){fprintf(stderr,"root %d/%zu nodes %ld %.0fs\n",i+1,cand.size(),nodes,(double)(clock()-t0)/CLOCKS_PER_SEC);}}}
int main(int c,char**v){FILE*f=fopen(v[1],"r");lim=atof(v[2]);outf=c>3?v[3]:"exact.sol";for(int i=4;i<c;i++){if(!strcmp(v[i],"nosym"))sym=false;if(!strcmp(v[i],"all"))all_=true;}
  auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(9);return x;};N=rd();G=rd();for(int i=1;i<5;i++)tgt[i]=rd();for(int g=0;g<G;g++)for(int i=0;i<N;i++)P[g][i]=rd();
  memset(pid,-1,sizeof pid);memset(oid,-1,sizeof oid);
  for(int a=0;a<N;a++){if(oid[a]<0){for(int g=0;g<G;g++)if(oid[P[g][a]]<0){oid[P[g][a]]=nO;osz[nO]++;}nO++;}
    for(int b=0;b<a;b++)if(pid[a][b]<0){int st=0;for(int g=0;g<G;g++){int x=P[g][a],y=P[g][b];pid[x][y]=pid[y][x]=nK;st+=(x==a&&y==b)||(x==b&&y==a);}gk[nK++]=st;}}
  nw=rd();memset(itw,-1,sizeof itw);nit=nK;for(int w=0;w<nw;w++){nS[w]=rd();for(int k=0;k<nS[w];k++)S[w][k]=rd();int nt=rd();while(nt--){rd();int tn=rd();while(tn--)rd();}
    cls[w]=w;for(int u=0;u<w;u++)if(nS[u]==nS[w]&&!memcmp(S[u],S[w],nS[w]*sizeof(int))){cls[w]=cls[u];break;}
    memset(wit[w],-1,sizeof wit[w]);for(int i=0;i<N;i++)if(wit[w][i]<0){for(int k=0;k<nS[w];k++)wit[w][P[S[w][k]][i]]=nit;itw[nit++]=w;}}
  bool many=tgt[2]>1;if(many&&tgt[3]){puts("needs at most one doubles week, or no trios");return 3;} /* no trios: the trio counter counts doubles */
  nit+=nO;if(nit>NW*64||nO>25){printf("%s too big\n",v[1]);return 3;}
  for(int w=0;w<nw;w++){for(int a=0;a<N;a++)for(int b=0;b<a;b++){u64 s=1ULL<<a|1ULL<<b;addrow(w,s,2);for(int d=0;d<b;d++){addrow(w,s|1ULL<<d,3);for(int e=0;e<d;e++)addrow(w,s|1ULL<<d|1ULL<<e,4);}}}
  /* permutations commuting with the group */
  vector<int> st;C.push_back(vector<signed char>(N,-1));
  if(sym){vector<int> rep;for(int o=0;o<nO;o++)for(int i=0;i<N;i++)if(oid[i]==o){rep.push_back(i);break;}
    for(int o=0;o<nO;o++){vector<vector<signed char>> D;for(auto&p:C)for(int y=0;y<N;y++){bool ok=true;for(int i=0;i<N&&ok;i++)if(p[i]>=0&&oid[(int)p[i]]==oid[y])ok=false;
        for(int g=0;g<G&&ok;g++)if((P[g][rep[o]]==rep[o])!=(P[g][y]==y))ok=false;if(!ok)continue;auto q=p;for(int g=0;g<G;g++)q[P[g][rep[o]]]=P[g][y];D.push_back(q);if(D.size()>60000)break;}
      if(D.size()>60000){D.clear();for(auto&p:C){auto q=p;for(int i=0;i<N;i++)if(oid[i]==o)q[i]=i;bool ok=true;for(int i=0;i<N;i++)if(p[i]>=0&&oid[(int)p[i]]==o)ok=false;if(ok)D.push_back(q);}}
      C=D;}}
  else for(int i=0;i<N;i++)C[0][i]=i;
  for(int i=0;i<(int)C.size();i++)st.push_back(i);
  u64 need[NW]={0};for(int i=0;i<nit;i++)need[i>>6]|=1ULL<<(i&63);u128 r3=0,r4=0;for(int o=0;o<25;o++)HI|=(u128)16<<5*o;for(int o=0;o<nO;o++){r3|=(u128)(many?tgt[2]:tgt[3])<<5*o;r4|=(u128)tgt[4]<<5*o;}
  if(tgt[2]!=1)for(int i=nit-nO;i<nit;i++)need[i>>6]&=~(1ULL<<(i&63));
  /* control: PLANT=base weeks of a known season, PKEEP=percent of the other rows kept at random */
  if(getenv("PLANT")){FILE*g=fopen(getenv("PLANT"),"r");map<int,int> k;char ln[4096];int miss=0,n=0;for(int w=0;w<nw&&fgets(ln,4096,g);w++)for(char*t=strtok(ln,"|");t;t=strtok(0,"|")){u64 s=0;int x,u;while(sscanf(t,"%d%n",&x,&u)==1){s|=1ULL<<x;t+=u;}if(!s)continue;n++;auto it=ix.find({w,canon(w,s,0)});if(it==ix.end())miss++;else k[it->second]=1;}
    printf("planted %d groups, %d missing from the rows\n",n,miss);srand(7);int pc=atoi(getenv("PKEEP"));vector<Row> Q;for(auto&r:R0)if(k.count(r.id)||rand()%100<pc)Q.push_back(r);R0=Q;}
  /* completion: NEAR=near misses (gan .near format). Keep a random clash-free KEEP percent of one of them, solve the rest exactly, up to CAP nodes */
  if(getenv("NEAR")){FILE*g=fopen(getenv("NEAR"),"r");vector<vector<int>> Z;char ln[4096];map<int,int> at;for(int i=0;i<(int)R0.size();i++)at[R0[i].id]=i;
    while(fgets(ln,4096,g)){vector<int> z;for(int w=0;w<nw&&fgets(ln,4096,g);w++)for(char*t=strtok(ln,"|");t;t=strtok(0,"|")){u64 s=0;int x,u;while(sscanf(t,"%d%n",&x,&u)==1){s|=1ULL<<x;t+=u;}if(!s)continue;auto it=ix.find({w,canon(w,s,0)});if(it!=ix.end())z.push_back(at[it->second]);}Z.push_back(z);}
    srand(atoi(getenv("SEED")?getenv("SEED"):"1"));int keep=atoi(getenv("KEEP"));long got=0,CAP=atol(getenv("CAP")),done=0,capped=0,tot=0;t0=clock();vector<int> none;sym=false;
    while((double)(clock()-t0)/CLOCKS_PER_SEC<lim){vector<int> z=Z[rand()%Z.size()];int full=z.size();for(int i=(int)z.size()-1;i>0;i--)swap(z[i],z[rand()%(i+1)]);
      u64 nd[NW];memcpy(nd,need,sizeof nd);u128 a3=r3,a4=r4;vector<Row> K;ch.clear();unsigned tw=0;
      for(int i:z){const Row&r=R0[i];if((int)K.size()*100>=keep*full)break;bool ok=true;for(auto&x:K)if(clash(x,r))ok=false;if((((a3|HI)-r.c3)&HI)!=HI||(((a4|HI)-r.c4)&HI)!=HI)ok=false;if(!ok)continue;
        K.push_back(r);ch.push_back(r.id);a3-=r.c3;a4-=r.c4;for(int q=0;q<NW;q++)nd[q]&=~r.m[q];tw|=1u<<r.w;}
      vector<Row> A;for(auto&x:R0){bool ok=true;for(int q=0;q<NW;q++)if(x.m[q]&~nd[q])ok=false;if(ok&&(((a3|HI)-x.c3)&HI)==HI&&(((a4|HI)-x.c4)&HI)==HI)A.push_back(x);}
      nodes=0;cap=CAP;stop_=false;rec(A,nd,a3,a4,tw,none,0,1.0);tot+=nodes;if(sols&&!getenv("MORE")){puts("FOUND");return 0;}if(sols){got++;sols=0;stop_=false;}if(stop_)capped++;else done++;}
    printf("%s found %ld, completions: %ld finished, %ld hit the node cap, %ld nodes\n",v[1],got,done,capped,tot);return 1;}
  t0=clock();size_t nr=R0.size();rec(R0,need,r3,r4,0,st,0,1.0);
  printf("%s %s K %d rows %zu commuting %zu nodes %ld sols %ld %.1fs share %.3g\n",v[1],sols&&!all_?"FOUND":stop_?"TIMEOUT":sols?"COUNT":"INFEASIBLE",nK,nr,C.size(),nodes,sols,(double)(clock()-t0)/CLOCKS_PER_SEC,frac);}

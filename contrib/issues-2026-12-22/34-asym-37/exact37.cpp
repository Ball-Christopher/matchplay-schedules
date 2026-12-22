/* Complete search of one symmetry layout (cfg from actions.py) for a scored season with mix 1/1/k, as an exact cover.
   Row = one scored component (connected graph on 2-4 bowlers) in a base week, with all its images.
   Items, each covered exactly once: couple orbits (scored); bowler orbits of each base week; per bowler orbit its night
   scoring one and its night scoring two; and, unless FREE is set, "the pair" and "the trio" of every ordinary week.
   At 37 at most one week is odd, and then every symmetry fixes it, so it is one of the weeks with full stabiliser.
   ODD=<week index>,<A|B>: A = no pair, up to 3 trios; B = up to 3 pairs, 1 trio (B covers the ordinary type as well).
   Without ODD the program runs every case. Partial fours: at most 4, at most 3 of a kind, one path4 or cycle.
   usage: exact37 cfg seconds [out] [nosym] [all] */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <ctime>
#include <vector>
#include <map>
#include <unordered_map>
#include <algorithm>
using namespace std;
#ifndef NW
#define NW 4
#endif
typedef uint64_t u64;
int N,G,P[24][40],tgt[5],nK,pid[40][40],gk[900],nO,oid[40],osz[40],nw,nS[24],S[24][24],wit[24][40],cls[24],cls0[24],nit,itw[NW*64],base_nit;
struct Row{u64 m[NW];int id;short w;signed char part,op,ot;}; /* partial fours, pairs and trios in the odd week */
struct Full{short w;signed char n,em;signed char b[4];int kind,imgs;}; vector<Full> F;vector<Row> R0;unordered_map<u64,int> ix[24];
vector<vector<signed char>> C;bool sym=true,all_=false,freeW=false;double lim,frac;clock_t t0;long nodes,sols;bool stop_;const char*outf;vector<int> ch;
static const int EI[4][4]={{-1,0,1,3},{0,-1,2,4},{1,2,-1,5},{3,4,5,-1}}; /* edge index between sorted positions */
static inline bool clash(const Row&x,const Row&r){u64 t=0;for(int q=0;q<NW;q++)t|=x.m[q]&r.m[q];return t;}
u64 key(const signed char*b,int n,int em,const int*p,const signed char*pc){int v[4],o[4];for(int i=0;i<n;i++){v[i]=p?p[b[i]]:pc[b[i]];o[i]=i;}
  for(int i=1;i<n;i++)for(int j=i;j&&v[o[j]]<v[o[j-1]];j--)swap(o[j],o[j-1]);
  u64 k=0;int e=0;for(int i=0;i<n;i++){k|=1ULL<<v[o[i]];for(int j=0;j<i;j++)if(em>>EI[o[i]][o[j]]&1)e|=1<<EI[i][j];}return k|(u64)e<<40;}
u64 canon(int w,const signed char*b,int n,int em,const signed char*pc,int*st){ /* least image under the week's stabiliser */
  signed char q[4];int e=em;if(pc){u64 k=key(b,n,em,0,pc);e=k>>40;int j=0;for(u64 x=k&((1ULL<<40)-1);x;x&=x-1)q[j++]=__builtin_ctzll(x);}else memcpy(q,b,4);
  u64 self=0,best=~0ULL;int c=0;for(int k=0;k<nS[w];k++){u64 t=key(q,n,e,P[S[w][k]],0);if(!k)self=t;if(t==self)c++;if(t<best)best=t;}if(st)*st=c;return best;}
int img(int r,int c){const Full&f=F[r];auto it=ix[f.w].find(canon(f.w,f.b,f.n,f.em,C[c].data(),0));return it==ix[f.w].end()?-1:it->second;}
enum{PAIR,PATH3,TRI,STAR,PATH4,CYC,PAW,DIAM,FULL};
void addrow(int w,const signed char*b,int n,int em,int kind){
  int st;u64 me=0;for(int i=0;i<n;i++)me|=1ULL<<b[i];u64 self=me|(u64)em<<40;if(canon(w,b,n,em,0,&st)!=self)return;
  for(int k=0;k<nS[w];k++){u64 t=key(b,n,em,P[S[w][k]],0);if(t!=self&&(t&me))return;}
  int im=G/st;if(!freeW){if((kind==PATH4||kind==CYC)&&im>1)return;if((kind==STAR||kind==PAW||kind==DIAM)&&im>3)return;if(kind==PATH3&&im>6)return;}
  Row r;memset(&r,0,sizeof r);int cv[6]={0},ck[6],nc=0,dg[4]={0};
  for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(em>>EI[i][j]&1){dg[i]++;dg[j]++;int k=pid[b[i]][b[j]],q=0;while(q<nc&&ck[q]!=k)q++;if(q==nc)ck[nc++]=k;cv[q]+=gk[k];}
  for(int q=0;q<nc;q++){if(cv[q]!=st)return;r.m[ck[q]>>6]|=1ULL<<(ck[q]&63);}
  for(int i=0;i<n;i++){int q=wit[w][b[i]];r.m[q>>6]|=1ULL<<(q&63);if(dg[i]==2&&!tgt[3])return;if(dg[i]<3){int c=0;for(int j=0;j<n;j++)if(oid[b[j]]==oid[b[i]]&&dg[j]==dg[i])c++;
      c=c*(G/osz[oid[b[i]]])/st;if(c>1)return;q=base_nit-2*nO+2*oid[b[i]]+dg[i]-1;r.m[q>>6]|=1ULL<<(q&63);}}
  Full f;f.w=w;f.n=n;f.em=em;memcpy(f.b,b,4);f.kind=kind;f.imgs=nS[w]/st;r.id=F.size();r.w=w;r.part=n==4&&kind!=FULL?im:0;ix[w][self]=r.id;F.push_back(f);R0.push_back(r);}
int capP,capQ,capT;
void rec(const vector<Row>&A,const u64*need,int part,int op,int ot,unsigned touched,const vector<int>&stb,double wt){
  nodes++;if((nodes&63)==0&&(double)(clock()-t0)/CLOCKS_PER_SEC>lim){stop_=true;return;}
  u64 nn=0;for(int q=0;q<NW;q++)nn|=need[q];if(!nn){sols++;if(!all_){stop_=true;FILE*f=fopen(outf,"w");for(int w=0;w<nw;w++){for(int r:ch)if(F[r].w==w){for(int i=0;i<F[r].n;i++)fprintf(f,"%d ",F[r].b[i]);fprintf(f,"/ %d | ",F[r].em);}fprintf(f,"\n");}fclose(f);}return;}
  unsigned dis=0;if(sym)for(int w=1;w<nw;w++)if(!(touched>>w&1))for(int u=0;u<w;u++)if(cls[u]==cls[w]&&!(touched>>u&1))dis|=1u<<w;
  int cnt[NW*64]={0};for(const Row&r:A)if(!(dis>>r.w&1))for(int q=0;q<NW;q++)for(u64 x=r.m[q];x;x&=x-1)cnt[q*64+__builtin_ctzll(x)]++;
  int bi=-1,bc=1<<30;for(int q=0;q<NW;q++)for(u64 x=need[q];x;x&=x-1){int i=q*64+__builtin_ctzll(x);if(itw[i]>=0&&(dis>>itw[i]&1))continue;if(cnt[i]<bc){bc=cnt[i];bi=i;}}
  if(!bc){frac+=wt;return;}
  vector<int> cand;for(int i=0;i<(int)A.size();i++)if(!(dis>>A[i].w&1)&&(A[i].m[bi>>6]>>(bi&63)&1))cand.push_back(i);
  vector<char> dead(cand.size(),0);
  if(stb.size()>1&&stb.size()*cand.size()<20000000){unordered_map<int,int> pos;for(int i=0;i<(int)cand.size();i++)pos[A[cand[i]].id]=i;
    for(int i=0;i<(int)cand.size();i++)if(!dead[i])for(int c:stb){int t=img(A[cand[i]].id,c);auto it=pos.find(t);if(it!=pos.end()&&it->second>i)dead[it->second]=1;}}
  int live=0;for(char x:dead)live+=!x;
  vector<Row> B;B.reserve(A.size());
  for(int i=0;i<(int)cand.size()&&!stop_;i++){if(dead[i])continue;const Row r=A[cand[i]];u64 nd[NW];for(int q=0;q<NW;q++)nd[q]=need[q]&~r.m[q];
    int p2=part-r.part,o2=op-r.op,t2=ot-r.ot;B.clear();for(const Row&x:A)if(!clash(x,r)&&x.part<=p2&&x.op<=o2&&x.ot<=t2)B.push_back(x);
    vector<int> s2;if(stb.size()>1)for(int c:stb)if(img(r.id,c)==r.id)s2.push_back(c);
    ch.push_back(r.id);rec(B,nd,p2,o2,t2,touched|1u<<r.w,s2,wt/live);ch.pop_back();}}
int runcase(const char*nm,int odd,char ty){ /* 1 found, 0 infeasible, 2 timeout */
  nit=base_nit;vector<Row> A;vector<int> ip(nw,-1),it(nw,-1);for(int i=base_nit;i<NW*64;i++)itw[i]=-1;
  if(!freeW)for(int w=0;w<nw;w++){if(w!=odd){itw[nit]=w;ip[w]=nit++;}if(w!=odd||ty=='B'){itw[nit]=w;it[w]=nit++;}}
  if(nit>NW*64){printf("%s too big (%d items)\n",nm,nit);return 3;}
  for(int w=0;w<nw;w++){cls[w]=cls0[w];}
  if(odd>=0){cls[odd]=100;int m=-1;for(int w=0;w<nw;w++)if(w!=odd&&cls0[w]==cls0[odd]){if(m<0)m=w;cls[w]=m;}}
  for(Row r:R0){const Full&f=F[r.id];if(!freeW&&f.n<4){int w=f.w,q=f.n==2?ip[w]:it[w];if(q>=0){if(f.imgs!=1)continue;r.m[q>>6]|=1ULL<<(q&63);}
      else if(f.n==2){if(ty=='A'||f.imgs>3)continue;r.op=f.imgs;}else{if(f.imgs>3)continue;r.ot=f.imgs;}}A.push_back(r);}
  u64 need[NW]={0};for(int i=0;i<nit;i++)need[i>>6]|=1ULL<<(i&63);if(!tgt[3])for(int o=0;o<nO;o++){int i=base_nit-2*nO+2*o+1;need[i>>6]&=~(1ULL<<(i&63));}
  if(getenv("PLANT")){FILE*g=fopen(getenv("PLANT"),"r");map<int,int> k;char ln[8192];int miss=0,n=0;for(int w=0;w<nw&&fgets(ln,8192,g);w++)for(char*t=strtok(ln,"|");t;t=strtok(0,"|")){signed char b[4];int x,u,m=0,em;while(sscanf(t,"%d%n",&x,&u)==1){b[m++]=x;t+=u;}if(!m)continue;sscanf(t," / %d",&em);n++;
      vector<signed char> id(40);for(int i=0;i<40;i++)id[i]=i;auto z=ix[w].find(canon(w,b,m,em,id.data(),0));if(z==ix[w].end())miss++;else k[z->second]=1;}
    int pc=atoi(getenv("PKEEP"));srand(7);vector<Row> Q;int kept=0;vector<char> keep(F.size(),0);for(auto&r:A){bool pl=k.count(r.id);kept+=pl;if(keep[r.id])continue;if(pl||rand()%10000<pc){keep[r.id]=1;if(getenv("CLOSED"))for(int c=0;c<(int)C.size();c++){int t=img(r.id,c);if(t>=0)keep[t]=1;}}}for(auto&r:A)if(keep[r.id])Q.push_back(r); /* PKEEP is per 10,000; CLOSED keeps whole classes, needed with the shortcuts on */printf("planted %d rows, %d not generated, %d in this case\n",n,miss,kept);A=Q;}
  vector<int> st;for(int i=0;i<(int)C.size();i++)st.push_back(i);
  frac=0;nodes=0;sols=0;stop_=false;ch.clear();t0=clock();size_t nr=A.size();rec(A,need,freeW?99:4,freeW?99:3,freeW?99:3,0,st,1.0);
  bool found=sols&&!all_;printf("%s odd %d%c %s items %d rows %zu commuting %zu nodes %ld sols %ld %.1fs share %.3g\n",nm,odd,ty,found?"FOUND":stop_?"TIMEOUT":sols?"COUNT":"INFEASIBLE",nit,nr,C.size(),nodes,sols,(double)(clock()-t0)/CLOCKS_PER_SEC,frac);fflush(stdout);
  return found?1:stop_?2:0;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");lim=atof(v[2]);outf=c>3?v[3]:"exact.sol";for(int i=4;i<c;i++){if(!strcmp(v[i],"nosym"))sym=false;if(!strcmp(v[i],"all"))all_=true;}freeW=getenv("FREE");
  auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(9);return x;};N=rd();G=rd();for(int i=1;i<5;i++)tgt[i]=rd();for(int g=0;g<G;g++)for(int i=0;i<N;i++)P[g][i]=rd();
  if(tgt[2]!=1||tgt[3]>1)return 3; /* tgt[3]=0 (mix 1/0/k) is the positive control at 20 and 38 */
  memset(pid,-1,sizeof pid);memset(oid,-1,sizeof oid);
  for(int a=0;a<N;a++){if(oid[a]<0){for(int g=0;g<G;g++)if(oid[P[g][a]]<0){oid[P[g][a]]=nO;osz[nO]++;}nO++;}
    for(int b=0;b<a;b++)if(pid[a][b]<0){int st=0;for(int g=0;g<G;g++){int x=P[g][a],y=P[g][b];pid[x][y]=pid[y][x]=nK;st+=(x==a&&y==b)||(x==b&&y==a);}gk[nK++]=st;}}
  nw=rd();memset(itw,-1,sizeof itw);nit=nK;vector<int> fixedW;for(int w=0;w<nw;w++){nS[w]=rd();for(int k=0;k<nS[w];k++)S[w][k]=rd();int nt=rd();while(nt--){rd();int tn=rd();while(tn--)rd();}
    cls0[w]=w;for(int u=0;u<w;u++)if(nS[u]==nS[w]&&!memcmp(S[u],S[w],nS[w]*sizeof(int))){cls0[w]=cls0[u];break;}
    if(nS[w]==G)fixedW.push_back(w);
    memset(wit[w],-1,sizeof wit[w]);for(int i=0;i<N;i++)if(wit[w][i]<0){if(nit>=NW*64){printf("%s too big\n",v[1]);return 3;}for(int k=0;k<nS[w];k++)wit[w][P[S[w][k]][i]]=nit;itw[nit++]=w;}}
  nit+=2*nO;base_nit=nit;if(nit>NW*64){printf("%s too big (%d)\n",v[1],nit);return 3;}
  auto con=[&](int n,int em){int s=1;for(int t=0;t<3;t++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j&&(s>>i&1)&&(em>>EI[i][j]&1))s|=1<<j;return s==(1<<n)-1;};
  auto kindof=[&](int n,int em){int d[4]={0},e=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(em>>EI[i][j]&1){d[i]++;d[j]++;e++;}int mx=*max_element(d,d+n);
    if(n==2)return (int)PAIR;if(n==3)return e==3?(int)TRI:(int)PATH3;if(e==6)return (int)FULL;if(e==5)return (int)DIAM;if(e==4)return mx==3?(int)PAW:(int)CYC;return mx==3?(int)STAR:(int)PATH4;};
  for(int w=0;w<nw;w++){signed char b[4];
    for(int n=2;n<=4;n++){int full=(1<<n*(n-1)/2)-1;vector<pair<int,int>> sh;for(int em=1;em<=full;em++)if(con(n,em))sh.push_back({em,kindof(n,em)});
      auto go=[&](auto&&self,int i,int from)->void{if(i==n){for(auto&s:sh)addrow(w,b,n,s.first,s.second);return;}for(int x=from;x<N;x++){b[i]=x;self(self,i+1,x+1);}};b[2]=b[3]=0;go(go,0,0);}}
  C.push_back(vector<signed char>(40,-1));
  if(sym){vector<int> rep;for(int o=0;o<nO;o++)for(int i=0;i<N;i++)if(oid[i]==o){rep.push_back(i);break;}
    const size_t LIM=getenv("CLIM")?atol(getenv("CLIM")):20000;
    for(int o=0;o<nO;o++){vector<vector<signed char>> D;for(auto&p:C)for(int y=0;y<N;y++){bool ok=true;for(int i=0;i<N&&ok;i++)if(p[i]>=0&&oid[(int)p[i]]==oid[y])ok=false;
        for(int g=0;g<G&&ok;g++)if((P[g][rep[o]]==rep[o])!=(P[g][y]==y))ok=false;if(!ok)continue;auto q=p;for(int g=0;g<G;g++)q[P[g][rep[o]]]=P[g][y];D.push_back(q);if(D.size()>LIM)break;}
      if(D.size()>LIM){D.clear();for(auto&p:C){auto q=p;for(int i=0;i<N;i++)if(oid[i]==o)q[i]=i;bool ok=true;for(int i=0;i<N;i++)if(p[i]>=0&&oid[(int)p[i]]==o)ok=false;if(ok)D.push_back(q);}}
      C=D;}}
  else for(int i=0;i<N;i++)C[0][i]=i;
  for(auto&p:C)for(int i=N;i<40;i++)p[i]=i;
  if(freeW||fixedW.empty())return runcase(v[1],-1,'-');
  int worst=0;vector<int> seen;for(int w:fixedW){if(find(seen.begin(),seen.end(),cls0[w])!=seen.end())continue;seen.push_back(cls0[w]);for(char ty:{'B','A'}){int r=runcase(v[1],w,ty);if(r==1)return 1;worst=max(worst,r);}}
  return worst;}

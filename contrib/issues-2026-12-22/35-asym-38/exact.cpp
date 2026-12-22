/* Complete search of one symmetry layout (cfg from actions.py) for a season of doubles and full fours only (mix 1/0/k).
   Row = a group in a base week with all its images. Items, each covered exactly once: couple orbits; bowler orbits of each
   base week under the week's stabiliser; one doubles night per bowler orbit. The number of doubles in each week is fixed in
   advance (every split of the N/2 doubles over the weeks that fits is run in turn) and used as a cap, so it is exact.
   Branch on the item with fewest rows. Symmetry: untouched weeks with the same stabiliser and doubles count are
   interchangeable; near the root, permutations of the bowlers commuting with the group leave one row per class.
   usage: exact cfg seconds [out] [nosym] [all]   seconds of processor time per doubles split. One line per split. */
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <ctime>
#include <vector>
#include <map>
#include <string>
#include <algorithm>
using namespace std;
#ifndef NW
#define NW 5
#endif
typedef uint64_t u64;
int N,G,P[40][40],tgt[5],nK,pid[40][40],gk[900],nO,oid[40],nw,nS[14],S[14][40],wit[14][40],cls0[14],cls[14],nit,itw[NW*64];
struct Row{u64 m[NW];u64 d;int id,w;};
struct Full{int w,n;int b[4];}; vector<Row> R0;vector<Full> F;map<pair<int,u64>,int> ix;vector<vector<signed char>> C;
bool sym=true,all_=false;double lim,frac;int ORD=0;bool probe=false;double pest;long CLIM=400000;clock_t t0;long nodes,sols;bool stop_;const char*outf="exact.sol";vector<int> ch;
const u64 HI=0x8888888888888888ULL; /* 4-bit doubles budget per base week */
u64 mv(const int*p,u64 s){u64 t=0;for(;s;s&=s-1)t|=1ULL<<p[__builtin_ctzll(s)];return t;}
u64 canon(int w,u64 s,int*st){u64 b=s;int c=0;for(int k=0;k<nS[w];k++){u64 t=mv(P[S[w][k]],s);c+=t==s;if(t<b)b=t;}if(st)*st=c;return b;}
int img(int r,int c){u64 t=0;for(int i=0;i<F[r].n;i++)t|=1ULL<<C[c][F[r].b[i]];auto it=ix.find({F[r].w,canon(F[r].w,t,0)});return it==ix.end()?-1:it->second;}
void addrow(int w,u64 s,int n){int st;if(canon(w,s,&st)!=s)return;
  for(int k=0;k<nS[w];k++){u64 t=mv(P[S[w][k]],s);if(t!=s&&(t&s))return;}
  Row r;memset(&r,0,sizeof r);Full f;f.w=w;f.n=n;int j=0;for(u64 x=s;x;x&=x-1)f.b[j++]=__builtin_ctzll(x);
  static int cv[900];for(int a=0;a<n;a++)for(int b=0;b<a;b++)cv[pid[f.b[a]][f.b[b]]]=0;
  for(int a=0;a<n;a++)for(int b=0;b<a;b++){int k=pid[f.b[a]][f.b[b]];cv[k]+=gk[k];}
  for(int a=0;a<n;a++)for(int b=0;b<a;b++){int k=pid[f.b[a]][f.b[b]];if(cv[k]!=st)return;r.m[k>>6]|=1ULL<<(k&63);}
  for(int a=0;a<n;a++){int q=wit[w][f.b[a]];r.m[q>>6]|=1ULL<<(q&63);}
  if(n==2){for(int a=0;a<n;a++){int q=nit-nO+oid[f.b[a]];r.m[q>>6]|=1ULL<<(q&63);}
    int im=nS[w]/st;if(im>7)return;r.d=(u64)im<<4*w;
    /* every bowler has one doubles night: the images of the pair over the whole group must be disjoint */
    for(int g=0;g<G;g++){u64 t=mv(P[g],s);if(t!=s&&(t&s))return;}}
  r.id=F.size();r.w=w;ix[{w,s}]=r.id;F.push_back(f);R0.push_back(r);}
void rec(const vector<Row>&A,const u64*need,u64 bud,unsigned touched,const vector<int>&stb,int dep,double wt){
  nodes++;if((nodes&63)==0&&(double)(clock()-t0)/CLOCKS_PER_SEC>lim){stop_=true;return;}
  u64 nn=0;for(int q=0;q<NW;q++)nn|=need[q];
  if(!nn){sols++;if(!all_||sols<=500){if(!all_)stop_=true;string fn=all_?string(outf)+"."+to_string(sols):string(outf);FILE*f=fopen(fn.c_str(),"w");for(int w=0;w<nw;w++){for(int r:ch)if(F[r].w==w){for(int i=0;i<F[r].n;i++)fprintf(f,"%d ",F[r].b[i]);fprintf(f,"| ");}fprintf(f,"\n");}fclose(f);}return;}
  unsigned dis=0;if(sym)for(int w=1;w<nw;w++)if(!(touched>>w&1))for(int u=0;u<w;u++)if(cls[u]==cls[w]&&!(touched>>u&1))dis|=1u<<w;
  int cnt[NW*64]={0};for(const Row&r:A)if(!(dis>>r.w&1))for(int q=0;q<NW;q++)for(u64 x=r.m[q];x;x&=x-1)cnt[q*64+__builtin_ctzll(x)]++;
  /* only items confined to one week may be branched on while weeks are hidden, or any item if none is hidden */
  int bi=-1,bc=1<<30;
  for(int q=0;q<NW;q++)for(u64 x=need[q];x;x&=x-1){int i=q*64+__builtin_ctzll(x);if(itw[i]>=0&&(dis>>itw[i]&1))continue;if(cnt[i]<bc){bc=cnt[i];bi=i;}}
  /* ORD=1: finish the weeks with the largest stabilisers first, unless some item has at most one row left */
  if(ORD&&bc>1){int bw=-1;for(int q=0;q<NW;q++)for(u64 x=need[q];x;x&=x-1){int w=itw[q*64+__builtin_ctzll(x)];if(w>=0&&!(dis>>w&1)&&(bw<0||nS[w]>nS[bw]))bw=w;}
    if(bw>=0&&nS[bw]>1){bc=1<<30;for(int q=0;q<NW;q++)for(u64 x=need[q];x;x&=x-1){int i=q*64+__builtin_ctzll(x);if(itw[i]==bw&&cnt[i]<bc){bc=cnt[i];bi=i;}}}}
  if(!bc){frac+=wt;return;}
  vector<int> cand;for(int i=0;i<(int)A.size();i++)if(!(dis>>A[i].w&1)&&(A[i].m[bi>>6]>>(bi&63)&1))cand.push_back(i);
  vector<char> dead(cand.size(),0);
  if(stb.size()>1){map<int,int> pos;for(int i=0;i<(int)cand.size();i++)pos[A[cand[i]].id]=i;
    for(int i=0;i<(int)cand.size();i++)if(!dead[i])for(int c:stb){int t=img(A[cand[i]].id,c);auto it=pos.find(t);if(it!=pos.end()&&it->second>i)dead[it->second]=1;}}
  int live=0;for(char x:dead)live+=!x;
  vector<Row> B;B.reserve(A.size());int pick=-1;if(probe){int k=rand()%live;for(int i=0;i<(int)cand.size();i++)if(!dead[i]&&k--==0)pick=i;pest+=live/wt;}
  for(int i=0;i<(int)cand.size()&&!stop_;i++){if(dead[i]||(probe&&i!=pick))continue;const Row r=A[cand[i]];u64 nd[NW],b2=bud-r.d;for(int q=0;q<NW;q++)nd[q]=need[q]&~r.m[q];
    B.clear();for(const Row&x:A){u64 t=0;for(int q=0;q<NW;q++)t|=x.m[q]&r.m[q];if(!t&&(((b2|HI)-x.d)&HI)==HI)B.push_back(x);}
    vector<int> s2;if(stb.size()>1)for(int c:stb)if(img(r.id,c)==r.id)s2.push_back(c);
    ch.push_back(r.id);rec(B,nd,b2,touched|1u<<r.w,s2,dep+1,wt/live);ch.pop_back();}}
int main(int c,char**v){FILE*f=fopen(v[1],"r");lim=atof(v[2]);if(getenv("ORD"))ORD=atoi(getenv("ORD"));if(getenv("CLIM"))CLIM=atol(getenv("CLIM"));if(c>3)outf=v[3];for(int i=4;i<c;i++){if(!strcmp(v[i],"nosym"))sym=false;if(!strcmp(v[i],"all"))all_=true;}
  auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(9);return x;};N=rd();G=rd();for(int i=1;i<5;i++)tgt[i]=rd();for(int g=0;g<G;g++)for(int i=0;i<N;i++)P[g][i]=rd();
  memset(pid,-1,sizeof pid);memset(oid,-1,sizeof oid);
  for(int a=0;a<N;a++){if(oid[a]<0){for(int g=0;g<G;g++)oid[P[g][a]]=nO;nO++;}
    for(int b=0;b<a;b++)if(pid[a][b]<0){int st=0;for(int g=0;g<G;g++){int x=P[g][a],y=P[g][b];pid[x][y]=pid[y][x]=nK;st+=(x==a&&y==b)||(x==b&&y==a);}gk[nK++]=st;}}
  nw=rd();memset(itw,-1,sizeof itw);nit=nK;for(int w=0;w<nw;w++){nS[w]=rd();for(int k=0;k<nS[w];k++)S[w][k]=rd();int nt=rd();while(nt--){rd();int tn=rd();while(tn--)rd();}
    cls0[w]=w;for(int u=0;u<w;u++)if(nS[u]==nS[w]&&!memcmp(S[u],S[w],nS[w]*sizeof(int))){cls0[w]=cls0[u];break;}
    memset(wit[w],-1,sizeof wit[w]);for(int i=0;i<N;i++)if(wit[w][i]<0){for(int k=0;k<nS[w];k++)wit[w][P[S[w][k]][i]]=nit;if(nit>=NW*64){puts("too big");return 3;}itw[nit++]=w;}}
  if(tgt[2]!=1||tgt[3]){puts("needs mix 1/0/k");return 3;}
  nit+=nO;if(nit>NW*64){printf("%s too big: %d items\n",v[1],nit);return 3;}
  for(int w=0;w<nw;w++)for(int a=0;a<N;a++)for(int b=0;b<a;b++){u64 s=1ULL<<a|1ULL<<b;addrow(w,s,2);for(int d=0;d<b;d++)for(int e=0;e<d;e++)addrow(w,s|1ULL<<d|1ULL<<e,4);}
  if(getenv("SHUF")){srand(atoi(getenv("SHUF")));for(size_t i=R0.size()-1;i>0;i--)swap(R0[i],R0[rand()%(i+1)]);} /* another branching order, so another draw */
  C.push_back(vector<signed char>(N,-1));
  /* automorphisms of the group that keep the stabiliser of every base week, as permutations of its element list */
  vector<vector<int>> AU;vector<vector<int>> mul(G,vector<int>(G));{map<vector<int>,int> at;for(int g=0;g<G;g++)at[vector<int>(P[g],P[g]+N)]=g;if((int)at.size()!=G){fprintf(stderr,"group not faithful on bowlers\n");AU.clear();}
    else{for(int a=0;a<G;a++)for(int b=0;b<G;b++){vector<int> t(N);for(int i=0;i<N;i++)t[i]=P[a][P[b][i]];mul[a][b]=at[t];}
      vector<int> gen;auto span=[&](vector<int>&gs){vector<char> in(G,0);vector<int> q{0};in[0]=1;for(size_t i=0;i<q.size();i++)for(int g:gs){int y=mul[q[i]][g];if(!in[y]){in[y]=1;q.push_back(y);}}return q.size();};
      for(int g=1;g<G;g++){vector<int> t=gen;t.push_back(g);if(span(t)>span(gen))gen=t;}
      vector<int> im(gen.size());auto tryall=[&](auto&&self,size_t k)->void{if(k<gen.size()){for(int y=0;y<G;y++){im[k]=y;self(self,k+1);}return;}
        vector<int> a(G,-1),q{0};a[0]=0;for(size_t i=0;i<q.size();i++)for(size_t j=0;j<gen.size();j++){int x=mul[q[i]][gen[j]],y=mul[a[q[i]]][im[j]];if(a[x]<0){a[x]=y;q.push_back(x);}else if(a[x]!=y)return;}
        vector<char> h(G,0);for(int x:a){if(h[x])return;h[x]=1;}
        for(int w=0;w<nw;w++){vector<char> z(G,0);for(int k=0;k<nS[w];k++)z[S[w][k]]=1;for(int k=0;k<nS[w];k++)if(!z[a[S[w][k]]])return;}
        AU.push_back(a);};tryall(tryall,0);}}
  if(AU.empty()){vector<int> a(G);for(int i=0;i<G;i++)a[i]=i;AU.push_back(a);}
  vector<int> al(1);if(sym){C.assign(AU.size(),vector<signed char>(N,-1));al.resize(AU.size());for(size_t i=0;i<AU.size();i++)al[i]=i;}
  if(sym){vector<int> rep;for(int o=0;o<nO;o++)for(int i=0;i<N;i++)if(oid[i]==o){rep.push_back(i);break;}
    for(int o=0;o<nO;o++){vector<vector<signed char>> D;vector<int> E;bool big=false;
      for(int pass=0;pass<2;pass++){D.clear();E.clear();for(size_t z=0;z<C.size();z++){auto&p=C[z];auto&A=AU[al[z]];for(int y=0;y<N;y++){if(pass&&y!=rep[o])continue;bool ok=true;for(int i=0;i<N&&ok;i++)if(p[i]>=0&&oid[(int)p[i]]==oid[y])ok=false;
          for(int g=0;g<G&&ok;g++)if((P[g][rep[o]]==rep[o])!=(P[A[g]][y]==y))ok=false;if(!ok)continue;auto q=p;for(int g=0;g<G;g++)q[P[g][rep[o]]]=P[A[g]][y];D.push_back(q);E.push_back(al[z]);}
          if(!pass&&(long)D.size()>CLIM){big=true;break;}}
        if(!big)break;} /* too many: second pass keeps only the ones fixing this orbit's first bowler, still a subgroup */
      C=D;al=E;}
    /* keep only a set closed under composition, so that dropping images is sound */
    map<vector<signed char>,int> in;for(auto&p:C)in[p]=1;for(size_t t=0;t<3000000&&t<C.size()*C.size();t++){auto&p=C[C.size()<=1700?t/C.size():rand()%C.size()];auto&q=C[C.size()<=1700?t%C.size():rand()%C.size()];vector<signed char> r(N);for(int i=0;i<N;i++)r[i]=p[q[i]];if(!in.count(r)){fprintf(stderr,"commuting set not closed\n");return 4;}}
  } else for(int i=0;i<N;i++)C[0][i]=i;
  vector<int> st;for(int i=0;i<(int)C.size();i++)st.push_back(i);
  u64 need[NW]={0};for(int i=0;i<nit;i++)need[i>>6]|=1ULL<<(i&63);
  /* doubles per base week: parity from N, at most 7, weighted total N/2; equivalent weeks in falling order */
  int par=(N/2)&1,d[14],split=0,open_=0,found=0;long tn=0;double ts=0;
  auto go=[&](auto&&self,int w,int left)->void{ if(found&&!all_)return;
    if(w==nw){if(left)return;split++;for(int u=0;u<nw;u++){cls[u]=u;for(int x=0;x<u;x++)if(cls0[x]==cls0[u]&&d[x]==d[u]){cls[u]=cls[x];break;}}
      u64 bud=0;for(int u=0;u<nw;u++)bud|=(u64)d[u]<<4*u;vector<Row> A;for(auto&r:R0)if((((bud|HI)-r.d)&HI)==HI)A.push_back(r);
      if(getenv("PROBE")){probe=true;double tot=0,mx=0;int np=atoi(getenv("PROBE"));for(int z=0;z<np;z++){pest=0;t0=clock();stop_=false;rec(A,need,bud,0,st,0,1.0);tot+=pest;mx=max(mx,pest);}
        printf("  %s d",v[1]);for(int u=0;u<nw;u++)printf(" %dx%d",G/nS[u],d[u]);printf(" probes %d estimate %.3g nodes, largest probe %.3g sols %ld commuting %zu\n",np,tot/np,mx,sols,C.size());fflush(stdout);return;}
      /* NEAR=base weeks, KEEP=k: hold k random groups of a known draw, solve the rest completely; new draws go to <out>.<n> and become the start */
      if(getenv("NEAR")){static int nout=0;map<int,int> at;for(int i=0;i<(int)A.size();i++)at[A[i].id]=i;auto load=[&](const char*fn){vector<int> z;FILE*h=fopen(fn,"r");char ln[4096];for(int w=0;w<nw&&fgets(ln,4096,h);w++)for(char*t=strtok(ln,"|");t;t=strtok(0,"|")){u64 q=0;int x,u;while(sscanf(t,"%d%n",&x,&u)==1){q|=1ULL<<x;t+=u;}if(!q)continue;auto it=ix.find({w,canon(w,q,0)});if(it==ix.end()||!at.count(it->second))return vector<int>();z.push_back(at[it->second]);}fclose(h);return z;};
        vector<int> z=load(getenv("NEAR"));if(z.empty()){return;}srand(atoi(getenv("SEED")?getenv("SEED"):"1"));int kp=atoi(getenv("KEEP"));double L0=atof(v[2]);clock_t T0=clock();long tr=0,to=0;sym=false;string base=outf;vector<int> none;
        while((double)(clock()-T0)/CLOCKS_PER_SEC<L0){tr++;for(int i=z.size()-1;i>0;i--)swap(z[i],z[rand()%(i+1)]);u64 nd[NW],b2=bud;memcpy(nd,need,sizeof nd);ch.clear();for(int i=0;i<kp;i++){const Row&r=A[z[i]];for(int q=0;q<NW;q++)nd[q]&=~r.m[q];b2-=r.d;ch.push_back(r.id);}
          vector<Row> B;for(auto&r:A){bool ok=(((b2|HI)-r.d)&HI)==HI;for(int q=0;q<NW;q++)if(r.m[q]&~nd[q])ok=false;if(ok&&r.id!=A[z[kp]].id)B.push_back(r);} /* leaving out one old group forces a change */
          for(size_t i=B.size();i>1;i--)swap(B[i-1],B[rand()%i]);
          string fn=base+"."+to_string(nout%500);outf=fn.c_str();lim=5;sols=0;stop_=false;t0=clock();rec(B,nd,b2,0,none,0,1.0);if(sols){printf("trial %ld new draw %d\n",tr,nout++);fflush(stdout);auto y=load(fn.c_str());if(y.size()==z.size())z=y;}else to+=stop_;}
        printf("%ld trials, %ld hit the time limit, %d new draws\n",tr,to,nout);return;}
      nodes=sols=0;frac=0;stop_=false;ch.clear();t0=clock();rec(A,need,bud,0,st,0,1.0);double s=(double)(clock()-t0)/CLOCKS_PER_SEC;tn+=nodes;ts+=s;
      const char*res=sols&&!all_?"FOUND":stop_?"TIMEOUT":sols?"COUNT":"INFEASIBLE";if(sols)found++;else if(stop_)open_++;
      printf("  %s d",v[1]);for(int u=0;u<nw;u++)printf(" %dx%d",G/nS[u],d[u]);printf(" %s items %d rows %zu commuting %zu nodes %ld sols %ld %.1fs share %.3g\n",res,nit,A.size(),C.size(),nodes,sols,s,frac);fflush(stdout);return;}
    int mu=G/nS[w],hi=7;for(int x=0;x<w;x++)if(cls0[x]==cls0[w])hi=min(hi,d[x]);
    for(int k=par;k<=hi;k+=2)if(mu*k<=left){d[w]=k;self(self,w+1,left-mu*k);}};
  go(go,0,N/2);
  printf("%s %s splits %d open %d nodes %ld %.1fs\n",v[1],found?"FOUND":open_?"TIMEOUT":"INFEASIBLE",split,open_,tn,ts);}

/* All lane layouts of given foursomes with at most K off, over every way into weeks; keeps the one with fewest visits out of place, then the
   lowest most-visits figure, then fewest same-lane moves (weeks reordered by exact dynamic program).  usage: best v R K < hex masks
   or: best v R -N : anneal lanes for fewest visits out instead (N million moves), printing the bowlers off too */
#define main main_sym
#include "sym.cpp"
#undef main
#include <iostream>
#include <sstream>
#include <tuple>
typedef vector<vector<int>> LL;/* lane of each bowler: [week][bowler] */
static int stay(const LL&a,vector<int>&ord){int R=a.size(),n=a[0].size();int c[8][8];for(int i=0;i<R;i++)for(int j=0;j<R;j++){c[i][j]=0;for(int p=0;p<n;p++)c[i][j]+=a[i][p]==a[j][p];}
 vector<vector<int>> d(1<<R,vector<int>(R,999)),pr=d;for(int i=0;i<R;i++)d[1<<i][i]=0;for(int m=1;m<1<<R;m++)for(int i=0;i<R;i++)if(d[m][i]<999)for(int j=0;j<R;j++)if(!(m>>j&1)){int x=d[m][i]+c[i][j];if(x<d[m|1<<j][j])d[m|1<<j][j]=x,pr[m|1<<j][j]=i;}
 int F=(1<<R)-1,b=0;for(int i=0;i<R;i++)if(d[F][i]<d[F][b])b=i;int r=d[F][b];ord.clear();int m=F;while(m){ord.push_back(b);int q=pr[m][b];m&=~(1<<b);b=q;if(!m)break;}return r;}
typedef tuple<int,int,int,int> Key;static Key bk{999,0,0,0};static long nsol=0;static string bs;static int prefOff=0;
static void consider(const Season&S,const vector<vector<int>>&L){nsol++;int n=S.v;LL a(S.R,vector<int>(n));vector<vector<int>> c(n,vector<int>(S.G));for(int w=0;w<S.R;w++)for(int g=0;g<(int)S.w[w].size();g++)for(int p:S.w[w][g])a[w][p]=L[w][g],c[p][L[w][g]]++;
 int out=0,mx=0,off=0;for(auto&r:c){int e=0;for(int x:r)e+=x<1?1-x:x>2?x-2:0,mx=max(mx,x);out+=e;off+=e>0;}Key k0{prefOff?off:out,prefOff?out:off,mx,0};if(k0>=bk&&make_tuple(get<0>(k0),get<1>(k0),get<2>(k0))>make_tuple(get<0>(bk),get<1>(bk),get<2>(bk)))return;
 vector<int> o;int st=stay(a,o);get<3>(k0)=st;if(k0>=bk)return;bk=k0;ostringstream f;f<<"SOLVED "<<off<<" ";for(int i=0;i<S.R;i++){int w=o[i];for(int g=0,Z=S.w[w].size();g<Z;g++){f<<L[w][g];for(int p:S.w[w][g])f<<" "<<p;f<<(g+1<Z?",":i+1<S.R?"|":"");}}bs=f.str();}
struct All:ColSolver{const Season*S;long cap=5000000;void run(vector<vector<Col>>&A,M128 used,uint32_t off,int left){if(nodes++>cap)return;if(!left){consider(*S,lanes());return;}int b=-1;for(size_t i=0;i<A.size();i++)if(avail[i]&&(b<0||A[i].size()<A[b].size()))b=i;if(A[b].empty())return;avail[b]=0;
  for(auto&c:A[b]){uint32_t o=off|c.off;if(__builtin_popcount(o)>K)continue;M128 u=used|c.g,can=u,full=(((M128)1)<<ng)-1;vector<vector<Col>> N(A.size());bool ok=true;for(size_t i=0;i<A.size()&&ok;i++)if(avail[i]){for(auto&d:A[i])if(!(d.g&c.g)&&__builtin_popcount(d.off|o)<=K){N[i].push_back(d);can|=d.g;}ok=!N[i].empty();}if(!ok||can!=full)continue;sol.push_back(c.g);run(N,u,o,left-1);sol.pop_back();}avail[b]=1;}
 void all(const Season&s,int k){S=&s;if(solve(s,k)!=1)return;/* columns are ready in C */sol.clear();nodes=0;avail.assign(G,1);vector<vector<Col>> A=C;run(A,0,0,G);if(nodes>cap)fprintf(stderr,"capped\n");}};
static void ann(const Season&S,long N){int n=S.v,G=S.G,R=S.R;for(int rs=0;rs<8;rs++){vector<vector<int>> L(R),at(R);vector<vector<int>> c(n,vector<int>(G));for(int w=0;w<R;w++){L[w].resize(G);at[w].resize(G);for(int g=0;g<G;g++)at[w][g]=g;for(int g=G-1;g;g--)swap(at[w][g],at[w][rn(g+1)]);for(int l=0;l<G;l++){L[w][at[w][l]]=l;for(int p:S.w[w][at[w][l]])c[p][l]++;}}
  auto pen=[](int x){return x<1?1-x:x>2?(x-2)*1:0;};int E=0,best=99;for(auto&r:c)for(int x:r)E+=pen(x);for(long it=0;it<N/8;it++){double T=1.2*pow(0.15/1.2,(double)it/(N/8));int w=rn(R),x=rn(G),y=rn(G);if(x==y)continue;int d=0;for(int s2=0;s2<2;s2++){int f=s2?y:x,t=s2?x:y;for(int p:S.w[w][at[w][f]])d+=pen(c[p][f]-1)+pen(c[p][t]+1)-pen(c[p][f])-pen(c[p][t]);}
   if(d<=0||rn(1u<<30)<(1u<<30)*exp(-d/T)){for(int s2=0;s2<2;s2++){int f=s2?y:x,t=s2?x:y;for(int p:S.w[w][at[w][f]])c[p][f]--,c[p][t]++;}swap(at[w][x],at[w][y]);L[w][at[w][x]]=x;L[w][at[w][y]]=y;E+=d;if(E<=best&&E<=get<0>(bk)){best=E;consider(S,L);}}}}}
int main(int ac,char**a){v=atoi(a[1]);if(v==23)v=24,dum=1;if(getenv("DUMMY"))dum=atoi(getenv("DUMMY")),v+=dum;R=atoi(a[2]);G=v/4;int K=atoi(a[3]);prefOff=K>=0;s=88172645463325252ULL;string l;while(getline(cin,l)){istringstream f(l);vector<uint32_t> bl;string t;while(f>>t)bl.push_back(stoul(t,0,16));if((int)bl.size()!=G*R&&!(dum==4&&(int)bl.size()>=(G-1)*R))continue;Reso Q;Q.go(bl,3000);
  for(auto&W:Q.out){vector<vector<uint32_t>> ww;Season S;S.v=v-dum;S.G=G;S.R=R;for(auto&c:W){vector<uint32_t> q;vector<vector<int>> gs;for(int k:c){q.push_back(bl[k]);vector<int> p;for(int i=0;i<v-dum;i++)if(bl[k]>>i&1)p.push_back(i);gs.push_back(p);}ww.push_back(q);S.w.push_back(gs);}if((v==20||dum)&&!getenv("ANY")&&!score2(ww))continue;if(K<0)ann(S,-K*1000000L);else{All A;A.all(S,K);}}}
 fprintf(stderr,"layouts seen %ld; best: %s %d, %s %d, most visits %d, same-lane %d\n",nsol,prefOff?"off":"visits out",get<0>(bk),prefOff?"visits out":"off",get<1>(bk),get<2>(bk),get<3>(bk));puts(bs.c_str());}

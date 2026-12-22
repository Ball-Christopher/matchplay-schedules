// f=3 fixed bowlers, 3 fixed weeks, 3 orbits of moved weeks. Each of the 11 swapped couples (axes)
// takes a route over the six representative weeks; two axes must share a block exactly 2+e times.
// Leaves are tested for signs (which mate sits where) by linear algebra mod 2 on the pairs with e=0.
// routes33 case(line) [relax] < routes33.txt   ; relax=k: control, allow |meet-want|<=k instead of equality
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
using namespace std; typedef unsigned long long u64; typedef unsigned char u8;
// blocks: W1 0:A1 1:B1 2:P1 3..6 quads; W2 7..13; W3 14:A3 15..19 quads; moved k: 20+7k: pair,trio,F0,F1,F2,Q,Q
int NB=41; int cap[41]; int kind[41]; // seat capacity in axes seats; weight for shared meets
struct Rt{u8 c[41];int sp;}; vector<Rt> R; int W; vector<u64> comp[4][64]; // unused
int na; struct Sp{int d,s,x;}sp[11]; int e[11][11]; int relax_=0;
typedef vector<u64> BS; 
int cls[11]; vector<vector<int>> list_; // routes for each axis class
u64 nodes=0,leaves=0,lin=0; int cap0[41];
static inline int meet(const Rt&a,const Rt&b){int m=0;for(int i=0;i<41;i++)if(a.c[i]&&b.c[i])m+=a.c[i]*b.c[i]*kind[i];return m;}
void gen(Sp s,vector<Rt>&out,bool first,int n1,int n2,int n3){
  // inv quads counts n1,n2 (0,2,4) and n3 (1,3,5)
  Rt r;memset(&r,0,sizeof r);
  auto wkopt=[&](int w,vector<int>&v){v.clear();int b=w*7;int inv=w==0?n1:w==1?n2:n3;int q=w<2?4:5,st=w<2?b+3:15;
     if(w<2){v={b,b+1,b+2};}else v={14};
     int ex=(q-inv)/2;for(int i=0;i<ex;i++){v.push_back(st+i);if(first)break;} for(int i=0;i<inv;i++){v.push_back(st+ex+i);if(first)break;}};
  vector<int>o[3];for(int w=0;w<3;w++)wkopt(w,o[w]);
  for(int a:o[0])for(int b:o[1])for(int c:o[2]){ Rt t=r;t.c[a]=t.c[b]=t.c[c]=1; int S=0,A=0,C=0,X[3]={0,0,0};
    for(int z:{a,b,c}){ if(kind[z]==2||z==0||z==1||z==2||z==7||z==8||z==9||z==14)S++; }
    if(a==0){C++;X[1]++;}if(a==1){X[0]++;X[2]++;}if(a==2)A++; if(b==7){C++;X[2]++;}if(b==8){X[0]++;X[1]++;}if(b==9)A++; if(c==14){C++;X[0]++;}
    if(S>1+s.s)continue;
    int k[3][2];
    for(k[0][0]=0;k[0][0]<7;k[0][0]++)for(k[0][1]=k[0][0];k[0][1]<7;k[0][1]++)for(k[1][0]=0;k[1][0]<7;k[1][0]++)for(k[1][1]=k[1][0];k[1][1]<7;k[1][1]++)for(k[2][0]=0;k[2][0]<7;k[2][0]++)for(k[2][1]=k[2][0];k[2][1]<7;k[2][1]++){
      if(first){ int q0=k[0][0]*7+k[0][1],q1=k[1][0]*7+k[1][1],q2=k[2][0]*7+k[2][1];if(q0>q1||q1>q2)continue;
        bool bad=false;for(int w=0;w<3;w++){int c5=(k[w][0]==5)+(k[w][1]==5),c6=(k[w][0]==6)+(k[w][1]==6);if(c6>c5)bad=true;}if(bad)continue;}
      int S2=S,A2=A,C2=C,Y[3]={X[0],X[1],X[2]};
      for(int w=0;w<3;w++){if(k[w][0]==k[w][1])S2+=2;for(int j=0;j<2;j++){int z=k[w][j];if(z==0)A2++;else if(z==1)C2++;else if(z<5)Y[z-2]++;}}
      if(S2!=1+s.s||2*A2+C2!=3-s.d||A2>1||A2+C2>2||Y[0]!=1+s.x||Y[1]!=1||Y[2]!=1)continue;
      Rt u=t;for(int w=0;w<3;w++)for(int j=0;j<2;j++)u.c[20+7*w+k[w][j]]++; out.push_back(u);} } }
vector<Rt> rt[11]; // per special axis, and index na = generic
vector<BS> okg[11]; // okg[a][r]: bitset over generic routes compatible with route r of axis a
vector<BS> gg; int G,GW; vector<int> blk[41]; vector<BS> bb;
const Rt* sel[11]; int caps[41]; int maxleaf=20;
bool signs(){ // variables: (axis,block) occupied singly; two seats in a moved week are opposite
  static int var[11][41];int nv=0;memset(var,-1,sizeof var);vector<array<u64,3>>eq;
  for(int i=0;i<11;i++)for(int b=0;b<41;b++)if(sel[i]->c[b]==1&&kind[b]==1)var[i][b]=nv++;
  auto add=[&](vector<int>v,int rhs){array<u64,3>q={0,0,0};for(int x:v)q[x>>6]^=1ull<<(x&63);q[2]^=(u64)rhs<<63;eq.push_back(q);};
  for(int i=0;i<11;i++)for(int w=0;w<3;w++){vector<int>v;for(int b=20+7*w;b<27+7*w;b++)if(var[i][b]>=0)v.push_back(var[i][b]);if(v.size()==2)add(v,1);}
  for(int i=0;i<11;i++)for(int j=0;j<i;j++){ if(i<na&&e[i][j])continue; vector<int>v;int m=0;for(int b=0;b<41;b++)if(var[i][b]>=0&&var[j][b]>=0){v.push_back(var[i][b]);v.push_back(var[j][b]);m++;}
     if(m==2)add(v,1);}
  int r=0;for(int c=0;c<nv;c++){int p=-1;for(size_t k=r;k<eq.size();k++)if(eq[k][c>>6]>>(c&63)&1){p=k;break;}if(p<0)continue;swap(eq[r],eq[p]);
    for(size_t k=0;k<eq.size();k++)if((int)k!=r&&(eq[k][c>>6]>>(c&63)&1))for(int z=0;z<3;z++)eq[k][z]^=eq[r][z];r++;}
  for(size_t k=r;k<eq.size();k++)if(eq[k][2]>>63)return false; return true;}
void leaf(){leaves++; if(relax_||signs()){lin++; if((int)lin<=maxleaf){printf("LEAF");for(int i=0;i<11;i++){printf(" |");for(int b=0;b<41;b++)for(int c=0;c<sel[i]->c[b];c++)printf(" %d",b);}puts("");fflush(stdout);}}}
void dfs(int k,const BS&cand){ nodes++; if(k==11){leaf();return;} if(relax_&&lin)return;
  int bestb=-1,bc=1<<30;static thread_local int dummy;
  for(int b=0;b<41;b++)if(caps[b]>0){int c=0;for(int w=0;w<GW;w++)c+=__builtin_popcountll(cand[w]&bb[b][w]);if(c<bc){bc=c;bestb=b;if(!c)return;}}
  BS cur=cand; for(int w=0;w<GW;w++){u64 m=cand[w]&bb[bestb][w];while(m){int j=w*64+__builtin_ctzll(m);m&=m-1;
      cur[j>>6]&=~(1ull<<(j&63)); const Rt&r=rt[na][j];bool ok=true;for(int b=0;b<41;b++)if(r.c[b]>caps[b]){ok=false;break;} if(!ok)continue;
      BS n(GW);for(int z=0;z<GW;z++)n[z]=cur[z]&gg[j][z]; sel[k]=&r;for(int b=0;b<41;b++)caps[b]-=r.c[b];
      // drop routes that no longer fit full blocks
      for(int b=0;b<41;b++)if(caps[b]==0)for(int z=0;z<GW;z++)n[z]&=~bb[b][z];
      dfs(k+1,n);for(int b=0;b<41;b++)caps[b]+=r.c[b];}}}
u64 spn=0; vector<vector<vector<int>>> deco; bool same_[11];
static bool place(const vector<int>&q){ // q[0]=3 trio/4 foursome, q[1]=fixed bowler 0, q[2+i]=mates of special axis i
  for(int b=0;b<41;b++){ int tr=(b==0||b==7||b==14||(b>=20&&(b-20)%7==1)); if((q[0]==3)!=tr)continue; if(b==2||b==9||(b>=20&&(b-20)%7==0))continue;
    int z=(b==1||b==8||b==14||(b>=20&&(b-20)%7==2)); if(q[1]&&!z)continue; int two=(kind[b]==2||b<2||b==7||b==8||b==14)?2:1; bool ok=true;
    for(int i=0;i<na&&ok;i++)if(q[2+i]>two*sel[i]->c[b])ok=false; if(ok)return true;} return false;}
static bool places(){ for(auto&d:deco){bool ok=true;for(auto&q:d)if(!place(q)){ok=false;break;}if(ok)return true;}return false;}
void special(int a,const BS&cand){ if(relax_&&lin)return; if(a==na){if(!places())return;spn++;dfs(na,cand);return;}
  for(size_t i=(a>1&&same_[a])?sel[a-1]-&rt[a-1][0]:0;i<rt[a].size();i++){const Rt&r=rt[a][i];bool ok=true;for(int b=0;b<41;b++)if(r.c[b]>caps[b]){ok=false;break;}if(!ok)continue;
    for(int j=0;j<a&&ok;j++)if(abs(meet(r,*sel[j])-2-e[a][j])>relax_)ok=false;if(!ok)continue;
    BS n(GW);u64 any=0;for(int z=0;z<GW;z++)any|=n[z]=cand[z]&okg[a][i][z];if(!any)continue;
    sel[a]=&r;for(int b=0;b<41;b++)caps[b]-=r.c[b];special(a+1,n);for(int b=0;b<41;b++)caps[b]+=r.c[b];}}
int main(int c,char**v){int want=atoi(v[1]);if(c>2)relax_=atoi(v[2]);int cs;
  while(scanf("%d %d",&cs,&na)==2){for(int i=0;i<na;i++)scanf("%d %d %d",&sp[i].d,&sp[i].s,&sp[i].x);memset(e,0,sizeof e);for(int i=0;i<na;i++)for(int j=0;j<i;j++){scanf("%d",&e[i][j]);e[j][i]=e[i][j];}
    {int nd,k,l;scanf("%d",&nd);deco.assign(nd,{});for(auto&d:deco){scanf("%d",&k);d.resize(k);for(auto&q:d){q.resize(na+2);for(int&x:q)scanf("%d",&x);}}}
    for(int a=0;a<na;a++){same_[a]=a>1&&sp[a].d==sp[a-1].d&&sp[a].s==sp[a-1].s&&sp[a].x==sp[a-1].x&&e[a][a-1]==0;for(int j=0;j<na&&a>1;j++)if(j!=a&&j!=a-1&&e[a][j]!=e[a-1][j])same_[a]=false;}
    if(cs!=want)continue; sp[na]={0,0,0}; int SE=0;for(int i=0;i<na;i++)SE+=sp[i].s;
    for(int n1=0;n1<5;n1+=2)for(int n2=0;n2<5;n2+=2)for(int n3=1;n3<6;n3+=2){int N0=n1+n2+n3;int M2=11+SE-7-2*N0;if(M2<0||M2%2)continue; // M2/2 double seats
      for(int b=0;b<41;b++){kind[b]=1;caps[b]=0;}
      for(int w=0;w<2;w++){int b=7*w;caps[b]=caps[b+1]=caps[b+2]=1;int in=w?n2:n1,ex=(4-in)/2;for(int i=0;i<ex;i++)caps[b+3+i]=4;for(int i=0;i<in;i++){caps[b+3+ex+i]=2;kind[b+3+ex+i]=2;}}
      caps[14]=1;{int ex=(5-n3)/2;for(int i=0;i<ex;i++)caps[15+i]=4;for(int i=0;i<n3;i++){caps[15+ex+i]=2;kind[15+ex+i]=2;}}
      for(int w=0;w<3;w++){int b=20+7*w;int q[7]={2,3,3,3,3,4,4};for(int i=0;i<7;i++)caps[b+i]=q[i];}
      for(int a=0;a<=na;a++){rt[a].clear();gen(sp[a],rt[a],a==0,n1,n2,n3);}
      G=rt[na].size();GW=(G+63)/64;gg.assign(G,BS(GW,0));for(int i=0;i<G;i++)for(int j=0;j<G;j++)if(i!=j||1)if(abs(meet(rt[na][i],rt[na][j])-2)<=relax_)gg[i][j>>6]|=1ull<<(j&63);
      bb.assign(41,BS(GW,0));for(int b=0;b<41;b++)for(int j=0;j<G;j++)if(rt[na][j].c[b])bb[b][j>>6]|=1ull<<(j&63);
      for(int a=0;a<na;a++){okg[a].assign(rt[a].size(),BS(GW,0));for(size_t i=0;i<rt[a].size();i++)for(int j=0;j<G;j++)if(abs(meet(rt[a][i],rt[na][j])-2)<=relax_)okg[a][i][j>>6]|=1ull<<(j&63);}
      printf("case %d inv %d %d %d doubles %d routes",cs,n1,n2,n3,M2/2);for(int a=0;a<=na;a++)printf(" %zu",rt[a].size());puts("");fflush(stdout);
      nodes=leaves=lin=spn=0;BS all(GW,~0ull);if(G%64)all[GW-1]=(1ull<<(G%64))-1;special(0,all);
      printf("  done special %llu nodes %llu leaves %llu signs-ok %llu\n",spn,nodes,leaves,lin);fflush(stdout);}
  }}

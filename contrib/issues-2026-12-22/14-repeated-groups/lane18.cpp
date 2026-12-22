// 18 trios, 5 patterns: lanes for the parts found by sym18, turning with the same rotation, even inside every pattern and exact over the season.
// Counts are kept for one bowler of each class of three (6 classes x 6 lane pairs = 36 cells).
//   lane18 PROBLEM A8.txt B7.txt CAP OUT
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <cstring>
#include <algorithm>
#include <map>
#include <set>
#include <array>
using namespace std;typedef uint64_t M;int sh(int x){return x/3*3+(x+1)%3;}int pi_[6],pinv;int R1[18][6],tailc[18][6];typedef array<signed char,36> C;
struct Wk{int t[6][3];};struct D{int mi;vector<Wk> w;int nb,nf;vector<M> ext;vector<vector<int>> lay;};
static long nodes;signed char c36[36];int db[6],dmax;
// visit / leave a cell: at most Q-6 lane pairs are seen twice by a bowler in an even pattern, none three times
inline bool vis(int c){if(++c36[c]==2)db[c/6]++;return c36[c]<=2&&db[c/6]<=dmax;}inline void unv(int c){if(c36[c]--==2)db[c/6]--;}int Q;D*cd;vector<vector<int>> lays;vector<M> exts;long capL;
int pw(int l,int s){while(s--)l=pi_[l];return l;}
// units: a base week = 6 trios to 6 lanes; a fixed week = two halves on two tracks, 3 turns each
void rec(int u,int used,int left,vector<int>&cur);
void nextu(int u,int left,vector<int>&cur){int nf=cd->nf,nb=cd->nb;if((long)lays.size()>=capL)return;if(u==nf+nb){M e=0;for(int i=0;i<36;i++){if(!c36[i])return;if(c36[i]==2)e|=1ull<<i;}lays.push_back(cur);exts.push_back(e);return;}
 if(u<nf){Wk&w=cd->w[u]; // orbit halves: trio 0 and the first trio not in its orbit
   int h[2]={0,-1};auto same=[&](int i,int j){for(int q=0;q<3;q++){bool ok=false;for(int r=0;r<3;r++)ok|=w.t[i][q]/3==w.t[j][r]/3;if(!ok)return false;}return true;};for(int j=1;j<6;j++)if(!same(0,j)){h[1]=j;break;}
   for(int z=0;z<18;z++){int tr=z/9,l0=pw(tr?3:0,z%3),l1=pw(tr?0:3,z/3%3);bool ok=true;int ch[6],k=0;for(int H=0;H<2;H++)for(int q=0;q<3;q++){int b=w.t[h[H]][q],s=(3-b%3)%3,l=pw(H?l1:l0,s);int cell=b/3*6+l;ch[k++]=cell;if(!vis(cell))ok=false;}
     if(ok){cur.push_back(z);nextu(u+1,left-1,cur);cur.pop_back();}for(int i=0;i<k;i++)unv(ch[i]);}return;}
 rec(u,0,0,cur);}
void rec(int u,int used,int i,vector<int>&cur){nodes++;if(i==6){nextu(u+1,0,cur);return;}Wk&w=cd->w[cd->nf+3*(u-cd->nf)];for(int l=0;l<6;l++)if(!(used>>l&1)){bool ok=true;int ch[3];for(int q=0;q<3;q++){int b=w.t[i][q],s=(3-b%3)%3;ch[q]=b/3*6+pw(l,s);if(!vis(ch[q]))ok=false;}if(ok){cur.push_back(l);rec(u,used|1<<l,i+1,cur);cur.pop_back();}for(int q=0;q<3;q++)unv(ch[q]);}}
vector<D> load(const char*p,int q){vector<D>o;FILE*f=fopen(p,"r");int mi;while(fscanf(f,"%d",&mi)==1){D d;d.mi=mi;d.w.resize(q);bool ok=true;for(auto&w:d.w)for(auto&t:w.t)for(int&x:t)if(fscanf(f,"%d",&x)!=1)ok=false;else x--;if(!ok)break;
  auto cls=[&](Wk&w){for(auto&t:w.t)if(t[0]/3==t[1]/3&&t[1]/3==t[2]/3)return true;return false;};auto fixed=[&](Wk&w){set<array<int,3>>s;for(auto&t:w.t){array<int,3>z={t[0],t[1],t[2]};sort(z.begin(),z.end());s.insert(z);}for(auto&t:w.t){array<int,3>z={sh(t[0]),sh(t[1]),sh(t[2])};sort(z.begin(),z.end());if(!s.count(z))return false;}return true;};
  d.nf=0;for(auto&w:d.w)if(fixed(w))d.nf++;d.nb=(q-d.nf)/3;for(auto&w:d.w)if(cls(w)&&fixed(w))ok=false;if(!ok)continue;o.push_back(d);}return o;}
void lanes(vector<D>&v,const char*nm){long tot=0;int good=0,best=0;map<int,int>gm;for(auto&d:v){cd=&d;dmax=d.w.size()-6;memset(db,0,sizeof db);lays.clear();exts.clear();memset(c36,0,sizeof c36);vector<int>cur;nextu(0,0,cur);d.lay=lays;d.ext=exts;tot+=lays.size();good+=lays.size()>0;if(lays.size())gm[d.mi]++;}printf("%s: designs %zu, with an even laning %d, lanings %ld, nodes %ld\n",nm,v.size(),good,tot,nodes);for(auto&g:gm)printf("  matching %d: %d designs\n",g.first,g.second);fflush(stdout);}
vector<array<int,18>> rows(D&d,int k){vector<array<int,18>>o;auto&c=d.lay[k];size_t p=0;for(int u=0;u<d.nf;u++){int z=c[p++];Wk&w=d.w[u];int tr=z/9,l0=pw(tr?3:0,z%3),l1=pw(tr?0:3,z/3%3);array<int,18>r;int h1=-1;for(int j=1;j<6;j++){bool s=false;for(int x:w.t[0])s|=x/3==w.t[j][0]/3;if(!s){h1=j;break;}}for(int H=0;H<2;H++)for(int s=0;s<3;s++){int l=pw(H?l1:l0,s);for(int q=0;q<3;q++){int b=w.t[H?h1:0][q];for(int i=0;i<s;i++)b=sh(b);r[l*3+q]=b+1;}}o.push_back(r);}
 for(int u=0;u<d.nb;u++){Wk&w=d.w[d.nf+3*u];for(int s=0;s<3;s++){array<int,18>r;for(int i=0;i<6;i++){int l=pw(c[p+i],s);for(int q=0;q<3;q++){int b=w.t[i][q];for(int j=0;j<s;j++)b=sh(b);r[l*3+q]=b+1;}}o.push_back(r);}p+=6;}return o;}
int main(int a,char**v){FILE*f=fopen(v[1],"r");auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(1);return x;};rd();rd();rd();for(int i=0;i<34;i++)rd();int W[19][18];for(auto&r:W)for(int&x:r)x=rd()-1;
 // lane permutation that goes with the rotation
 memset(pi_,-1,sizeof pi_);{int at[17][18];for(int i=0;i<17;i++)for(int j=0;j<18;j++)at[i][W[i][j]]=j/3;vector<vector<int>>can;int p[6]={0,1,2,3,4,5};do{bool ok=true;for(int i=0;i<17&&ok;i++){bool any=false;for(int j=0;j<17&&!any;j++){any=true;for(int x=0;x<18&&any;x++)any=at[j][sh(x)]==p[at[i][x]];}ok=any;}if(ok){memcpy(pi_,p,sizeof p);printf("lane rotation %d %d %d %d %d %d\n",p[0],p[1],p[2],p[3],p[4],p[5]);}}while(next_permutation(p,p+6));if(pi_[0]<0){puts("no lane rotation");return 1;}
  // relabel lanes so tracks are 0-2, 3-5
  int nm[6],k=0;memset(nm,-1,sizeof nm);for(int l=0;l<6;l++)if(nm[l]<0){int x=l;do{nm[x]=k++;x=pi_[x];}while(x!=l);}int q[6];for(int l=0;l<6;l++)q[nm[l]]=nm[pi_[l]];memcpy(pi_,q,sizeof q);for(int i=0;i<17;i++)for(int x=0;x<18;x++){int l=nm[at[i][x]];R1[x][l]++;if(i>=12)tailc[x][l]++;}FILE*g=fopen("tmp/lanename18","w");for(int l=0;l<6;l++)fprintf(g,"%d ",nm[l]);fclose(g);}
 capL=atol(v[4]);auto A=load(v[2],8),B=load(v[3],7);lanes(B,"7 weeks");lanes(A,"8 weeks");
 if(getenv("DUMP")){FILE*o=fopen(v[5],"w");for(auto*X:{&A,&B})for(auto&d:*X){int k=d.lay.size(),st=X==&A?max(1,k/3):1;for(int j=0;j<k;j+=st){fprintf(o,"%c ",X==&A?'A':'B');for(auto&r:rows(d,j))for(int b:r)fprintf(o,"%d ",b);fputs("\n",o);}}return 0;}
 // the joining weeks: every laning with at most 7 visits off in the shared pattern (joinlanes.py), least first; then a season-exact fit, cell by cell (18 x 6)
 typedef unsigned __int128 H;auto wide=[&](M e){H h=0;for(int x=0;x<18;x++){int s=(3-x%3)%3;/* rep = shifted s times; lane of x = pi^-s(lane of rep) */for(int l=0;l<6;l++)if(e>>(x/3*6+pw(l,s))&1)h|=(H)1<<(x*6+l);}return h;};
 vector<vector<H>>wa(A.size()),wb(B.size());for(size_t i=0;i<A.size();i++)for(M e:A[i].ext)wa[i].push_back(wide(e));for(size_t i=0;i<B.size();i++)for(M e:B[i].ext)wb[i].push_back(wide(e));
 int nm[6];{FILE*g=fopen("tmp/lanename18","r");for(int&x:nm)fscanf(g,"%d",&x);}FILE*g=fopen("tmp/F18lay","r");FILE*o=fopen(v[5],"w");int z;long hit=0;map<int,long>per;while(fscanf(g,"%d",&z)==1){int r[2][18],c[108]={0};for(auto&w:r){int t[18];for(int j=0;j<18;j++)fscanf(g,"%d",&t[j]);for(int j=0;j<18;j++){w[nm[j/3]*3+j%3]=t[j];c[(t[j]-1)*6+nm[j/3]]++;}}
   H must=0,two=0,none=0;bool bad=false;for(int i=0;i<108;i++){int t=R1[i/6][i%6]+c[i]+2;if(t>6||t<4-1)bad=true;if(t<5)must|=(H)1<<i;if(t==6)none|=(H)1<<i;if(t<=4)two|=(H)1<<i;if(t==3)bad=true;}if(bad)continue;
   for(size_t e=0;e<B.size();e++)for(size_t j=0;j<wb[e].size();j++)if(!(wb[e][j]&none))for(size_t d=0;d<A.size();d++)if(A[d].mi==B[e].mi)for(size_t i=0;i<wa[d].size();i++)if(!(wa[d][i]&none)&&!(wa[d][i]&wb[e][j]&~two)&&!(must&~(wa[d][i]|wb[e][j]))){hit++;if(per[z]++<3000){fprintf(o,"%d ",z);for(auto&w:r)for(int b:w)fprintf(o,"%d ",b);for(auto&w:rows(A[d],i))for(int b:w)fprintf(o,"%d ",b);for(auto&w:rows(B[e],j))for(int b:w)fprintf(o,"%d ",b);fputs("\n",o);}}}
 for(auto&p:per)printf("visits off %d: %ld season-exact round 2s\n",p.first,p.second);printf("total %ld\n",hit);}

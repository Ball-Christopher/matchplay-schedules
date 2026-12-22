// Seasons of 36: groups are three 9-week patterns (given by the classes they miss) and an 8-week pattern; lanes move with the nine
// translations. Finds the fewest visits off inside patterns with EXACT season lanes, over all pool realisations of the three
// patterns, all their lane rules with at most D doubled offsets, and all lane rules of the 8-week pattern.
// Cost: doubled offset in a 9-week pattern 18 visits, in the 8-week pattern 9.
// usage: lanes36 POOL D < lines "W C | M1 M2 M3 | weeks"     out: cost | P4 | P1 | P2 | P3, each as blocks "h lane p p p p ..."
#include "pool.hpp"
#include <map>
#include <set>
#include <tuple>
struct Blk{int h;int n;int q[9][4];}; // h -1 transversal(1 foursome) ; 0..3 week-orbit (3) ; 9 regular week (9 foursomes)
struct Opt{u64 dup,miss;int src;int ln[11];};
int Hs[4][3]={{0,1,2},{0,3,6},{0,4,8},{0,5,7}},cs[4][9];
static u64 om(const int*q,int l,bool&bad){u64 m=0;for(int j=0;j<4;j++){u64 z=1ull<<(9*(q[j]/9)+S(l,q[j]%9));if(m&z)bad=1;m|=z;}return m;}
const u64 F36=(1ull<<36)-1;
struct Gen{vector<Blk>*B;int D;int src;bool eight;map<pair<u64,u64>,Opt>*out;int ln[11];int n;
 bool add(u64&s,u64&d,u64 m){if(d&m)return 0;d|=s&m;s|=m;return __builtin_popcountll(d)<=D;}
 void go(size_t b,u64 s,u64 d,bool first){if(b==B->size()){u64 miss=F36&~s;auto k=make_pair(d,miss);if(!out->count(k)){Opt o;o.dup=d;o.miss=miss;o.src=src;memcpy(o.ln,ln,sizeof ln);(*out)[k]=o;}return;}
  Blk&K=(*B)[b];if(K.h<0){for(int e=0;e<9;e++){bool x=0;u64 m=om(K.q[0],e,x),s2=s,d2=d;if(!add(s2,d2,m))continue;int t=n;ln[n++]=e;go(b+1,s2,d2,0);n=t;}}
  else if(K.h<4)rec3(b,0,0,s,d);else rec9(b,0,0,s,d);}
 void rec3(size_t b,int k,int u,u64 s,u64 d){Blk&K=(*B)[b];if(k==3){go(b+1,s,d,0);return;}for(int l=0;l<9;l++){int c=1<<cs[K.h][l];if(u&c)continue;bool x=0;u64 m=om(K.q[k],l,x),s2=s,d2=d;if(!add(s2,d2,m))continue;int t=n;ln[n++]=l;rec3(b,k+1,u|c,s2,d2);n=t;}}
 void rec9(size_t b,int k,int u,u64 s,u64 d){Blk&K=(*B)[b];if(k==9){go(b+1,s,d,0);return;}for(int l=0;l<9;l++){if(u>>l&1)continue;bool x=0;u64 m=0;int*q=K.q[k];u64 s2=s,d2=d;bool ok=1;for(int j=0;j<4&&ok;j++){m=1ull<<(9*(q[j]/9)+S(l,q[j]%9));ok=add(s2,d2,m);}if(!ok)continue;int t=n;ln[n++]=l;rec9(b,k+1,u|1<<l,s2,d2);n=t;}}
};
string show(const vector<Blk>&B,const int*ln){string t;char b[64];int n=0;for(auto&K:B){snprintf(b,64," %d",K.h);t+=b;for(int i=0;i<K.n;i++){snprintf(b,64," %d %d %d %d %d",ln[n++],K.q[i][0],K.q[i][1],K.q[i][2],K.q[i][3]);t+=b;}}return t;}
int main(int c,char**v){init();for(int h=0;h<4;h++)for(int x=0,k=0;x<9;x++){int m=9;for(int t:Hs[h])m=min(m,A(x,t));cs[h][x]=m==x?k++:cs[h][m];}
 int D=atoi(v[2]);struct Pt{u128 m;vector<Blk> b;};vector<Pt> pool;{FILE*f=fopen(v[1],"r");char*l=0;size_t z=0;set<string> sn;while(getline(&l,&z,f)>0){if(!sn.insert(l).second)continue;char*p=l;u64 a=strtoull(p,&p,10),b=strtoull(p,&p,10);vector<int>w;char*e;while(1){long x=strtol(p,&e,10);if(e==p)break;w.push_back(x);p=e;}Pt P;P.m=ALL&~(((u128)a<<64)|b);
   if(w.size()==36||w.size()==37){Blk K;K.h=9;K.n=9;int n[9]={0};for(int i=0;i<36;i++)K.q[w[i]][n[w[i]]++]=i;P.b.push_back(K);}else{int B=w[0],AA=w[1];int o=5;for(int j=0;j<B;j++){Blk K;K.h=w[2+j];K.n=3;for(int i=0;i<3;i++,o+=5)for(int k=0;k<4;k++)K.q[i][k]=w[o+1+k];P.b.push_back(K);}for(int j=0;j<AA;j++,o+=5){Blk K;K.h=-1;K.n=1;for(int k=0;k<4;k++)K.q[0][k]=w[o+1+k];P.b.push_back(K);}}pool.push_back(P);}}
 fprintf(stderr,"pool %zu\n",pool.size());vector<Sym> Y;allsym([&](const Sym&y){Y.push_back(y);});
 char*l=0;size_t z=0;int line=0;while(getline(&l,&z,stdin)>0){if(l[0]!='W')continue;u64 a[8];int off=0;sscanf(l,"W %llu %llu | %llu %llu %llu %llu %llu %llu |%n",a,a+1,a+2,a+3,a+4,a+5,a+6,a+7,&off);vector<Blk> P4;{char*p=l+off,*e;while(1){long h=strtol(p,&e,10);if(e==p)break;p=e;Blk K;K.h=h;K.n=h<0?1:3;for(int i=0;i<K.n;i++)for(int k=0;k<4;k++)K.q[i][k]=strtol(p,&p,10);P4.push_back(K);}}
  map<pair<u64,u64>,Opt> O4;{Gen g;g.B=&P4;g.D=4;g.src=0;g.out=&O4;g.n=0;g.go(0,0,0,1);}
  int m4=9;for(auto&x:O4)m4=min(m4,__builtin_popcountll(x.second.dup));
  map<pair<u64,u64>,Opt> O[3];vector<vector<Blk>> real[3];int nr[3];for(int i=0;i<3;i++){u128 M=((u128)a[2+2*i]<<64)|a[3+2*i];for(auto&P:pool){if(pc(P.m)!=pc(M)||pc(P.m&65535)!=pc(M&65535))continue;int b[16],n=0;for(u128 x=P.m;x;x&=x-1)b[n++]=ctz(x);for(auto&y:Y){bool ok=1;for(int j=0;j<16&&ok;j++)ok=M>>idp[y.f(rp[b[j]][0])][y.f(rp[b[j]][1])]&1;if(!ok)continue;auto B=P.b;for(auto&K:B){for(int r=0;r<K.n;r++)for(int k=0;k<4;k++)K.q[r][k]=y.f(K.q[r][k]);if(K.h>=0&&K.h<4){int t=GL[y.g][Hs[K.h][1]];for(int h=0;h<4;h++)for(int x=1;x<3;x++)if(Hs[h][x]==t){K.h=h;h=4;break;}}}
     real[i].push_back(B);Gen g;g.B=&real[i].back();g.D=D;g.src=real[i].size()-1;g.out=&O[i];g.n=0;g.go(0,0,0,1);}}nr[i]=real[i].size();}
  // join
  int best=1<<30;string bs;int np[3];for(int i=0;i<3;i++){np[i]=0;for(auto&x:O[i])np[i]+=!x.second.dup;}
  auto test=[&](const Opt&o4,const Opt*o[3]){ // counts
   int cost=9*__builtin_popcountll(o4.dup);for(int i=0;i<3;i++)cost+=18*__builtin_popcountll(o[i]->dup);if(cost>=best)return;int zero[4]={0};for(int r=0;r<36;r++){int x=1+(int)(o4.dup>>r&1)-(int)(o4.miss>>r&1);for(int i=0;i<3;i++)x+=(int)(o[i]->dup>>r&1)-(int)(o[i]->miss>>r&1);if(x==0){if(zero[r/9]++)return;}else if(x!=1)return;}
   best=cost;bs=show(P4,o4.ln);for(int i=0;i<3;i++)bs+=" |"+show(real[i][o[i]->src],o[i]->ln);};
  vector<Opt> L4,LL[3];for(auto&x:O4)L4.push_back(x.second);for(int i=0;i<3;i++)for(auto&x:O[i])LL[i].push_back(x.second);
  auto cmp=[](const Opt&a,const Opt&b){return __builtin_popcountll(a.dup)<__builtin_popcountll(b.dup);};sort(L4.begin(),L4.end(),cmp);for(auto&x:LL)stable_sort(x.begin(),x.end(),cmp);
  // P1,P2 loops; P3 and P4: index P4 by (dup-miss) signature
  unordered_map<u64,vector<int>> ix; // key: residues where P4 count is 2 -> list
  for(size_t i=0;i<L4.size();i++)ix[L4[i].dup].push_back(i);
  long work=0;for(auto&x:LL[0])for(auto&y:LL[1]){int c2=18*(__builtin_popcountll(x.dup)+__builtin_popcountll(y.dup));if(c2>=best)break;for(auto&w:LL[2]){int c3=c2+18*__builtin_popcountll(w.dup);if(c3>=best||c3>18*2*D)break;if(++work>400000000)break;
    // sums over the three: plus, minus ; P4 doubled exactly where the sum is -1 .. and P4 may only be missing or once elsewhere
    // residue sum t: need t+c4 in {0,1}: t=1 -> c4=0 ; t=0 -> c4 0 or 1 ; t=-1 -> c4 1 or 2 ; other impossible
    int bad=0;u64 p1=0,m1=0;u64 pl[3]={x.dup,y.dup,w.dup},mi[3]={x.miss,y.miss,w.miss};u64 any=pl[0]|pl[1]|pl[2]|mi[0]|mi[1]|mi[2];for(u64 q=any;q;q&=q-1){int r=__builtin_ctzll(q),t=0;for(int i=0;i<3;i++)t+=(int)(pl[i]>>r&1)-(int)(mi[i]>>r&1);if(t>1||t<-2){bad=1;break;}if(t==1)p1|=1ull<<r;if(t<0)m1|=1ull<<r;}
    if(bad)continue;const Opt*o[3]={&x,&y,&w};for(u64 sub=m1;;sub=(sub-1)&m1){auto it=ix.find(sub);if(it!=ix.end())for(int i:it->second)if(!(p1&~L4[i].miss))test(L4[i],o);if(!sub)break;}}}
  fprintf(stderr,"%d: P4 lane rules %zu (fewest doubled %d), realisations %d %d %d, rules %zu %zu %zu, perfect %d %d %d -> best %d%s\n",line,L4.size(),m4,nr[0],nr[1],nr[2],LL[0].size(),LL[1].size(),LL[2].size(),np[0],np[1],np[2],best==1<<30?-1:best,work>400000000?" (cut)":"");if(bs.size()){printf("%d |%s\n",best,bs.c_str());fflush(stdout);}line++;}}

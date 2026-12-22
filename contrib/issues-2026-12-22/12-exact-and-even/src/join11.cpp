// Join three 11-week runs (pat11 output) and two final transversal weeks into a 35-week round of 36 with EXACT season lanes.
// WLOG the final weeks are (0,0,0,0) and (0,a,b,c), one of two shapes. Runs take every symmetry and lane shift.
// usage: join11 MAXFAULTS SEED MAXOUT seconds < runs     (visits off in patterns = 9 x faults)
// out: faults then 35 weeks x 36 numbers 1-36 in lane order (runs 11 11 11 2)
#include "pool.hpp"
#include <random>
#include <chrono>
struct R{int f;u128 miss;vector<array<int,6>> cell;/* h,lane,p*4 */int B;};
struct X{u128 c;short run;char s;int y;u64 dup;};
int Hs[4][3]={{0,1,2},{0,3,6},{0,4,8},{0,5,7}};
int main(int c,char**v){init();int MF=atoi(v[1]);mt19937_64 rng(atol(v[2]));long MO=atol(v[3]);double sec=atof(v[4]);vector<Sym> Y;allsym([&](const Sym&y){Y.push_back(y);});
 vector<R> run;char*l=0;size_t z=0;unordered_set<string> sn;while(getline(&l,&z,stdin)>0){if(!sn.insert(l).second)continue;char*p=l;R r;r.f=strtol(p,&p,10);if(r.f>MF)continue;u64 a=strtoull(p,&p,10),b=strtoull(p,&p,10);r.miss=ALL&~(((u128)a<<64)|b);if(pc(r.miss)!=4||r.miss&65535)continue;r.B=strtol(p,&p,10);int AA=strtol(p,&p,10);int h[3];for(int&x:h)x=strtol(p,&p,10);int n=3*r.B+AA;for(int k=0;k<n;k++){array<int,6> q;q[0]=k<3*r.B?h[k/3]:-1;for(int i=1;i<6;i++)q[i]=strtol(p,&p,10);r.cell.push_back(q);}run.push_back(r);}
 fprintf(stderr,"runs %zu\n",run.size()); const u128 one=[]{u128 o=0;for(int i=0;i<36;i++)o|=(u128)1<<(3*i);return o;}();const u128 hi=one<<2,m6=hi|(one<<1);
 int F2s[2][4]={{0,1,2,3},{0,1,3,4}};int cyc[3][4][2]={{{0,1},{1,2},{2,3},{0,3}},{{0,1},{1,3},{2,3},{0,2}},{{0,2},{1,2},{1,3},{0,3}}};auto pid=[](int i,int j){return i==0?j-1:i==1?j+1:5;};
 auto t0=chrono::steady_clock::now();long out=0,pairs=0;auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 for(int cl0=0;cl0<2;cl0++){int cl=(cl0+atoi(v[2]))%2;int*F=F2s[cl];int bit6[6][2];for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){bit6[pid(i,j)][0]=idp[9*i][9*j];bit6[pid(i,j)][1]=idp[9*i][9*j+0]*0+idp[9*i+F[i]][9*j+F[j]];}
  // missing set -> (edges used, choice): allow double edges too: key = 12-bit set of the 12 classes
  u128 D=0;for(auto&b:bit6)D|=bit(b[0])|bit(b[1]); unordered_map<int,vector<X>> T;
  for(size_t k=0;k<run.size();k++){int b[4],n=0;for(u128 x=run[k].miss;x;x&=x-1)b[n++]=ctz(x);for(size_t yi=0;yi<Y.size();yi++){auto&y=Y[yi];int key=0;for(int j=0;j<4;j++){int o=idp[y.f(rp[b[j]][0])][y.f(rp[b[j]][1])];if(!(D>>o&1)){key=-1;break;}for(int e=0;e<6;e++)for(int w=0;w<2;w++)if(bit6[e][w]==o)key|=1<<(2*e+w);}if(key<0)continue;
    for(int s=0;s<9;s++){u128 q=0;for(auto&cc:run[k].cell){int L=A(GL[y.g][cc[1]],s);for(int i=2;i<6;i++){int p=y.f(cc[i]);q+=(u128)1<<(3*(9*(p/9)+S(L,p%9)));}}T[key].push_back({q,(short)k,(char)s,(int)yi,0});}}}
  size_t tot=0;for(auto&t:T)tot+=t.second.size();fprintf(stderr,"shape %d: missing kinds %zu, run images %zu\n",cl,T.size(),tot);
  struct J{int a,b,c;};vector<J> js;for(auto&a:T)for(auto&b:T)if(a.first<b.first&&!(a.first&b.first)){int r=4095&~(a.first|b.first);if(r>b.first&&T.count(r))js.push_back({a.first,b.first,r});}fprintf(stderr,"joins %zu\n",js.size());
  vector<pair<int,int>> ee;for(int e=0;e<9;e++)ee.push_back({0,e});/* lane shift: e1=0 */ 
  vector<pair<J,int>> work;for(auto&j:js)for(int e=0;e<9;e++)work.push_back({j,e});shuffle(work.begin(),work.end(),rng);double lim=sec*(cl0+1)/2;
  for(auto&wk:work){if(el()>lim||out>=MO*(cl0+1)/2)break;J j=wk.first;int e2=wk.second;u128 f=0;for(int i=0;i<4;i++){f+=(u128)1<<(3*(9*i+0));f+=(u128)1<<(3*(9*i+S(e2,F[i])));}
   auto flt=[&](int k){vector<X> o;for(auto&x:T[k]){u128 t=x.c+f+one*3;/* field <=4 -> t<=7 */ bool ok=1;for(int i=0;i<36&&ok;i++)ok=((int)(x.c>>(3*i))&7)+((int)(f>>(3*i))&7)<=3;(void)t;if(ok)o.push_back(x);}shuffle(o.begin(),o.end(),rng);return o;};
   auto a=flt(j.a),b=flt(j.b),d=flt(j.c);if(a.empty()||b.empty()||d.empty())continue;long here=0;
   for(auto&x:a){if(here>=40||el()>lim)break;for(auto&y:b){if(run[x.run].f+run[y.run].f>MF)continue;u128 s=x.c+y.c+f;/* fields up to 2+2+1..: need <=4 */u128 g=s+one*3;/*<=7 iff s<=4*/ // detect s>=5: s has bit2 and (bit0|bit1)
      if((s>>2&one)&((s>>1|s)&one))continue;pairs++;for(auto&w:d){u128 t=s+w.c+one;if((t&m6)!=hi)continue;int ft=run[x.run].f+run[y.run].f+run[w.run].f;if(ft>MF)continue;(void)g;
       bool ok=1;for(int i=0;i<36&&ok;i++){int q=((int)(x.c>>(3*i))&7)+((int)(y.c>>(3*i))&7)+((int)(w.c>>(3*i))&7)+((int)(f>>(3*i))&7);ok=q==3||q==4;}if(!ok)continue;
       // write
       printf("%d",ft);auto wr=[&](const int*lane,int g4[9][4]){int at[9];for(int q=0;q<9;q++)at[lane[q]]=q;for(int L=0;L<9;L++)for(int i=0;i<4;i++)printf(" %d",g4[at[L]][i]+1);};
       for(const X*u:{(const X*)&x,(const X*)&y,(const X*)&w}){auto&r=run[u->run];auto&sy=Y[u->y];auto cc=r.cell;for(auto&q:cc){q[1]=A(GL[sy.g][q[1]],u->s);for(int i=2;i<6;i++)q[i]=sy.f(q[i]);}
        for(size_t k=0;k<cc.size();){int ln[9],g4[9][4];if(cc[k][0]<0){for(int t=0;t<9;t++){ln[t]=A(cc[k][1],t);for(int i=0;i<4;i++){int p=cc[k][2+i];g4[t][i]=p/9*9+A(p%9,t);}}wr(ln,g4);k++;}
         else{int H[3];for(int t=0;t<3;t++)H[t]=GL[sy.g][Hs[cc[k][0]][t]];bool sd[9]={0};for(int t=0;t<9;t++){if(sd[t])continue;for(int h:H)sd[A(t,h)]=1;for(int m=0;m<3;m++)for(int h=0;h<3;h++){int u2=A(t,H[h]);ln[3*m+h]=A(cc[k+m][1],u2);for(int i=0;i<4;i++){int p=cc[k+m][2+i];g4[3*m+h][i]=p/9*9+A(p%9,u2);}}wr(ln,g4);}k+=3;}}}
       for(int k=0;k<2;k++){int ln[9],g4[9][4];for(int t=0;t<9;t++){ln[t]=A(k?e2:0,t);for(int i=0;i<4;i++)g4[t][i]=9*i+A(k?F[i]:0,t);}wr(ln,g4);}
       puts("");out++;if(++here>=40)break;}if(here>=40)break;}}}
  }
 fprintf(stderr,"pairs %ld seasons %ld\n",pairs,out);}

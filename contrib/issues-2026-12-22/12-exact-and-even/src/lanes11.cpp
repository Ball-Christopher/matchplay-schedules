// For 11-week group designs (pat11 lines, lanes ignored): all lane rules following the translations with at most MAXF faults
// (complete for each design). usage: lanes11 MAXF < runs > runs with lanes (same format, first number = faults)
#include "pool.hpp"
int Hs[4][3]={{0,1,2},{0,3,6},{0,4,8},{0,5,7}},cs[4][9];const u64 F36=(1ull<<36)-1;
int MF;struct Cel{int h;int p[4];u64 m[9];};vector<Cel> C;struct BO{u64 s,d,t;int l[3];};vector<vector<BO>> bo;int best;long nn;int pick[11];vector<array<int,12>> res;
void rec(size_t b,u64 s,u64 d,u64 t){if(__builtin_popcountll(t)>MF)return;if(b==bo.size()){int f=__builtin_popcountll(t)+__builtin_popcountll(F36&~s);best=min(best,f);if(f<=MF){array<int,12>r;int n=0;for(size_t i=0;i<bo.size();i++){auto&o=bo[i][pick[i]];for(int k=0;k<3&&o.l[k]>=0;k++)r[n++]=o.l[k];}r[11]=f;res.push_back(r);}return;}
 for(size_t i=0;i<bo[b].size();i++){auto&o=bo[b][i];nn++;pick[b]=i;/* add counts: ones/twos/threes as s (>=1), d (>=2), t (>=3) */u64 s2=s|o.s,d2=d|o.d|(s&o.s),t2=t|o.t|(d&o.s)|(s&o.d);if((d&o.d)|(t&o.s))continue;rec(b+1,s2,d2,t2);}}
int main(int c,char**v){init();MF=atoi(v[1]);for(int h=0;h<4;h++)for(int x=0,k=0;x<9;x++){int m=9;for(int t:Hs[h])m=min(m,A(x,t));cs[h][x]=m==x?k++:cs[h][m];}
 char*l=0;size_t z=0;int hist[20]={0};long N=0;unordered_set<u128,H128> seen;while(getline(&l,&z,stdin)>0){char*p=l;strtol(p,&p,10);u64 a=strtoull(p,&p,10),b=strtoull(p,&p,10);int B=strtol(p,&p,10),AA=strtol(p,&p,10);int h[3];for(int&x:h)x=strtol(p,&p,10);int n=3*B+AA;if(!seen.insert(((u128)a<<64)|b).second&&c<3)continue;N++;C.clear();for(int k=0;k<n;k++){Cel q;q.h=k<3*B?h[k/3]:-1;strtol(p,&p,10);for(int&x:q.p)x=strtol(p,&p,10);for(int e=0;e<9;e++){q.m[e]=0;for(int x:q.p)q.m[e]|=1ull<<(9*(x/9)+S(e,x%9));}C.push_back(q);}
  bo.clear();for(int k=3*B;k<n;k++){vector<BO> o;for(int e=0;e<9;e++)if(k>3*B||e==0)o.push_back({C[k].m[e],0,0,{e,-1,-1}});bo.push_back(o);}
  for(int j=0;j<B;j++){vector<BO> o;for(int x=0;x<9;x++)for(int y=0;y<9;y++)for(int w=0;w<9;w++){int H=h[j];if(cs[H][x]==cs[H][y]||cs[H][x]==cs[H][w]||cs[H][y]==cs[H][w])continue;u64 q[3]={C[3*j].m[x],C[3*j+1].m[y],C[3*j+2].m[w]};
     // within a layer two bowlers of one foursome can share an offset only if equal points: no; counts across the three (same-layer bowlers of a foursome have different offsets)
     u64 s=0,d=0,t=0;for(u64 e:q){t|=d&e;d|=s&e;s|=e;}o.push_back({s,d,t,{x,y,w}});}bo.push_back(o);}
  best=99;res.clear();rec(0,0,0,0);hist[min(best,19)]++;for(auto&r:res){printf("%d %llu %llu %d %d %d %d %d",r[11],a,b,B,AA,h[0],h[1],h[2]);auto pr=[&](int k,int L){printf(" %d",L);for(int x:C[k].p)printf(" %d",x);};for(int k=0;k<3*B;k++)pr(k,r[AA+k]);for(int k=0;k<AA;k++)pr(3*B+k,r[k]);puts("");}fflush(stdout);}
 fprintf(stderr,"designs %ld options tried %ld; fewest faults (19 = more than %d):",N,nn,MF);for(int i=0;i<20;i++)if(hist[i])fprintf(stderr," %d:%d",i,hist[i]);fprintf(stderr,"\n");}

/* Settle lanes for given foursomes: every way of sorting them into weeks, fewest bowlers off (complete).
   usage: settle v R Kmin Kmax < lines of hex foursome masks ; for v=20 only arrangements that can score 0/2/5 unless ANY=1 is set */
#define main main_sym
#include "sym.cpp"
#undef main
#include <iostream>
#include <sstream>
int main(int ac,char**a){v=atoi(a[1]);if(v==23)v=24,dum=1;if(getenv("DUMMY"))dum=atoi(getenv("DUMMY")),v+=dum;R=atoi(a[2]);G=v/4;int k0=atoi(a[3]),K=atoi(a[4]);bool any=getenv("ANY");string l;int n=0;while(getline(cin,l)){istringstream f(l);vector<uint32_t> bl;string t;while(f>>t)bl.push_back(stoul(t,0,16));if((int)bl.size()!=G*R&&!(dum==4&&(int)bl.size()>=(G-1)*R))continue;n++;Reso Q;Q.go(bl,3000);
 int bk=99,nw=0;for(auto&W:Q.out){vector<vector<uint32_t>> ww;Season S;S.v=v-dum;S.G=G;S.R=R;for(auto&c:W){vector<uint32_t> q;vector<vector<int>> gs;for(int k:c){q.push_back(bl[k]);vector<int> p;for(int i=0;i<v-dum;i++)if(bl[k]>>i&1)p.push_back(i);gs.push_back(p);}ww.push_back(q);S.w.push_back(gs);}
  if((v==20||dum)&&!any&&!score2(ww))continue;nw++;for(int k=k0;k<=K&&k<bk;k++){ColSolver C;int r=C.solve(S,k,3000000);if(r<0){printf("undecided at %d\n",k);continue;}if(r==1){bk=k;auto L=C.lanes();printf("SOLVED %d ",k);for(int w=0;w<R;w++)for(int g=0,Z=S.w[w].size();g<Z;g++){printf("%d",L[w][g]);for(int p:S.w[w][g])printf(" %d",p);printf(g+1<Z?",":w+1<R?"|":"\n");}break;}}}
 fprintf(stderr,"set %d (class %016llx): %zu ways into weeks%s, %d usable, fewest off %d\n",n,(unsigned long long)inv(bl),Q.out.size(),Q.out.size()>=Q.lim||Q.nodes>2000000?" (capped)":"",nw,bk);fflush(stdout);}}

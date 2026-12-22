/* Every way to split the groups of a 36-bowler 0/1/11 season (99 fours, 12 trios) into weeks for ten lane pairs under a symmetry of order 3 that moves every
   group and every week: three base weeks of nine fours and one of four trios + six fours, all groups of a base week from different cycles.
   Complete for that symmetry. usage: split season.txt perm.txt outprefix max   (the season may be uniform or mixed: only its groups are used) */
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <map>
#include <unordered_map>
#include <algorithm>
using namespace std;typedef uint64_t U;static int g[36];static vector<vector<int>> B;static vector<U> pm;static vector<int> cy;static vector<int> at[36];struct Pc{U c;vector<int> b;};static vector<Pc> Fv,Tv;static vector<int> ch;static long nodes=0;
static void rec(U used,U cyc,int f,int t){nodes++;if(used==(1ULL<<36)-1){if(t==0)Fv.push_back({cyc,ch});else if(t==4)Tv.push_back({cyc,ch});return;}
  U fr=~used&((1ULL<<36)-1);int bp=-1,bc=99;for(U z=fr;z;z&=z-1){int p=__builtin_ctzll(z),c=0;for(int b:at[p])c+=!(pm[b]&used)&&!(cyc>>cy[b]&1);if(c<bc){bc=c;bp=p;if(!c)return;}}
  for(int b:at[bp]){if((pm[b]&used)||(cyc>>cy[b]&1))continue;int tr=B[b].size()==3;if(tr&&t==4)continue;ch.push_back(b);rec(used|pm[b],cyc|1ULL<<cy[b],f+!tr,t+tr);ch.pop_back();}}
int main(int c,char**a){FILE*f=fopen(a[1],"r");int v,G,R;if(fscanf(f,"%d %d %d",&v,&G,&R)!=3)return 1;for(int w=0;w<R;w++){int n;if(fscanf(f,"%d",&n)!=1)return 1;while(n--){int k;if(fscanf(f,"%d",&k)!=1)return 1;vector<int> q(k);for(int&x:q)if(fscanf(f,"%d",&x)!=1)return 1;sort(q.begin(),q.end());B.push_back(q);}}f=fopen(a[2],"r");for(int&x:g)if(fscanf(f,"%d",&x)!=1)return 1;int mx=atoi(a[4]);
 map<vector<int>,int> ix;for(size_t i=0;i<B.size();i++)ix[B[i]]=i;cy.assign(B.size(),-1);int nc=0;auto im=[&](int i){auto q=B[i];for(int&x:q)x=g[x];sort(q.begin(),q.end());auto it=ix.find(q);if(it==ix.end()){puts("not a symmetry");exit(1);}return it->second;};
 for(size_t i=0;i<B.size();i++)if(cy[i]<0){int j=i,k=0;do{cy[j]=nc;j=im(j);k++;}while(j!=(int)i);if(k!=3){puts("kept group");return 1;}nc++;}for(size_t i=0;i<B.size();i++){U m=0;for(int x:B[i])m|=1ULL<<x,at[x].push_back(i);pm.push_back(m);}
 rec(0,0,0,0);/* keep one of each three images: the one whose group on bowler 0's cycle ... simply the least */
 auto thin=[&](vector<Pc>&V){vector<Pc> o;for(auto&p:V){auto s0=p.b;sort(s0.begin(),s0.end());bool least=true;auto q=s0;for(int r=0;r<2;r++){for(int&x:q)x=im(x);sort(q.begin(),q.end());if(q<s0)least=false;}if(least)o.push_back(p);}V=o;};thin(Fv);thin(Tv);
 U all=(1ULL<<nc)-1;unordered_multimap<U,int> H;for(size_t i=0;i<Fv.size();i++)H.emplace(Fv[i].c,i);long n=0;vector<int> L;
 for(auto&t:Tv){L.clear();for(size_t i=0;i<Fv.size();i++)if(!(Fv[i].c&t.c))L.push_back(i);for(size_t x=0;x<L.size();x++)for(size_t y=x+1;y<L.size();y++){U u=t.c|Fv[L[x]].c;if(u&Fv[L[y]].c)continue;auto r=H.equal_range(all&~(u|Fv[L[y]].c));for(auto it=r.first;it!=r.second;++it)if(it->second>L[y]){if(n<mx){char nm[200];snprintf(nm,200,"%s_%ld.txt",a[3],n);FILE*h=fopen(nm,"w");fprintf(h,"36 10 12\n");for(Pc*p:{&Fv[L[x]],&Fv[L[y]],&Fv[it->second],&t}){auto q=p->b;for(int k=0;k<3;k++){fprintf(h,"%zu",q.size());for(int&b:q){fprintf(h," %zu",B[b].size());for(int z:B[b])fprintf(h," %d",z);b=im(b);}fputs("\n",h);}}fclose(h);}n++;}}}
 printf("base weeks: %zu of nine fours, %zu mixed; splits %ld; nodes %ld\n",Fv.size(),Tv.size(),n,nodes);}

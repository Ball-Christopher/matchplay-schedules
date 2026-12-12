// Which sets S of triangle types are unavoidable in every 4-colouring of K_n (n=6,7)? List the cheapest.
#include <cstdio>
#include <vector>
#include <algorithm>
#include <cstdlib>
int N,id[4][4][4],col[8][8]; unsigned S; 
std::vector<std::pair<int,int>> E;
bool avoid(size_t k){ if(k==E.size())return true; auto[i,j]=E[k]; for(int c=0;c<4;c++){ bool ok=1; for(int m=0;m<i&&ok;m++) if(S>>id[col[m][i]][col[m][j]][c]&1)ok=0; if(!ok)continue; col[i][j]=c; if(avoid(k+1))return true;} return false; }
int main(int argc,char**v){ N=atoi(v[1]); int mode=argc>2?atoi(v[2]):0; int cost[20]; const char*nm[20]; static char buf[20][4]; int n=0;
 int cl[20]={44,138,282,678,531,2201,5769,2705,13129,17696,1022,5680,15133,13259,67616,90628,9924,77230,203506,180550};
 for(int a=0;a<4;a++)for(int b=a;b<4;b++)for(int c=b;c<4;c++){ int p[3]={a,b,c}; do id[p[0]][p[1]][p[2]]=n; while(std::next_permutation(p,p+3)); sprintf(buf[n],"%d%d%d",a,b,c); nm[n]=buf[n]; cost[n]=cl[n]; n++; }
 for(int j=1;j<N;j++)for(int i=0;i<j;i++)E.push_back({i,j});
 unsigned excl=mode?strtoul(v[3],0,10):0; // types not allowed
 std::vector<std::pair<long,unsigned>> L; for(unsigned s=0;s<1u<<20;s++){ if(s&excl)continue; long c=0; for(int i=0;i<20;i++)if(s>>i&1)c+=cost[i]; L.push_back({c,s}); } std::sort(L.begin(),L.end());
 std::vector<unsigned> found; long tested=0;
 for(auto[c,s]:L){ bool sup=0; for(unsigned f:found)if((f&s)==f)sup=1; if(sup)continue; if(!((s>>0&1)&&(s>>10&1)&&(s>>16&1)&&(s>>19&1)))continue; /* each monochromatic colouring must be hit */
   S=s; tested++; if(!avoid(0)){ found.push_back(s); printf("K%d cost %ld mask %u:",N,c,s); for(int i=0;i<20;i++)if(s>>i&1)printf(" %s",nm[i]); puts(""); fflush(stdout); if(found.size()>=8)break; } }
 printf("tested %ld\n",tested); }

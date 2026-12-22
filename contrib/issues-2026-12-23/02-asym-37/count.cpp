// number of routes of a single couple per job (before any symmetry), and the largest
#include "routes37.h"
int main(){Job J;double mx=0,mn=1e30,sum=0;int n=0;vector<double>all;while(J.read(stdin)){vector<Opt>o[16];options(J,o);int S=1<<(J.f+3);vector<double>c(S,0),d;c[S-1]=1;for(int w=J.nw-1;w>=0;w--){d.assign(S,0);for(int s=0;s<S;s++)for(auto&x:o[w])if(!(x.st&s))d[s]+=c[s|x.st];c=d;}
  // identical blocks in untouched weeks are interchangeable: count with only the first blocks used
  all.push_back(c[0]);sum+=c[0];n++;}
  sort(all.begin(),all.end());printf("jobs %d routes: least %.3g median %.3g most %.3g\n",n,all[0],all[n/2],all[n-1]);}

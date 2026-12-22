// usage: col season.txt K [node limit]
#include "col.h"
int main(int c,char**a){FILE*f=fopen(a[1],"r");Season s;if(fscanf(f,"%d %d %d",&s.v,&s.G,&s.R)!=3)return 1;s.w.resize(s.R);for(auto&w:s.w){int n;if(fscanf(f,"%d",&n)!=1)return 1;w.resize(n);for(auto&g:w){int k;if(fscanf(f,"%d",&k)!=1)return 1;g.resize(k);for(int&p:g)if(fscanf(f,"%d",&p)!=1)return 1;}}
 ColSolver S;clock_t t=clock();int r=S.solve(s,atoi(a[2]),c>3?atol(a[3]):-1);printf("K %s: %s, %ld columns, %ld nodes, %.2fs\n",a[2],r==1?"SOLVED":r?"undecided":"impossible",S.ncol,S.nodes,(clock()-t)/1e6);}

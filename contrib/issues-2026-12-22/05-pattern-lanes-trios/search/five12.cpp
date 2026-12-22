// 12 bowlers: is there a clash-free run of 5 weeks?  First two weeks fixed (all pairs of clash-free weeks are alike).  Counts runs of 3,4,5.
#include <cstdio>
#include <vector>
#include <functional>
using namespace std; typedef unsigned __int128 M;
int main(){int id[12][12],z=0;for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)id[i][j]=id[j][i]=z++;vector<M> C;function<void(int,M)> go=[&](int u,M m){if(u==4095){C.push_back(m);return;}int p=0;while(u>>p&1)p++;for(int q=p+1;q<12;q++)if(!(u>>q&1))for(int r=q+1;r<12;r++)if(!(u>>r&1))go(u|1<<p|1<<q|1<<r,m|(M)1<<id[p][q]|(M)1<<id[p][r]|(M)1<<id[q][r]);};go(0,0);
 size_t b=1;while(C[b]&C[0])b++;vector<M> D;for(M x:C)if(!(x&(C[0]|C[b])))D.push_back(x);long n4=0,n5=0;for(size_t i=0;i<D.size();i++)for(size_t j=i+1;j<D.size();j++)if(!(D[i]&D[j])){n4++;for(size_t k=j+1;k<D.size();k++)if(!(D[k]&(D[i]|D[j])))n5++;}printf("third weeks %zu, 4-week runs %ld, 5-week runs %ld\n",D.size(),n4,n5);}

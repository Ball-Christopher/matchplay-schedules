// Sort perfect base weeks into classes by their missing-couple set under the 839,808 symmetries. usage: cat lanes | classes > reps (first 36 numbers of each line are lanes)
#include "pool.hpp"
int main(){init();unordered_map<u128,int,H128> pool;vector<int> cnt,siz;vector<array<int,36>>reps;char*l=0;size_t z=0;int n=0;
 while(getline(&l,&z,stdin)>0){array<int,36>L;char*p=l;for(int&x:L)x=strtol(p,&p,10);n++;u128 m=missing(L.data());auto it=pool.find(m);if(it!=pool.end()){cnt[it->second]++;continue;}
  int k=reps.size();reps.push_back(L);cnt.push_back(1);size_t s0=pool.size();allsym([&](const Sym&y){pool.emplace(img(y,m),k);});siz.push_back(pool.size()-s0);}
 for(size_t k=0;k<reps.size();k++){for(int x:reps[k])printf("%d ",x);puts("");u128 m=missing(reps[k].data());fprintf(stderr,"class %zu hits %d images %d missing pure %d\n",k,cnt[k],siz[k],pc(m&65535));}
 fprintf(stderr,"%d weeks, %zu classes\n",n,reps.size());}

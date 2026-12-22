// All sets of three perfect 9-week patterns (from reps, images under the symmetries, plus the transversal kind) whose missing
// couple classes are disjoint; the classes missed by the three are what the 8-week pattern must cover: 48 classes, each once,
// by 8 foursome types. usage: join36 [max] < reps > covers (hi lo M1 M2 M3)
#include "pool.hpp"
int main(int c,char**v){init();vector<u128> reps;int x;for(;;){int L[36];int i=0;for(;i<36&&scanf("%d",&x)==1;i++)L[i]=x;if(i<36)break;reps.push_back(missing(L));} reps.push_back(65535);
 vector<vector<u128>> P;for(u128 m:reps){unordered_set<u128,H128> s;allsym([&](const Sym&y){s.insert(img(y,m));});P.emplace_back(s.begin(),s.end());}
 unordered_map<u128,long,H128> cov; long tot=0;
 for(size_t a=0;a<reps.size();a++){vector<pair<u128,int>> D;for(size_t b=a;b<reps.size();b++)for(u128 m:P[b])if(!(m&reps[a]))D.push_back({m,(int)b}); long t=0,n[8][8]={{0}};
  for(size_t i=0;i<D.size();i++)for(size_t j=i+1;j<D.size();j++)if(!(D[i].first&D[j].first)){t++;n[min(D[i].second,D[j].second)][max(D[i].second,D[j].second)]++;u128 C=reps[a]|D[i].first|D[j].first;if(cov.emplace(C,1).second)printf("%llu %llu %llu %llu %llu %llu %llu %llu\n",(u64)(C>>64),(u64)C,(u64)(reps[a]>>64),(u64)reps[a],(u64)(D[i].first>>64),(u64)D[i].first,(u64)(D[j].first>>64),(u64)D[j].first);}
  fprintf(stderr,"first class %zu: disjoint from it %zu, triples %ld :",a,D.size(),t);for(size_t p=0;p<reps.size();p++)for(size_t q=p;q<reps.size();q++)if(n[p][q])fprintf(stderr," %zu%zu%zu=%ld",a,p,q,n[p][q]);fprintf(stderr,"\n");tot+=t;}
 fprintf(stderr,"triples %ld distinct covers %zu\n",tot,cov.size());}

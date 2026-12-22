// Join four perfect patterns into a season: P1, P2 images of the regular class R0 (one same-layer class missing), P3 any
// pattern in the pool, P4 an 8-week pattern; every couple class is missed by exactly one of the four.
// usage: season36 POOL < p4 lines (hi lo ...)     POOL lines: "hi lo ..." classes met by a 9-week pattern
// out: P4 line | R0 line + symmetry | R0 line + symmetry | third line + symmetry   (symmetry: g pi0-3 c0-3)
#include "pool.hpp"
#include <cstdint>
struct E{u128 m;int src;int sy;};
int main(int c,char**v){init();vector<Sym> Y;allsym([&](const Sym&y){Y.push_back(y);});vector<array<unsigned char,70>> op(Y.size());for(size_t i=0;i<Y.size();i++)for(int o=0;o<70;o++)op[i][o]=idp[Y[i].f(rp[o][0])][Y[i].f(rp[o][1])];
 vector<string> src;vector<u128> sm;vector<E> all;FILE*f=fopen(v[1],"r");char*l=0;size_t z=0;unordered_set<u128,H128> s0;while(getline(&l,&z,f)>0){u64 a,b;sscanf(l,"%llu %llu",&a,&b);u128 m=ALL&~(((u128)a<<64)|b);int pp=pc(m&65535);if(pc(m)!=16||pp>7)continue;if(!s0.insert(m).second)continue;l[strcspn(l,"\n")]=0;src.push_back(l);sm.push_back(m);}
 for(size_t k=0;k<sm.size();k++){int b[16],n=0;for(u128 x=sm[k];x;x&=x-1)b[n++]=ctz(x);for(size_t i=0;i<Y.size();i++){u128 r=0;for(int j=0;j<16;j++)r|=bit(op[i][b[j]]);all.push_back({r,(int)k,(int)i});}}
 sort(all.begin(),all.end(),[](const E&a,const E&b){return a.m<b.m;});all.erase(unique(all.begin(),all.end(),[](const E&a,const E&b){return a.m==b.m;}),all.end());
 vector<uint64_t> bl(1u<<26,0);auto hs=[](u128 m){u64 h=((u64)m*0x9E3779B97F4A7C15ull)^((u64)(m>>64)*0xC2B2AE3D27D4EB4Full);h^=h>>31;h*=0xD6E8FEB86659FD93ull;return h>>32;};for(auto&e:all){u64 h=hs(e.m);bl[h>>6]|=1ull<<(h&63);}
 vector<E> R;for(auto&e:all)if(pc(e.m&65535)==1)R.push_back(e);fprintf(stderr,"patterns %zu images %zu R0 images %zu\n",sm.size(),all.size(),R.size());
 long n4=0,in=0,pr=0,hit=0;while(getline(&l,&z,stdin)>0){u64 a,b;if(sscanf(l,"%llu %llu",&a,&b)!=2)continue;u128 C=((u128)a<<64)|b;if(pc(C)!=48)continue;n4++;vector<E>I;for(auto&e:R)if(!(e.m&~C))I.push_back(e);in+=I.size();
  for(size_t i=0;i<I.size();i++)for(size_t j=i+1;j<I.size();j++)if(!(I[i].m&I[j].m)){pr++;u128 x=C&~(I[i].m|I[j].m);u64 h=hs(x);if(!(bl[h>>6]>>(h&63)&1))continue;auto it=lower_bound(all.begin(),all.end(),x,[](const E&a,u128 b){return a.m<b;});if(it==all.end()||it->m!=x)continue;hit++;l[strcspn(l,"\n")]=0;printf("%s",l);for(const E*e:{(const E*)&I[i],(const E*)&I[j],(const E*)&*it}){auto&y=Y[e->sy];printf(" | %s ; %d %d %d %d %d %d %d %d %d",src[e->src].c_str(),y.g,y.pi[0],y.pi[1],y.pi[2],y.pi[3],y.c[0],y.c[1],y.c[2],y.c[3]);}puts("");fflush(stdout);}
  if(n4%200==0)fprintf(stderr,"P4 %ld R0 inside %ld pairs %ld SEASONS %ld\n",n4,in,pr,hit);}
 fprintf(stderr,"P4 %ld R0 inside %ld pairs %ld SEASONS %ld\n",n4,in,pr,hit);}

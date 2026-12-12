// own enumeration: 18 bowlers, 12 given trios; cover the other 117 couples by foursomes and a perfect matching of doubles.
// state: adjacency masks of couples still to cover + mask of bowlers without a double. Branch on the bowler with fewest
// completions of one chosen couple. No symmetry used.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <array>
typedef uint32_t u; static u A[18]; static u nd; static unsigned long long nodes,sols; static int st[40][4],sp; static bool print_;
static inline int ctz(u x){return __builtin_ctz(x);} static inline int pc(u x){return __builtin_popcount(x);}
static int cnt(int a,int b,int cap){ // ways to cover couple ab
  int c=((nd>>a&1)&&(nd>>b&1)); u m=A[a]&A[b]; for(u x=m;x;x&=x-1){int p=ctz(x); c+=pc(A[p]&x); if(c>=cap)return c;} return c; }
static void rec(){ nodes++;
  // local feasibility: remaining degree = 3*(foursomes) + (1 if double still due)
  int best=1<<30,ba=-1,bb=-1; bool any=false;
  for(int a=0;a<18;a++){ int d=pc(A[a]); if(d%3!=(int)(nd>>a&1))return; if(!d)continue; any=true;
    for(u x=A[a]>>(a+1)<<(a+1);x;x&=x-1){int b=ctz(x); int c=cnt(a,b,best); if(c<best){best=c;ba=a;bb=b; if(c==0)return; if(c==1)goto go;}} }
  if(!any){ if(nd)return; sols++; if(print_){printf("SOL");for(int i=0;i<sp;i++){printf(" %d-%d",st[i][0],st[i][1]);if(st[i][2]>=0)printf("-%d-%d",st[i][2],st[i][3]);}puts("");} return; }
  go:; int a=ba,b=bb; u ma=1u<<a,mb=1u<<b;
  if((nd&ma)&&(nd&mb)){A[a]^=mb;A[b]^=ma;nd^=ma|mb;st[sp][0]=a;st[sp][1]=b;st[sp][2]=st[sp][3]=-1;sp++;rec();sp--;nd^=ma|mb;A[a]^=mb;A[b]^=ma;}
  u m=A[a]&A[b]; for(u x=m;x;x&=x-1){int p=ctz(x);for(u y=A[p]&x;y;y&=y-1){int q=ctz(y);u f=ma|mb|1u<<p|1u<<q;A[a]^=f^ma;A[b]^=f^mb;A[p]^=f^(1u<<p);A[q]^=f^(1u<<q);st[sp][0]=a;st[sp][1]=b;st[sp][2]=p;st[sp][3]=q;sp++;rec();sp--;A[a]^=f^ma;A[b]^=f^mb;A[p]^=f^(1u<<p);A[q]^=f^(1u<<q);}}
}
int main(int c,char**v){ print_=c>1; for(int i=0;i<18;i++)A[i]=((1u<<18)-1)^(1u<<i); nd=(1u<<18)-1; int t[3];int k=0; while(scanf("%d %d %d",t,t+1,t+2)==3){k++;for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j)A[t[i]]&=~(1u<<t[j]);}
  if(k!=12)return 1; rec(); printf("COMPLETE nodes %llu sols %llu\n",nodes,sols); }

// exact lanes, settled completely: list every season one lane pair could have (every bowler once or twice), then cover all groups by L disjoint ones.
// EX="p q ..": bowlers excused from the lane rule (for controls).
// usage: col in [maxsol] [nodelimit]. weeks with fewer groups than lanes may leave the lane empty.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
using namespace std;typedef unsigned __int128 U;typedef uint64_t u;
int V,L,R,k[20],id0[20],n,mx[21];u gm[20][16],FULL,EX;vector<U> col;int vis[21];int maxE;
void rec(int w,u o,u t,U s,int e){if(__builtin_popcountll(FULL&~o)>mx[w])return;if(w==R){col.push_back(s);return;}
 for(int i=0;i<k[w];i++){u m=gm[w][i];if(m&t)continue;rec(w+1,o|m,t|(o&m&~EX),s|(U)1<<(id0[w]+i),e);}
 if(k[w]<L)rec(w+1,o,t,s,e+1);}
long nodes,sols,lim=1,nl=1L<<60,dn[20];U ch[20],ALL;
static inline int pc(U x){return __builtin_popcountll((u)x)+__builtin_popcountll((u)(x>>64));}
void cov(int d,U used,U*A,long m){nodes++;dn[d]++;if(nodes>nl||sols>=lim)return;if(d==L){if(used==ALL){sols++;printf("SOL");for(int i=0;i<L;i++){printf(" |");for(int g=0;g<n;g++)if(ch[i]>>g&1)printf(" %d",g);}puts("");fflush(stdout);}return;}
 // remaining groups: every group needs a column; branch on rarest
 static thread_local int cnt[128];U un=ALL&~used;U or_=0;for(long i=0;i<m;i++)or_|=A[i];if(un&~or_)return;
 if(d==L-1){for(long i=0;i<m;i++)if(A[i]==un){ch[d]=A[i];cov(d+1,ALL,0,0);}return;}
 for(int i=0;i<n;i++)cnt[i]=0;if(m<4000)for(long i=0;i<m;i++){u a=A[i],b=A[i]>>64;while(a){cnt[__builtin_ctzll(a)]++;a&=a-1;}while(b){cnt[64+__builtin_ctzll(b)]++;b&=b-1;}}
 else for(long i=0;i<m;i+=m/3000){u a=A[i],b=A[i]>>64;while(a){cnt[__builtin_ctzll(a)]++;a&=a-1;}while(b){cnt[64+__builtin_ctzll(b)]++;b&=b-1;}}
 int bg=-1;for(int i=0;i<n;i++)if(un>>i&1&&(bg<0||cnt[i]<cnt[bg]))bg=i;
 U bit=(U)1<<bg;long c=0;for(long i=0;i<m;i++)if(A[i]&bit){U t=A[i];A[i]=A[c];A[c++]=t;} // columns with bg first
 U*K=(U*)malloc((m-c+1)*sizeof(U));for(long i=0;i<c;i++){U x=A[i];long q=0;for(long j=c;j<m;j++){K[q]=A[j];q+=!(A[j]&x);}ch[d]=x;cov(d+1,used|x,K,q);if(nodes>nl||sols>=lim)break;}free(K);}
int main(int a,char**v){FILE*f=fopen(v[1],"r");if(a>2)lim=atol(v[2]);if(a>3)nl=atol(v[3]);fscanf(f,"%d%d%d",&V,&L,&R);if(getenv("L"))L=atoi(getenv("L"));if(getenv("EX")){char*e=getenv("EX");for(;;){int q=strtol(e,&e,10);if(!q)break;EX|=1ull<<(q-1);}}FULL=((1ull<<V)-1)&~EX;for(int w=0;w<R;w++){fscanf(f,"%d",k+w);id0[w]=n;for(int i=0;i<k[w];i++){int s,p;fscanf(f,"%d",&s);while(s--){fscanf(f,"%d",&p);gm[w][i]|=1ull<<(p-1);}}n+=k[w];}
 for(int w=R-1;w>=0;w--)mx[w]=mx[w+1]+4;ALL=((U)1<<n)-1;rec(0,0,0,0,0);printf("%s: %zu lane seasons\n",v[1],col.size());fflush(stdout);if(getenv("DUMPC")){FILE*o=fopen(getenv("DUMPC"),"w");for(U c:col)fprintf(o,"%016llx%016llx\n",(unsigned long long)(c>>64),(unsigned long long)(u)c);fclose(o);}if(getenv("CO"))return 0;
 cov(0,0,col.data(),col.size());printf("%s solutions %ld nodes %ld %s depth",v[1],sols,nodes,nodes>nl?"LIMIT":"complete");for(int i=0;i<=L;i++)printf(" %ld",dn[i]);puts("");}

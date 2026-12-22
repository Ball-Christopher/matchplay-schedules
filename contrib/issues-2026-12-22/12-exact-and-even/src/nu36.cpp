// Complete list of PERFECT base weeks on 4 layers x Z3^2 (nine foursomes, no couple class twice, in each layer the nine
// offsets lane-bowler all differ) kept by nu: (i,x)->(pi i, R x), R=diag(1,-1), lanes l->R l. Same-layer classes may be missing.
// usage: nu36 PI(0: id, 1: (01), 2: (01)(23)) nodelimit > out
// out: lane[36] missing-class mask (hi lo)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std; typedef unsigned long long u64;
int A(int x,int y){return (x%3+y%3)%3+3*((x/3+y/3)%3);} int N(int x){return (3-x%3)%3+3*((3-x/3)%3);} int S(int x,int y){return A(x,N(y));} int R(int x){return x%3+3*((3-x/3)%3);}
struct B{u64 a,b,c;bool hit(const B&o)const{return (a&o.a)|(b&o.b)|(c&o.c);}B operator|(const B&o)const{return{a|o.a,b|o.b,c|o.c};}}; // a: points + pure ; b mixed ; c offsets
struct Q{B m;signed char p[4];char o;}; // o = lane orbit
int nu[36],lr[6]={0,1,2,3,4,5}; int idp[36][36]; vector<Q> st[8]; int L[36]; long nodes,lim,sol; Q ch[6];
void out(){ int l[36]; for(int k=0;k<6;k++){int o=ch[k].o;for(int j=0;j<4;j++){int p=ch[k].p[j];l[p]=lr[o];l[nu[p]]=R(lr[o]);}}
 B u{0,0,0};for(int k=0;k<6;k++)u=u|ch[k].m; unsigned __int128 h=((unsigned __int128)u.b<<16)|(u.a>>36); h=~h&((((unsigned __int128)1)<<70)-1); for(int i=0;i<36;i++)printf("%d ",l[i]);printf("%llu %llu\n",(u64)(h>>64),(u64)h);sol++;}
void rec(int d,B u,int used){ if(nodes>lim)return;nodes++; if(d==6){out();return;} auto&V=st[d]; int cp[36]={0},co[36]={0},cl[6]={0};
 for(auto&q:V){u64 x=q.m.a&((1ull<<36)-1);while(x){cp[__builtin_ctzll(x)]++;x&=x-1;}x=q.m.c;while(x){co[__builtin_ctzll(x)]++;x&=x-1;}cl[(int)q.o]++;}
 int b=1<<30,w=0,i=0;for(int k=0;k<6;k++)if(!(used>>k&1)&&cl[k]<b){b=cl[k];w=0;i=k;}for(int k=0;k<36;k++){if(!(u.a>>k&1)&&cp[k]<b){b=cp[k];w=1;i=k;}if(!(u.c>>k&1)&&co[k]<b){b=co[k];w=2;i=k;}} if(!b)return;
 for(size_t s=0;s<V.size();s++){Q q=V[s];if(w==0?q.o!=i:w==1?!(q.m.a>>i&1):!(q.m.c>>i&1))continue;ch[d]=q;auto&M=st[d+1];M.clear();for(auto&r:V)if(r.o!=q.o&&!r.m.hit(q.m))M.push_back(r);rec(d+1,u|q.m,used|1<<q.o);if(nodes>lim)return;}}
int main(int c,char**v){int P=atoi(v[1]);lim=atol(v[2]);int pi[3][4]={{0,1,2,3},{1,0,2,3},{1,0,3,2}};
 int pu[9],pn=0;for(int x=1;x<9;x++)if(x<N(x))pu[x]=pu[N(x)]=pn++; int mi[4][4],mn=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)mi[i][j]=mn++;
 for(int p=0;p<36;p++){nu[p]=9*pi[P][p/9]+R(p%9);for(int q=0;q<36;q++)if(p!=q){int x=p,y=q;if(x/9>y/9)swap(x,y);idp[p][q]=x/9==y/9?4*(x/9)+pu[S(y%9,x%9)]:16+9*mi[x/9][y/9]+S(y%9,x%9);}}
 vector<Q> all; for(int o=0;o<6;o++)for(int a=0;a<36;a++)for(int b=a+1;b<36;b++)for(int d=b+1;d<36;d++)for(int e=d+1;e<36;e++){int p[4]={a,b,d,e};B m{0,0,0};bool ok=1; int l=lr[o];
   if(o<3){u64 s=0,t=0;for(int x:p){s|=1ull<<x;t|=1ull<<nu[x];}if(s!=t)continue;}
   for(int r=0;r<(o<3?1:2)&&ok;r++){for(int i=0;i<4&&ok;i++){B z{1ull<<p[i],0,1ull<<(9*(p[i]/9)+S(l,p[i]%9))};if(z.hit(m))ok=0;m=m|z;for(int j=0;j<i&&ok;j++){int h=idp[p[i]][p[j]];B y{0,0,0};if(h<16)y.a=1ull<<(36+h);else y.b=1ull<<(h-16);if(y.hit(m))ok=0;m=m|y;}}for(int&x:p)x=nu[x];l=R(l);}
   if(ok)all.push_back({m,{(signed char)a,(signed char)b,(signed char)d,(signed char)e},(char)o});}
 int n[6]={0};for(auto&q:all)n[(int)q.o]++;fprintf(stderr,"candidates");for(int x:n)fprintf(stderr," %d",x);fprintf(stderr,"\n");
 st[0]=all; rec(0,B{0,0,0},0); fprintf(stderr,"pi %d nodes %ld %s solutions %ld\n",P,nodes,nodes>lim?"CUT":"complete",sol);}

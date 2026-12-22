// Screen triples of 9-week patterns for season-exact lanes, before touching the 8-week pattern.
// Each class keeps a pool of low-excess lanes (count matrix bowler x lane pair). For a triple, anneal over
// pool entry, translation and relabelling of the lane pairs of each pattern, on
//   excess in the three patterns + 3 x V, V = visits by which the three patterns overfill a lane pair for the
//   standard perfect 8-week block, in which bowler (i,x) misses lane pair x (labels are free) and is once on the rest.
// V = 0: the block fits and the season is exact. Prints V, excess, triple number, then the 27 weeks.
// usage: screen36 classes triples seed pool slack moves restarts stride offset maxcost > out
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
using namespace std; typedef unsigned long long u64; typedef signed char C; static u64 s[2]; static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;} static inline double ru(){return (rn()>>11)*0x1.0p-53;} static inline int rk(int n){return (int)(((rn()>>32)*(u64)n)>>32);}
int S[9][9],A[9][9];int GM[48][9],PM[24][4];
struct Lay{C lane[9][9];/*week,group*/ C n[36][9];int ex;};
int WV=6; int main(int c,char**v){s[0]=atol(v[3])*0x9E3779B97F4A7C15ull+1;s[1]=5;for(int i=0;i<30;i++)rn();int K=atoi(v[4]),slack=atoi(v[5]);long M=atol(v[6]);int RS=atoi(v[7]),stride=atoi(v[8]),off=atoi(v[9]),mc=atoi(v[10]);
 for(int a=0;a<9;a++)for(int b=0;b<9;b++){A[a][b]=(a%3+b%3)%3+3*((a/3+b/3)%3);S[a][b]=(a%3-b%3+3)%3+3*((a/3-b/3+3)%3);}
 {int ng=0;for(int a=0;a<81;a++){int P=a%3,Q=a/3%3,R=a/9%3,D=a/27;if((P*D-Q*R+9)%3==0)continue;for(int x=0;x<9;x++){int u=x%3,w=x/3;GM[ng][x]=(P*u+Q*w)%3+3*((R*u+D*w)%3);}ng++;}int p[4]={0,1,2,3},np=0;do{for(int i=0;i<4;i++)PM[np][i]=p[i];np++;}while(next_permutation(p,p+4));}
 vector<array<int,36>> cl;FILE*f=fopen(v[1],"r");int b,o;while(fscanf(f,"%d %d",&b,&o)==2){array<int,36>L;for(int&x:L)if(fscanf(f,"%d",&x)!=1)return 1;cl.push_back(L);}fclose(f);
 vector<vector<Lay>> pool(cl.size());double TL[1000],TT[1000];for(int i=0;i<1000;i++){TL[i]=1.5*pow(.2/1.5,i/999.);TT[i]=30*pow(2./30,i/999.);}
 auto getpool=[&](int k)->vector<Lay>&{auto&P=pool[k];if(!P.empty())return P;int gr[9][4],z[9]={0};for(int p=0;p<36;p++)gr[cl[k][p]][z[cl[k][p]]++]=p;int mn=1e9;
  for(int t=0;t<K;t++){Lay y;C g[9][9];/*week,lane->group*/int cb[36][9]={};auto bw=[&](int j,int a,int h){int p=gr[j][a];return p/9*9+A[p%9][h];};for(int h=0;h<9;h++){for(int i=0;i<9;i++)g[h][i]=i;for(int i=8;i;i--)swap(g[h][i],g[h][rk(i+1)]);for(int l=0;l<9;l++)for(int a=0;a<4;a++)cb[bw(g[h][l],a,h)][l]++;}
   int co=0;for(auto&r:cb)for(int x:r)co+=abs(x-1);int best=1e9;long LM=600000;for(long it=0;it<LM;it++){int h=rk(9),l=rk(9),m=rk(8);if(m>=l)m++;int*X[4],*Y[4];int d=0;for(int a=0;a<4;a++){int*x=X[a]=cb[bw(g[h][l],a,h)],*q=Y[a]=cb[bw(g[h][m],a,h)];d+=(x[l]>1?-1:1)+(x[m]?1:-1)+(q[m]>1?-1:1)+(q[l]?1:-1);}
    if(d<=0||ru()<exp(-d/TL[it*1000/LM])){co+=d;for(int a=0;a<4;a++){X[a][l]--;X[a][m]++;Y[a][m]--;Y[a][l]++;}swap(g[h][l],g[h][m]);if(co<best){best=co;for(int h=0;h<9;h++)for(int l=0;l<9;l++)y.lane[h][g[h][l]]=l;for(int x=0;x<36;x++)for(int l=0;l<9;l++)y.n[x][l]=cb[x][l];}}}
   y.ex=best;mn=min(mn,best);P.push_back(y);}
  vector<Lay>Q;for(auto&y:P)if(y.ex<=mn+slack)Q.push_back(y);P=Q;return P;};
 f=fopen(v[2],"r");int tot;long line=0;while(fscanf(f,"%d",&tot)==1){int T[3][6];for(auto&r:T)for(int&x:r)if(fscanf(f,"%d",&x)!=1)return 1;if(line++%stride!=off)continue;
  vector<Lay>*P[3];int src[3][36];for(int p=0;p<3;p++){P[p]=&getpool(T[p][0]);int cc[4]={0,T[p][1],T[p][2],T[p][3]};for(int i=0;i<4;i++)for(int y=0;y<9;y++)src[p][9*PM[T[p][5]][i]+GM[T[p][4]][S[y][cc[i]]]]=9*i+y;}
  int bc=1e9,bex=0;int be[3],bsft[3];C bn[3][9];
  // columns are stored lane by lane (n[p][lane][bowler]) so a relabelling only touches two 36-byte columns
  typedef C Col[36]; static Col thr[9]; for(int l=0;l<9;l++)for(int x=0;x<36;x++)thr[l][x]=x%9==l?4:3;
  auto colc=[&](const C*__restrict w,int l){int k=0;const C*h=thr[l];for(int x=0;x<36;x++)k+=w[x]>h[x]?w[x]-h[x]:0;return k;};
  for(int r=0;r<RS;r++){Col n[3][9],t[9];int e[3],sf[3];C lab[3][9];int cc[9],co=0,X=0;
   auto load=[&](int p,Col*out){auto&y=(*P[p])[e[p]];for(int x=0;x<36;x++){int q=src[p][x];const C*w=y.n[q/9*9+A[q%9][sf[p]]];for(int l=0;l<9;l++)out[l][x]=w[lab[p][l]];}};
   memset(t,0,sizeof t);for(int p=0;p<3;p++){e[p]=rk(P[p]->size());X+=(*P[p])[e[p]].ex;sf[p]=rk(9);for(int i=0;i<9;i++)lab[p][i]=i;for(int i=8;i;i--)swap(lab[p][i],lab[p][rk(i+1)]);load(p,n[p]);for(int l=0;l<9;l++)for(int x=0;x<36;x++)t[l][x]+=n[p][l][x];}
   int V=0;for(int l=0;l<9;l++)V+=cc[l]=colc(t[l],l); 
   for(long it=0;it<M;it++){double Tm=TT[it*1000/M];int p=rk(3);co=WV*V+2*X;
    if((rn()&63)==0){int oe=e[p],os=sf[p];Col on[9],nt[9];memcpy(on,n[p],sizeof on);e[p]=rk(P[p]->size());sf[p]=rk(9);load(p,n[p]);int nc[9],nV=0;for(int l=0;l<9;l++){for(int x=0;x<36;x++)nt[l][x]=t[l][x]-on[l][x]+n[p][l][x];nV+=nc[l]=colc(nt[l],l);}
     int nX=X-(*P[p])[oe].ex+(*P[p])[e[p]].ex,k=WV*nV+2*nX;
     if(k<=co||ru()<exp((co-k)/Tm)){V=nV;X=nX;memcpy(t,nt,sizeof t);memcpy(cc,nc,sizeof cc);}else{e[p]=oe;sf[p]=os;memcpy(n[p],on,sizeof on);}
    } else {int l=rk(9),m=rk(8);if(m>=l)m++;Col a,b;C*__restrict N=n[p][l];C*__restrict Q=n[p][m];const C*tl=t[l],*tm=t[m];for(int x=0;x<36;x++){a[x]=tl[x]-N[x]+Q[x];b[x]=tm[x]-Q[x]+N[x];}
     int ca=colc(a,l),cb=colc(b,m),d=WV*(ca+cb-cc[l]-cc[m]);
     if(d<=0||ru()<exp(-d/Tm)){V+=ca+cb-cc[l]-cc[m];cc[l]=ca;cc[m]=cb;memcpy(t[l],a,36);memcpy(t[m],b,36);Col z;memcpy(z,N,36);memcpy(N,Q,36);memcpy(Q,z,36);swap(lab[p][l],lab[p][m]);}}
    co=WV*V+2*X;if(co<bc){bc=co;bex=X;memcpy(be,e,sizeof be);memcpy(bsft,sf,sizeof sf);memcpy(bn,lab,sizeof lab);}
   }}
  bc=(bc-2*bex)/WV;
  if(bex+3*bc<=mc){ // print the 27 weeks: group rows by lane pair
   printf("%d %d %ld",bc,bex,line-1);for(int p=0;p<3;p++){auto&y=(*P[p])[be[p]];int inv[9];for(int l=0;l<9;l++)inv[(int)bn[p][l]]=l;static int g[9][9][4];int z[9][9]={};
     // bowler X behaves as pool bowler (i, y+shift): in pool week h it is in the group of point y+shift-h
     for(int X=0;X<36;X++){int q=src[p][X];for(int h=0;h<9;h++){int pt=q/9*9+S[A[q%9][bsft[p]]][h];int l=inv[(int)y.lane[h][cl[T[p][0]][pt]]];g[h][l][z[h][l]++]=X+1;}}
     for(auto&w:g)for(auto&l:w)for(int x:l)printf(" %d",x);}puts("");}
  else printf("%d %d %ld\n",bc,bex,line-1);
  fflush(stdout);}
}

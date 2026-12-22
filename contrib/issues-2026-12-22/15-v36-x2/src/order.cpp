// Polish a 70-week season (runs 11 11 11 2 | 2 11 11 11): week order inside each run, order of whole runs, lanes.
// usage: order IN SEED MOVES T0 T1 OUT   IN/OUT: 70 lines of 36 bowlers in lane order. LANES=0 keeps lanes with their groups.
// Weights by environment variables of the names in NM.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <random>
#include <algorithm>
#include <vector>
using namespace std;
enum{FIN,PAT,GAP3,GAP2,STAY,WALK,OPP,SP3,SP2,NT};const char*NM[]={"fin","pat","gap3","gap2","stay","walk","opp","sp3","sp2"};
double w[NT]={40,6,60,1.5,5,0.02,5,200,1};
const int N=70;int W[N][9][4];signed char at[N][37];int len[8]={11,11,11,2,2,11,11,11},st[9],run_[N];int plen_;
int pat7[N]; // pattern 0..6
struct B{int v[6];};B pb[37];
void bow(int p,int*o){int t[9]={0},q[9]={0},prev=-1,fin=0,pat=0,g3=0,g2=0,stay=0,walk=0,bl=0;
 for(int i=0;i<N;i++){int l=at[i][p];if(i&&pat7[i]!=pat7[i-1]){for(int x=0;x<9;x++){pat+=max(0,q[x]-(bl+8)/9)+max(0,bl/9-q[x]);q[x]=0;}bl=0;}bl++;
  t[l]++;q[l]++;if(i){stay+=l==prev;walk+=abs(l-prev);}prev=l;int a=99,b=0;for(int x=0;x<9;x++){a=min(a,t[x]);b=max(b,t[x]);}g3+=b-a>3;g2+=b-a>2;
  if(i==34)for(int x=0;x<9;x++)fin+=max(0,t[x]-4)+max(0,3-t[x]);}
 for(int x=0;x<9;x++){pat+=max(0,q[x]-(bl+8)/9)+max(0,bl/9-q[x]);fin+=max(0,t[x]-8)+max(0,7-t[x]);}
 o[0]=fin;o[1]=pat;o[2]=g3;o[3]=g2;o[4]=stay;o[5]=walk;}
int lastsp[N];
void weeks(int*o){static int c[37][37];memset(c,0,sizeof c);int h[10]={630},lo=0,hi=0,op=0;static int last[37][37];memset(last,-9,sizeof last);o[1]=o[2]=0;
 for(int i=0;i<N;i++){for(int l=0;l<9;l++)for(int a=0;a<4;a++)for(int b=0;b<a;b++){int x=W[i][l][a],y=W[i][l][b];if(x>y)swap(x,y);op+=last[x][y]==i-1;last[x][y]=i;int z=c[x][y]++;h[z]--;h[z+1]++;hi=max(hi,z+1);}while(!h[lo])lo++;o[1]+=hi-lo>2;o[2]+=hi-lo>=2;}o[0]=op;}
int main(int a,char**v){FILE*f=fopen(v[1],"r");for(auto&x:W)for(auto&y:x)for(int&z:y)if(fscanf(f,"%d",&z)!=1)return 1;
 for(int i=0;i<NT;i++)if(getenv(NM[i]))w[i]=atof(getenv(NM[i]));bool lanes=!getenv("LANES")||atoi(getenv("LANES"));
 for(int r=0,k=0;r<8;r++){st[r]=k;for(int j=0;j<len[r];j++){run_[k]=r;pat7[k++]=r-(r>3);}}
 for(int i=0;i<N;i++)for(int l=0;l<9;l++)for(int p:W[i][l])at[i][p]=l;
 mt19937_64 g(atoi(v[2]));long M=atol(v[3]);double t0=atof(v[4]),t1=atof(v[5]);auto R=[&](int m){return int(g()%m);};uniform_real_distribution<double>U(0,1);
 int t[NT]={0};for(int p=1;p<37;p++){bow(p,pb[p].v);for(int j=0;j<6;j++)t[j]+=pb[p].v[j];}weeks(t+6);
 auto cost=[&](int*t){double c=0;for(int i=0;i<NT;i++)c+=w[i]*t[i];return c;};double cur=cost(t),best=1e9;static int bW[N][9][4];int bt[NT];
 auto pr=[&](const char*s,int*t){printf("%s %.2f",s,cost(t));for(int i=0;i<NT;i++)printf(" %s=%d",NM[i],t[i]);puts("");fflush(stdout);};pr("start",t);
 for(long it=0;it<M;it++){double T=t0*pow(t1/t0,double(it)/M);int nt[NT];memcpy(nt,t,sizeof t);
  if(lanes&&R(10)<8){int i=R(N),l=R(9),m=R(9);if(l==m)continue;int two=R(3)?1:0,j=i;
    if(two){int p=W[i][l][R(4)];/* another week where p is on m: swap l,m there too */int c[N],k=0;for(int x=0;x<N;x++)if(x!=i&&at[x][p]==m)c[k++]=x;if(!k)continue;j=c[R(k)];}
    auto fl=[&](int i){for(int q=0;q<4;q++){int x=W[i][l][q],y=W[i][m][q];at[i][x]=m;at[i][y]=l;W[i][l][q]=y;W[i][m][q]=x;}};
    int S[16],k=0;bool in[37]={0};for(int z:{i,j})for(int L:{l,m})for(int p:W[z][L])if(!in[p]){in[p]=1;S[k++]=p;}
    fl(i);if(two)fl(j);B nb[16];for(int q=0;q<k;q++){bow(S[q],nb[q].v);for(int z=0;z<6;z++)nt[z]+=nb[q].v[z]-pb[S[q]].v[z];}
    double c=cost(nt);if(c<=cur||U(g)<exp((cur-c)/T)){cur=c;memcpy(t,nt,sizeof t);for(int q=0;q<k;q++)pb[S[q]]=nb[q];}else{fl(i);if(two)fl(j);}}
  else{int kind=R(30);int A_[N];for(int i=0;i<N;i++)A_[i]=i;
    if(kind){int i=R(N),r=run_[i],j=st[r]+R(len[r]);if(i==j)continue;if(kind<20)swap(A_[i],A_[j]);else{int lo=min(i,j),hi=max(i,j);reverse(A_+lo,A_+hi+1);}}
    else{int h=R(2)*5,r=h+R(3),s=h+R(3);if(r==s)continue;for(int j=0;j<11;j++)swap(A_[st[r]+j],A_[st[s]+j]);}
    static int oW[N][9][4];static signed char oa[N][37];memcpy(oW,W,sizeof W);memcpy(oa,at,sizeof at);for(int i=0;i<N;i++)if(A_[i]!=i){memcpy(W[i],oW[A_[i]],sizeof W[i]);memcpy(at[i],oa[A_[i]],sizeof at[i]);}
    B nb[37];for(int z=0;z<6;z++)nt[z]=0;for(int p=1;p<37;p++){bow(p,nb[p].v);for(int z=0;z<6;z++)nt[z]+=nb[p].v[z];}weeks(nt+6);
    double c=cost(nt);if(c<=cur||U(g)<exp((cur-c)/T)){cur=c;memcpy(t,nt,sizeof t);memcpy(pb,nb,sizeof pb);}else{memcpy(W,oW,sizeof W);memcpy(at,oa,sizeof at);}}
  if(cur<best-1e-9){best=cur;memcpy(bW,W,sizeof W);memcpy(bt,t,sizeof t);}
  if(it%(M/6+1)==0)pr("  at",t);}
 pr("best",bt);f=fopen(v[6],"w");for(auto&x:bW){for(auto&y:x)for(int z:y)fprintf(f,"%d ",z);fprintf(f,"\n");}}

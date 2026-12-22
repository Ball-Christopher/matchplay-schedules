// Order the patterns and the weeks inside them, then rename lane pairs. Groups, patterns and lane balance do not change.
// cost = 1000 x weeks with prefix spread above 2 + A x bowlers on the same lane pair two weeks running + C x couples meeting in
// consecutive weeks; then lane names by least mean walk. usage: order in seed restarts moves A C out
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std; typedef unsigned long long u64; static u64 s[2]; static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;} static inline double ru(){return (rn()>>11)*0x1.0p-53;} static inline int rk(int n){return (int)(((rn()>>32)*(u64)n)>>32);}
int n,W,nb,L,B[8],g[64][12][4],ln[64][48],ST[64][64],CO[64][64];signed char inc[64][2256];int np;
int main(int c,char**v){FILE*f=fopen(v[1],"r");if(fscanf(f,"%d %d %d",&n,&W,&nb)!=3)return 1;L=n/4;vector<vector<int>>P(nb);int k=0;for(int i=0;i<nb;i++){if(fscanf(f,"%d",&B[i])!=1)return 1;for(int j=0;j<B[i];j++)P[i].push_back(k++);}for(int w=0;w<W;w++)for(int l=0;l<L;l++)for(int a=0;a<4;a++){if(fscanf(f,"%d",&g[w][l][a])!=1)return 1;ln[w][--g[w][l][a]]=l;}
 np=0;for(int x=0;x<n;x++)for(int y=x+1;y<n;y++,np++)for(int w=0;w<W;w++)inc[w][np]=ln[w][x]==ln[w][y];for(int u=0;u<W;u++)for(int w=0;w<W;w++){for(int x=0;x<n;x++)ST[u][w]+=ln[u][x]==ln[w][x];for(int p=0;p<np;p++)CO[u][w]+=inc[u][p]&inc[w][p];}
 s[0]=atol(v[2])*0x9E3779B97F4A7C15ull+1;s[1]=5;for(int i=0;i<30;i++)rn();int RS=atoi(v[3]);long M=atol(v[4]);int A=atoi(v[5]),C=atoi(v[6]);
 auto flat=[&](vector<vector<int>>&Q){vector<int>o;for(auto&b:Q)for(int w:b)o.push_back(w);return o;};auto path=[&](vector<int>&o){int t=0;for(int i=1;i<W;i++)t+=A*ST[o[i-1]][o[i]]+C*CO[o[i-1]][o[i]];return t;};auto spr=[&](vector<int>&o){static signed char t[2256];memset(t,0,np);int b=0;for(int w:o){int lo=99,hi=0;for(int p=0;p<np;p++){t[p]+=inc[w][p];lo=min(lo,(int)t[p]);hi=max(hi,(int)t[p]);}b+=max(0,hi-lo-2);}return b;};
 vector<int> best;int bc=1e9;for(int r=0;r<RS;r++){auto Q=P;for(int i=nb-1;i;i--)swap(Q[i],Q[rk(i+1)]);for(auto&b:Q)for(int i=b.size()-1;i;i--)swap(b[i],b[rk(i+1)]);auto o=flat(Q);int sp=spr(o),co=path(o);
  for(long it=0;it<M;it++){double T=25*pow(1./25,(double)it/M);auto S=Q;if(rk(40)==0)swap(Q[rk(nb)],Q[rk(nb)]);else{auto&b=Q[rk(nb)];int i=rk(b.size()),j=rk(b.size());if(rk(2))swap(b[i],b[j]);else{if(i>j)swap(i,j);reverse(b.begin()+i,b.begin()+j+1);}}auto o2=flat(Q);int c2=path(o2);if(c2-co>0&&ru()>=exp((co-c2)/T)){Q=S;continue;}int s2=spr(o2);if(s2>sp){Q=S;continue;}sp=s2;co=c2;if(1000*sp+co<bc){bc=1000*sp+co;best=o2;}}}
 // lane names
 static int mv[12][12];int st=0,cc=0;for(int i=1;i<W;i++){st+=ST[best[i-1]][best[i]];cc+=CO[best[i-1]][best[i]];for(int x=0;x<n;x++)mv[ln[best[i-1]][x]][ln[best[i]][x]]++;}int q[12],bq[12],bw=1e9;for(int r=0;r<400;r++){for(int i=0;i<L;i++)q[i]=i;for(int i=L-1;i;i--)swap(q[i],q[rk(i+1)]);auto wk=[&]{int t=0;for(int a=0;a<L;a++)for(int b=0;b<L;b++)t+=mv[a][b]*abs(q[a]-q[b]);return t;};int c0=wk();bool im=true;while(im){im=false;for(int a=0;a<L;a++)for(int b=0;b<a;b++){swap(q[a],q[b]);int t=wk();if(t<c0){c0=t;im=true;}else swap(q[a],q[b]);}}if(c0<bw){bw=c0;memcpy(bq,q,sizeof q);}}
 printf("spread excess %d same lane %d consecutive couples %d mean walk %.2f\n",spr(best),st,cc,bw/(double)(n*(W-1)));
 FILE*o=fopen(v[7],"w");fprintf(o,"%d %d %d",n,W,nb);int ns=0;for(int i=0;i<W;){int b=0;for(int j=0;j<nb;j++)for(int w:P[j])if(w==best[i])b=j;fprintf(o," %d",B[b]);i+=B[b];ns++;}fputs("\n",o);int iv[12];for(int i=0;i<L;i++)iv[bq[i]]=i;for(int w:best){for(int l=0;l<L;l++)for(int a=0;a<4;a++)fprintf(o,"%d ",g[w][iv[l]][a]+1);fputs("\n",o);}}

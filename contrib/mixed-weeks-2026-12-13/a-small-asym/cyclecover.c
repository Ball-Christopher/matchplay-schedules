/* Anneal a covering season with lane pairs built in.
   cost = uncovered couples + lane visits outside floor/ceil(R/n) (all bowlers, all lane pairs).
   usage: lanecover v n 4433,4442,... seed maxiters nout
   Restarts after each solution; prints up to nout solutions separated by blank lines.
   One line per week, lane pairs separated by '|', '-' for an empty lane pair. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MV 64
#define MR 32
static int v,n,R,sz[MR][16],g[MR][16][4],m[MV][MV],c[MV][16],lo,hi;
static unsigned long long rs;
static inline unsigned rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);}
static inline double ur(void){return (rnd()&0xffffff)/16777216.0;}
static inline int f(int x){return x<lo?lo-x:x>hi?x-hi:0;}
static int unc,lan;
static inline void mv(int P,int r,int d){if(d>0){if(!m[P][r])unc--;}else if(m[P][r]==1)unc++;m[P][r]+=d;m[r][P]+=d;}
static inline void vis(int P,int L,int d){lan+=f(c[P][L]+d)-f(c[P][L]);c[P][L]+=d;}
static void swapb(int w,int A,int x,int B,int y){int P=g[w][A][x],Q=g[w][B][y];
  for(int k=0;k<sz[w][A];k++)if(k!=x&&(sz[w][A]<4||(k-x)%2)){int r=g[w][A][k];mv(P,r,-1);mv(Q,r,1);}
  for(int k=0;k<sz[w][B];k++)if(k!=y&&(sz[w][B]<4||(k-y)%2)){int r=g[w][B][k];mv(Q,r,-1);mv(P,r,1);}
  vis(P,A,-1);vis(P,B,1);vis(Q,B,-1);vis(Q,A,1);g[w][A][x]=Q;g[w][B][y]=P;}
static void swapi(int w,int A,int x,int y){int*G=g[w][A];for(int i=0;i<4;i++)mv(G[i],G[(i+1)%4],-1);int t=G[x];G[x]=G[y];G[y]=t;for(int i=0;i<4;i++)mv(G[i],G[(i+1)%4],1);}
static void swapl(int w,int A,int B){for(int k=0;k<sz[w][A];k++){vis(g[w][A][k],A,-1);vis(g[w][A][k],B,1);}
  for(int k=0;k<sz[w][B];k++){vis(g[w][B][k],B,-1);vis(g[w][B][k],A,1);}
  int t[4];memcpy(t,g[w][A],16);memcpy(g[w][A],g[w][B],16);memcpy(g[w][B],t,16);int q=sz[w][A];sz[w][A]=sz[w][B];sz[w][B]=q;}
int main(int ac,char**a){
  v=atoi(a[1]);n=atoi(a[2]);char*p=strdup(a[3]);int S0[MR][16]={{0}};
  for(char*t=strtok(p,",");t;t=strtok(0,",")){int x=0;for(int i=0;t[i];i++)x+=S0[R][i]=t[i]-'0';if(x!=v)return 1;R++;}
  lo=R/n;hi=(R+n-1)/n;rs=0x9E3779B97F4A7C15ULL^((unsigned long long)atoll(a[4])*2654435761ULL);for(int i=0;i<20;i++)rnd();
  long long N=atoll(a[5]);int want=atoi(a[6]),got=0,best=999;long long it=0;
  while(it<N&&got<want){
    memset(m,0,sizeof m);memset(c,0,sizeof c);unc=v*(v-1)/2;lan=0;for(int i=0;i<v;i++)for(int L=0;L<n;L++)lan+=f(0);
    for(int w=0;w<R;w++){int b[MV];for(int i=0;i<v;i++)b[i]=i;for(int i=v-1;i>0;i--){int j=rnd()%(i+1),t=b[i];b[i]=b[j];b[j]=t;}
      int x=0;for(int L=0;L<n;L++){sz[w][L]=S0[w][L];for(int k=0;k<sz[w][L];k++){int P=b[x++];for(int q=0;q<k;q++)if(sz[w][L]<4||(k-q)%2)mv(P,g[w][L][q],1);g[w][L][k]=P;vis(P,L,1);}}}
    long long M=20000000;double T=1;
    for(long long k=0;k<M&&it<N&&unc+lan;k++,it++){
      if(!(k&0xfff))T=.7*pow(.12/.7,(double)k/M);
      int w=rnd()%R,A=rnd()%n,B=rnd()%n;int o=unc+lan;
      if(A==B){if(sz[w][A]<4)continue;int x=rnd()%4,y=(x+1)%4;swapi(w,A,x,y);int d=unc+lan-o;if(d>0&&ur()>=exp(-d/T))swapi(w,A,x,y);}
      else if(rnd()%16==0){swapl(w,A,B);int d=unc+lan-o;if(d>0&&ur()>=exp(-d/T))swapl(w,A,B);}
      else{if(!sz[w][A]||!sz[w][B])continue;int x=rnd()%sz[w][A],y=rnd()%sz[w][B];swapb(w,A,x,B,y);int d=unc+lan-o;if(d>0&&ur()>=exp(-d/T))swapb(w,A,x,B,y);}
      if(unc+lan<best)best=unc+lan;}
    if(unc+lan==0){got++;for(int w=0;w<R;w++)for(int L=0;L<n;L++){if(!sz[w][L])printf("-");for(int k=0;k<sz[w][L];k++)printf("%d%s",g[w][L][k]+1,k+1<sz[w][L]?" ":"");printf(L+1<n?"|":"\n");}
      printf("\n");fflush(stdout);}}
  fprintf(stderr,"%s found %d best %d iters %lld\n",a[3],got,best,it);return !got;}

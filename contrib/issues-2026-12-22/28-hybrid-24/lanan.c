/* Lane annealer. A lane pair in a week is two halves; a trio or four fills both, a doubles match one.
   cost = 2 * visits outside [lo,hi] + shared lane pairs above the target; restarts until cost 0.
   stdin: R n then per week: count, groups "k p.."; args: seed seconds maxwraps out [Msteps T0 T1]. Output line per week: lane:group lists. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>
static uint64_t s[2];static inline uint64_t rn(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline int ri(int n){return (int)((rn()>>32)*(uint64_t)n>>32);}static inline double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
int R,n,gn[12],gz[12][16],gp[12][16][4],h[12][20],V[25][12],lo,hi,pen[16],cost;
static inline void vis(int w,int g,int L,int d){for(int i=0;i<gz[w][g];i++){int*c=&V[gp[w][g][i]][L];cost-=pen[*c];*c+=d;cost+=pen[*c];}}
static int wr(int w,int L){int a=h[w][2*L],b=h[w][2*L+1];return a>=0&&b>=0&&a!=b;}
int main(int c,char**v){s[0]=atoi(v[1])*0x9E3779B97F4A7C15ULL+1;s[1]=atoi(v[1])*0xD1B54A32D192ED03ULL+7;for(int i=0;i<50;i++)rn();double lim=atof(v[2]);int mw=atoi(v[3]);
  long NS=(c>5?atof(v[5]):20)*1e6;double T0=c>6?atof(v[6]):1.5,T1=c>7?atof(v[7]):0.25;
  if(scanf("%d%d",&R,&n)!=2)return 9;for(int w=0;w<R;w++){scanf("%d",gn+w);for(int g=0;g<gn[w];g++){scanf("%d",&gz[w][g]);for(int i=0;i<gz[w][g];i++)scanf("%d",&gp[w][g][i]);}}
  lo=R/n;hi=(R+n-1)/n;for(int i=0;i<16;i++)pen[i]=2*(i<lo?lo-i:i>hi?i-hi:0);
  time_t t0=time(0);int best=999,runs=0,hist[40]={0};
  while(time(0)-t0<lim){memset(h,-1,sizeof h);memset(V,0,sizeof V);cost=24*n*pen[0];int W=0;
    for(int w=0;w<R;w++){int o[20],L=0,big=0;for(int g=0;g<gn[w];g++)if(gz[w][g]>2){h[w][2*L]=h[w][2*L+1]=g;L++;}
      int k=2*L;for(int g=0;g<gn[w];g++)if(gz[w][g]==2){if(k>=2*n)k=2*L+1;h[w][k]=g;k+=2;}   /* spread doubles over lanes, then fill second halves */
      for(int L=0;L<n;L++){W+=wr(w,L);for(int q=0;q<2;q++){int g=h[w][2*L+q];if(g>=0&&(q==0||h[w][2*L]!=g))vis(w,g,L,1);}}}
    double T=T0,al=pow(T1/T0,1000.0/NS);int rb=999;
    for(long it=0;it<NS;it++){if(it%1000==0)T*=al;int w=ri(R),a=ri(n),b=ri(n);if(a==b)continue;int old=cost+(W>mw?W-mw:0);
      int*A=h[w]+2*a,*B=h[w]+2*b;int sa[2]={A[0],A[1]},sb[2]={B[0],B[1]},W0=W;
      if((sa[0]<0||sa[0]!=sa[1])&&(sb[0]<0||sb[0]!=sb[1])&&ri(2)){int i=ri(2),j=ri(2);int x=sa[i],y=sb[j];if(x<0&&y<0)continue;W-=wr(w,a)+wr(w,b);if(x>=0){vis(w,x,a,-1);vis(w,x,b,1);}if(y>=0){vis(w,y,b,-1);vis(w,y,a,1);}A[i]=y;B[j]=x;W+=wr(w,a)+wr(w,b);}
      else{if(sa[0]>=0){vis(w,sa[0],a,-1);vis(w,sa[0],b,1);}if(sa[1]>=0&&sa[1]!=sa[0]){vis(w,sa[1],a,-1);vis(w,sa[1],b,1);}
        if(sb[0]>=0){vis(w,sb[0],b,-1);vis(w,sb[0],a,1);}if(sb[1]>=0&&sb[1]!=sb[0]){vis(w,sb[1],b,-1);vis(w,sb[1],a,1);}
        A[0]=sb[0];A[1]=sb[1];B[0]=sa[0];B[1]=sa[1];}
      int nw=cost+(W>mw?W-mw:0);
      if(nw<=old||rd()<exp((old-nw)/T)){if(nw<rb)rb=nw;if(!nw)break;continue;}
      /* undo: move everything back */
      for(int z=0;z<2;z++){int L=z?b:a,*H=z?B:A;if(H[0]>=0)vis(w,H[0],L,-1);if(H[1]>=0&&H[1]!=H[0])vis(w,H[1],L,-1);}
      A[0]=sa[0];A[1]=sa[1];B[0]=sb[0];B[1]=sb[1];W=W0;
      for(int z=0;z<2;z++){int L=z?b:a,*H=z?B:A;if(H[0]>=0)vis(w,H[0],L,1);if(H[1]>=0&&H[1]!=H[0])vis(w,H[1],L,1);}}
    runs++;hist[rb<39?rb:39]++;if(rb<best)best=rb;
    if(!rb){FILE*f=fopen(v[4],"a");for(int w=0;w<R;w++)for(int L=0;L<n;L++)for(int q=0;q<2;q++){int g=h[w][2*L+q];if(g>=0&&(q==0||h[w][2*L]!=g))fprintf(f,"%d:%d ",L,g);if(q&&L==n-1)fprintf(f,"%s",w==R-1?"\n":"| ");}fclose(f);if(!getenv("MORE"))break;}}
  printf("runs %d best %d hist",runs,best);for(int i=0;i<40;i++)if(hist[i])printf(" %d:%d",i,hist[i]);printf(" %lds\n",(long)(time(0)-t0));return best?1:0;}

/* 29 bowlers, 28 weeks, 10 lane pairs. A 14-week round with lanes even on its own gives each bowler a set S of four lane pairs visited twice.
   Over two rounds everyone has 2 or 3 visits everywhere when each bowler's two sets are disjoint, so a renaming is a perfect matching in the
   29 x 29 graph of disjoint sets. The lane renaming of round 2 is hill-climbed on the matching size. usage: match29 round.txt seed matches > out */
#include "lay.h"
int ma[64],mb[64],v;
struct M{int own[64];uint32_t adj[64];uint32_t seen;bool go(int q){uint32_t a=adj[q]&~seen;while(a){int b=__builtin_ctz(a);a&=a-1;if(seen>>b&1)continue;seen|=1u<<b;if(own[b]<0||go(own[b])){own[b]=q;return true;}a&=~seen;}return false;}
  int size(const int*p){int t[64];for(int q=0;q<v;q++){t[q]=0;for(int l=0;l<10;l++)if(mb[q]>>l&1)t[q]|=1<<p[l];adj[q]=0;for(int b=0;b<v;b++)if(!(t[q]&ma[b]))adj[q]|=1u<<b;}memset(own,-1,sizeof own);int k=0;for(int q=0;q<v;q++){seen=0;k+=go(q);}return k;}} m;
int main(int ac,char**av){Round R;R.read(av[1]);v=R.v;rs^=(atoll(av[2])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)rnd();long N=atol(av[3]),got=0,tr=0;int hist[64]={0};Walk w(R);
  auto fresh=[&](int*k,Lay&l){do w.shuffle();while(!w.solve(1,.2,2000000));for(int b=0;b<v;b++){k[b]=0;for(int x=0;x<10;x++)if(w.c[b][x]==2)k[b]|=1<<x;}l=w.l;};
  Lay a,b;while(got<N){fresh(ma,a);fresh(mb,b);for(int z=0;z<40&&got<N;z++){tr++;int p[10];for(int i=0;i<10;i++)p[i]=i;for(int i=9;i;i--)swap(p[i],p[rnd()%(i+1)]);int s=m.size(p);for(int i=0;i<600&&s<v;i++){int x=rnd()%10,y=rnd()%10;if(x==y)continue;swap(p[x],p[y]);int t=m.size(p);if(t>=s)s=t;else swap(p[x],p[y]);}hist[s]++;
      if(s==v){got++;for(auto&x:a)for(int l:x)printf("%d ",l);for(auto&x:b)for(int l:x)printf("%d ",p[l]);printf("\n");}}}
  fprintf(stderr,"climbs %ld; matching sizes:",tr);for(int i=0;i<=v;i++)if(hist[i])fprintf(stderr," %d:%d",i,hist[i]);fprintf(stderr,"\n");}

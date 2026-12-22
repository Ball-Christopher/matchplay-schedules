// Heat-bath on pairs of lane pairs, groups and weeks fixed: for two lane pairs, list EVERY way to swap their foursomes week by week
// that keeps season lanes exact (depth-first with pruning), and pick one with weight exp(-visits off / T).
// SL: season counts may stray this far outside, at WS a visit.
// usage: pairx V W "6,6,6,5" SEED SWEEPS T0 T1 OUT [SL WS] < start (W lines of V bowlers, lane order, exact season)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <random>
using namespace std;int V,W,L,nb,B[8],bo[40],g[40][9][4],cb[8][40][9],cs[40][9];mt19937_64 r;int SL;double WS;int so(int c){int lo=W/L,hi=(W+L-1)/L;return max(0,c-hi)+max(0,lo-c);}
int pen(int c,int b){int lo=b/L,hi=(b+L-1)/L;return max(0,c-hi)+max(0,lo-c);}
int main(int a,char**v){V=atoi(v[1]);W=atoi(v[2]);L=V/4;char*p=v[3];int k=0;while(*p){B[nb]=strtol(p,&p,10);for(int j=0;j<B[nb];j++)bo[k++]=nb;nb++;if(*p==',')p++;}r.seed(atol(v[4]));long SW=atol(v[5]);SL=a>9?atoi(v[9]):0;WS=a>10?atof(v[10]):0;double T0=atof(v[6]),T1=atof(v[7]);
 for(int w=0;w<W;w++)for(int l=0;l<L;l++)for(int i=0;i<4;i++){if(scanf("%d",&g[w][l][i])!=1)return 1;g[w][l][i]--;int x=g[w][l][i];cb[bo[w]][x][l]++;cs[x][l]++;}
 int lo=W/L,hi=(W+L-1)/L,E=0;for(int b=0;b<nb;b++)for(int x=0;x<V;x++)for(int l=0;l<L;l++)E+=pen(cb[b][x][l],B[b]);int SE=0;for(int x=0;x<V;x++)for(int l=0;l<L;l++)SE+=so(cs[x][l]);int best=SE?1<<30:E;long ex=0;printf("start %d\n",E);long tot=0,cnt=0,mv=0;uniform_real_distribution<double>u(0,1);
 for(long s=0;s<SW;s++){double T=T0*pow(T1/T0,(double)s/SW);for(int t=0;t<L*(L-1)/2;t++){int l=r()%L,m=r()%(L-1);if(m>=l)m++;
   // rest[x]: visits to l or m still to come; cl: season count on l ; total tt
   int tt[40]={0};for(int x=0;x<V;x++)tt[x]=cs[x][l]+cs[x][m];int cl[40]={0},cm[40]={0},pl[40]={0},pm[40]={0};unsigned bits=0,ch=0;double Z=0;int cE=0,base=E;for(int b=0;b<nb;b++)for(int x=0;x<V;x++)base-=pen(cb[b][x][l],B[b])+pen(cb[b][x][m],B[b]);long found=0;int chE=E;int S0=0;for(int x=0;x<V;x++)S0+=so(cs[x][l])+so(cs[x][m]);int chS=S0;
   auto rec=[&](auto&&self,int w)->void{ if(w==W||bo[w]!=(w?bo[w-1]:bo[0])){ // pattern finished: add its cost
      int b=bo[w-1],add=0;int sl[40],sm[40];for(int x=0;x<V;x++){add+=pen(pl[x],B[b])+pen(pm[x],B[b]);sl[x]=pl[x];sm[x]=pm[x];pl[x]=pm[x]=0;}cE+=add;
      if(w==W){found++;int S=0;for(int x=0;x<V;x++)S+=so(cl[x])+so(cm[x]);double q=exp(-(base+cE-E+WS*(S-S0))/T);Z+=q;if(u(r)*Z<q){ch=bits;chE=base+cE;chS=S;}}
      else{for(int z=0;z<2;z++){bool ok=1;for(int i=0;i<4;i++){int x=g[w][z?m:l][i],y=g[w][z?l:m][i];cl[x]++;pl[x]++;cm[y]++;pm[y]++;ok&=cl[x]<=hi+SL&&cm[y]<=hi+SL;}if(z)bits|=1u<<w;if(ok)self(self,w+1);bits&=~(1u<<w);for(int i=0;i<4;i++){int x=g[w][z?m:l][i],y=g[w][z?l:m][i];cl[x]--;pl[x]--;cm[y]--;pm[y]--;}}}
      cE-=add;for(int x=0;x<V;x++){pl[x]=sl[x];pm[x]=sm[x];}return;}
     for(int z=0;z<2;z++){bool ok=1;for(int i=0;i<4;i++){int x=g[w][z?m:l][i],y=g[w][z?l:m][i];cl[x]++;pl[x]++;cm[y]++;pm[y]++;ok&=cl[x]<=hi+SL&&cm[y]<=hi+SL;}if(z)bits|=1u<<w;if(ok)self(self,w+1);bits&=~(1u<<w);for(int i=0;i<4;i++){int x=g[w][z?m:l][i],y=g[w][z?l:m][i];cl[x]--;pl[x]--;cm[y]--;pm[y]--;}}};
   rec(rec,0);
   tot+=found;cnt++;if(ch){mv+=ch!=(1u<<W)-1;for(int w=0;w<W;w++)if(ch>>w&1){for(int i=0;i<4;i++){int x=g[w][l][i],y=g[w][m][i];cs[x][l]--;cs[x][m]++;cb[bo[w]][x][l]--;cb[bo[w]][x][m]++;cs[y][m]--;cs[y][l]++;cb[bo[w]][y][m]--;cb[bo[w]][y][l]++;}for(int i=0;i<4;i++)swap(g[w][l][i],g[w][m][i]);}E=chE;SE+=chS-S0;}
   ex+=!SE;if(!SE&&E<best){best=E;FILE*o=fopen(v[8],"w");for(int w=0;w<W;w++){for(int q=0;q<L;q++)for(int x:g[w][q])fprintf(o,"%d ",x+1);fputs("\n",o);}fclose(o);}}
  }
 (void)lo;int chk=0;for(int b=0;b<nb;b++)for(int x=0;x<V;x++)for(int l=0;l<L;l++)chk+=pen(cb[b][x][l],B[b]);
 printf("exact %ld of the steps, end season %d; best %d end %d (recount %d) ways per pair %.1f moves %ld of %ld\n",ex,SE,best,E,chk,(double)tot/cnt,mv,cnt);}

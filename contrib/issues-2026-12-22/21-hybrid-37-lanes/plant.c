/* Makes groups of the shape of the 37-bowler round: 8 weeks of 4 fours + 7 trios, 6 of 7 fours + 3 trios (+ an empty lane pair), everyone 6 trios
   and 8 fours, couples meeting as near once as annealing gets. mode 1: a hidden exact laning is built in. mode 0: no lanes in the cost.
   usage: plant seed mode moves(millions) [hidden.txt] > groups.txt (lanesa/ptf format, groups shuffled); stderr: repeats, hidden lanes off */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static uint64_t s;static uint64_t rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
enum{V=37,N=11,R=14};static int sz[R][N],at[R][V],pl[R][V],ps[R][V]; /* slot -> bowler, lane of slot, group start */
static int st[R][N],c[V][N],m[V][V],f[V];static const int W=4;static int mode;
static int lc(int x){return x?x>2?x-2:0:1;}static int pc(int x){return x>1?(x-1)*(x-1):0;}
static int cost(void){int t=0;for(int a=0;a<V;a++){t+=W*abs(f[a]-8);for(int l=0;l<N;l++)if(mode)t+=W*lc(c[a][l]);for(int b=0;b<a;b++)t+=pc(m[a][b]);}return t;}
static int app(int w,int i,int sg){int a=at[w][i],l=pl[w][i],d=0;if(mode)d-=W*lc(c[a][l]);c[a][l]+=sg;if(mode)d+=W*lc(c[a][l]);
 if(sz[w][l]==4){d-=W*abs(f[a]-8);f[a]+=sg;d+=W*abs(f[a]-8);}
 for(int j=st[w][l];j<st[w][l]+sz[w][l];j++)if(j!=i){int b=at[w][j];d-=pc(m[a][b]);m[a][b]+=sg;m[b][a]+=sg;d+=pc(m[a][b]);}return d;}
int main(int ac,char**v){s=atol(v[1])*0x9E3779B97F4A7C15ULL+9;mode=atoi(v[2]);double Nn=atof(v[3])*1e6;for(int i=0;i<30;i++)rn();
 for(int w=0;w<R;w++){int q[N];for(int l=0;l<N;l++)q[l]=w<8?(l<4?4:3):(l<7?4:l<10?3:0);for(int l=N-1;l;l--){int j=rn()%(l+1),t=q[l];q[l]=q[j];q[j]=t;}
  int x=0;for(int l=0;l<N;l++){sz[w][l]=q[l];st[w][l]=x;for(int i=0;i<q[l];i++){pl[w][x]=l;at[w][x]=x;x++;}}for(int i=V-1;i;i--){int j=rn()%(i+1),t=at[w][i];at[w][i]=at[w][j];at[w][j]=t;}
  for(int i=0;i<V;i++){int a=at[w][i],l=pl[w][i];c[a][l]++;f[a]+=sz[w][l]==4;for(int j=st[w][l];j<i;j++){int b=at[w][j];m[a][b]++;m[b][a]++;}}}
 int C=cost();for(double it=0;it<Nn;it++){static double T;if(!((long)it&1023))T=2.0*pow(0.1/2.0,it/Nn);int w=rn()%R,i=rn()%V,j=rn()%V;if(pl[w][i]==pl[w][j])continue;
  int d=app(w,i,-1)+app(w,j,-1);
  /* both slots vacated: put them back swapped (their old groups no longer count them) */
  int a=at[w][i],b=at[w][j];at[w][i]=b;at[w][j]=a;d+=app(w,i,1)+app(w,j,1);
  if(d>0&&(rn()>>11)*0x1p-53>=exp(-d/T)){app(w,i,-1);app(w,j,-1);at[w][i]=a;at[w][j]=b;app(w,i,1);app(w,j,1);}else C+=d;}
 int rep=0,miss=0,off=0,mix=0;for(int a=0;a<V;a++){mix+=f[a]!=8;for(int l=0;l<N;l++)off+=c[a][l]<1||c[a][l]>2;for(int b=0;b<a;b++){rep+=m[a][b]>1?m[a][b]-1:0;miss+=!m[a][b];}}
 fprintf(stderr,"cost %d (check %d): repeats %d, couples missed %d, mix wrong %d, hidden visits off %d\n",C,cost(),rep,miss,mix,off);
 FILE*h=ac>4?fopen(v[4],"w"):0;if(h)fprintf(h,"SOL");
 printf("%d %d %d\n",V,N,R);for(int w=0;w<R;w++){int o[N];for(int l=0;l<N;l++)o[l]=l;for(int l=N-1;l;l--){int j=rn()%(l+1),t=o[l];o[l]=o[j];o[j]=t;}
  for(int z=0;z<N;z++){int l=o[z];printf("%d",sz[w][l]);for(int i=0;i<sz[w][l];i++)printf(" %d",at[w][st[w][l]+i]+1);puts("");}
  if(h){fprintf(h," |");for(int l=0;l<N;l++)for(int z=0;z<N;z++)if(o[z]==l)fprintf(h," %d",z);}}
 if(h){fprintf(h,"\n");fclose(h);} }

// For each grouping: enumerate every balanced lane assignment (first block fixed), keep those whose
// sharing maximum is <=32, then anneal the block order (and hop between assignments) for the
// takeover key (succ_max, share_max, succ_sum, share_over), then walking.
// usage: lay groupings.txt seed seconds part parts
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define B 10
static int G[B][3][4]; static const int P6[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
static unsigned long long s_; static inline unsigned long long rn(){s_^=s_<<13;s_^=s_>>7;s_^=s_<<17;return s_;}
static double u01(){return (rn()>>11)*(1.0/9007199254740992.0);}
static int v[12][3],as[B]; static int (*sol)[B]; static int ns; static int smin,meet[12][12];
#define MAXS 200000
static int shmax(int*over){int m=0;*over=0;for(int a=0;a<12;a++)for(int b=0;b<a;b++){int u=-meet[a][b];for(int p=0;p<3;p++)u+=v[a][p]*v[b][p];if(u>m)m=u;if(u>31)*over+=u-31;}return m;}
static void rec(int t){
  if(ns>=MAXS)return;
  if(t==B){int o,m=shmax(&o);if(m<smin){smin=m;ns=0;}if(m==smin){memcpy(sol[ns++],as,sizeof as);}return;}
  for(int k=0;k<(t?6:1);k++){int ok=1;
    for(int g=0;g<3;g++)for(int i=0;i<4;i++){int x=G[t][g][i],p=P6[k][g];v[x][p]++;}
    for(int x=0;x<12&&ok;x++){int f=0,need=0;for(int p=0;p<3;p++){if(v[x][p]>4)ok=0;if(v[x][p]==4)f++;if(v[x][p]<3)need+=3-v[x][p];}if(f>1||need>B-1-t)ok=0;}
    if(ok){as[t]=k;rec(t+1);}
    for(int g=0;g<3;g++)for(int i=0;i<4;i++)v[G[t][g][i]][P6[k][g]]--;}
}
static int loc[B][12]; // lane of bowler in grouping-block t under current assignment
static void setloc(int*a){for(int t=0;t<B;t++)for(int g=0;g<3;g++)for(int i=0;i<4;i++)loc[t][G[t][g][i]]=P6[a[t]][g];}
static int D[B][B][66]; // contribution if t before u: sign (a takes over from b) - ...
static void cost(int*ord,int*mx,int*sum,double*e){
  int T[12][12];memset(T,0,sizeof T);
  int c[12][3];memset(c,0,sizeof c); // c[b][p]= earlier visits
  for(int t=0;t<B;t++){int*l=loc[ord[t]];
    for(int a=0;a<12;a++)for(int b=0;b<12;b++)T[a][b]+=c[b][l[a]];
    for(int a=0;a<12;a++)c[a][l[a]]++;}
  *mx=*sum=0;*e=0;for(int a=0;a<12;a++)for(int b=0;b<a;b++){int d=abs(T[a][b]-T[b][a]);if(d>*mx)*mx=d;*sum+=d;*e+=d<=1?0.05*d:(d-1)*(d-1);} }
static void walk(int*ord,int*w){int ww=0,lm=0,tw=0;for(int x=0;x<12;x++){int s=0;for(int t=1;t<B;t++){int d=abs(loc[ord[t]][x]-loc[ord[t-1]][x]);s+=d;if(d>lm)lm=d;}tw+=s;if(s>ww)ww=s;}w[0]=ww+lm;w[1]=ww;w[2]=tw;}
int main(int c,char**v_){FILE*f=fopen(v_[1],"r");s_=atoi(v_[2])*2654435761ULL+88172645463325252ULL;double tl=atof(v_[3]);int part=atoi(v_[4]),parts=atoi(v_[5]);
  sol=malloc(sizeof(int)*B*MAXS);long best[8]={99,99,9999,99,99,99,999,0};time_t t0=time(0);int gi=0,x;long balanced=0,ideal=0,seen=0;
  while(time(0)-t0<tl){int n=0;for(int t=0;t<B;t++)for(int g=0;g<3;g++)for(int i=0;i<4;i++)n+=fscanf(f,"%d",&x)==1?(G[t][g][i]=x,1):0;
    if(n<120){break;}
    if(gi++%parts!=part)continue;seen++;
    memset(meet,0,sizeof meet);for(int t=0;t<B;t++)for(int g=0;g<3;g++)for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j)meet[G[t][g][i]][G[t][g][j]]++;
    memset(v,0,sizeof v);ns=0;smin=99;rec(0);
    if(!ns)continue;balanced++;if(smin==31)ideal++;
    int runs=ns<40?ns*2:80;
    for(int r=0;r<runs;r++){int*a=sol[ns<40?r%ns:(int)(rn()%ns)];setloc(a);int o[B];for(int i=0;i<B;i++)o[i]=i;for(int i=B-1;i>0;i--){int j=rn()%(i+1),q=o[i];o[i]=o[j];o[j]=q;}
      int mx,su;double e,ne;cost(o,&mx,&su,&e);int N=6000;
      for(int it=0;it<N;it++){double T=3.0*pow(0.02,(double)it/N);int i=rn()%B,j=rn()%B;if(i==j)continue;int sv[B];memcpy(sv,o,sizeof o);
        if(rn()&1){int q=o[i];o[i]=o[j];o[j]=q;}else{int q=o[i];if(i<j)memmove(o+i,o+i+1,(j-i)*sizeof(int));else memmove(o+j+1,o+j,(i-j)*sizeof(int));o[j]=q;}
        int m2,s2;cost(o,&m2,&s2,&ne);
        if(ne<=e||u01()<exp((e-ne)/T)){e=ne;mx=m2;su=s2;
          if(mx<=best[0]){int w[3],ov;walk(o,w);memset(v,0,sizeof v);for(int t=0;t<B;t++)for(int x=0;x<12;x++)v[x][loc[t][x]]++;int sm=shmax(&ov);
            long k[7]={mx,sm,su,ov,w[0],w[1],w[2]};int z=0;while(z<7&&k[z]==best[z])z++;
            if(z<7&&k[z]<best[z]){memcpy(best,k,sizeof k);printf("KEY %ld %ld %ld %ld | %ld %ld %ld | grouping %d t=%ld | ",k[0],k[1],k[2],k[3],k[4],k[5],k[6],gi-1,(long)(time(0)-t0));
              for(int t=0;t<B;t++)for(int p=0;p<3;p++)for(int g=0;g<3;g++)if(P6[a[o[t]]][g]==p)for(int i=0;i<4;i++)printf("%d ",G[o[t]][g][i]);puts("");fflush(stdout);}}
        }else memcpy(o,sv,sizeof o);}
    }}
  printf("done: groupings %ld, with balanced lanes %ld, share max 31 possible %ld, %lds\n",seen,balanced,ideal,(long)(time(0)-t0));}

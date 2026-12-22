/* As six.c without symmetry, for M=4,6,7,8, but the cost of putting ANY history into the draw is kept up to date for all of them,
   so trying a change costs a few look-ups. usage: six2 M cap seed seconds moves T0 T1 wm ws wc wz [maxzero]
   cost = wm*(meetings above limit) + ws*(gap excess steps) + wc*sum|cell-4| + wz*(repeats above the library's) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
static int M,n,cap,mlim,rlim,NW,wm,ws,wc,wz;static signed char (*A)[6];static unsigned char*T,*Rp;static unsigned short*c1,*r1;static int*nb,nn;static int cnt[6][10],id[40];
static unsigned long long s0;static inline unsigned rnd(unsigned m){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (unsigned)(((s0>>32)*m)>>32);}
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static int code(const signed char*a){int c=0;for(int t=0;t<6;t++)c=c*M+a[t];return c;}
static void addrow(int w,int s){unsigned char*t=T+(size_t)w*NW;if(s>0)for(int i=0;i<NW;i++)c1[i]+=t[i];else for(int i=0;i<NW;i++)c1[i]-=t[i];
  if(Rp){t=Rp+(size_t)w*NW;if(s>0)for(int i=0;i<NW;i++)r1[i]+=t[i];else for(int i=0;i<NW;i++)r1[i]-=t[i];}}
int main(int c,char**v){M=atoi(v[1]);cap=atoi(v[2]);s0=atoll(v[3])*2654435761ULL+88172645463325252ULL;double TT=atof(v[4]);long mv=atol(v[5]);double T0=atof(v[6]),T1=atof(v[7]);wm=atoi(v[8]);ws=atoi(v[9]);wc=atoi(v[10]);wz=atoi(v[11]);int maxz=c>12?atoi(v[12]):5;
  n=4*M;mlim=M<7?2:1;rlim=M==4?29:M==6?(getenv("RL")?atoi(getenv("RL")):17):0;for(int i=0;i<30;i++)rnd(2);int lim=1;for(int t=0;t<6;t++)lim*=M;int*ix=malloc(sizeof(int)*lim);A=malloc(6*20200);
  for(int k=0;k<lim;k++){signed char a[6];int z=k,f[10]={0},ok=1;for(int t=5;t>=0;t--){a[t]=z%M;z/=M;f[a[t]]++;}for(int p=0;p<M;p++)if(f[p]>(M<6?2:1)||(M<6&&!f[p]))ok=0;ix[k]=-1;if(ok){ix[k]=NW;memcpy(A[NW++],a,6);}}
  T=malloc((size_t)NW*NW);if(M<7)Rp=malloc((size_t)NW*NW);c1=calloc(NW,2);r1=calloc(NW,2);
  for(int i=0;i<NW;i++)for(int j=0;j<=i;j++){int m=0,g=0;for(int t=0;t<6;t++)for(int u=0;u<6;u++)if(A[i][t]==A[j][u]){if(t==u)m++;else g+=t>u?1:-1;}g=abs(g);
    int q=wm*(m>mlim?m-mlim:0)+ws*(g>cap?(g-cap+1)/2:0);T[(size_t)i*NW+j]=T[(size_t)j*NW+i]=q>255?255:q;if(Rp)Rp[(size_t)i*NW+j]=Rp[(size_t)j*NW+i]=m>1?m-1:0;}
  int mxn=60;nb=malloc(sizeof(int)*NW*mxn);int*nc=calloc(NW,sizeof(int));
  for(int i=0;i<NW;i++){for(int t=0;t<6;t++){for(int u=0;u<t;u++){signed char a[6];memcpy(a,A[i],6);if(a[t]==a[u])continue;a[t]=A[i][u];a[u]=A[i][t];nb[i*mxn+nc[i]++]=ix[code(a)];}
      if(M!=6)for(int p=0;p<M;p++){signed char a[6];memcpy(a,A[i],6);if(a[t]==p)continue;a[t]=p;int k=ix[code(a)];if(k>=0)nb[i*mxn+nc[i]++]=k;}}}
  double t0=now();long tot=0,runs=0,acc=0,best=1<<30,sum=0;int zero=0;
  while(now()-t0<TT&&zero<maxz){memset(cnt,0,sizeof cnt);memset(c1,0,2*NW);memset(r1,0,2*NW);for(int i=0;i<n;i++){id[i]=rnd(NW);for(int t=0;t<6;t++)cnt[t][A[id[i]][t]]++;addrow(id[i],1);}
    long e=0,rep=0,cl=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++){e+=T[(size_t)id[i]*NW+id[j]];if(Rp)rep+=Rp[(size_t)id[i]*NW+id[j]];}for(int t=0;t<6;t++)for(int p=0;p<M;p++)cl+=abs(cnt[t][p]-4);
    #define TOT(e_,r_,l_) ((e_)+(Rp?wz*((r_)>rlim?(r_)-rlim:0):0)+wc*(l_))
    long cur=TOT(e,rep,cl),rb=cur;double tmp=T0;double fac=pow(T1/T0,1024.0/mv);static double ex[512];
    for(long it=0;it<mv;it++){if((it&1023)==0){if(it)tmp*=fac;for(int i=0;i<512;i++)ex[i]=exp(-i/tmp)*4294967296.0;}
      int x=rnd(n),w=id[x];
      if(rnd(3)){int q=nb[w*mxn+rnd(nc[w])];long ne=e-(c1[w]-T[(size_t)w*NW+w])+c1[q]-T[(size_t)w*NW+q],nr=0;if(Rp)nr=rep-(r1[w]-Rp[(size_t)w*NW+w])+r1[q]-Rp[(size_t)w*NW+q];
        long nl=cl;const signed char*a=A[w],*b=A[q];for(int t=0;t<6;t++)if(a[t]!=b[t]){int o=cnt[t][a[t]],p=cnt[t][b[t]];nl+=(o>4?-1:1)+(p>=4?1:-1);}
        long d=TOT(ne,nr,nl)-cur;if(d<=0||(d<512&&rnd(1u<<31)*2.0<ex[d])){for(int t=0;t<6;t++)if(a[t]!=b[t]){cnt[t][a[t]]--;cnt[t][b[t]]++;}addrow(w,-1);addrow(q,1);id[x]=q;e=ne;rep=nr;cl=nl;cur+=d;acc++;}}
      else{ /* two histories trade blocks, cells unchanged */
        int y=rnd(n),w2=id[y];if(x==y||w==w2)continue;signed char a[6],b[6];memcpy(a,A[w],6);memcpy(b,A[w2],6);int t=rnd(6);if(a[t]==b[t])continue;int g=t,ok=0;
        for(int s=0;s<6;s++){signed char z=a[g];a[g]=b[g];b[g]=z;int ka=ix[code(a)],kb=ix[code(b)];if(ka>=0&&kb>=0){ok=1;break;}int u=-1;for(int r=0;r<6;r++)if(r!=g&&a[r]==a[g])u=r;if(u<0)break;g=u;}
        if(!ok)continue;int q=ix[code(a)],q2=ix[code(b)];if(q==w2||q==w)continue;
        #define TT_(i,j) (long)T[(size_t)(i)*NW+(j)]
        #define RR_(i,j) (long)Rp[(size_t)(i)*NW+(j)]
        long ne=e-(c1[w]-TT_(w,w))-(c1[w2]-TT_(w2,w2))+TT_(w,w2)+(c1[q]-TT_(q,w)-TT_(q,w2))+(c1[q2]-TT_(q2,w)-TT_(q2,w2))+TT_(q,q2),nr=0;
        if(Rp)nr=rep-(r1[w]-RR_(w,w))-(r1[w2]-RR_(w2,w2))+RR_(w,w2)+(r1[q]-RR_(q,w)-RR_(q,w2))+(r1[q2]-RR_(q2,w)-RR_(q2,w2))+RR_(q,q2);
        long d=TOT(ne,nr,cl)-cur;if(d<=0||(d<512&&rnd(1u<<31)*2.0<ex[d])){addrow(w,-1);addrow(w2,-1);addrow(q,1);addrow(q2,1);id[x]=q;id[y]=q2;e=ne;rep=nr;cur+=d;acc++;}}
      if(cur<rb){rb=cur;if(cur>0&&cur<=(getenv("NR")?atoi(getenv("NR")):0)){printf("NEAR %ld rep %ld cells %ld",cur,rep,cl);for(int i=0;i<n;i++){printf(" ");for(int t=0;t<6;t++)printf("%d",A[id[i]][t]);}puts("");}if(cur==0){zero++;printf("ZERO");for(int i=0;i<n;i++){printf(" ");for(int t=0;t<6;t++)printf("%d",A[id[i]][t]);}puts("");fflush(stdout);tot+=it;goto nx;}}
      if((it&0xfffff)==0&&now()-t0>TT)break;}
    tot+=mv;nx:runs++;sum+=rb;if(rb<best)best=rb;}
  printf("moves %ld acc %.3f runs %ld zero %d best %ld mean %.1f %.0fs\n",tot,(double)acc/tot,runs,zero,best,(double)sum/runs,now()-t0);}

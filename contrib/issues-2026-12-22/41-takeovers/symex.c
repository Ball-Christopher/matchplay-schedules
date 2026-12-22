/* Complete search for K=4, six-block draws kept by a group acting on pairs (and time by reversal).
   Every orbit of histories that is legal with itself is a candidate; choose orbits, pairwise legal, filling every (block,pair) with four.
   usage: symex M cap groupfile nodelimit [replimit]   Meetings: at most one (M>=7) or two with at most replimit repeats in all (M<7).
   Orbits where the group fixes a history are skipped (that history would meet itself... only for reversal: none is legal as a 6-word with distinct pairs). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long U;typedef signed char W[6];
static int M,cap,h,G[64][10],rv[64],mlim,NC,wd,need,R;static W *w;static unsigned char*cc,*srep;static U*ok,*cell;static unsigned char*xr;static long nodes,lim,sols;static int ch[40],cnt[60];
static void raw(const signed char*a,const signed char*b,int*m,int*g){*m=*g=0;for(int t=0;t<6;t++)for(int u=0;u<6;u++)if(a[t]==b[u]){if(t==u)++*m;else *g+=t>u?1:-1;}}
static void img(int j,const signed char*a,signed char*q){for(int t=0;t<6;t++)q[t]=G[j][a[rv[j]?5-t:t]];}
static int deep;static unsigned char*one;static int left=1;
static int cross(int a,int b,int*rep){int r=0;W q;for(int j=0;j<(one[b]?1:h);j++){int m,g;img(j,w[b],q);raw(w[a],q,&m,&g);if(m>mlim||abs(g)>cap)return 0;r+=m>1?m-1:0;}*rep=r*(one[a]?1:h);return 1;}
static unsigned char*rp,(*ac)[8192];static U nxs[42][160];
static void dfs(U*pool,int d,int rep){if(nodes++>lim)return;if(d>deep)deep=d;{int f=0;for(int c=0;c<6*M;c++)f+=cnt[c]<4;left=f;}if(!left){sols++;if(sols<=(getenv("ALL")?100000:20)){printf("ZERO");W q;for(int i=0;i<d;i++)for(int j=0;j<(one[ch[i]]?1:h);j++){img(j,w[ch[i]],q);printf(" ");for(int t=0;t<6;t++)printf("%d",q[t]);}puts("");fflush(stdout);}return;}
  int bc=-1,bk=1<<30;for(int c=0;c<6*M;c++)if(cnt[c]<4){int k=0;for(int i=0;i<wd;i++)k+=__builtin_popcountll(pool[i]&cell[(size_t)c*wd+i]);if(!k)return;if(k<bk)bk=k,bc=c;}
  U*nx=nxs[d];if(wd>160)nx=malloc(8*wd);for(int i=0;i<wd;i++){U z;while((z=pool[i]&cell[(size_t)bc*wd+i])){int b=__builtin_ctzll(z),x=i*64+b;pool[i]&=~(1ULL<<b);int r=rep+srep[x],bad=r>R;if(mlim>1){r+=ac[d][x];bad=r>R;}if(bad)continue;
      for(int c=0;c<6*M;c++)cnt[c]+=cc[(size_t)x*60+c];U*o=ok+(size_t)x*wd;for(int j=0;j<wd;j++)nx[j]=pool[j]&o[j];
      if(mlim>1){unsigned char*q=rp+(size_t)x*NC,*A=ac[d],*N_=ac[d+1];for(int j=0;j<NC;j++){int z=A[j]+q[j];N_[j]=z>255?255:z;}for(int j=0;j<wd;j++){U y=nx[j];while(y){int e=__builtin_ctzll(y);y&=y-1;if(r+srep[j*64+e]+N_[j*64+e]>R)nx[j]&=~(1ULL<<e);}}}
      /* drop orbits that would overfill a cell */
      for(int c=0;c<6*M;c++){int l=4-cnt[c];if(l<4&&cc[(size_t)x*60+c])for(int j=0;j<wd;j++){U y=nx[j]&cell[(size_t)c*wd+j];if(!l)nx[j]&=~y;else while(y){int e=__builtin_ctzll(y);y&=y-1;if(cc[(size_t)(j*64+e)*60+c]>l)nx[j]&=~(1ULL<<e);}}}
      ch[d]=x;dfs(nx,d+1,r);for(int c=0;c<6*M;c++)cnt[c]-=cc[(size_t)x*60+c];if(nodes>lim){if(wd>160)free(nx);return;}}}if(wd>160)free(nx);}
static double est[41];static U*pp[42];
static void probe(void){double wt=1;memset(cnt,0,sizeof cnt);int d=0;for(;;){est[d]+=wt;if(d==need){sols++;return;}int bc=-1,bk=1<<30;U*pool=pp[d];
  for(int c=0;c<6*M;c++)if(cnt[c]<4){int k=0;U*q=cell+(size_t)c*wd;for(int i=0;i<wd;i++)k+=__builtin_popcountll(pool[i]&q[i]);if(k<4-cnt[c]&&h==1)return;if(!k)return;if(k<bk)bk=k,bc=c;}
  if(d==0)bk=1;int r=d?(int)(drand48()*bk):0,x=-1,s=0;U*q=cell+(size_t)bc*wd;for(int i=0;i<wd&&x<0;i++){U z=pool[i]&q[i];int k=__builtin_popcountll(z);if(s+k<=r){s+=k;pool[i]&=~q[i];continue;}while(s<r){z&=z-1;s++;}int b=__builtin_ctzll(z);x=i*64+b;pool[i]&=~q[i]|~((2ULL<<b)-1);}
  wt*=bk;for(int c=0;c<6*M;c++)cnt[c]+=cc[(size_t)x*60+c];U*o=ok+(size_t)x*wd;for(int j=0;j<wd;j++)pp[d+1][j]=pool[j]&o[j];
  if(d==0){}for(int c=0;c<6*M;c++)if(cnt[c]>=4&&cc[(size_t)x*60+c]){U*l=cell+(size_t)c*wd;for(int j=0;j<wd;j++)pp[d+1][j]&=~l[j];}d++;}}
int main(int c,char**v){M=atoi(v[1]);cap=atoi(v[2]);lim=atol(v[4]);R=c>5?atoi(v[5]):0;mlim=M<7?2:1;FILE*f=fopen(v[3],"r");while(fscanf(f,"%d",&rv[h])==1){for(int i=0;i<M;i++)if(fscanf(f,"%d",&G[h][i])!=1)return 1;h++;}need=4*M/h;if(need*h!=4*M)return 2;
  int tot=1;for(int t=0;t<6;t++)tot*=M;w=malloc(6*160000);srep=malloc(160000);cc=calloc(160000,60);one=calloc(160000,1);long orb=0;
  for(int k=0;k<tot;k++){W a,q;int z=k,g[10]={0},o=1;for(int t=5;t>=0;t--){a[t]=z%M;z/=M;if(g[a[t]]++)o=0;}if(!o)continue;int rep=0;
    for(int j=1;j<h&&o;j++){img(j,a,q);int s=memcmp(q,a,6);if(s==0&&h==2){o=3;break;}if(s<=0){o=0;break;}int m,d;raw(a,q,&m,&d);if(m>mlim||abs(d)>cap)o=2;rep+=m>1?m-1:0;}
    if(!o)continue;orb++;if(o==2)continue;memset(cc+(size_t)NC*60,0,60);int big=0;one[NC]=o==3;for(int j=0;j<(o==3?1:h);j++){img(j,a,q);for(int t=0;t<6;t++)if(++cc[(size_t)NC*60+t*M+q[t]]>4)big=1;}if(big||rep*h/2>R)continue;srep[NC]=rep*h/2;memcpy(w[NC++],a,6);}
  wd=(NC+63)/64;ok=calloc((size_t)NC*wd,8);cell=calloc((size_t)6*M*wd,8);long e=0;for(int x=0;x<NC;x++){for(int k=0;k<6*M;k++)if(cc[(size_t)x*60+k])cell[(size_t)k*wd+x/64]|=1ULL<<(x%64);
    for(int y=0;y<x;y++){int r;if(cross(x,y,&r)&&r<=R){e++;ok[(size_t)x*wd+y/64]|=1ULL<<(y%64);ok[(size_t)y*wd+x/64]|=1ULL<<(x%64);}}}
  if(mlim>1){if(NC>8192)return 4;rp=calloc(NC,NC);ac=calloc(42,8192);for(int x=0;x<NC;x++)for(int y=0;y<x;y++){int r;if(cross(x,y,&r))rp[(size_t)x*NC+y]=rp[(size_t)y*NC+x]=r>255?255:r;}}
  U*p=malloc(8*wd);memset(p,0,8*wd);for(int x=0;x<NC;x++)p[x/64]|=1ULL<<(x%64);
  if(lim<0){for(int i=0;i<42;i++)pp[i]=malloc(8*wd);long N=-lim;for(long t=0;t<N;t++){memcpy(pp[0],p,8*wd);probe();}double T=0;for(int i=0;i<=need;i++){printf("%d:%.2g ",i,est[i]/N);T+=est[i]/N;}printf("total %.3g, compatible %.4f\n",T,2.0*e/NC/(NC-1));return 0;}
  if(c>6){ /* roots: one orbit from each class under the normaliser; earlier classes are removed from the pool */
    static int Nn[200000][11];int nn=0;FILE*q=fopen(v[6],"r");while(fscanf(q,"%d",&Nn[nn][10])==1){for(int i=0;i<M;i++)if(fscanf(q,"%d",&Nn[nn][i])!=1)return 1;nn++;}
    int*ix=malloc(sizeof(int)*tot);memset(ix,-1,sizeof(int)*tot);
    #define CODE(a_) ({int k_=0;for(int t_=0;t_<6;t_++)k_=k_*M+(a_)[t_];k_;})
    for(int x=0;x<NC;x++)for(int j=0;j<h;j++){W z;img(j,w[x],z);ix[CODE(z)]=x;}
    char*seen=calloc(NC,1);int roots=0,done=0,first=c>7?atoi(v[7]):0;long tl=lim;U*pp2=malloc(8*wd);
    for(int x=0;x<NC;x++){if(seen[x])continue;roots++;int*cl=malloc(sizeof(int)*nn),nc=0;for(int g=0;g<nn;g++){W z;for(int t=0;t<6;t++)z[t]=Nn[g][w[x][Nn[g][10]?5-t:t]];int y=ix[CODE(z)];if(y<0){printf("NOT A NORMALISER\n");return 3;}if(!seen[y]){seen[y]=1;cl[nc++]=y;}}
      if(roots>first){long n0=nodes;nodes=0;lim=tl;memset(cnt,0,sizeof cnt);for(int k=0;k<6*M;k++)cnt[k]=cc[(size_t)x*60+k];for(int j=0;j<wd;j++)pp2[j]=p[j]&ok[(size_t)x*wd+j];
        for(int k=0;k<6*M;k++)if(cnt[k]>=4)for(int j=0;j<wd;j++)pp2[j]&=~cell[(size_t)k*wd+j];
        ch[0]=x;if(mlim>1)for(int j=0;j<NC;j++)ac[1][j]=rp[(size_t)x*NC+j];if(srep[x]<=R)dfs(pp2,1,srep[x]);if(nodes<=lim)done++;nodes+=n0;}
      if(getenv("ONE")){printf("one root only: ");break;}
      for(int i=0;i<nc;i++)p[cl[i]/64]&=~(1ULL<<(cl[i]%64));free(cl);if(roots%20==0){fprintf(stderr,"%d roots %ld nodes deepest %d sol %ld\n",roots,nodes,deep,sols);}}
    printf("%s roots %d finished %d nodes %ld deepest %d solutions %ld\n",v[3],roots,done,nodes,deep,sols);return 0;}
  dfs(p,0,0);printf("%s h %d orbits %ld legal %d compatible %.4f need %d | nodes %ld deepest %d solutions %ld %s\n",v[3],h,orb,NC,NC>1?2.0*e/NC/(NC-1):0,need,nodes,deep,sols,nodes>lim?"STOPPED":"complete");}

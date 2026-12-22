/* 25 bowlers, 10 weeks, 0/6/4: complete search for a symmetry of order three acting on bowlers and weeks.
   Counting (README) forces: fixed bowler x=24, 8 three-cycles 3c+r; fixed weeks A1,A2 (7 trios, 1 four), B1,B2 (3 trios, 4 fours),
   base weeks A,B. x sits with whole cycle 0,1,2,3 in A1,A2,B1,B2 and in trios {x,4_0,5_0} in A, {x,6_0,7_0} in B (WLOG).
   Items: 100 couple orbits, 25+25 places in A,B, 8 cycles in each fixed week.
   usage: exh25z3 part parts [relax seed]   relax = number of random couple orbits not to care about (positive control) */
#include "cover.h"
static int pid[25][25],np;static Opt *F[6],T[60000];static int nF[6],nT;static int cnt[9];static long lev[8];static char rx[128];static int rlx;
static char *first;
static int base(int sl){return sl<2?100+25*sl:150+8*(sl-2);}
static void found(void){printf("SOLUTION");for(int i=0;i<nsel;i++){printf(" %d:",sel[i]->sl);for(int j=0;j<sel[i]->n;j++)printf("%d%s",sel[i]->p[j],j<sel[i]->n-1?",":"");}puts("");fflush(stdout);if(rlx&&sols>=20)exit(0);}
static int cp(M*m,int q){if(rx[q])return 1;if(has(m,q))return 0;set(m,q);return 1;}
static void add(Opt*L,int*n,int sl,int k,int*p){M m={{0,0,0}};
  for(int i=0;i<k;i++){int it=base(sl)+(sl<2?p[i]:p[i]/3);if(has(&m,it))return;set(&m,it);for(int j=0;j<i;j++)if(!cp(&m,pid[p[i]][p[j]]))return;}
  Opt*o=L+(*n)++;o->m=m;o->sl=sl;o->n=k;memcpy(o->p,p,k*4);}
static void whole(Opt*L,int*n,int sl,int c,int x){M m={{0,0,0}};set(&m,base(sl)+c);cp(&m,pid[3*c][3*c+1]);if(x)cp(&m,pid[24][3*c]);Opt*o=L+(*n)++;o->m=m;o->sl=sl;o->n=3+x;int p[4]={3*c,3*c+1,3*c+2,24};memcpy(o->p,p,16);}
static int nx(int*p,int k,int hi){int i=k-1;while(i>=0&&p[i]==hi-k+i)i--;if(i<0)return 0;p[i]++;for(i++;i<k;i++)p[i]=p[i-1]+1;return 1;}
static int bump(const Opt*o,int d){int ok=1;for(int j=0;j<4;j++)if((cnt[o->p[j]/3]+=d)>4)ok=0;return ok;}
static int prep(const Opt*o,const Opt**L,int n,const Opt**K){int m=0;for(int j=0;j<n;j++)if(!hit(&L[j]->m,&o->m))K[m++]=L[j];return m;}
static void four(int d,M U,const Opt**L,int n,const Opt**R,int r){ /* d fours of B still to place */
  if(!d){leaves++;for(int t=0;t<8;t++)if(cnt[t]!=4)return;trio(U,R,r);return;}
  const Opt**K=malloc((n+r+2)*sizeof*K),**Q=K+n+1;
  for(int i=0;i<n;i++){if(bump(L[i],1)){int m=prep(L[i],L+i+1,n-i-1,K);if(m>=d-1){int q=prep(L[i],R,r,Q);sel[nsel++]=L[i];four(d-1,orr(U,L[i]->m),K,m,Q,q);nsel--;}}bump(L[i],-1);}
  free(K);}
/* index of a transversal four orbit in the fixed weeks */
static int tid[25][25][25][25];
static int img(const Opt*o,int*pm,int inv,int*rot){int q[4];for(int i=0;i<4;i++){int c=o->p[i]/3,r=o->p[i]%3;if(inv)r=(3-r)%3;q[i]=pm[c]*3+(r+rot[c])%3;}
  for(int i=1;i<4;i++)for(int j=i;j&&q[j]<q[j-1];j--){int t=q[j];q[j]=q[j-1];q[j-1]=t;}int s=q[0]%3;for(int i=0;i<4;i++)q[i]=q[i]/3*3+(q[i]%3+3-s)%3;return tid[q[0]][q[1]][q[2]][q[3]];}
int main(int c,char**v){int part=atoi(v[1]),parts=atoi(v[2]);rlx=c>3?atoi(v[3]):0;srand(c>4?atoi(v[4]):1);
  memset(pid,-1,sizeof pid);for(int a=0;a<25;a++)for(int b=0;b<a;b++)if(pid[a][b]<0){int x=a,y=b;for(int i=0;i<3;i++){pid[x][y]=pid[y][x]=np;if(x<24)x=x/3*3+(x+1)%3;y=y/3*3+(y+1)%3;}np++;}
  for(int i=0;i<rlx;){int q=rand()%np;if(!rx[q])rx[q]=1,i++;}
  NI=182;for(int i=0;i<182;i++)if(i>=100||!rx[i])set(&ALL,i);
  for(int s=0;s<6;s++)F[s]=malloc(12000*sizeof(Opt));
  int p[4];
  for(int s=0;s<6;s++){for(int i=0;i<3;i++)p[i]=i;do{if(s<2||p[0]<3)add(T,&nT,s,3,p);}while(nx(p,3,24));if(s>1)for(int k=0;k<8;k++)whole(T,&nT,s,k,0);}
  for(int i=0;i<4;i++)p[i]=i;do add(F[0],nF,0,4,p);while(nx(p,4,24));
  /* fixed-week trios and fours are orbits: name each by the member whose lowest cycle has residue 0 */
  int k=0;for(int i=0;i<nT;i++)if(T[i].sl<2||(T[i].p[0]%3==0))T[k++]=T[i];nT=k;
  k=0;{int q=nT;nT=0;for(int i=0;i<q;i++)nT++;}
  for(int a=0;a<24;a+=3)for(int b=a+3;b<24;b++)for(int d=(b/3+1)*3;d<24;d++){int t[3]={a,b,d};if(a>=3)for(int s=2;s<6;s++)add(T,&nT,s,3,t);
    for(int e=(d/3+1)*3;e<24;e++){int f[4]={a,b,d,e};tid[a][b][d][e]=k++;for(int s=4;s<6;s++){int w=nF[s];nF[s]++;Opt*o=F[s]+w;int z=0;Opt tmp;add(&tmp,&z,s,4,f);*o=tmp;o->n=z?4:0;}}}
  /* base week B: fours */
  for(int i=0;i<4;i++)p[i]=i;do add(F[1],nF+1,1,4,p);while(nx(p,4,24));
  printf("orbits %d, fours A %d B %d fixed %d, trios %d\n",np,nF[0],nF[1],k,nT);
  static Opt fx[6];static int nfx;for(int i=0;i<4;i++)whole(fx,&nfx,2+i,i,1);{int a[3]={12,15,24},b[3]={18,21,24};add(fx,&nfx,0,3,a);add(fx,&nfx,1,3,b);}
  M U={{0,0,0}};for(int i=0;i<nfx;i++){if(hit(&U,&fx[i].m)){puts("clash");return 1;}U=orr(U,fx[i].m);sel[nsel++]=fx+i;}printf("placed %d\n",nfx);
  int n4=k;char*sn=calloc(n4*n4,1);int cls=0,rep[5000][2],sz[5000];
  for(int a=0;a<n4;a++)for(int b=0;b<n4;b++){const Opt*A=F[4]+a,*B=F[5]+b;if(!A->n||!B->n||sn[a*n4+b]||hit(&A->m,&U)||hit(&B->m,&U)||hit(&A->m,&B->m))continue;int z=0;
    if(rlx){rep[cls][0]=a;rep[cls][1]=b;if(++cls==5000)goto go;continue;} /* the control breaks the symmetry, so no classes */
    for(int g=0;g<32;g++){int pm[8]={0,1,2,3,4,5,6,7};if(g&1){pm[0]=1;pm[1]=0;}if(g&2){pm[2]=3;pm[3]=2;}if(g&4){pm[4]=5;pm[5]=4;}if(g&8){pm[6]=7;pm[7]=6;}
      for(int r=0;r<729;r++){int x=r,R[8];for(int i=0;i<4;i++){R[i]=x%3;x/=3;}R[4]=R[5]=x%3;R[6]=R[7]=x/3;int i=img(A,pm,g>>4,R),j=img(B,pm,g>>4,R);if(g&2){int t=i;i=j;j=t;}if(!sn[i*n4+j]){sn[i*n4+j]=1;z++;}}}
    rep[cls][0]=a;rep[cls][1]=b;sz[cls++]=z;}
  go:{long tt=0;for(int i=0;i<cls;i++)tt+=sz[i];printf("classes of the fours in B1 and B2: %d (%ld raw)\n",cls,tt);fflush(stdout);}
  const Opt**L=malloc(9*12000*sizeof*L),**R=malloc(2*60000*sizeof*R),**L2=L+12000,**LA=L+24000,**R2=R+60000,**LB=L+36000;
  for(int i=part;i<cls;i+=parts){const Opt*A=F[4]+rep[i][0],*B=F[5]+rep[i][1];M V=orr(orr(U,A->m),B->m);memset(cnt,0,sizeof cnt);for(int j=0;j<4;j++)cnt[j]=1;bump(A,1);bump(B,1);
    int nb=0,na=0,r=0;for(int j=0;j<nF[1];j++)if(!hit(&F[1][j].m,&V))LB[nb++]=F[1]+j;for(int j=0;j<nF[0];j++)if(!hit(&F[0][j].m,&V))LA[na++]=F[0]+j;for(int j=0;j<nT;j++)if(!hit(&T[j].m,&V))R[r++]=T+j;
    sel[nsel++]=A;sel[nsel++]=B;
    for(int a=0;a<na;a++){if(bump(LA[a],1)){int m=prep(LA[a],LB,nb,L2),q=prep(LA[a],R,r,R2);sel[nsel++]=LA[a];four(4,orr(V,LA[a]->m),L2,m,R2,q);nsel--;}bump(LA[a],-1);}
    nsel-=2;printf("class %d of %d: lists %d %d %d, four-sets %ld, trio nodes %ld, deepest %d, solutions %ld\n",i,cls,na,nb,r,leaves,nodes,deepest,sols);fflush(stdout);}
  printf("DONE part %d/%d solutions %ld\n",part,parts,sols);}

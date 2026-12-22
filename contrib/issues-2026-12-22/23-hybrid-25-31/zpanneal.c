/* Annealing on orbits: a symmetry of prime order p (2 or 3) on bowlers and weeks together. Weeks have only trios and fours.
   usage: zpanneal layoutfile seed seconds T0 T1 steps(millions) W out [only-layout]
   layout file: "p v f fours" (fours = four-weeks per bowler), then one line per layout: name, then weeks separated by "/":
     B a b        base week of a trios and b fours, developed into p weeks
     F cells...   fixed week. cell = T3 or T4 (p images of a block of single cycles), or Wk_j (one block of k whole cycles and j fixed bowlers); "*n" repeats.
   A layout is picked at random for each run. Cost = sum over couple orbits (times covered-1)^2 + W*|fours-target|. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>
static uint64_t s[2];static inline uint64_t rn(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline int ri(int n){return (int)((rn()>>32)*(uint64_t)n>>32);}static inline double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
#define V 40
static uint8_t q8[V][V];static float LG[65536];static long acc,mvs;
static int p,v,f,D,cy,np,pid[V][V],pur[V],cnt[900],d4[V],W,cost;
typedef struct{int kind,n,sz,m[4];}Cell; /* kind 0 base, 1 T, 2 W; n tokens, sz bowlers in the block */
typedef struct{int fix,nc;Cell c[14];}Wk;
static char name[60][24];static Wk L[60][12],K[12];static int nw[60],nl;
static inline int sh(int a,int k){return a<cy*p?a/p*p+(a%p+k)%p:a;}static inline int orb(int a){return a<cy*p?a/p:cy+a-cy*p;}
static inline void bump(int k,int d){int c=cnt[k];cnt[k]=c+d;cost+=d*(2*(c-1)+d);}
static inline void deg(int o,int d){int a=d4[o]-D;d4[o]+=d;cost+=W*(abs(a+d)-abs(a));}
/* token a joins (g=1) or leaves (g=-1) cell C, whose other tokens are all except slot i */
static inline void tok(Cell*C,int i,int a,int g){int o=orb(a);
  if(C->sz==4)deg(o,g*(C->kind==0&&a>=cy*p?p:1));
  for(int j=0;j<C->n;j++)if(j!=i){int b=C->m[j];
    if(C->kind==0&&p==2&&a<cy*2&&b==(a^1)){bump(pid[a][b],2*g);continue;}
    bump(pid[a][b],g);if(C->kind==2&&a<cy*p&&b<cy*p)bump(pid[a][sh(b,1)],g);}
  if(C->kind==2&&a<cy*p)bump(pur[o],g);}
/* swap a (slot i of C) with b (slot j of E) in a base week, order three: about 12 table look-ups; undone if refused */
static inline int fast(Cell*C,int i,Cell*E,int j,float thr){int a=C->m[i],b=E->m[j],d=0;const uint8_t*A=q8[a],*B=q8[b];int*n=cnt;
#define DEC(o) {int c_=n[o]--;d+=3-2*c_;}
#define INC(o) {int c_=n[o]++;d+=2*c_-1;}
  for(int t=0;t<C->n;t++)if(t!=i){int c=C->m[t];DEC(A[c]);INC(B[c]);}
  for(int t=0;t<E->n;t++)if(t!=j){int c=E->m[t];DEC(B[c]);INC(A[c]);}
  int oa=-1,ob=0,ga=0,gb=0;if(C->sz!=E->sz){oa=orb(a);ob=orb(b);int s4=C->sz==4?-1:1;ga=s4*(a>=cy*p?p:1);gb=-s4*(b>=cy*p?p:1);int x=d4[oa]-D;d+=W*(abs(x+ga)-abs(x));d4[oa]+=ga;x=d4[ob]-D;d+=W*(abs(x+gb)-abs(x));d4[ob]+=gb;}
  if(d<=thr){C->m[i]=b;E->m[j]=a;cost+=d;return 1;}
  if(oa>=0){d4[oa]-=ga;d4[ob]-=gb;}
  for(int t=0;t<C->n;t++)if(t!=i){int c=C->m[t];n[A[c]]++;n[B[c]]--;}
  for(int t=0;t<E->n;t++)if(t!=j){int c=E->m[t];n[B[c]]++;n[A[c]]--;}
  return 0;}
int main(int c,char**A){for(int i=0;i<65536;i++)LG[i]=-logf((i+.5f)/65536);FILE*fp=fopen(A[1],"r");char ln[1000];fgets(ln,1000,fp);sscanf(ln,"%d%d%d%d",&p,&v,&f,&D);cy=(v-f)/p;
  while(fgets(ln,1000,fp)){char*t=strtok(ln," \n");if(!t||*t=='#')continue;strcpy(name[nl],t);int w=-1,mode=0,q=0,a=0;
    while((t=strtok(0," \n"))){if(*t=='/')continue;if(*t=='B'){w++;mode=1;q=0;L[nl][w].fix=0;continue;}if(*t=='F'){w++;mode=2;L[nl][w].fix=1;continue;}Wk*k=&L[nl][w];
      if(mode==1){int n=atoi(t);for(int i=0;i<n;i++)k->c[k->nc++]=(Cell){0,3+q,3+q,{0}};q++;}
      else{int r=strchr(t,'*')?atoi(strchr(t,'*')+1):1;for(int i=0;i<r;i++){if(*t=='T')k->c[k->nc++]=(Cell){1,t[1]-'0',t[1]-'0',{0}};else{int kk=t[1]-'0',j=t[3]-'0';k->c[k->nc++]=(Cell){2,kk+j,kk*p+j,{kk,j}};}}}}
    (void)a;nw[nl++]=w+1;}
  s[0]=atoi(A[2])*0x9E3779B97F4A7C15ULL+1;s[1]=atoi(A[2])*0xD1B54A32D192ED03ULL+7;for(int i=0;i<50;i++)rn();
  double lim=atof(A[3]),T0=atof(A[4]),T1=atof(A[5]);long N=atof(A[6])*1e6;W=atoi(A[7]);int only=c>9?atoi(A[9]):-1;
  memset(pid,-1,sizeof pid);for(int a=0;a<v;a++)for(int b=0;b<a;b++)if(pid[a][b]<0){for(int i=0;i<p;i++)pid[sh(a,i)][sh(b,i)]=pid[sh(b,i)][sh(a,i)]=np;np++;}for(int a=0;a<v;a++)for(int b=0;b<v;b++)q8[a][b]=pid[a][b];for(int i=0;i<cy;i++)pur[i]=pid[p*i][p*i+1];
  time_t t0=time(0);static int h[60][100];int runs=0;static double sum[60];static int rn_[60];
  while(time(0)-t0<lim){int l=only>=0?only:ri(nl);memcpy(K,L[l],sizeof K);memset(cnt,0,sizeof cnt);memset(d4,0,sizeof d4);cost=np+W*D*(cy+f);
    for(int w=0;w<nw[l];w++){int P[V],n=0,X[V],x=0;Wk*k=K+w;for(int i=0;i<(k->fix?cy:v);i++)P[n++]=k->fix?p*i+ri(p):i;for(int i=0;i<f;i++)X[x++]=cy*p+i;
      for(int i=n-1;i>0;i--){int j=ri(i+1),t=P[i];P[i]=P[j];P[j]=t;}for(int i=x-1;i>0;i--){int j=ri(i+1),t=X[i];X[i]=X[j];X[j]=t;}
      for(int j=0;j<k->nc;j++){Cell*C=k->c+j;int m=C->n,kk=C->kind==2?C->m[0]:m;C->n=0;for(int i=0;i<m;i++){int a=i<kk?P[--n]:X[--x];if(n<0||x<0){printf("layout %s week %d wrong\n",name[l],w);return 1;}tok(C,-1,a,1);C->m[C->n++]=a;}}
      if(n||(k->fix&&x)){printf("layout %s week %d: %d %d left\n",name[l],w,n,x);return 1;}}
    double T=T0,al=pow(T1/T0,1.0/(N/1000));int rb=cost;int cum[12],nt=0;
    for(int w=0;w<nw[l];w++){nt+=K[w].fix?1:3;cum[w]=nt;}
    for(long it=0;it<N;it++){if(it%1000==0)T*=al;int w=0,r=ri(nt);while(cum[w]<=r)w++;Wk*k=K+w;Cell*C=k->c+ri(k->nc);int i=ri(C->n),a=C->m[i],old=cost;
      if(C->kind==1&&ri(3)==0){int b=sh(a,1+(p>2?ri(p-1):0));tok(C,i,a,-1);tok(C,i,b,1);if(cost>old&&rd()>=exp((old-cost)/T)){tok(C,i,b,-1);tok(C,i,a,1);}else C->m[i]=b;}
      else{Cell*E=k->c+ri(k->nc);if(E==C)continue;int j=ri(E->n);mvs++;if(!k->fix&&p==3){if(!fast(C,i,E,j,T*LG[rn()&65535]))continue;acc++;if(cost<rb){rb=cost;if(!cost)break;}continue;}int b=E->m[j];if(k->fix&&(a>=cy*p)!=(b>=cy*p))continue;
        int a2=a,b2=b;if(k->fix&&a<cy*p){a2=sh(a,ri(p));b2=sh(b,ri(p));}
        tok(C,i,a,-1);tok(E,j,b,-1);tok(C,i,b2,1);tok(E,j,a2,1);
        if(cost>old&&rd()>=exp((old-cost)/T)){tok(C,i,b2,-1);tok(E,j,a2,-1);tok(C,i,a,1);tok(E,j,b,1);}else{C->m[i]=b2;E->m[j]=a2;}}
      if(cost<rb){rb=cost;if(!cost)break;}}
    runs++;h[l][rb<99?rb:99]++;sum[l]+=rb;rn_[l]++;
    if(runs%10==0||!rb){printf("== seed %s runs %d %lds, %.1fM moves/s, accepted %.4f\n",A[2],runs,(long)(time(0)-t0),mvs/1e6/(time(0)-t0+.01),acc/(double)mvs);for(int q=0;q<nl;q++)if(rn_[q]){printf("%-6s n %d mean %.1f:",name[q],rn_[q],sum[q]/rn_[q]);for(int i=0,z=0;i<100&&z<6;i++)if(h[q][i])printf(" %d:%d",i,h[q][i]),z++;puts("");}fflush(stdout);}
    if(!cost){FILE*o=fopen(A[8],"w");fprintf(o,"%d %d %d %s\n",p,v,f,name[l]);for(int w=0;w<nw[l];w++){fprintf(o,"%c",K[w].fix?'F':'B');for(int j=0;j<K[w].nc;j++){Cell*C=K[w].c+j;fprintf(o," %c:",C->kind==0?'B':C->kind==1?'T':'W');for(int i=0;i<C->n;i++)fprintf(o,"%d%s",C->m[i],i<C->n-1?",":"");}fprintf(o,"\n");}fclose(o);puts("FOUND");return 0;}}
  return 1;}

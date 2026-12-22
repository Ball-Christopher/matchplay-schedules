// Z5 draw = one orbit of five blocks + six fixed blocks (each: one foursome per track, classes split 4/4).
// Random walk over orbit blocks with no repeated couple orbit and room for all lanes; each is extended
// by a complete DFS over the six fixed blocks (track 0, then track 1 with the complementary class sets).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <time.h>
typedef uint64_t u64;
static u64 s[2];
static inline u64 rnd(void){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static int idx[40][40],sh[40][5],NF=6;static int op[156][10];static u64 cls[8];
static int pt[40];static long nodes,lim,t0sol,deep[16];
typedef struct{u64 a[40];}Adj;
static u64 need[2];static int cap[8];static int grp[2][8][4],sets[8];static int found;
static int lack;static int score(int*w){lack=0;uint8_t c[156]={0};int e=0;*w=0;u64 cv[2]={0,0};
 for(int k=0;k<10;k++){int*g=pt+4*k;for(int i=0;i<4;i++){cv[k/5]|=1ull<<sh[g[i]][(5-k%5)%5];for(int j=0;j<i;j++){int x=idx[g[i]][g[j]];if(c[x]++)e+=1;else if(g[i]/5==g[j]/5)++*w;}}}
 for(int i=0;i<8;i++){int d=__builtin_popcountll(cv[0]&cls[i])+__builtin_popcountll(cv[1]&cls[i]);if(d<4)e+=4-d;}
 for(int t=0;t<2;t++){int d=__builtin_popcountll(cv[t]);if(d<44-4*NF-4)e+=44-4*NF-4-d;need[t]=((1ull<<40)-1)&~cv[t];lack+=20-d;}
 return e;}
static inline void kill_orbit(Adj*A,int o){int*e=op[o];for(int i=0;i<10;i+=2){A->a[e[i]]&=~(1ull<<e[i+1]);A->a[e[i+1]]&=~(1ull<<e[i]);}}
static void output(void){printf("SOL");for(int i=0;i<40;i++)printf(" %d",pt[i]);for(int f=0;f<NF;f++){for(int i=0;i<4;i++)printf(" %d",grp[0][f][i]);
  int st=255^sets[f];for(int g=0;g<NF;g++){int m=0;for(int i=0;i<4;i++)m|=1<<(grp[1][g][i]/5);if(m==st){for(int i=0;i<4;i++)printf(" %d",grp[1][g][i]);grp[1][g][0]=grp[1][g][1]=grp[1][g][2]=grp[1][g][3]=0;break;}}}puts("");fflush(stdout);}
static void dfs(int t,int k,const Adj*A,u64 U,int ex,int used,const int*cp){
 if(found||++nodes>lim)return;deep[t*8+k]++;
 if(k==NF){if(U)return;if(t==0){t0sol++;dfs(1,0,A,need[1],4*NF-__builtin_popcountll(need[1]),0,cp);}else{found=1;output();}return;}
 if(!U){return;} // extras are counted so U empties only at the end unless ex>=4
 int bp=-1,bn=99;for(u64 m=U;m;m&=m-1){int p=__builtin_ctzll(m);int n=__builtin_popcountll(A->a[p]&U);if(n+ex<3)return;if(n<bn){bn=n;bp=p;}}
 int cp0=bp/5;u64 al=A->a[bp];
 if(t==0){if(!cp[cp0])return;for(int c=0;c<8;c++)if(!cp[c])al&=~cls[c];}
 else{int m=0;for(int f=0;f<NF;f++)if(!(used>>f&1)&&(~sets[f]>>cp0&1))m|=255^sets[f];for(int c=0;c<8;c++)if(!(m>>c&1))al&=~cls[c];}
 if(!ex)al&=U;
 for(u64 m1=al;m1;m1&=m1-1){int a=__builtin_ctzll(m1);int e1=ex-!(U>>a&1);if(e1<0)continue;u64 r=(m1&(m1-1))&A->a[a];if(!e1)r&=U;
  for(u64 m2=r;m2;m2&=m2-1){int b=__builtin_ctzll(m2);int e2=e1-!(U>>b&1);if(e2<0)continue;u64 r2=(m2&(m2-1))&A->a[b];if(!e2)r2&=U;
   for(u64 m3=r2;m3;m3&=m3-1){int c=__builtin_ctzll(m3);int e3=e2-!(U>>c&1);if(e3<0)continue;
    int S=1<<cp0|1<<(a/5)|1<<(b/5)|1<<(c/5),us=used;
    if(t){int f;for(f=0;f<NF;f++)if(!(us>>f&1)&&(255^sets[f])==S)break;if(f==NF)continue;us|=1<<f;}
    // the six couples must lie in six different orbits: classes differ, so they do
    Adj N=*A;kill_orbit(&N,idx[bp][a]);kill_orbit(&N,idx[bp][b]);kill_orbit(&N,idx[bp][c]);kill_orbit(&N,idx[a][b]);kill_orbit(&N,idx[a][c]);kill_orbit(&N,idx[b][c]);
    int nc[8];memcpy(nc,cp,sizeof nc);if(!t){nc[cp0]--;nc[a/5]--;nc[b/5]--;nc[c/5]--;sets[k]=S;}
    int*g=grp[t][k];g[0]=bp;g[1]=a;g[2]=b;g[3]=c;
    dfs(t,k+1,&N,U&~(1ull<<bp|1ull<<a|1ull<<b|1ull<<c),e3,us,nc);if(found||nodes>lim)return;}}}
}
int main(int c,char**v){int seed=atoi(v[1]);double secs=atof(v[2]);double T=atof(v[3]),mu=atof(v[4]);int wmin=atoi(v[5]);lim=atof(v[6]);int gap=atoi(v[7]);if(c>8)NF=atoi(v[8]);int want=c>9?atoi(v[9]):1;
 s[0]=seed*0x9E3779B97F4A7C15ull+1;s[1]=seed^0xD1B54A32D192ED03ull;for(int i=0;i<50;i++)rnd();
 int m=0;memset(idx,-1,sizeof idx);for(int i=0;i<8;i++)cls[i]=31ull<<5*i;
 for(int a=0;a<40;a++)for(int j=0;j<5;j++)sh[a][j]=a/5*5+(a+j)%5;
 for(int a=0;a<40;a++)for(int b=0;b<40;b++)if(a!=b&&idx[a][b]<0){for(int j=0;j<5;j++){op[m][2*j]=sh[a][j];op[m][2*j+1]=sh[b][j];idx[sh[a][j]][sh[b][j]]=idx[sh[b][j]][sh[a][j]]=m;}m++;}
 for(int i=0;i<40;i++)pt[i]=i;for(int i=39;i;i--){int j=rnd()%(i+1),t=pt[i];pt[i]=pt[j];pt[j]=t;}
 int w,E=score(&w);double nu=getenv("NU")?atof(getenv("NU")):0;int lmax=getenv("LM")?atoi(getenv("LM")):8;double cur=E-mu*w+nu*lack;long tried=0,cut=0,tot=0,since=0,mvs=0,wh[17]={0};time_t st=time(0);int nf=0;
 while(nf<want){if((++mvs&1023)==0&&difftime(time(0),st)>=secs)break;
  int x=rnd()%40,y=rnd()%40;if(x/4==y/4)continue;int t=pt[x];pt[x]=pt[y];pt[y]=t;int w2,E2=score(&w2);double n=E2-mu*w2+nu*lack;
  if(n>cur&&(rnd()>>11)*0x1p-53>=exp((cur-n)/T)){pt[y]=pt[x];pt[x]=t;continue;}
  cur=n;E=E2;w=w2;since++;
  if(E||w<wmin||since<gap)continue;since=0;score(&w);if(lack>lmax)continue;
  Adj A;for(int p=0;p<40;p++)A.a[p]=((1ull<<40)-1)&~cls[p/5];
  for(int k=0;k<10;k++)for(int i=0;i<4;i++)for(int j=0;j<i;j++)kill_orbit(&A,idx[pt[4*k+i]][pt[4*k+j]]);
  int cp[8];for(int i=0;i<8;i++)cp[i]=NF-__builtin_popcountll(need[1]&cls[i]);
  tried++;wh[w]++;nodes=0;found=0;dfs(0,0,&A,need[0],4*NF-__builtin_popcountll(need[0]),0,cp);tot+=nodes;if(nodes>lim)cut++;nf+=found;}
 fprintf(stderr,"walk %ld orbit blocks tried %ld cut %ld found %d nodes %ld track0 solutions %ld time %.0f\nnodes by depth",mvs,tried,cut,nf,tot,t0sol,difftime(time(0),st));
 for(int i=0;i<16;i++)fprintf(stderr," %ld",deep[i]);fprintf(stderr,"\nw");for(int i=0;i<17;i++)fprintf(stderr," %ld",wh[i]);fprintf(stderr,"\n");}

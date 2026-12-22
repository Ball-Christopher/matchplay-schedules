/* Exact search for seasons of W weeks on n lane pairs, seen as v words of length W over n letters:
   letter c of a bowler's word is the lane pair in week c.
   Every word visits each lane pair floor(W/n) or ceil(W/n) times (exact lanes).  Two bowlers share a
   group once for every column where their words agree, so "everybody meets" = every two words agree somewhere.
   Seats: size[c][s] bowlers on lane pair s in week c.
   usage: words W n sizes(e.g. 4444,4444,...) maxmiss mode maxprint [part parts]
     mode 0: fix the first word only (all words equivalent when every size is equal; otherwise
             nothing is fixed and the first cell is branched on)
     mode k>=2: fix two words agreeing in >= k columns, one pair per orbit (equal sizes only)
   Words are taken as distinct.  Two bowlers with one word would meet W times, which 16 in 6 has no room for
   (5 spare meetings each against 3 plus one per miss).  Elsewhere set COPIES=2 (mode 0 or PLANT).
   PLANT=w1,w2,... fixes those words and searches for the rest.
     WITHIN=w1,w2,... (mode -1, control): only starts made of these words
     mode -1: fix two couples who never meet (needs maxmiss >= 2)
     OFF=1..3 (with maxmiss 0): instead, exactly that many bowlers off lane balance
   maxmiss couples may never meet.  Reports nodes and solutions found. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MW 4096
static int W,n,v,miss,maxp,nw,part=0,parts=1; static signed char w[MW][8]; static unsigned char ag[MW][MW];
static int need[8][8],sz[8][8],ch[32],nc; static long long nodes,sols; static int slack[32],mis[32],totmis;
/* slack[i] = seats still to be shared by chosen word i, minus bowlers still to come = spare meetings
   (>= 0 when nobody is missed; a miss gives one more). */
static void out(void){printf("SOL");for(int i=0;i<nc;i++){printf(" ");for(int c=0;c<W;c++)printf("%d",w[ch[i]][c]);}printf("\n");fflush(stdout);}
static long long top=0;static int copies=1;static unsigned char ty[MW][MW];static int curty=0; /* pair orbits done earlier are forbidden */
static void dfs(int*cand,int m,int depth0){
  nodes++;
  if(nc==v){sols++;if(sols<=maxp)out();return;}
  int cnt[8][8];memset(cnt,0,sizeof cnt);
  for(int i=0;i<m;i++)for(int c=0;c<W;c++)cnt[c][(int)w[cand[i]][c]]++;
  int bc=-1,bs=-1,b=1<<30;
  for(int c=0;c<W;c++)for(int s=0;s<n;s++)if(need[c][s]){if(cnt[c][s]<need[c][s])return;
    int k=cnt[c][s]-need[c][s];if(k<b){b=k;bc=c;bs=s;}}
  int *cur=malloc(sizeof(int)*m),*nx=malloc(sizeof(int)*m);memcpy(cur,cand,sizeof(int)*m);int cm=m;
  int left=cnt[bc][bs];
  while(left>=need[bc][bs]){
    int p=-1;for(int i=0;i<cm;i++)if(w[cur[i]][bc]==bs){p=i;break;}
    int x=cur[p];memmove(cur+p,cur+p+1,sizeof(int)*(cm-p-1));cm--;left--;
    if(nc==depth0&&(top++%parts)!=part)continue;
    /* place x */
    int sl=0;for(int c=0;c<W;c++)sl+=sz[c][(int)w[x][c]]-1;sl-=v-1;
    int om=totmis,save[32],sm[32];memcpy(save,slack,sizeof save);memcpy(sm,mis,sizeof sm);
    mis[nc]=0;int ok=1;
    for(int i=0;i<nc;i++){int a=ag[x][ch[i]];slack[i]-=a-1;sl-=a-1;if(!a){totmis++;}}
    slack[nc]=sl;ch[nc++]=x;for(int c=0;c<W;c++)need[c][(int)w[x][c]]--;
    int r=miss-totmis;if(r<0)ok=0;
    for(int i=0;i<nc&&ok;i++)if(slack[i]+r<0)ok=0;
    if(ok){int k=0;
      for(int i=0;i<cm;i++){int y=cur[i],g=1,z=0,e=0;
        for(int c=0;c<W&&g;c++)if(!need[c][(int)w[y][c]])g=0;
        if(!g)continue;
        for(int c=0;c<W;c++)e+=sz[c][(int)w[y][c]]-1;e-=v-1;
        for(int j=0;j<nc&&g;j++){int a=ag[y][ch[j]];if(!a)z++;if(ty[y][ch[j]]<curty)g=0;if(z>r||a-1>slack[j]+r)g=0;e-=a-1;}
        if(g&&e+r-z>=0)nx[k++]=y;}
      if(k>=v-nc)dfs(nx,k,depth0);}
    for(int c=0;c<W;c++)need[c][(int)w[x][c]]++;nc--;totmis=om;memcpy(slack,save,sizeof save);memcpy(mis,sm,sizeof sm);
  }
  free(cur);free(nx);}
static void force(int x){int sl=0;for(int c=0;c<W;c++)sl+=sz[c][(int)w[x][c]]-1;sl-=v-1;
  for(int i=0;i<nc;i++){int a=ag[x][ch[i]];slack[i]-=a-1;sl-=a-1;if(!a)totmis++;}
  slack[nc]=sl;ch[nc++]=x;for(int c=0;c<W;c++)need[c][(int)w[x][c]]--;}
static int filt(int*c0){int k=0,r=miss-totmis;for(int y=0;y<nw;y++){int g=1,z=0;for(int j=0;j<nc;j++)if(ch[j]==y)g=0;
    for(int c=0;c<W;c++)if(!need[c][(int)w[y][c]])g=0;
    int e=0;for(int c=0;c<W;c++)e+=sz[c][(int)w[y][c]]-1;e-=v-1;
    for(int j=0;j<nc;j++){int a=ag[y][ch[j]];if(!a)z++;if(ty[y][ch[j]]<curty)g=0;if(z>r||a-1>slack[j]+r)g=0;e-=a-1;}
    if(g&&e+r-z>=0)c0[k++]=y;}return k;}
int perm[720][8],np;static void gp(int*p,int k,int N,int(*o)[8],int*cnt){if(k==N){memcpy(o[(*cnt)++],p,32);return;}
  for(int i=k;i<N;i++){int t=p[k];p[k]=p[i];p[i]=t;gp(p,k+1,N,o,cnt);t=p[k];p[k]=p[i];p[i]=t;}}
static int code(signed char*x){int r=0;for(int c=0;c<W;c++)r=r*n+x[c];return r;}
int main(int ac,char**a){W=atoi(a[1]);n=atoi(a[2]);char*p=strdup(a[3]);int R=0;for(char*t=strtok(p,",");t;t=strtok(0,",")){int s=0;for(int i=0;t[i];i++)s+=sz[R][i]=t[i]-'0';if(R&&s!=v)return 2;v=s;R++;}
  if(R!=W)return 2;miss=atoi(a[4]);int mode=atoi(a[5]);maxp=atoi(a[6]);if(ac>8){part=atoi(a[7]);parts=atoi(a[8]);}
  if(getenv("COPIES")&&!mode)copies=atoi(getenv("COPIES"));memcpy(need,sz,sizeof sz);int lo=W/n,hi=(W+n-1)/n,T=1;for(int i=0;i<W;i++)T*=n;static int idx[1<<20];
  for(int t=0;t<T;t++){int q=t,c[8]={0},ok=1;signed char x[8];for(int i=W-1;i>=0;i--){x[i]=q%n;q/=n;c[(int)x[i]]++;}for(int s=0;s<n;s++)if(c[s]<lo||c[s]>hi)ok=0;idx[t]=-1;if(ok){idx[t]=nw;for(int k=0;k<copies;k++)memcpy(w[nw++],x,8);}}
  for(int i=0;i<nw;i++)for(int j=0;j<nw;j++)for(int c=0;c<W;c++)ag[i][j]+=w[i][c]==w[j][c];
  printf("%d words, %d bowlers\n",nw,v);
  memset(ty,255,sizeof ty);int*c0=malloc(sizeof(int)*nw);int eq=1;for(int c=0;c<W;c++)for(int s=0;s<n;s++)if(sz[c][s]!=sz[0][0])eq=0;
  if(getenv("PLANT")){for(char*t=strtok(strdup(getenv("PLANT")),",");t;t=strtok(0,",")){int i=0;for(;i<nw;i++){int g=1;for(int c=0;c<W;c++)g&=w[i][c]==t[c]-'0';for(int j=0;j<nc;j++)if(ch[j]==i)g=0;if(g)break;}if(i==nw)return 5;force(i);}
    int k=filt(c0);dfs(c0,k,nc);printf("planted %d: nodes %lld solutions %lld\n",nc,nodes,sols);return 0;}
  if(!eq){if(mode)return 3;int k=filt(c0);dfs(c0,k,0);printf("nodes %lld solutions %lld\n",nodes,sols);return 0;}
  if(!mode){force(0);int k=filt(c0);dfs(c0,k,1);printf("nodes %lld solutions %lld\n",nodes,sols);return 0;}
  if(getenv("OFF")){ /* exactly OFF bowlers off lane balance, everybody else exact, nobody missed: their words are
       fixed first, the first up to symmetry, the second up to the symmetries keeping the first; types ascending */
    int K=atoi(getenv("OFF")),nx=nw,q[8];for(int i=0;i<8;i++)q[i]=i;static int cp[5040][8],sp[720][8];int a1=0,b1=0;gp(q,0,W,cp,&a1);gp(q,0,n,sp,&b1);
    for(int t=0;t<T;t++)if(idx[t]<0){int z=t;for(int i=W-1;i>=0;i--){w[nw][i]=z%n;z/=n;}idx[t]=nw++;}
    for(int i=0;i<nw;i++)for(int j=0;j<nw;j++){ag[i][j]=0;for(int c=0;c<W;c++)ag[i][j]+=w[i][c]==w[j][c];}
    #define ACT(y,i,j,k) {signed char x[8];for(int c=0;c<W;c++)x[c]=sp[j][(int)w[y][cp[i][c]]];k=idx[code(x)];}
    int*typ=malloc(sizeof(int)*nw),nt=0;static int rep[99];for(int y=0;y<nw;y++)typ[y]=-1;
    for(int y=nx;y<nw;y++)if(typ[y]<0){for(int i=0;i<a1;i++)for(int j=0;j<b1;j++){int k;ACT(y,i,j,k);typ[k]=nt;}rep[nt++]=y;}
    int all=nw;long long starts=0;static int s1[20000][2];
    for(int o=0;o<nt;o++){int f=rep[o],ns1=0;long long n0=nodes,q0=starts,z0=sols;for(int i=0;i<a1;i++)for(int j=0;j<b1;j++){int k;ACT(f,i,j,k);if(k==f){s1[ns1][0]=i;s1[ns1++][1]=j;}}
      char*sn=calloc(all,1);
      for(int g=nx;g<(K>1?all:nx+1);g++){if(K>1){if(sn[g]||typ[g]<o)continue;for(int t=0;t<ns1;t++){int k;ACT(g,s1[t][0],s1[t][1],k);sn[k]=1;}if(!ag[f][g]||ag[f][g]>4)continue;}
        for(int h=nx;h<(K>2?all:nx+1);h++){if(K>2&&(typ[h]<typ[g]||(typ[h]==typ[g]&&typ[g]!=o&&h<=g)||!ag[f][h]||!ag[g][h]||ag[f][h]>4||ag[g][h]>4))continue;
          if((starts++)%parts!=part)continue;
          nc=0;totmis=0;memcpy(need,sz,sizeof sz);force(f);if(K>1)force(g);if(K>2)force(h);int ok=1;for(int i=0;i<nc;i++)if(slack[i]<0)ok=0;if(!ok)continue;
          nw=nx;int m=filt(c0=realloc(c0,sizeof(int)*all));nw=all;if(m>=v-nc)dfs(c0,m,99);}}
      free(sn);printf("off word ");for(int c=0;c<W;c++)printf("%d",w[f][c]);printf(" starts %lld nodes %lld solutions %lld\n",starts-q0,nodes-n0,sols-z0);fflush(stdout);}
    printf("off %d: nodes %lld solutions %lld\n",K,nodes,sols);return 0;}
  /* orbits of pairs (w0,y) under the stabiliser of word 0 in S_W x S_n */
  int q[8];for(int i=0;i<8;i++)q[i]=i;static int cp[5040][8],sp[720][8];int nc1=0,ns=0;gp(q,0,W,cp,&nc1);gp(q,0,n,sp,&ns);
  char*seen=calloc(nw,1);int orb=0;long long stab=0,tr=0;char*hit=calloc(nw,1);
  static int st[100000][2];
  for(int i=0;i<nc1;i++)for(int j=0;j<ns;j++){signed char x[8];for(int c=0;c<W;c++)x[c]=sp[j][(int)w[0][cp[i][c]]];int k=idx[code(x)];if(!hit[k]){hit[k]=1;tr++;}if(k==0){st[stab][0]=i;st[stab++][1]=j;}}
  printf("orbit of word 0: %lld of %d, stabiliser %lld\n",tr,nw,stab);if(tr!=nw)return 4;
  static int reps[MW],osz[MW],t0[MW];for(int y=0;y<nw;y++)t0[y]=255;
  for(int y=0;y<nw;y++)if(!seen[y]&&(mode<0?!ag[0][y]:ag[0][y]>=mode)){int os=0;for(int t=0;t<stab;t++){signed char x[8];for(int c=0;c<W;c++)x[c]=sp[st[t][1]][(int)w[y][cp[st[t][0]][c]]];int k=idx[code(x)];if(!seen[k]){seen[k]=1;t0[k]=orb;os++;}}reps[orb]=y;osz[orb++]=os;}
  /* type of any couple: carry the first word to word 0; take the smaller of the two directions */
  char*dn=calloc(nw,1);for(int i=0;i<nc1;i++)for(int j=0;j<ns;j++){int inv[8];for(int c=0;c<n;c++)inv[sp[j][c]]=c;int ci[8];for(int c=0;c<W;c++)ci[cp[i][c]]=c;
    signed char x[8];for(int c=0;c<W;c++)x[c]=sp[j][(int)w[0][cp[i][c]]];int k=idx[code(x)];if(dn[k])continue;dn[k]=1;
    for(int y=0;y<nw;y++){signed char z[8];for(int c=0;c<W;c++)z[c]=inv[(int)w[y][ci[c]]];ty[k][y]=t0[idx[code(z)]];}}
  for(int i=0;i<nw;i++)for(int k=0;k<i;k++){int a=ty[i][k],b=ty[k][i];ty[i][k]=ty[k][i]=a<b?a:b;}
  if(mode<0){ /* fix two couples who never meet (4 bowlers, or 3 when they share one); nobody else may miss,
                 beyond maxmiss-2.  Second couple's type >= the first's.  Stops at maxprint solutions. */
    char*within=0;if(getenv("WITHIN")){within=calloc(nw,1);for(char*t=strtok(strdup(getenv("WITHIN")),",");t;t=strtok(0,",")){signed char x[8];for(int c=0;c<W;c++)x[c]=t[c]-'0';within[idx[code(x)]]=1;}}
    long long starts=0;for(int o=0;o<orb;o++){if(ty[0][reps[o]]<o)continue;int y=reps[o];long long n0=nodes,q0=starts;
      for(int a=0;a<nw;a++)for(int b=a+1;b<nw;b++)if(!ag[a][b]&&ty[a][b]>=o){
        int sh=(a==0||a==y||b==0||b==y);if((a==0&&b==y)||(a==y&&b==0))continue;
        int f[4],k=0;f[k++]=0;f[k++]=y;if(a!=0&&a!=y)f[k++]=a;if(b!=0&&b!=y)f[k++]=b;
        int z=0,ok=1;for(int i=0;i<k;i++)for(int j=0;j<i;j++)z+=!ag[f[i]][f[j]];if(z>miss)continue;
        if(within){int g=1;for(int i=0;i<k;i++)g&=within[f[i]];if(!g)continue;}
        if((starts++)%parts!=part)continue;
        nc=0;totmis=0;memcpy(need,sz,sizeof sz);for(int i=0;i<k;i++)force(f[i]);
        for(int c=0;c<W;c++)for(int q2=0;q2<n;q2++)if(need[c][q2]<0)ok=0;
        for(int i=0;i<k;i++)if(slack[i]+miss-totmis<0)ok=0;
        (void)sh;if(!ok)continue;int m=filt(c0);if(m>=v-nc)dfs(c0,m,99);if(sols>=maxp)goto end;}
      printf("missing pair type %d: ",o);for(int c=0;c<W;c++)printf("%d",w[y][c]);printf(" orbit %d starts %lld nodes %lld solutions %lld\n",osz[o],starts-q0,nodes-n0,sols);fflush(stdout);}
    end:printf("nodes %lld solutions %lld\n",nodes,sols);return 0;}
  int one=getenv("ONLY")?atoi(getenv("ONLY")):-1;
  for(int o=0;o<orb;o++){int y=reps[o],os=osz[o];if(y==0||ty[0][y]<o){printf("pair %d: %s\n",o,y?"same as an earlier pair":"one word twice, no room");continue;}if(one>=0&&o!=one)continue;curty=o;
    long long n0=nodes,s0=sols;nc=0;totmis=0;memcpy(need,sz,sizeof sz);force(0);force(y);int k=0;
    if(slack[0]+miss>=0&&slack[1]+miss>=0){k=filt(c0);top=0;dfs(c0,k,2);}
    printf("pair %d: ",o);for(int c=0;c<W;c++)printf("%d",w[0][c]);printf(" ");for(int c=0;c<W;c++)printf("%d",w[y][c]);
    printf(" agree %d orbit %d candidates %d nodes %lld solutions %lld\n",ag[0][y],os,k,nodes-n0,sols-s0);fflush(stdout);}
  printf("nodes %lld solutions %lld\n",nodes,sols);return 0;}

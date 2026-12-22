// Lane-exact resolvable 2-(88,4,1).  Points Z_29 x {0,1,2} + infinity (id 29c+x, inf=87).
// Weeks W0+i, W0 fixed by H = <g>, g=7^k of order 7 in Z_29*: block {inf,0,0',0''} and three H-orbits of blocks.
// Lanes: 0 = fixed by H, 1+7t+k = track t, k -> k+1 under multiplication by g.
// usage: search88 seed seconds [moves per restart] [T start] [T end] [restarts per design]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <chrono>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;
int G=0,pw[7],cosetOf[29],rep4[4];
mt19937_64 R; inline unsigned rnd(unsigned n){return (unsigned)(((R()>>32)*(unsigned long long)n)>>32);}
int mulp(int p,int e){return p==87?87:p/29*29+(p%29)*pw[e]%29;}
int addp(int p,int i){return p==87?87:p/29*29+(p%29+i)%29;}
int lmul(int L,int e){return L==0?0:1+(L-1)/7*7+((L-1)%7+e)%7;}
typedef array<int,4> B4;
int main(int c,char**v){
  unsigned long long seed=atoll(v[1]);double lim=atof(v[2]);R.seed(seed);long N=c>3?atof(v[3]):1e8;double T1=c>4?atof(v[4]):1,T2=c>5?atof(v[5]):.2;int RS=c>6?atoi(v[6]):4;
  G=7;pw[0]=1;for(int i=1;i<7;i++)pw[i]=pw[i-1]*G%29; if(pw[6]*G%29!=1){puts("bad g");return 1;}
  fill(cosetOf,cosetOf+29,-1);int nc=0;for(int x=1;x<29;x++)if(cosetOf[x]<0){for(int e=0;e<7;e++)cosetOf[x*pw[e]%29]=nc;rep4[nc++]=x;}
  auto T0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-T0).count();};
  long tries=0,designs=0,moves=0;int best=1e9;
  while(el()<lim){
    // random starter: partition the 12 point orbits into three blocks, random representatives
    tries++;int o[12];for(int i=0;i<12;i++)o[i]=i;for(int i=11;i>0;i--)swap(o[i],o[rnd(i+1)]);
    B4 b[3];unsigned used=0;bool ok=true;
    for(int k=0;k<3&&ok;k++)for(int j=0;j<4&&ok;j++){
      int q=o[4*k+j];b[k][j]=q/4*29+rep4[q%4]*pw[rnd(7)]%29;
      for(int m=0;m<j&&ok;m++){int p=b[k][m],r=b[k][j];if(p>r)swap(p,r);int cp=p/29,cr=r/29,d=(r%29-p%29+29)%29;
        if(!d){ok=false;break;}
        if(cp==cr){for(int s:{d,29-d}){unsigned t=1u<<(cp*4+cosetOf[s]);if(used&t)ok=false;used|=t;}}
        else{unsigned t=1u<<(12+(cp+cr-1)*4+cosetOf[d]);if(used&t)ok=false;used|=t;}}}
    if(!ok)continue; designs++;
    vector<B4> W0;W0.push_back({87,0,29,58});
    for(int k=0;k<3;k++)for(int e=0;e<7;e++){B4 x;for(int j=0;j<4;j++)x[j]=mulp(b[k][j],e);W0.push_back(x);}
    // point-orbit representatives: 0..11 long, 12..15 fixed
    int orb[88],ex[88];for(int cc=0;cc<3;cc++){orb[29*cc]=12+cc;ex[29*cc]=0;for(int q=0;q<4;q++)for(int e=0;e<7;e++){int p=29*cc+rep4[q]*pw[e]%29;orb[p]=4*cc+q;ex[p]=e;}}
    orb[87]=15;ex[87]=0;
    static B4 wk[4][22];int at[4][22],fs[3],ft[3]={0,1,2};
    for(int w=0;w<4;w++)for(int i=0;i<22;i++)for(int j=0;j<4;j++)wk[w][i][j]=addp(W0[i][j],rep4[w]);
    // flat cells: long orbit q, lane L -> 22q+L (wants 1..2); fixed point q, track t -> 264+4(q-12)+t, one visit = all 7 lanes, wants 1..2;
    // fixed point on the fixed lane -> 264+4(q-12)+3, wants 0 (it is there in week 0 already)
    static unsigned short cell[4][22][22][4],cellF[3][7][28];static signed char cnt[280];static int pen[2][64];
    for(int n=0;n<64;n++){int m=n-24;pen[0][n]=m<1?(1-m)*(1-m):m>2?(m-2)*(m-2):0;pen[1][n]=m>0?4*m:0;if(m<0)pen[0][n]=pen[1][n]=9999;}
    auto ty=[](int x){return x>=264&&(x-264)%4==3;};
    for(int w=0;w<4;w++)for(int i=0;i<22;i++)for(int L=0;L<22;L++)for(int j=0;j<4;j++){int p=wk[w][i][j],q=orb[p];
      cell[w][i][L][j]=q<12?22*q+lmul(L,(7-ex[p])%7):264+4*(q-12)+(L==0?3:(L-1)/7);}
    for(int k=0;k<3;k++)for(int z=0;z<7;z++){int n=0;for(int j=0;j<4;j++){int p=W0[1+7*k][j];cellF[k][z][j]=22*orb[p]+lmul(1+7*ft[k]+z,(7-ex[p])%7);n++;}}
    int cost=0;
    auto add=[&](const unsigned short*x,int s){for(int j=0;j<4;j++){int c=x[j];const int*P=pen[c>=264&&(c&3)==3]+24;cost-=P[cnt[c]];cnt[c]+=s;cost+=P[cnt[c]];}};
    static_assert(264%4==0);(void)ty;
    for(int rs=0;rs<RS&&el()<lim;rs++){
      fill(cnt,cnt+280,0);cost=0;for(int c=0;c<280;c++)cost+=pen[c>=264&&(c&3)==3][24];
      for(int w=0;w<4;w++){for(int i=0;i<22;i++)at[w][i]=i;for(int i=21;i>0;i--)swap(at[w][i],at[w][rnd(i+1)]);for(int i=0;i<22;i++)add(cell[w][i][at[w][i]],1);}
      for(int k=0;k<3;k++){fs[k]=rnd(7);add(cellF[k][fs[k]],1);}
      double T=T1,al=pow(T2/T1,1000.0/N);int lo=cost;
      for(long it=0;it<N&&cost;it++){moves++;if(it%1000==0)T*=al;
        int old=cost;double thr=old-T*log((R()>>11)*0x1p-53+1e-300);
        if(rnd(60)==0){int k=rnd(3),z=fs[k];add(cellF[k][z],-1);fs[k]=rnd(7);add(cellF[k][fs[k]],1);if(cost>thr){add(cellF[k][fs[k]],-1);fs[k]=z;add(cellF[k][z],1);}}
        else{int w=rnd(4),i=rnd(22),j=rnd(21);j+=j>=i;int a=at[w][i],b=at[w][j];
          add(cell[w][i][a],-1);add(cell[w][j][b],-1);add(cell[w][i][b],1);add(cell[w][j][a],1);
          if(cost>thr){add(cell[w][i][b],-1);add(cell[w][j][a],-1);add(cell[w][i][a],1);add(cell[w][j][b],1);}else at[w][i]=b,at[w][j]=a;}
        if(cost<lo)lo=cost;}
      best=min(best,lo);
      fprintf(stderr,"design %ld (try %ld) restart %d low %d best %d moves %ld t %.1f\n",designs,tries,rs,lo,best,moves,el());
      if(!cost){
        vector<vector<B4>> out(29,vector<B4>(22));
        out[0][0]=W0[0];for(int k=0;k<3;k++)for(int e=0;e<7;e++)out[0][lmul(1+7*ft[k]+fs[k],e)]=W0[1+7*k+e];
        for(int w=0;w<4;w++)for(int e=0;e<7;e++)for(int i=0;i<22;i++){B4 x;for(int j=0;j<4;j++)x[j]=mulp(wk[w][i][j],e);out[rep4[w]*pw[e]%29][lmul(at[w][i],e)]=x;}
        printf("{\"base\":[");for(int k=0;k<3;k++)printf("%s[%d,%d,%d,%d]",k?",":"",b[k][0],b[k][1],b[k][2],b[k][3]);
        printf("],\"weeks\":[");for(int w=0;w<29;w++){printf("%s[",w?",":"");for(int i=0;i<22;i++)printf("%s[%d,%d,%d,%d]",i?",":"",out[w][i][0],out[w][i][1],out[w][i][2],out[w][i][3]);printf("]");}
        puts("]}");return 0;}
    }
  }
  fprintf(stderr,"none: tries %ld designs %ld best %d\n",tries,designs,best);return 2;}

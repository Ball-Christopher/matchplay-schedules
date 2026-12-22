// 36 in fours, lanes equivariant under an order-3 translation subgroup H of GF(9): week w+h, group g+h, lane l+h.
// stdin: rounds of 35 weeks x 36 seats 0-based: blocks 0,1,2 with week = translation 0..8, then 8 transversal weeks.
// Weeks move only inside their pattern; the patterns run in a random order. Cost = A*season deviation + bowler-weeks over gap 2.
// args: seed Mmoves T0 T1 A restarts mix out   (mix=1: weeks may go anywhere, cost adds couples breaking spread 2)
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <vector>
using namespace std; typedef uint64_t u; const int B=35; int AW; int add9(int a,int b){return (a%3+b%3)%3+3*((a/3+b/3)%3);}
int at[B][36],ord[B]; u mt[B][10]; const int FULL=511;
int cost(int p,int&dev){int c[7]={};int k=0;for(int t=0;t<B;t++){int q=1<<at[ord[t]][p];for(int h=0;h<7&&q;h++){int n=c[h]&q;c[h]|=q;q=n;}
    if(t<B-1)k+=(c[2]&&c[0]!=FULL)||(c[3]&&c[1]!=FULL)||(c[4]&&c[2]!=FULL)||(c[5]&&c[3]!=FULL); if(t<B-1)k+=(c[3]&&c[0]!=FULL)||(c[4]&&c[1]!=FULL)||(c[5]&&c[2]!=FULL);}
  dev=2*(9-__builtin_popcount(c[2]))+__builtin_popcount(c[4])+2*__builtin_popcount(c[5])+(9-__builtin_popcount(c[1]))*2;return k+AW*dev;}
int spread(){u m[3][10]={};int s=0;for(int t=0;t<B-1;t++){int a=0,b=0;for(int i=0;i<10;i++){u q=mt[ord[t]][i];m[2][i]|=m[1][i]&q;m[1][i]|=m[0][i]&q;m[0][i]|=q;a+=__builtin_popcountll(m[2][i]);b+=__builtin_popcountll((i<9?~0ull:(1ull<<54)-1)&~m[0][i]);}s+=min(a,b);}return s;}
int main(int c,char**v){mt19937_64 r(atoll(v[1]));long M=atof(v[2])*1e6;double T0=atof(v[3]),T1=atof(v[4]);AW=atoi(v[5]);int R=atoi(v[6]),mix=atoi(v[7]);
  vector<vector<int>> D;for(;;){vector<int> d(B*36);bool ok=true;for(int&x:d)if(scanf("%d",&x)!=1){ok=false;break;}if(!ok)break;D.push_back(d);}
  int id[36][36],n=0;for(int i=0;i<36;i++)for(int j=i+1;j<36;j++)id[i][j]=n++;uniform_real_distribution<double> U(0,1);int gb=1e9;
  const int HH[4]={1,3,4,5};
  for(int rr=0;rr<R;rr++){int di=r()%D.size();auto&d=D[di];int h1=HH[r()%4],h2=add9(h1,h1),h[3]={0,h1,h2};memset(mt,0,sizeof mt);
    for(int t=0;t<B;t++)for(int l=0;l<9;l++)for(int q=0;q<4;q++){int p=d[36*t+4*l+q];at[t][p]=l;for(int k=0;k<q;k++){int o=d[36*t+4*l+k],e=id[min(o,p)][max(o,p)];mt[t][e/64]|=1ull<<(e%64);}}
    int bl[4]={0,1,2,3};shuffle(bl,bl+4,r);int bs[B],be[B],s=0;for(int b:bl){int z=b==3?8:9;for(int i=0;i<z;i++){ord[s+i]=9*b+i;bs[s+i]=s;be[s+i]=s+z;}shuffle(ord+s,ord+s+z,r);s+=z;}
    int pc[36],pd[36],C=0;for(int p=0;p<36;p++)C+=pc[p]=cost(p,pd[p]);int sp=0;if(mix)C+=sp=spread();int st=C,best=C;
    for(long m=0;m<M&&C;m++){double T=T0*pow(T1/T0,(double)m/M);int nc[36],nd[36],N=0;
      if(r()%6==0){int o[B];memcpy(o,ord,sizeof o);int a=r()%B,b=mix&&r()%2?r()%B:bs[a]+r()%(be[a]-bs[a]);if(a==b)continue;if(r()&1)swap(ord[a],ord[b]);else{int x=ord[a];if(a<b)memmove(ord+a,ord+a+1,(b-a)*4);else memmove(ord+b+1,ord+b,(a-b)*4);ord[b]=x;}
        for(int p=0;p<36;p++)N+=nc[p]=cost(p,nd[p]);int ns=0;if(mix)N+=ns=spread();
        if(N<=C||U(r)<exp((C-N)/T)){C=N;sp=ns;memcpy(pc,nc,sizeof pc);memcpy(pd,nd,sizeof pd);}else memcpy(ord,o,sizeof o);}
      else{int kk=1+(r()%3==0),tw[2],sv[6][36],wk[6],nw=0;
        int a=r()%9,b=r()%9;if(a==b)continue;
        for(int k=0;k<kk;k++){int t=r()%B;tw[k]=t;if(k&&(t<27&&tw[0]<27?t/9==tw[0]/9&&(add9(t%9,0)==tw[0]%9||add9(t%9,h1)==tw[0]%9||add9(t%9,h2)==tw[0]%9):t==tw[0]))break;
          bool same=b==add9(a,h1)||b==add9(a,h2);int pm[9];
          if(t<27){for(int j=0;j<3;j++){int w=9*(t/9)+add9(t%9,h[j]);wk[nw]=w;memcpy(sv[nw++],at[w],sizeof at[w]);int x=add9(a,h[j]),y=add9(b,h[j]);for(int p=0;p<36;p++){int&z=at[w][p];z=z==x?y:z==y?x:z;}}}
          else{for(int l=0;l<9;l++)pm[l]=l;if(same){int e=b==add9(a,h1)?h1:h2;for(int j=0;j<3;j++)pm[add9(a,h[j])]=add9(add9(a,h[j]),e);}else for(int j=0;j<3;j++){int x=add9(a,h[j]),y=add9(b,h[j]);pm[x]=y;pm[y]=x;}
            wk[nw]=t;memcpy(sv[nw++],at[t],sizeof at[t]);for(int p=0;p<36;p++)at[t][p]=pm[at[t][p]];}}
        N=sp;for(int p=0;p<36;p++){bool ch=false;for(int k=0;k<nw;k++)ch|=at[wk[k]][p]!=sv[k][p];if(ch)nc[p]=cost(p,nd[p]);else nc[p]=pc[p],nd[p]=pd[p];N+=nc[p];}
        if(N<=C||U(r)<exp((C-N)/T)){C=N;memcpy(pc,nc,sizeof pc);memcpy(pd,nd,sizeof pd);}else for(int k=nw-1;k>=0;k--)memcpy(at[wk[k]],sv[k],sizeof sv[k]);}
      best=min(best,C);}
    int dv=0;for(int p=0;p<36;p++)dv+=pd[p];if(C<gb||!C){gb=C;printf("restart %d design %d H %d blocks %d%d%d%d start %d best %d final %d dev %d spread %d\n",rr,di,h1,bl[0],bl[1],bl[2],bl[3],st,best,C,dv,sp);fflush(stdout);
      FILE*f=fopen(v[8],"w");fprintf(f,"[");for(int t=0;t<B;t++){fprintf(f,t?",[":"[");for(int l=0;l<9;l++){fprintf(f,l?",[":"[");int k=0;for(int p=0;p<36;p++)if(at[ord[t]][p]==l)fprintf(f,k++?",%d":"%d",p+1);fprintf(f,"]");}fprintf(f,"]");}fprintf(f,"]");fclose(f);if(!C){puts("ZERO");return 0;}}}
}

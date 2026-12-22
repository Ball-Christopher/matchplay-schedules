// Two-round files: search round 2 with round 1 fixed. Moves: swap two cells of a week, swap two weeks of a pattern part,
// swap two bowler names throughout round 2, (F) swap two bowlers of one early week is NOT done: groups keep their structure.
// Totals of every scored measure are kept; cost = weight * (amount over the limit) + a tenth of the weight below it.
//   sa PROBLEM SEED MOVES T0 T1 OUT
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <array>
#include <random>
#include <algorithm>
#include <cstring>
using namespace std;
enum{FIN,CLASH,REP,RAIN,GAP,SPR,STAY,PAT,WALK,OPP,SSP,NT};
const char*NM[]={"fin","clash","rep","rain","gap","spr","stay","pat","walk","opp","ssp"};
int V,L,n,NB; int bl[80]; int A[40][16][3]; int S[40][16][3]; // round 1 names, round 2 slots
int lim[NT]; double w[NT]={30,45,15,12,25,60,6,4,0.05,3,3};
int sg[41]; // slot->name
signed char at[40][41]; // week position, slot -> lane
int r1c[41][16],r1q[41][16],r1gap[41],last1[41],mis[41]; bool tail_[41][41],lastw[41][41]; static bool old_[64*64*64];
int tstart; // block id of first r2 week
int O[40][40]; int id[40]; // structure week id at position
struct T{int v[NT];};
int T0t[NT];
void lane(int s,int*o){int p=sg[s];int t[16],q[16];memcpy(t,r1c[p],sizeof t);memcpy(q,r1q[p],sizeof q);int prev=last1[p],g=0,stay=0,pat=0,walk=0,fin=0;int blen=0;for(int i=0;i<n;i++)if(bl[i]==bl[n])blen++;
 for(int i=0;i<n;i++){int l=at[i][s];if(i&&bl[n+i]!=bl[n+i-1]){for(int x=0;x<L;x++){pat+=max(0,q[x]-(blen+L-1)/L)+max(0,blen/L-q[x]);q[x]=0;}blen=0;}
  blen++;t[l]++;q[l]++;stay+=l==prev;walk+=abs(l-prev);prev=l;int a=99,b=0;for(int x=0;x<L;x++){a=min(a,t[x]);b=max(b,t[x]);}g=max(g,b-a);}
 for(int x=0;x<L;x++)pat+=max(0,q[x]-(blen+L-1)/L)+max(0,blen/L-q[x]);int W=2*n;for(int x=0;x<L;x++)fin+=max(0,t[x]-(W+L-1)/L)+max(0,W/L-t[x]);
 o[0]=fin;o[1]=max(0,g-lim[GAP]);o[2]=stay;o[3]=pat;o[4]=walk;}
int pl[41][5];
const int MP[5]={FIN,GAP,STAY,PAT,WALK};
int ct[41][16],cq[41][6][16],pb[80],plen[6],np_; // season and per-part lane counts of each slot (round 1 included)
int LO,HI;inline int bad(int c,int lo,int hi){return max(0,c-hi)+max(0,lo-c);}
void tables(){memset(ct,0,sizeof ct);memset(cq,0,sizeof cq);np_=0;memset(plen,0,sizeof plen);for(int i=0;i<n;i++){if(i&&bl[n+i]!=bl[n+i-1])np_++;pb[i]=np_;plen[np_]++;}for(int i=0;i<n;i++)plen[0]+=bl[i]==bl[n];LO=2*n/L;HI=(2*n+L-1)/L;
 for(int s=1;s<=V;s++){int p=sg[s];for(int l=0;l<L;l++){ct[s][l]=r1c[p][l];cq[s][0][l]=r1q[p][l];}for(int i=0;i<n;i++){ct[s][at[i][s]]++;cq[s][pb[i]][at[i][s]]++;}}}
// change in fin, stay, pat, walk when slot s moves from lane a to b in week i (at[i][s] still a)
inline void quick(int s,int i,int a,int b,int*nt){int*c=ct[s];nt[FIN]+=bad(c[a]-1,LO,HI)-bad(c[a],LO,HI)+bad(c[b]+1,LO,HI)-bad(c[b],LO,HI);int*q=cq[s][pb[i]],lo=plen[pb[i]]/L,hi=(plen[pb[i]]+L-1)/L;nt[PAT]+=bad(q[a]-1,lo,hi)-bad(q[a],lo,hi)+bad(q[b]+1,lo,hi)-bad(q[b],lo,hi);
 int p=i?at[i-1][s]:last1[sg[s]];nt[STAY]+=(p==b)-(p==a);nt[WALK]+=abs(p-b)-abs(p-a);if(i<n-1){p=at[i+1][s];nt[STAY]+=(p==b)-(p==a);nt[WALK]+=abs(p-b)-abs(p-a);}}
int rgap(int s){int p=sg[s],t[16],g=0;memcpy(t,r1c[p],sizeof t);int mn=99,mx=0,k=0;for(int x=0;x<L;x++){if(t[x]<mn)mn=t[x],k=0;k+=t[x]==mn;mx=max(mx,t[x]);}for(int i=0;i<n;i++){int l=at[i][s];if(t[l]==mn&&!--k){mn++;for(int x=0;x<L;x++)k+=(x==l?t[x]+1:t[x])==mn;}t[l]++;mx=max(mx,t[l]);g=max(g,mx-mn);}return max(0,g-lim[GAP]);}
int key(const int*g){int a=sg[g[0]],b=sg[g[1]],c=sg[g[2]];if(a>b)swap(a,b);if(b>c)swap(b,c);if(a>b)swap(a,b);return a*4096+b*64+c;}
int gclash(int i,const int*g){if(bl[n+i]!=bl[n-1])return 0;int a=sg[g[0]],b=sg[g[1]],c=sg[g[2]];return tail_[a][b]+tail_[a][c]+tail_[b][c];}
int grain(const int*g){int a=mis[sg[g[0]]],b=mis[sg[g[1]]],c=mis[sg[g[2]]];return (a==b)+(b==c)+(a==c);}
int gopp(const int*g){int a=sg[g[0]],b=sg[g[1]],c=sg[g[2]];return lastw[a][b]+lastw[a][c]+lastw[b][c];}
void groups(int*o){o[0]=o[1]=o[2]=o[3]=0;for(int i=0;i<n;i++)for(int l=0;l<L;l++){o[0]+=gclash(i,S[i][l]);o[1]+=old_[key(S[i][l])];if(!i){o[2]+=grain(S[i][l]);o[3]+=gopp(S[i][l]);}}}
void order(int*o){int c[41][41]={{0}};int h[12]={0};h[0]=V*(V-1)/2;int lo=0,hi=0,wo=0,su=0,op=0;for(int i=0;i<n;i++){for(int l=0;l<L;l++)for(int a=0;a<3;a++)for(int b=0;b<a;b++){int x=S[i][l][a],y=S[i][l][b];if(x>y)swap(x,y);int z=c[x][y]++;h[z]--;h[z+1]++;hi=max(hi,z+1);}while(!h[lo])lo++;wo=max(wo,hi-lo);su+=hi-lo;if(i)op+=O[id[i]][id[i-1]];}o[0]=wo;o[1]=su;o[2]=op;}
double wu[NT]={0,0,0,0,0,6,0.6,0.1,0.004,0.6,0.3};
double cost(const int*t){double c=0;for(int i=0;i<NT;i++){int e=t[i]-(i==GAP?0:lim[i]);c+=(e>0?w:wu)[i]*e;}return c;}
int main(int a,char**v){FILE*f=fopen(v[1],"r");auto rd=[&]{int x;if(fscanf(f,"%d",&x)!=1)exit(1);return x;};V=rd();L=rd();n=rd();for(int i=0;i<2*n;i++)bl[i]=rd();for(int i=0;i<n;i++)for(int l=0;l<L;l++)for(int q=0;q<3;q++)A[i][l][q]=rd();for(int i=0;i<n;i++)for(int l=0;l<L;l++)for(int q=0;q<3;q++)S[i][l][q]=rd();
 for(int i=0;i<NT;i++)lim[i]=rd();for(int i=0;i<NT;i++)if(getenv(NM[i]))w[i]=atof(getenv(NM[i]));
 mt19937_64 g(atoi(v[2]));long M=atol(v[3]);double t0=atof(v[4]),t1=atof(v[5]);auto R=[&](int m){return int(g()%m);};uniform_real_distribution<double>U(0,1);
 int pc[41][3]={{0}};for(int i=0;i<n;i++)for(int l=0;l<L;l++)for(int q=0;q<3;q++){int p=A[i][l][q];pc[p][q]++;r1c[p][l]++;if(bl[i]==bl[n])r1q[p][l]++;if(i==n-1)last1[p]=l;}
 for(int p=1;p<=V;p++)for(int q=0;q<3;q++)if(pc[p][q]<pc[p][(q+1)%3]||pc[p][q]<pc[p][(q+2)%3])mis[p]=q;
 for(int i=0;i<n;i++)for(int l=0;l<L;l++){int*z=A[i][l];for(int x=1;x<=V;x++)sg[x]=x;old_[key(z)]=1;for(int q=0;q<3;q++)for(int r=0;r<3;r++)if(q!=r){if(bl[i]==bl[n])tail_[z[q]][z[r]]=1;if(i==n-1)lastw[z[q]][z[r]]=1;}}
 bool even=getenv("EVEN"),join_=getenv("JOIN");bool fixn=getenv("FIXN");if(getenv("SHUF"))shuffle(sg+1,sg+V+1,g);
 for(int i=0;i<n;i++)id[i]=i;for(int i=0;i<n;i++)for(int j=0;j<n;j++){bool c[41][41]={{0}};for(int l=0;l<L;l++)for(int q=0;q<3;q++)for(int r=0;r<3;r++)c[S[i][l][q]][S[i][l][r]]=1;for(int l=0;l<L;l++)O[i][j]+=c[S[j][l][0]][S[j][l][1]]+c[S[j][l][0]][S[j][l][2]]+c[S[j][l][1]][S[j][l][2]];}
 for(int i=0;i<n;i++)for(int l=0;l<L;l++)for(int q=0;q<3;q++)at[i][S[i][l][q]]=l;
 int t[NT]={0},gr[4],od[3];for(int s=1;s<=V;s++){lane(s,pl[s]);for(int j=0;j<5;j++)t[MP[j]]+=pl[s][j];}groups(gr);order(od);auto gl=[&](int*t){t[CLASH]=gr[0];t[REP]=gr[1];t[RAIN]=gr[2];t[SPR]=od[0];t[SSP]=od[1];t[OPP]=od[2]+gr[3];};gl(t);double cur=cost(t),best=1e9;
 auto pr=[&](const char*s,double c){printf("%s %.2f",s,c);for(int i=0;i<NT;i++)printf(" %s=%d/%d",NM[i],t[i],i==GAP?0:lim[i]);puts("");fflush(stdout);};pr("start",cur);
 tables();long tryc=0,acc=0;int nj=0;while(nj<n&&bl[n+nj]==bl[n])nj++;static int bS[40][16][3];int bsg[41],bt[NT];
 for(long it=0;it<M;it++){if(it%(M/8)==0){double T=t0*pow(t1/t0,double(it)/M);printf("T%.2f acc %.4f",T,double(acc)/max(1L,tryc));acc=tryc=0;pr("",cur);}double T=t0*pow(t1/t0,double(it)/M);double r=U(g);int nt[NT];memcpy(nt,t,sizeof t);
  if(even&&join_&&R(5)<3)r=0.8;else if(even)r=0.96+0.04*U(g);if(even&&r>0.95&&r<0.97){ // EVEN mode: swap two lane pairs through one whole pattern of round 2; names and week swaps otherwise
   int i0=R(n),b0=bl[n+i0],l=R(L),m=R(L);if(l==m)continue;bool all=R(4)==0;auto sw=[&]{for(int i=0;i<n;i++)if(all||bl[n+i]==b0){for(int q=0;q<3;q++){at[i][S[i][l][q]]=m;at[i][S[i][m][q]]=l;swap(S[i][l][q],S[i][m][q]);}}};
   int np[41][5];sw();for(int x=0;x<5;x++)nt[MP[x]]=0;for(int s=1;s<=V;s++){lane(s,np[s]);for(int x=0;x<5;x++)nt[MP[x]]+=np[s][x];}double c=cost(nt);if(c<=cur||U(g)<exp((cur-c)/T)){cur=c;memcpy(t,nt,sizeof t);memcpy(pl,np,sizeof pl);tables();}else sw();}
  else if(r<0.55){ // two weeks, same two lane pairs: one bowler keeps both counts
   int x=1+R(V),i=R(n),l=at[i][x],j=R(n),m=at[j][x];if(i==j||l==m)continue;tryc++;double thr=cur-T*log(U(g));int wk[2]={i,j},sl[12],k=0;uint64_t seen=0;
   auto flip=[&](int i,bool q_){for(int z=0;z<2;z++)for(int q=0;q<3;q++){int y=S[i][z?m:l][q],A_=z?m:l,B_=z?l:m;if(q_)quick(y,i,A_,B_,nt);}
     for(int z=0;z<2;z++)for(int q=0;q<3;q++){int y=S[i][z?m:l][q],A_=z?m:l,B_=z?l:m;at[i][y]=B_;ct[y][A_]--;ct[y][B_]++;cq[y][pb[i]][A_]--;cq[y][pb[i]][B_]++;}
     for(int q=0;q<3;q++)swap(S[i][l][q],S[i][m][q]);};
   flip(i,1);flip(j,1);for(int w_:wk)for(int z=0;z<2;z++)for(int q=0;q<3;q++){int y=S[w_][z?m:l][q];if(!(seen>>y&1)){seen|=1ull<<y;sl[k++]=y;}}
   for(int q=0;q<k;q++)nt[GAP]-=pl[sl[q]][1];if(cost(nt)<=thr){int ng[12];for(int q=0;q<k;q++)nt[GAP]+=ng[q]=rgap(sl[q]);double c=cost(nt);if(c<=thr){acc++;cur=c;memcpy(t,nt,sizeof t);for(int q=0;q<k;q++)pl[sl[q]][1]=ng[q];goto done;}}
   flip(j,0);flip(i,0);done:;}
  else if(r<0.94){int i=even?R(nj):R(n),l=R(L),m=R(L);if(l==m)continue;int sl[6];for(int q=0;q<3;q++){sl[q]=S[i][l][q];sl[q+3]=S[i][m][q];}for(int q=0;q<6;q++)quick(sl[q],i,q<3?l:m,q<3?m:l,nt);double thr=cur-T*log(U(g));tryc++;for(int q=0;q<6;q++)nt[GAP]-=pl[sl[q]][1];if(cost(nt)>thr)continue;
   int ng[6];for(int q=0;q<6;q++)at[i][sl[q]]=q<3?m:l;for(int q=0;q<6;q++)nt[GAP]+=ng[q]=rgap(sl[q]);double c=cost(nt);
   if(c<=thr){acc++;cur=c;memcpy(t,nt,sizeof t);for(int q=0;q<6;q++){int x=sl[q],A_=q<3?l:m,B_=l+m-A_;pl[x][1]=ng[q];ct[x][A_]--;ct[x][B_]++;cq[x][pb[i]][A_]--;cq[x][pb[i]][B_]++;}for(int q=0;q<3;q++)swap(S[i][l][q],S[i][m][q]);}else for(int q=0;q<6;q++)at[i][sl[q]]=q<3?l:m;}
  else if(even?r<0.975:(r<0.95||fixn)){int i=R(n),j=R(n);if(i==j||bl[n+i]!=bl[n+j])continue;int np[41][5],g0[4],o0[3];memcpy(g0,gr,sizeof gr);memcpy(o0,od,sizeof od);for(int x=0;x<5;x++)nt[MP[x]]=0;auto sw=[&]{swap(S[i],S[j]);swap(at[i],at[j]);swap(id[i],id[j]);};sw();for(int s=1;s<=V;s++){lane(s,np[s]);for(int x=0;x<5;x++)nt[MP[x]]+=np[s][x];}groups(gr);order(od);gl(nt);
   double c=cost(nt);if(c<=cur||U(g)<exp((cur-c)/T)){cur=c;memcpy(t,nt,sizeof t);memcpy(pl,np,sizeof pl);tables();}else{sw();memcpy(gr,g0,sizeof gr);memcpy(od,o0,sizeof od);}}
  else{if(fixn)continue;int x=1+R(V),y=1+R(V);if(x==y)continue;int np[2][5],g0[4];memcpy(g0,gr,sizeof gr);auto part=[&](int sgn){for(int i=0;i<n;i++){int a=at[i][x],b=at[i][y];for(int z=0;z<(a==b?1:2);z++){int*q=S[i][z?b:a];gr[0]+=sgn*gclash(i,q);gr[1]+=sgn*old_[key(q)];if(!i){gr[2]+=sgn*grain(q);gr[3]+=sgn*gopp(q);}}}};
   part(-1);swap(sg[x],sg[y]);part(1);int o1[2][5];swap(sg[x],sg[y]);lane(x,o1[0]);lane(y,o1[1]);swap(sg[x],sg[y]);lane(x,np[0]);lane(y,np[1]);for(int j=0;j<5;j++)nt[MP[j]]+=np[0][j]+np[1][j]-o1[0][j]-o1[1][j];gl(nt);
   double c=cost(nt);if(c<=cur||U(g)<exp((cur-c)/T)){cur=c;memcpy(t,nt,sizeof t);memcpy(pl[x],np[0],sizeof np[0]);memcpy(pl[y],np[1],sizeof np[1]);tables();}else{swap(sg[x],sg[y]);memcpy(gr,g0,sizeof gr);}}
  if(cur<best-1e-9&&(T<t0*0.5||it<1)){best=cur;memcpy(bS,S,sizeof S);memcpy(bsg,sg,sizeof sg);memcpy(bt,t,sizeof t);}

 }
 {int z[NT]={0},o[5];for(int s=1;s<=V;s++){lane(s,o);for(int j=0;j<5;j++)z[MP[j]]+=o[j];}groups(gr);order(od);gl(z);if(memcmp(z,t,sizeof z))puts("SCORE DRIFT");}
 memcpy(t,bt,sizeof t);pr("best",best);f=fopen(v[6],"w");fputs("[",f);for(int i=0;i<2*n;i++){fputs(i?",[":"[",f);for(int l=0;l<L;l++)for(int q=0;q<3;q++)fprintf(f,"%s%d",l+q?",":"",i<n?A[i][l][q]:bsg[bS[i-n][l][q]]);fputs("]",f);}fputs("]\n",f);}

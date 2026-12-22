// Base weeks for 36 bowlers: point = 9*layer + x, x in Z3^2 (x = u+3v), lane pair in Z3^2.
// Week h: the group on lane l moves to l+h with its bowlers. Anneal for a base week in which
// all 16 same-layer classes occur once, no mixed difference twice, and the offset counts
// f(b)-b per layer are as near to a permutation as possible.
// Prints: number of imperfect layers, offset cost, then lane of each point.
// usage: sa36 seed restarts moves maxcost lane_weight T0 T1   (used: 5000000 moves, 3, 1.0, 0.45, 0.24; and 2000000, 4, 1.0, 0.5, 0.24)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <map>
#include <array>
#include <vector>
#include <algorithm>
using namespace std; typedef unsigned long long u64;
static u64 s[2]; static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double ru(){return (rn()>>11)*0x1.0p-53;}
int sub_[9][9]; int cls[36][36]; 
int main(int c,char**v){ int seed=atoi(v[1]); long restarts=atol(v[2]); long iters=atol(v[3]); int maxbad=atoi(v[4]); double WL=c>5?atof(v[5]):1.0;
 s[0]=seed*0x9E3779B97F4A7C15ull+1;s[1]=seed*77777ull+3; for(int i=0;i<20;i++)rn();
 for(int a=0;a<9;a++)for(int b=0;b<9;b++)sub_[a][b]=(a%3-b%3+3)%3+3*((a/3-b/3+3)%3);
 int id=0; map<array<int,3>,int> M;
 for(int p=0;p<36;p++)for(int q=0;q<36;q++)if(p!=q){int i=p/9,j=q/9,a=p%9,b=q%9; array<int,3>k; if(i==j)k={i,i,min(sub_[a][b],sub_[b][a])}; else if(i<j)k={i,j,sub_[b][a]}; else k={j,i,sub_[a][b]}; if(!M.count(k))M[k]=id++; cls[p][q]=M[k];}
 long hist[40]={0}; long found=0;
 for(long r=0;r<restarts;r++){ int L[36],slot[36],g[9][4]; int P[36]; for(int i=0;i<36;i++)P[i]=i; for(int i=35;i;i--)swap(P[i],P[rn()%(i+1)]);
  int cc[80]={0},oc[4][9]={{0}}; for(int i=0;i<36;i++){L[P[i]]=i/4;slot[P[i]]=i%4;g[i/4][i%4]=P[i];}
  double cost=0; for(int l=0;l<9;l++)for(int a=0;a<4;a++)for(int b=0;b<a;b++)if(cc[cls[g[l][a]][g[l][b]]]++)cost+=1;
  auto pure=[&](int p,int q){return p/9==q/9;}; (void)pure;
  // mixed+pure repeats cost 1; missing pure classes cost 1 as well
  bool isp[80]={0}; for(auto&k:M) if(k.first[0]==k.first[1])isp[k.second]=1;
  for(int k=0;k<id;k++)if(isp[k]&&!cc[k])cost+=1;
  for(int p=0;p<36;p++)if(oc[p/9][sub_[L[p]][p%9]]++)cost+=WL;
  double T0=atof(v[6]),T1=atof(v[7]); 
  auto add=[&](int k,int d){ if(d>0){double r=cc[k]?1:(isp[k]?-1:0);cc[k]++;return r;} cc[k]--; return cc[k]?-1.0:(isp[k]?1.0:0.0);};
  double al=pow(T1/T0,1.0/iters),T=T0;
  for(long it=0;it<iters;it++,T*=al){ int p=rn()%36,q=rn()%36; int lp=L[p],lq=L[q]; if(lp==lq)continue; double d=0; int sp=slot[p],sq=slot[q];
   for(int a=0;a<4;a++){if(a!=sp)d+=add(cls[p][g[lp][a]],-1); if(a!=sq)d+=add(cls[q][g[lq][a]],-1);}
   for(int a=0;a<4;a++){if(a!=sp)d+=add(cls[q][g[lp][a]],1); if(a!=sq)d+=add(cls[p][g[lq][a]],1);}
   auto o=[&](int x,int l,int s){int&k=oc[x/9][sub_[l][x%9]]; if(s>0){double r=k?WL:0;k++;return r;} k--; return k?-WL:0.0;};
   d+=o(p,lp,-1);d+=o(q,lq,-1);d+=o(p,lq,1);d+=o(q,lp,1);
   bool acc=d<=0||ru()<exp(-d/T); if(acc){cost+=d;L[p]=lq;L[q]=lp;g[lp][sp]=q;g[lq][sq]=p;slot[p]=sq;slot[q]=sp;}
   else{ for(int a=0;a<4;a++){if(a!=sp)add(cls[q][g[lp][a]],-1); if(a!=sq)add(cls[p][g[lq][a]],-1);}
    for(int a=0;a<4;a++){if(a!=sp)add(cls[p][g[lp][a]],1); if(a!=sq)add(cls[q][g[lq][a]],1);}
    o(p,lq,-1);o(q,lp,-1);o(p,lp,1);o(q,lq,1);}
   if(acc&&cost<maxbad*WL+0.01){ // check design clean
     bool ok=true; for(int k=0;k<id;k++)if(cc[k]>1||(isp[k]&&!cc[k])){ok=false;break;}
     if(ok){int bad=0,oct=0;for(int i=0;i<4;i++){int e=0;for(int x=0;x<9;x++)if(oc[i][x]>1)e+=oc[i][x]-1;oct+=e;bad+=e>0;}
      printf("%d %d",bad,oct);for(int i=0;i<36;i++)printf(" %d",L[i]);puts("");fflush(stdout);found++; if(cost<2.01)break;}}
  }
  hist[min(39,(int)(cost+.5))]++; }
 fprintf(stderr,"found %ld; final cost hist:",found);for(int i=0;i<20;i++)fprintf(stderr," %ld",hist[i]);fputs("\n",stderr);}

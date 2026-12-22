// Lanes for fixed groups that respect one symmetry: bowlers move by sigma, lane pairs by tau (tau tried from a list).
// Anneals exact season lanes and least excess inside patterns with moves that keep the symmetry.
// in file: schedule (v W nb blocks weeks), then sigma (v numbers), then repeated tau (L numbers, 0-based).
// usage: eqv in seed restarts moves WS T0 T1 out
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <map>
#include <algorithm>
using namespace std; typedef unsigned long long u64; static u64 s[2]; static inline u64 rn(){u64 a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;} static inline double ru(){return (rn()>>11)*0x1.0p-53;} static inline int rk(int n){return (int)(((rn()>>32)*(u64)n)>>32);}
int n,W,nb,B[8],bo[64],L,g0[64][12][4],sg[48],wm[64],gm[64][12],tau[12],at[64][12],cs[48][12],cb[8][48][12],fsv[80],fbv[8][80],se,ex;
static int pen(int x,int b){if(x<0)return 99;int lo=b/L,hi=(b+L-1)/L;return max(0,x-hi)+max(0,lo-x);}
static inline void mv(int x,int b,int l,int d){int&c=cs[x][l],&k=cb[b][x][l];se-=fsv[c];ex-=fbv[b][k];c+=d;k+=d;se+=fsv[c];ex+=fbv[b][k];}
static inline void sw(int w,int l,int m){int G=at[w][l],Q=at[w][m],b=bo[w];for(int a=0;a<4;a++){int x=g0[w][G][a],y=g0[w][Q][a];mv(x,b,l,-1);mv(x,b,m,1);mv(y,b,m,-1);mv(y,b,l,1);}at[w][l]=Q;at[w][m]=G;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");if(fscanf(f,"%d %d %d",&n,&W,&nb)!=3)return 1;L=n/4;int k=0;for(int i=0;i<nb;i++){if(fscanf(f,"%d",&B[i])!=1)return 1;for(int j=0;j<B[i];j++)bo[k++]=i;}for(int w=0;w<W;w++)for(int l=0;l<L;l++){for(int a=0;a<4;a++){if(fscanf(f,"%d",&g0[w][l][a])!=1)return 1;g0[w][l][a]--;}sort(g0[w][l],g0[w][l]+4);}for(int x=0;x<n;x++){if(fscanf(f,"%d",&sg[x])!=1)return 1;sg[x]--;}
 for(int w=0;w<W;w++){bool ok=false;for(int u=0;u<W&&!ok;u++){bool a=true;for(int l=0;l<L&&a;l++){int q[4];for(int i=0;i<4;i++)q[i]=sg[g0[w][l][i]];sort(q,q+4);a=false;for(int m=0;m<L;m++)if(!memcmp(q,g0[u][m],sizeof q)){gm[w][l]=m;a=true;}}if(a){ok=true;wm[w]=u;}}if(!ok){puts("not a symmetry");return 2;}}
 s[0]=atol(v[2])*0x9E3779B97F4A7C15ull+1;s[1]=5;for(int i=0;i<30;i++)rn();int RS=atoi(v[3]);long M=atol(v[4]);int WS=atoi(v[5]);double T0=atof(v[6]),T1=atof(v[7]),TT[1000];for(int i=0;i<1000;i++)TT[i]=T0*pow(T1/T0,i/999.);for(int x=0;x<60;x++){fsv[x]=pen(x,W);for(int b=0;b<nb;b++)fbv[b][x]=pen(x,B[b]);}
 vector<vector<int>> wo;{bool dn[64]={};for(int w=0;w<W;w++)if(!dn[w]){vector<int>o;int u=w;while(!dn[u]){dn[u]=true;o.push_back(u);u=wm[u];}wo.push_back(o);}}
 int gb=1e9;while(true){for(int l=0;l<L;l++)if(fscanf(f,"%d",&tau[l])!=1)return 0;int tp[64][12];for(int l=0;l<L;l++)tp[0][l]=l;for(int k=1;k<64;k++)for(int l=0;l<L;l++)tp[k][l]=tau[tp[k-1][l]];
  map<int,int>H,HF;bool bad=false;
  for(int r=0;r<RS&&!bad;r++){memset(cs,0,sizeof cs);memset(cb,0,sizeof cb);
   for(auto&o:wo){int w=o[0],K=o.size();int rho[12],gr[12];for(int l=0;l<L;l++){rho[l]=tp[K][l];int x=l;for(int j=0;j<K;j++)x=gm[o[j]][x];gr[l]=x;}
     auto cyc=[&](int*p){vector<vector<int>>C;bool dn[12]={};for(int l=0;l<L;l++)if(!dn[l]){vector<int>q;int x=l;while(!dn[x]){dn[x]=true;q.push_back(x);x=p[x];}C.push_back(q);}return C;};auto A=cyc(rho),D=cyc(gr);for(int i=A.size()-1;i>0;i--)swap(A[i],A[rk(i+1)]);auto bl=[](const vector<int>&a,const vector<int>&b){return a.size()<b.size();};stable_sort(A.begin(),A.end(),bl);stable_sort(D.begin(),D.end(),bl);if(A.size()!=D.size()){bad=true;break;}
     int lane[12];for(size_t i=0;i<A.size();i++){if(A[i].size()!=D[i].size()){bad=true;break;}int z=rk(A[i].size());for(size_t j=0;j<A[i].size();j++)lane[D[i][j]]=A[i][(j+z)%A[i].size()];}if(bad)break;
     int G[12];for(int l=0;l<L;l++)G[l]=l;for(int j=0;j<K;j++){for(int l=0;l<L;l++)at[o[j]][tp[j][lane[l]]]=G[l];for(int l=0;l<L;l++)G[l]=gm[o[j]][G[l]];}}
   if(bad)break;se=ex=0;for(int w=0;w<W;w++)for(int l=0;l<L;l++)for(int a=0;a<4;a++){int x=g0[w][at[w][l]][a];cs[x][l]++;cb[bo[w]][x][l]++;}for(int x=0;x<n;x++)for(int l=0;l<L;l++){se+=fsv[cs[x][l]];for(int b=0;b<nb;b++)ex+=fbv[b][cb[b][x][l]];}
   int best=1e9;
   for(long it=0;it<M;it++){double T=TT[it*1000/M];auto&o=wo[rk(wo.size())];int K=o.size();int*rho=tp[K];int l=rk(L),m=rk(L);if(l==m)continue;int cl=1,cm=1;bool same=false;for(int x=rho[l];x!=l;x=rho[x]){cl++;same|=x==m;}for(int x=rho[m];x!=m;x=rho[x])cm++;if(cl!=cm)continue;
    int s0=se,x0=ex;static int st[64][3];int k=0;auto ds=[&](int w,int a,int b){st[k][0]=w;st[k][1]=a;st[k++][2]=b;sw(w,a,b);};
    for(int j=0;j<K;j++){int a=tp[j][l],b=tp[j][m];if(same){int q[12];q[0]=a;for(int i=1;i<cl;i++)q[i]=rho[q[i-1]];for(int i=1;i<cl;i++)ds(o[j],q[i-1],q[i]);}else for(int i=0;i<cl;i++){ds(o[j],a,b);a=rho[a];b=rho[b];}}
    int d=WS*(se-s0)+ex-x0;if(!(d<=0||ru()<exp(-d/T))){while(k--)sw(st[k][0],st[k][1],st[k][2]);}
    else if(!se&&ex<best){best=ex;if(ex<gb){gb=ex;FILE*q=fopen(v[8],"w");fprintf(q,"%d %d %d",n,W,nb);for(int i=0;i<nb;i++)fprintf(q," %d",B[i]);fputs("\n",q);for(int w=0;w<W;w++){for(int l=0;l<L;l++)for(int a=0;a<4;a++)fprintf(q,"%d ",g0[w][at[w][l]][a]+1);fputs("\n",q);}fclose(q);}}}
   H[best>99999?-1:best]++;HF[se*1000+ex]++;}
  printf("tau");for(int l=0;l<L;l++)printf(" %d",tau[l]);if(bad){puts(" : cycle types do not fit");continue;}printf(" : exact totals");int q=0;for(auto&h:H)if(q++<5)printf(" %d:%d",h.first,h.second);printf(" ; final season/excess");q=0;for(auto&h:HF)if(q++<4)printf(" %d/%d:%d",h.first/1000,h.first%1000,h.second);puts("");fflush(stdout);}
}

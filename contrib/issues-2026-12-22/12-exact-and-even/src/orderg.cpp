// Week order of any one-round season with patterns: weeks move inside patterns, patterns change places. Cost = WS x same lane pair next
// week + WO x couples meeting in consecutive weeks, meeting spread <= 2 after every week and lane gap <= GAP as penalties. Annealing.
// usage: orderg V "6,6,6,5" WS WO GAP MOVES RESTARTS SEED < weeks    out: "cost stay opp spread2 sumspread gap blocks" then the weeks
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <algorithm>
#include <random>
using namespace std;int V,L,N,GAP;int W[40][40],at[40][41],cs[40][40],co[40][40],pr[40][60],id[41][41],np;double WS,WO;int st,op,s2,ss,gp;
struct S{vector<vector<int>> b;};
double cost(const S&s,double cut){int o[40],n=0;for(auto&b:s.b)for(int x:b)o[n++]=x;st=op=0;for(int i=1;i<N;i++)st+=cs[o[i-1]][o[i]],op+=co[o[i-1]][o[i]];double c=WS*st+WO*op;if(c>=cut)return c;static signed char m[800];memset(m,0,np);int cnt[4]={np,0,0,0};s2=ss=0;for(int i=0;i<N;i++){for(int k=0;k<V/4*6;k++){int p=pr[o[i]][k];cnt[(int)m[p]]--;cnt[(int)++m[p]]++;}int lo=0,hi=3;while(!cnt[lo])lo++;while(!cnt[hi])hi--;ss+=hi-lo;s2+=hi-lo==2;if(hi-lo>2)c+=40;}
 gp=0;for(int p=1;p<=V;p++){int t[9]={0};for(int i=0;i<N;i++){t[at[o[i]][p]]++;int a=99,b=0;for(int l=0;l<L;l++){a=min(a,t[l]);b=max(b,t[l]);}gp=max(gp,b-a);if(b-a>GAP)c+=2;}}return c+0.02*s2;}
int main(int a,char**v){V=atoi(v[1]);L=V/4;vector<int>B;char*p=v[2];while(*p){B.push_back(strtol(p,&p,10));N+=B.back();if(*p==',')p++;}WS=atof(v[3]);WO=atof(v[4]);GAP=atoi(v[5]);long M=atol(v[6]);int RS=atoi(v[7]);mt19937 r(atoi(v[8]));uniform_real_distribution<double>u(0,1);
 for(int i=1;i<=V;i++)for(int j=i+1;j<=V;j++)id[i][j]=id[j][i]=np++;for(int i=0;i<N;i++){int k=0;for(int j=0;j<V;j++){if(scanf("%d",&W[i][j])!=1)return 1;at[i][W[i][j]]=j/4;for(int q=j/4*4;q<j;q++)pr[i][k++]=id[W[i][q]][W[i][j]];}}
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){for(int x=1;x<=V;x++)cs[i][j]+=at[i][x]==at[j][x];for(int x=0;x<V/4*6;x++)for(int y=0;y<V/4*6;y++)co[i][j]+=pr[i][x]==pr[j][y];}
 S b0;int n=0;for(int x:B){b0.b.push_back({});while(x--)b0.b.back().push_back(n++);}S best=b0;double bc=1e18;
 for(int q=0;q<RS;q++){S s=b0;shuffle(s.b.begin(),s.b.end(),r);for(auto&x:s.b)shuffle(x.begin(),x.end(),r);double c=cost(s,1e18);for(long m=0;m<M;m++){double T=8*pow(0.03,(double)m/M);S t=s;int k=r()%10;if(!k)swap(t.b[r()%B.size()],t.b[r()%B.size()]);else{auto&x=t.b[r()%B.size()];int i=r()%x.size(),j=r()%x.size();if(i==j)continue;if(k<5)swap(x[i],x[j]);else if(i>j)swap(i,j),reverse(x.begin()+i,x.begin()+j+1);else rotate(x.begin()+i,x.begin()+i+1,x.begin()+j+1);}
   double lim=c-T*log(u(r)+1e-12),d=cost(t,lim);if(d<=lim){c=d;s=t;if(c<bc){bc=c;best=s;}}}}
 cost(best,1e18);printf("%.2f %d %d %d %d %d",bc,st,op,s2,ss,gp);for(auto&b:best.b)printf(" %zu",b.size());puts("");for(auto&b:best.b)for(int w:b){for(int x=0;x<V;x++)printf("%d ",W[w][x]);puts("");}}

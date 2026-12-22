// The family of starter.py in three steps: (1) anneal pattern 1 alone (no pair orbit twice, no lane residue twice);
// (2) pattern 2 by exact cover: it must meet every pair orbit pattern 1 missed, others at most once; lanes by backtracking, which
// forces its fixed week; (3) pattern 3 by exact cover: exactly the pair orbits met once so far; lanes by backtracking.
// Trio orbits already used are not offered again, so {i,j,k} is the only repeated trio.
// usage: chain n seed seconds T nodes_for_pattern_2 nodes_for_pattern_3   -> "SOL n  base1 fixed1 base2 fixed2 base3" (places in lane order)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <map>
#include <set>
#include <array>
#include <vector>
#include <chrono>
#include <algorithm>
using namespace std; typedef unsigned long long u64;
int n,m,v; u64 S[2]; inline u64 rnd(){u64 a=S[0],b=S[1];S[0]=b;a^=a<<23;S[1]=a^b^(a>>17)^(b>>26);return S[1]+b;}
inline double uf(){return (rnd()>>11)*0x1p-53;}
int orb[60][60],NO,bad=-1; int B[3][60],Fx[2][4],cov[2][2000],tot[2000],res[2][3][64],cost;
inline void addo(int k,int o,int s){ if(o==bad){cost+=3*s;return;}
  if(s>0){ if(cov[k][o]++>=1)cost++; if(tot[o]++==0)cost--; } else { if(--cov[k][o]>=1)cost--; if(--tot[o]==0)cost++; } }
inline void addr(int k,int c,int d,int s){ if(s>0){ if(res[k][c][d]++>=1)cost++; } else { if(--res[k][c][d]>=1)cost--; } }
inline void lane(int k,int l,int s){ int*b=B[k]+3*l; addo(k,orb[b[0]][b[1]],s);addo(k,orb[b[0]][b[2]],s);addo(k,orb[b[1]][b[2]],s);
  for(int i=0;i<3;i++){int p=b[i]; if(p>=3*m){ if(l==m)cost+=2*s; continue;} addr(k,p/m,l==m?m:(l-p%m+m)%m,s);} }
inline void fixw(int k,int s){int*f=Fx[k]; int a=f[1],b=m+f[2],c=2*m+f[3]; addo(k,orb[a][b],s);addo(k,orb[a][c],s);addo(k,orb[b][c],s);
  for(int i=0;i<3;i++)addr(k,i,(f[0]-f[i+1]+m)%m,s);}
array<int,3> canon(int a,int b,int c){ array<int,3> best={999,999,999}; for(int s=0;s<m;s++){auto f=[&](int p){return p>=3*m?p:p/m*m+(p%m+s)%m;};array<int,3>t={f(a),f(b),f(c)};sort(t.begin(),t.end());if(t<best)best=t;}return best;}
vector<array<int,3>> AT; vector<array<int,3>> CT; // all trios, their orbit names
vector<array<int,6>> op; vector<int> opt; vector<vector<int>> inc; int NI,itemorb[400]; long nodes,cap; bool done_[400]; int cnt[400]; vector<char> alive; vector<int> pick; long covers,lanesTried,laneNodes;
int stage; set<array<int,3>> used0; int NP; long cov2,lan2;
bool lanes3(){ // pick = n trios; one transversal on F, others on Z_m with all residues of a class different
  (stage==3?covers:cov2)++; for(int f=0;f<n;f++){auto&t=AT[opt[pick[f]]]; if(!(t[0]/m==0&&t[1]/m==1&&t[2]/m==2))continue; vector<int> o; for(int i=0;i<n;i++)if(i!=f)o.push_back(opt[pick[i]]);
    sort(o.begin(),o.end(),[&](int a,int b){return (AT[a][2]>=3*m)<(AT[b][2]>=3*m);}); u64 used[4]={0,0,0,0}; int at[64];
    auto rec=[&](auto&&self,int i)->bool{ if(i==m){ if(stage==3)return true; int d[3];for(int k=0;k<3;k++)for(d[k]=0;used[k]>>d[k]&1;d[k]++); lan2++;
        int y=(d[0]-d[1]+m)%m,z=(d[0]-d[2]+m)%m,p=m+y,q=2*m+z; int os[3]={orb[0][p],orb[0][q],orb[p][q]}; for(int o:os)for(int u:pick)for(int e=3;e<6;e++)if(op[u][e]>=0&&itemorb[op[u][e]]==o)return false;
        if(used0.count(canon(0,p,q)))return false; for(int o:os)if(tot[o]==0)return false; Fx[1][0]=d[0];Fx[1][1]=0;Fx[1][2]=y;Fx[1][3]=z; return true;} for(int l=0;l<m;l++){ if(i==0&&l)break; if(used[3]>>l&1)continue; u64 sv[4];memcpy(sv,used,32);bool ok=true;
        for(int q:AT[o[i]]){if(q>=3*m)continue;int c=q/m,d=(l-q%m+m)%m;if(used[c]>>d&1){ok=false;break;}used[c]|=1ull<<d;} if(ok){used[3]|=1ull<<l;at[l]=o[i];if(self(self,i+1))return true;} memcpy(used,sv,32);} return false;};
    if(rec(rec,0)){for(int l=0;l<m;l++)for(int i=0;i<3;i++)B[stage-1][3*l+i]=AT[at[l]][i];for(int i=0;i<3;i++)B[stage-1][3*m+i]=t[i];return true;} } return false;}
bool cover(int d){ if(d==n)return lanes3(); if(++nodes>cap)return false; int bi=-1,bc=1e9; for(int i=0;i<NP;i++)if(!done_[i]&&cnt[i]<bc){bc=cnt[i];bi=i;} if(bc==0)return false;
  vector<int> c; for(int x:inc[bi])if(alive[x])c.push_back(x); for(int i=c.size()-1;i>0;i--)swap(c[i],c[rnd()%(i+1)]);
  for(int x:c){ vector<int> rem; for(int it:op[x]){ if(it<0)continue; done_[it]=true; for(int y:inc[it])if(alive[y]){alive[y]=0;rem.push_back(y);for(int z:op[y])if(z>=0)cnt[z]--;} }
    pick.push_back(x); bool r=cover(d+1); if(r)return true; pick.pop_back(); for(int y:rem){alive[y]=1;for(int z:op[y])if(z>=0)cnt[z]++;} for(int it:op[x])if(it>=0)done_[it]=false; if(nodes>cap)return false; }
  return false; }
int main(int c,char**a){ n=atoi(a[1]);m=n-1;v=3*n;S[0]=atoi(a[2])*0x9E3779B97F4A7C15ULL+1;S[1]=88172645463325252ULL;for(int i=0;i<50;i++)rnd();
  double tl=atof(a[3]),T=atof(a[4]);cap=atol(a[5]);
  map<array<int,3>,int> id; for(int p=0;p<v;p++)for(int q=p+1;q<v;q++){array<int,3>k; if(p>=3*m)k={9,9,9}; else if(q>=3*m)k={p/m,3,q}; else{int d=((q%m)-(p%m)+m)%m; if(p/m==q/m)d=min(d,m-d); k={p/m,q/m,d};}
    if(!id.count(k)){int z=id.size();id[k]=z; if(k[0]==9)bad=z;} orb[p][q]=orb[q][p]=id[k];} NO=id.size();
  for(int p=0;p<v;p++)for(int q=p+1;q<v;q++)for(int r=q+1;r<v;r++){int x=orb[p][q],y=orb[p][r],z=orb[q][r]; if(x==bad||y==bad||z==bad||x==y||x==z||y==z)continue; AT.push_back({p,q,r});CT.push_back(canon(p,q,r));}
  auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; long p1=0,p2=0,c2=0,f2=0,c3=0,f3=0,sols=0; long cap2=atol(a[5]),cap3=atol(a[6]);
  auto build=[&](int st){ stage=st; vector<int> item(NO,-1); NI=v; // primary items first
    for(int o=0;o<NO;o++)if(o!=bad&&tot[o]==(st==2?0:1)){itemorb[NI]=o;item[o]=NI++;} NP=NI; if(st==2)for(int o=0;o<NO;o++)if(o!=bad&&tot[o]==1){itemorb[NI]=o;item[o]=NI++;}
    op.clear();opt.clear();inc.assign(NI,{}); memset(cnt,0,sizeof cnt);memset(done_,0,sizeof done_);
    for(size_t i=0;i<AT.size();i++){auto&t=AT[i];int x=item[orb[t[0]][t[1]]],y=item[orb[t[0]][t[2]]],z=item[orb[t[1]][t[2]]];if(x<0||y<0||z<0||used0.count(CT[i]))continue;
      int e=op.size();op.push_back({t[0],t[1],t[2],x,y,z});opt.push_back(i);for(int q:op[e]){inc[q].push_back(e);cnt[q]++;}}
    alive.assign(op.size(),1);pick.clear();nodes=0;cap=st==2?cap2:cap3; bool r=cover(0); if(st==2){(nodes>cap?c2:f2)++;}else (nodes>cap?c3:f3)++; return r; };
  while(el()<tl){ // pattern 1: cost counts only repeats inside the pattern (tot is held at 1 so that missing orbits cost nothing)
    memset(cov,0,sizeof cov);memset(res,0,sizeof res);for(int o=0;o<NO;o++)tot[o]=1;cost=0;
    for(int i=0;i<v;i++)B[0][i]=i; for(int i=v-1;i>0;i--)swap(B[0][i],B[0][rnd()%(i+1)]); for(int l=0;l<n;l++)lane(0,l,1);for(int i=0;i<4;i++)Fx[0][i]=rnd()%m;fixw(0,1);
    long mv=0; while(cost&&++mv<50000000){int o=cost,r=rnd()%40;
      if(r<2){int i=rnd()%4,old=Fx[0][i];fixw(0,-1);Fx[0][i]=rnd()%m;fixw(0,1); if(cost>o&&uf()>=exp((o-cost)/T)){fixw(0,-1);Fx[0][i]=old;fixw(0,1);} continue;}
      int i,j,w=1; if(r<8){i=3*(rnd()%n);j=3*(rnd()%n);w=3;}else{i=rnd()%v;j=rnd()%v;} int l1=i/3,l2=j/3;if(l1==l2)continue; auto sw=[&]{for(int z=0;z<w;z++)swap(B[0][i+z],B[0][j+z]);};
      lane(0,l1,-1);lane(0,l2,-1);sw();lane(0,l1,1);lane(0,l2,1); if(cost>o&&uf()>=exp((o-cost)/T)){lane(0,l1,-1);lane(0,l2,-1);sw();lane(0,l1,1);lane(0,l2,1);} }
    if(cost)continue; p1++; for(int o=0;o<NO;o++)tot[o]--; // now 0 = missed, 1 = met
    used0.clear(); auto usek=[&](int k){for(int l=0;l<n;l++)used0.insert(canon(B[k][3*l],B[k][3*l+1],B[k][3*l+2])); used0.insert(canon(Fx[k][1],m+Fx[k][2],2*m+Fx[k][3]));}; usek(0);
    if(!build(2))continue; p2++; memset(cov[1],0,sizeof cov[1]); memset(res[1],0,sizeof res[1]); for(int l=0;l<n;l++)lane(1,l,1); fixw(1,1);
    bool ok=true; for(int o=0;o<NO;o++)if(o!=bad&&(tot[o]<1||tot[o]>2))ok=false; for(int k=0;k<3;k++)for(int d=0;d<m;d++)if(res[1][k][d]!=1)ok=false; if(!ok){fprintf(stderr,"internal check failed\n");return 1;}
    usek(1); if(build(3)){sols++;printf("SOL %d",n);for(int k=0;k<3;k++){for(int i=0;i<v;i++)printf(" %d",B[k][i]);if(k<2)for(int i=0;i<4;i++)printf(" %d",Fx[k][i]);}puts("");fflush(stdout);}
    fprintf(stderr,"%.0fs pattern 1: %ld; pattern-2 covers cut/finished %ld/%ld, groupings %ld, lanes %ld, valid %ld; pattern-3 covers cut/finished %ld/%ld, groupings %ld; SOLVED %ld\n",el(),p1,c2,f2,cov2,lan2,p2,c3,f3,covers,sols); }
  fprintf(stderr,"end %.0fs pattern 1: %ld; pattern-2 covers cut/finished %ld/%ld, groupings %ld, lanes %ld, valid %ld; pattern-3 covers cut/finished %ld/%ld, groupings %ld; SOLVED %ld\n",el(),p1,c2,f2,cov2,lan2,p2,c3,f3,covers,sols); }

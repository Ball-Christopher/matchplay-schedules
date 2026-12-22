// 12 bowlers: every laning with excess 27 and exact season lanes of the rounds that reach it (each pattern then sits at its own
// minimum 12, 12, 3), and for each the best order of patterns and weeks.  First week's lanes fixed (lane pairs can be renamed).
// usage: best12 d12.txt weight_same_lane weight_consecutive weight_spread2 weight_repeated_trio
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
#include <set>
using namespace std; struct Ln{array<signed char,48> n; array<int,4> pm;}; int G[15400][4][3],P4[24][4];
int main(int c,char**a){ int ws=atoi(a[2]),wc=atoi(a[3]),wp=atoi(a[4]),wr=atoi(a[5]); int p[4]={0,1,2,3},k=0;do{for(int i=0;i<4;i++)P4[k][i]=p[i];k++;}while(next_permutation(p,p+4));
  FILE*f=fopen(a[1],"r");char L[999];vector<array<int,11>> D;while(fgets(L,999,f)){if(L[0]=='C'){int i,n;sscanf(L+2,"%d%n",&i,&n);char*q=L+2+n;for(int t=0;t<12;t++)G[i][t/3][t%3]=strtol(q,&q,10);}else{array<int,11> d;char*q=L+2;for(int t=0;t<11;t++)d[t]=strtol(q,&q,10);D.push_back(d);}} // weeks 0-2, 3-6, 7-10
  int st[4]={0,3,7,11}; long best=1e9,minst=99; map<int,long> hist; long rounds=0,joint=0;
  for(auto&d:D){ vector<Ln> S[3]; for(int b=0;b<3;b++){int w=st[b+1]-st[b],tot=1;for(int i=0;i<w;i++)tot*=24; int lim=b?12:3; for(int x=0;x<tot;x++){ if(b==1&&x%24)continue; Ln s;s.n.fill(0);s.pm={0,0,0,0};int y=x;for(int i=0;i<w;i++,y/=24){s.pm[i]=y%24;for(int t=0;t<4;t++)for(int q:G[d[st[b]+i]][t])s.n[4*q+P4[y%24][t]]++;} int e=0;for(int z:s.n)e+=max(0,z-1)+(b&&!z);if(e<=lim)S[b].push_back(s);} }
    if(S[0].empty()||S[1].empty()||S[2].empty())continue; long j0=joint; int M[11][11];bool pr[11][66]={};int id=0,ix[12][12];for(int x=0;x<12;x++)for(int y=x+1;y<12;y++)ix[x][y]=id++; for(int w=0;w<11;w++)for(auto&t:G[d[w]])pr[w][ix[t[0]][t[1]]]=pr[w][ix[t[0]][t[2]]]=pr[w][ix[t[1]][t[2]]]=1; int rep=0; {map<array<int,3>,int> m;for(int w:d)for(auto&t:G[w])if(m[{t[0],t[1],t[2]}]++)rep++;} for(int x=0;x<11;x++)for(int y=0;y<11;y++){M[x][y]=0;for(int e=0;e<66;e++)M[x][y]+=pr[x][e]&&pr[y][e];}
    for(auto&A:S[1])for(auto&B:S[2]){ int u=0;for(int z=0;z<48&&u<=0;z++)if(A.n[z]+B.n[z]>3||A.n[z]+B.n[z]<1)u=1; if(u)continue; for(auto&C:S[0]){ bool ok=true;for(int z=0;z<48&&ok;z++){int s=A.n[z]+B.n[z]+C.n[z];ok=s==2||s==3;} if(!ok)continue; joint++;
        int ln[11][12];const Ln*q[3]={&C,&A,&B};for(int b=0;b<3;b++)for(int w=st[b];w<st[b+1];w++)for(int t=0;t<4;t++)for(int x:G[d[w]][t])ln[w][x]=P4[q[b]->pm[w-st[b]]][t]; int cs[11][11],S2[11][11];for(int x=0;x<11;x++)for(int y=0;y<11;y++){int s=0;for(int z=0;z<12;z++)s+=ln[x][z]==ln[y][z];S2[x][y]=s;cs[x][y]=ws*s+wc*M[x][y];}
        int bo[3]={0,1,2};do{ // cheapest inside path for every (first,last) of a block
          int o[3][4][4],arg[3][4][4];for(int b=0;b<3;b++){memset(o[b],63,sizeof o[b]);int w=st[b+1]-st[b],h[4]={0,1,2,3};do{int s=0;for(int i=1;i<w;i++)s+=cs[st[b]+h[i-1]][st[b]+h[i]];int&r=o[b][h[0]][h[w-1]];if(s<r){r=s;arg[b][h[0]][h[w-1]]=h[0]|h[1]<<2|h[2]<<4|h[3]<<6;}}while(next_permutation(h,h+w));}
          int x=bo[0],y=bo[1],z=bo[2];for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(o[x][i][j]<1e8)for(int k1=0;k1<4;k1++)for(int l=0;l<4;l++)if(o[y][k1][l]<1e8)for(int m=0;m<4;m++)for(int n=0;n<4;n++)if(o[z][m][n]<1e8){ int v=o[x][i][j]+o[y][k1][l]+o[z][m][n]+cs[st[x]+j][st[y]+k1]+cs[st[y]+l][st[z]+m]+wr*rep; if(v>=best)continue;
            vector<int> sq;int ar[3]={arg[x][i][j],arg[y][k1][l],arg[z][m][n]};for(int b=0;b<3;b++)for(int w=0;w<st[bo[b]+1]-st[bo[b]];w++)sq.push_back(st[bo[b]]+(ar[b]>>2*w&3)); int mt[66]={0},s2=0,s3=0;for(int w:sq){int lo=9,hi=0;for(int e=0;e<66;e++){mt[e]+=pr[w][e];lo=min(lo,mt[e]);hi=max(hi,mt[e]);}s2+=hi-lo==2;s3+=hi-lo>2;} v+=wp*s2+1000*s3; if(v>=best)continue; best=v;int ss=0,cc=0;for(int w=1;w<11;w++)ss+=S2[sq[w-1]][sq[w]],cc+=M[sq[w-1]][sq[w]];
            printf("cost %d same-lane %d consecutive %d spread2 %d repeated %d |%d %d %d|",v,ss,cc,s2,rep,st[x+1]-st[x],st[y+1]-st[y],st[z+1]-st[z]);for(int w:sq){int inv[4]={0,0,0,0};for(int t=0;t<4;t++)inv[ln[w][G[d[w]][t][0]]]=t;for(int t=0;t<4;t++)for(int e:G[d[w]][inv[t]])printf(" %d",e+1);}puts("");fflush(stdout);} }while(next_permutation(bo,bo+3)); } }
    if(joint>j0){rounds++;} }
  printf("rounds with excess 27: %ld, lanings %ld\n",rounds,joint); }

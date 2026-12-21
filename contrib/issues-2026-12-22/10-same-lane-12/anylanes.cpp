// Lower bounds with NO lane-balance rule: fewest same-lane moves over every lane assignment and week order, by consecutive-week meetings.
// Usage: anylanes MAXSPREAD
#include "core.h"
int main(int c,char**v){auto ds=load("designs.txt");int SP=atoi(v[1]);const int O=80,INF=1<<28;vector<int>f(2048*66*(O+1));
 for(int di=0;di<5;di++)for(int vac=-1;vac<12;vac++){D d=ds[di];d.init(vac,SP);fill(f.begin(),f.end(),INF);auto F=[&](int S,int s,int o)->int&{return f[(S*66+s)*(O+1)+o];};
  static int co[66][66];for(int a=0;a<66;a++)for(int b=0;b<66;b++)co[a][b]=d.stay(a/6,a%6,b/6,b%6);
  for(int w=0;w<11;w++)for(int p=0;p<6;p++)F(1<<w,w*6+p,0)=0;
  for(int S=1;S<2048;S++)if(d.spreadOK[S])for(int s=0;s<66;s++)if(S>>(s/6)&1)for(int o=0;o<=O;o++){int z=F(S,s,o);if(z<INF)for(int t=0;t<66;t++){int u=t/6;if(S>>u&1||!d.spreadOK[S|1<<u])continue;int e=o+d.opp[s/6][u];if(e>O)continue;int&q=F(S|1<<u,t,e);q=min(q,z+co[s][t]);}}
  printf("design %d vacant %d spread<=%d:",di,vac,SP);int b=INF;for(int o=0;o<=O;o++){int m=INF;for(int s=0;s<66;s++)m=min(m,F(2047,s,o));if(m<b){b=m;printf(" %d/%d",m,o);}}puts("");fflush(stdout);}}

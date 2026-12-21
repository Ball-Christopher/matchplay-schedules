// Exact fewest same-lane moves for one round of 12 in fours. For every lane assignment (exhaustive) and every week order
// (dynamic programme over sets of weeks), lists the trade-off front: consecutive-week meetings -> fewest same-lane moves, then least walking.
// Usage: solve1 DESIGN VACANT(-1 = none) MAXSPREAD MAXGAP [OUT]   (SHORT=1 in the environment: the empty slot stays on one outside lane pair)
#include "core.h"
int main(int c,char**v){ auto ds=load("designs.txt");D d=ds[atoi(v[1])];int vac=atoi(v[2]),SP=atoi(v[3]),G=atoi(v[4]);d.init(vac,SP);
  const int O=100,INF=1<<28; vector<int> f(2048*11*(O+1)); vector<int> front(O+1,INF);vector<array<int,22>> sol(O+1);vector<u8> ok(2048); long na=0;
  lanes(d,vac<0?1:0,[&](const array<u8,11>&A0){if(getenv("SHORT")){int l0=PM[A0[0]][d.g[0][vac]];for(int w=1;w<11;w++)if(PM[A0[w]][d.g[w][vac]]!=l0)return;} na++; gapOK(d,A0,G,ok.data());
    for(int mid=0;mid<3;mid++){ // which lane is in the middle: only walking changes
      if(getenv("SHORT")&&PM[A0[0]][d.g[0][vac]]==mid)continue; int nm[3];nm[mid]=1;nm[(mid+1)%3]=0;nm[(mid+2)%3]=2; auto L=[&](int w,int g){return nm[PM[A0[w]][g]];};
      int co[11][11];for(int a=0;a<11;a++)for(int b=0;b<11;b++){co[a][b]=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++){int z=abs(L(a,i)-L(b,j));co[a][b]+=d.ov[a][b][i][j]*(z?z:1000);}}
      fill(f.begin(),f.end(),INF);auto F=[&](int S,int l,int o)->int&{return f[(S*11+l)*(O+1)+o];};
      for(int w=0;w<11;w++)if(ok[1<<w])F(1<<w,w,0)=0;
      for(int S=1;S<2048;S++)if(ok[S])for(int l=0;l<11;l++)if(S>>l&1)for(int u=0;u<11;u++)if(!(S>>u&1)&&ok[S|1<<u]){int e=d.opp[l][u];for(int o=0;o+e<=O;o++){int z=F(S,l,o);if(z<INF){int&t=F(S|1<<u,u,o+e);t=min(t,z+co[l][u]);}}}
      for(int o=0;o<=O;o++)for(int l=0;l<11;l++)if(F(2047,l,o)<front[o]){front[o]=F(2047,l,o); // trace back
        int S=2047,x=l,oo=o;array<int,22> r;for(int k=10;k>=0;k--){r[2*k]=x;int m=0;for(int g=0;g<3;g++)m=m*3+L(x,g);r[2*k+1]=m;if(!k)break;int T=S^(1<<x),got=-1;for(int y=0;y<11;y++)if(T>>y&1){int e=d.opp[y][x];if(oo>=e&&F(T,y,oo-e)+co[y][x]==F(S,x,oo)){got=y;break;}}S=T;oo-=d.opp[got][x];x=got;}sol[o]=r;}
    }});
  printf("design %s vacant %d spread<=%d gap<=%d assignments %ld:",v[1],vac,SP,G,na);int b=INF;for(int o=0;o<=O;o++)if(front[o]<b){b=front[o];printf(" [%d meet: %d stay %d walk]",o,b/1000,b%1000);
    if(c>5){FILE*h=fopen(v[5],"a");fprintf(h,"%s %d %d %d %d %d",v[1],vac,SP,o,b/1000,b%1000);for(int x:sol[o])fprintf(h," %d",x);fputs("\n",h);fclose(h);}}
  puts("");}

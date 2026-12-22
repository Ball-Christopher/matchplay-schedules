/* 20 bowlers, 7 weeks of five foursomes, every couple shares a group, no trio shares two groups (needed for 0/2/5). No symmetry.
   Cost = couples never together + P * trios repeated. Then scoring test and exact-lane test. usage: s20 seed sec moves T0 T1 P K out */
#define main main_sym
#include "sym.cpp"
#undef main
int main(int ac,char**a){v=20;R=7;G=5;s=(atoll(a[1])+1)*0x9E3779B97F4A7C15ULL;for(int i=0;i<9;i++)rn(2);double TL=atof(a[2]);long N=atol(a[3]);double A0=atof(a[4]),A1=atof(a[5]);int P=atoi(a[6]),K=atoi(a[7]);
 static int c[20][20];static uint32_t m[35];int Q[7][20];map<int,long> hs,bk;clock_t t0=clock();long runs=0,des=0,neu=0,tot=0,sc=0,zero=0;set<uint64_t> seen;
 while((clock()-t0)/1e6<TL){runs++;memset(c,0,sizeof c);memset(m,0,sizeof m);for(int w=0;w<7;w++){for(int i=0;i<20;i++)Q[w][i]=i;for(int i=19;i>0;i--)swap(Q[w][i],Q[w][rn(i+1)]);for(int i=0;i<20;i++)m[w*5+i/4]|=1u<<Q[w][i];}
  for(auto b:m)for(int i=0;i<20;i++)for(int j=0;j<20;j++)if(i!=j&&(b>>i&1)&&(b>>j&1))c[i][j]++;
  auto tr=[&](uint32_t b,int w){int n=0;for(int k=0;k<35;k++)n+=(k/5!=w)&(__builtin_popcount(m[k]&b)>=3);return n;};
  int U=0,X=0;for(int i=0;i<20;i++)for(int j=0;j<i;j++)U+=!c[i][j];for(int k=0;k<35;k++)X+=tr(m[k],k/5);X/=2;int E=U+P*X,best=E;double T=A0;
  for(long it=0;it<N&&E;it++){if(!(it&1023))T=A0*pow(A1/A0,(double)it/N);int w=rn(7),i=rn(20),j=rn(20);if(i/4==j/4)continue;tot++;int*q=Q[w],x=q[i],y=q[j],gi=i/4,gj=j/4;uint32_t A=m[w*5+gi]&~(1u<<x),B=m[w*5+gj]&~(1u<<y);int d=0;
   for(uint32_t t=A;t;t&=t-1){int z=__builtin_ctz(t);d+=(c[x][z]==1)-(c[y][z]==0);}for(uint32_t t=B;t;t&=t-1){int z=__builtin_ctz(t);d+=(c[y][z]==1)-(c[x][z]==0);}
   if(d>0&&d>T*20)continue;double lim=T*-log((rn(1u<<30)+1.0)/(1u<<30));if(d-2*P*2>lim)continue;d+=P*(tr(A|1u<<y,w)+tr(B|1u<<x,w)-tr(A|1u<<x,w)-tr(B|1u<<y,w));if(d>lim)continue;
   E+=d;for(uint32_t t=A;t;t&=t-1){int z=__builtin_ctz(t);c[x][z]--;c[z][x]--;c[y][z]++;c[z][y]++;}for(uint32_t t=B;t;t&=t-1){int z=__builtin_ctz(t);c[y][z]--;c[z][y]--;c[x][z]++;c[z][x]++;}q[i]=y;q[j]=x;m[w*5+gi]=A|1u<<y;m[w*5+gj]=B|1u<<x;if(E<best)best=E;}
  hs[best]++;if(E)continue;des++;for(int i=0;i<20;i++)for(int j=0;j<i;j++)if(!c[i][j]){puts("MISCOUNT");return 1;}vector<uint32_t> bl(m,m+35);uint64_t h=inv(bl);if(!seen.insert(h).second)continue;neu++;
  vector<vector<uint32_t>> W(7);Season S;S.v=20;S.G=5;S.R=7;S.w.resize(7);for(int k=0;k<35;k++){W[k/5].push_back(m[k]);vector<int> p;for(int i=0;i<20;i++)if(m[k]>>i&1)p.push_back(i);S.w[k/5].push_back(p);}bool ok=score2(W);sc+=ok;if(P&&!ok)continue;
  int b=99;for(int k=0;k<=K;k++){ColSolver C;int r=C.solve(S,k,2000000);if(!k)zero+=C.ncol==0;if(r==1){b=k;auto L=C.lanes();FILE*o=fopen(a[8],"a");fprintf(o,"SOLVED %d ",k);for(int w=0;w<7;w++)for(int g=0;g<5;g++){fprintf(o,"%d",L[w][g]);for(int p:S.w[w][g])fprintf(o," %d",p);fprintf(o,g<4?",":w<6?"|":"\n");}fclose(o);printf("s20 seed %s: %d off, score %d, design %ld %.0fs\n",a[1],k,ok,neu,(clock()-t0)/1e6);fflush(stdout);break;}}bk[b]++;}
 double sec=(clock()-t0)/1e6;printf("s20 seed %s: runs %ld solved %ld new %ld scorable %ld, no exact lane season %ld, %.1fM moves/s; left:",a[1],runs,des,neu,sc,zero,tot/sec/1e6);int k=0;for(auto&p:hs)if(k++<6)printf(" %d:%ld",p.first,p.second);printf("; off:");for(auto&p:bk)printf(" %d:%ld",p.first,p.second);puts("");}

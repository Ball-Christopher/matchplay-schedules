// Job reader shared by the programs here. A place = seat type of a block; a route = one couple's places, week by week.
#pragma once
#include "guard.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;typedef unsigned long long u64;typedef unsigned char u8;typedef unsigned __int128 u128;
static inline int pc(u128 x){return __builtin_popcountll((u64)x)+__builtin_popcountll((u64)(x>>64));}
struct Pl{int w,b,inv,cap,in,d1,d2,fx;int st;}; // st = state bits: fixed bowlers met | own match | night of 1 | night of 2
struct Job{char id[32];int f,s,nw,fix[16],all;vector<Pl>P;vector<int>b0,b1;/*places of block*/ vector<int>wb0,wb1;/*blocks of week*/ int X[128][128];u128 N1[128],N2[128];
  bool read(FILE*fp){char t[8];if(fscanf(fp,"%7s %31s %d %d %d",t,id,&f,&s,&nw)!=5)return false;P.clear();b0.clear();b1.clear();wb0.clear();wb1.clear();memset(X,0,sizeof X);
    for(int w=0;w<nw;w++){int nb;if(fscanf(fp,"%d %d",&fix[w],&nb)!=2)exit(2);wb0.push_back(b0.size());for(int b=0;b<nb;b++){int inv,np;if(fscanf(fp,"%d %d",&inv,&np)!=2)exit(2);int o=P.size();b0.push_back(o);
        for(int i=0;i<np;i++){Pl p;p.w=w;p.b=b0.size()-1;p.inv=inv;if(fscanf(fp,"%d %d %d %d %d",&p.cap,&p.in,&p.d1,&p.d2,&p.fx)!=5)exit(2);p.st=p.fx|p.in<<f|p.d1<<(f+1)|p.d2<<(f+2);P.push_back(p);}
        int nc;if(fscanf(fp,"%d",&nc)!=1)exit(2);for(int i=0;i<nc;i++){int a,c,m;if(fscanf(fp,"%d %d %d",&a,&c,&m)!=3)exit(2);X[o+a][o+c]=X[o+c][o+a]=m;}b1.push_back(P.size());}
      wb1.push_back(b0.size());}
    int n=P.size();if(n>128){puts("too many places");exit(2);}for(int i=0;i<n;i++){N1[i]=N2[i]=0;for(int j=0;j<n;j++){if(X[i][j]>=1)N1[i]|=(u128)1<<j;if(X[i][j]>=2)N2[i]|=(u128)1<<j;}}
    // totals that must hold
    int c[4]={0},x=0,v[8]={0};for(int w=0;w<nw;w++){int t=0;for(auto&p:P)if(p.w==w)t+=p.cap;if(t!=(fix[w]?s:2*s)){printf("bad week %d\n",w);exit(3);}}
    for(auto&p:P){c[0]+=p.cap*p.in;c[1]+=p.cap*p.d1;c[2]+=p.cap*p.d2;for(int i=0;i<f;i++)if(p.fx>>i&1)v[i]+=p.cap;}
    for(int i=0;i<n;i++)for(int j=0;j<=i;j++)x+=X[i][j]*(i==j?P[i].cap*(P[i].cap-1)/2:P[i].cap*P[j].cap);
    all=0;for(auto&p:P)all|=p.st; // controls without nights of 1 and 2 leave those bits out
    bool ok=c[0]==s&&(c[1]==s||!c[1])&&(c[2]==s||!c[2])&&x==s*(s-1);for(int i=0;i<f;i++)ok&=v[i]==s;if(!ok){printf("bad totals %s: %d %d %d meets %d\n",id,c[0],c[1],c[2],x);exit(3);}
    return true;}
  bool samep(int a,int b)const{const Pl&x=P[a],&y=P[b];return x.inv==y.inv&&x.cap==y.cap&&x.st==y.st;}
  bool sameb(int a,int b)const{if(b1[a]-b0[a]!=b1[b]-b0[b]||P[b0[a]].w!=P[b0[b]].w)return false;for(int i=0;i<b1[a]-b0[a];i++){if(!samep(b0[a]+i,b0[b]+i))return false;for(int j=0;j<=i;j++)if(X[b0[a]+i][b0[a]+j]!=X[b0[b]+i][b0[b]+j])return false;}return true;}
  bool samew(int a,int b)const{if(fix[a]!=fix[b]||wb1[a]-wb0[a]!=wb1[b]-wb0[b])return false;for(int i=0;i<wb1[a]-wb0[a];i++){int x=wb0[a]+i,y=wb0[b]+i;if(b1[x]-b0[x]!=b1[y]-b0[y])return false;for(int k=0;k<b1[x]-b0[x];k++){if(!samep(b0[x]+k,b0[y]+k))return false;for(int j=0;j<=k;j++)if(X[b0[x]+k][b0[x]+j]!=X[b0[y]+k][b0[y]+j])return false;}}return true;}
};
struct Opt{u8 p,q;int st;}; // week option: place, or two places (q=255 for a kept week)
static void options(const Job&J,vector<Opt>*o){for(int w=0;w<J.nw;w++){o[w].clear();int n=J.P.size();for(int i=0;i<n;i++)if(J.P[i].w==w){if(J.fix[w])o[w].push_back({(u8)i,255,J.P[i].st});else for(int j=i;j<n;j++)if(J.P[j].w==w){
      if(J.X[i][j]||(i==j&&J.P[i].cap<2)||(J.P[i].st&J.P[j].st))continue;o[w].push_back({(u8)i,(u8)j,J.P[i].st|J.P[j].st});}}}}

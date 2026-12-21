#include "core.h"
int main(){auto v=load("designs.txt");for(int i=0;i<(int)v.size();i++){v[i].init(-1,2);long n=0,m=0;lanes(v[i],1,[&](auto&){n++;});lanes(v[i],0,[&](auto&){m++;});int sp=0,s3=0;for(u8 x:v[i].spreadOK)sp+=x;v[i].init(-1,3);for(u8 x:v[i].spreadOK)s3+=x;
 printf("design %d: all exact %ld, one off %ld; subsets spread<=2 %d, <=3 %d; vacant:",i,m,n,sp,s3);
 for(int x=0;x<12;x++){v[i].init(x,2);long c=0;lanes(v[i],0,[&](auto&){c++;});printf(" %ld",c);}puts("");fflush(stdout);}}

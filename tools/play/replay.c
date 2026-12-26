// 見つけた操作を電源オンから再生し、クリアまでと、その後の画面を確かめる
// replay rom 面(16進) 操作 後の画面数 写真の間隔 写真の前置き [近さの表]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "core.h"
int main(int c,char**v){int lv=LV=strtol(v[2],0,16),post=atoi(v[4]),iv=atoi(v[5]);if(c>7&&!field(v[7]))return 1;core(v[1]);if(!enter(lv)){puts("入れない");return 3;}
 if(getenv("XF"))fr(1); // 探したときに写真を撮った分のずれ
 static uint8_t p[200000];FILE*f=fopen(v[3],"rb");int n=fread(p,1,200000,f);fclose(f);int lives=HR(0xffaa),dn=-1,fl=0;for(int i=0;i<n;i++){step(p[i]);if(p[i]>=0xe0)fl++;if(done(lv)){dn=i*4;break;}}
 char b[300];int k=0;if(dn>=0||1){keys(0);static uint8_t old[160*144*2];int still=0,mx=0;for(int i=0;i<post;i++){fr(1);if(dn<0&&done(lv))dn=n*4+i;if(iv&&i%iv==0){sprintf(b,"%s_%03d.ppm",v[6],k++);ppm(b);}
   if(getenv("PRESSA")&&i%240==239)press(KA,4,1);}}
 printf("%s 面%02x クリア%s (%d画面) 残り%d→%d 今の面%02x 地図%d,%d c5c2=%02x 写真%d 飛びこえ%d\n",v[1],lv,dn>=0?"○":"×",dn,lives,HR(0xffaa),HR(0xffa6),HR(0xffae),HR(0xffaf),M(0xc5c2),k,fl);return dn<0;}

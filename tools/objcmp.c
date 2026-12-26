// 物の床判定の修正で、敵や物の動きが変わった所をさがす：2つのROMを同じ飛びかたで並べ、最初に位置がずれた物を出す
// objcmp rom1 rom2 state boot 種 画面数
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <Core/gb.h>
static GB_gameboy_t*G[2];static int vb;static uint32_t px[2][256*224];
static void v0(GB_gameboy_t*x,GB_vblank_type_t t){vb=1;}
static uint32_t enc(GB_gameboy_t*x,uint8_t r,uint8_t gg,uint8_t b){return 0;}
static char*noi(GB_gameboy_t*x){return 0;}static void lg(GB_gameboy_t*x,const char*s,GB_log_attributes_t a){}
#define R(g,a) GB_safe_read_memory(g,a)
#define R2(g,a) (int16_t)(R(g,a)*256+R(g,(a)+1))
int main(int c,char**v){for(int i=0;i<2;i++){GB_gameboy_t*g=G[i]=GB_alloc();GB_init(g,GB_MODEL_DMG_B);GB_load_boot_rom(g,v[4]);GB_load_rom(g,v[1+i]);GB_set_vblank_callback(g,v0);GB_set_rgb_encode_callback(g,enc);GB_set_pixels_output(g,px[i]);GB_set_log_callback(g,lg);GB_set_async_input_callback(g,noi);GB_set_input_callback(g,noi);GB_set_turbo_mode(g,1,1);GB_set_rendering_disabled(g,1);GB_load_state(g,v[3]);}
 GB_gameboy_t*g=G[0];srand(atoi(v[5]));int N=atoi(v[6]),X=R2(g,0xdf05),Y=R2(g,0xdf07),ty=Y,d=1,lv=R(g,0xffa6),lc=0,st=0,rep=0;size_t sz=GB_get_save_state_size(g);uint8_t*S=malloc(sz);
 for(int f=0;f<N;f++){int cx=R2(g,0xde80),cy=R2(g,0xde82);if(cx==lc)st++;else st=0;lc=cx;if(st>60||abs(X-cx-80)>200){st=0;X=cx+80;d=-d;}if(rand()%60==0)ty=cy+rand()%200-30;if(rand()%400==0)d=-d;X+=2*d;if(X<16)X=16;Y+=Y<ty?2:Y>ty?-2:0;if(Y<20)Y=20;
  for(int i=0;i<2;i++){g=G[i];GB_write_memory(g,0xdf05,X>>8);GB_write_memory(g,0xdf06,X);GB_write_memory(g,0xdf07,Y>>8);GB_write_memory(g,0xdf08,Y);GB_write_memory(g,0xffad,1);GB_write_memory(g,0xffaa,9);vb=0;while(!vb)GB_run(g);}
  g=G[0];if(R(g,0xffa6)!=lv||R(G[1],0xffa6)!=lv)break;
  for(int k=0;k<8;k++){int o=0xc100+k*32;if(R(g,o)==255||R(G[1],o)==255)continue;int y0=R2(g,o+11),y1=R2(G[1],o+11),x0=R2(g,o+9),x1=R2(G[1],o+9);if(abs(y0-y1)>1||abs(x0-x1)>1){
    printf("%02x type %02x at %d,%d / ",lv,R(g,o+0x1e),x0,y0);for(int q=0;q<50;q++)for(int i=0;i<2;i++){vb=0;while(!vb)GB_run(G[i]);}printf("50f later %d / %d (alive %d %d)\n",R2(g,o+11),R2(G[1],o+11),R(g,o)!=255,R(G[1],o)!=255);
    rep++;GB_save_state_to_buffer(g,S);GB_load_state_from_buffer(G[1],S,sz);if(rep>40)return 0;break;}}}
 return 0;}

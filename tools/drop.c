// 面のあちこちから落として、着地するかミスになるかを調べる
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <Core/gb.h>
static GB_gameboy_t*g;static int vb;static uint32_t px[256*224];
static void v0(GB_gameboy_t*x,GB_vblank_type_t t){vb=1;}
static uint32_t enc(GB_gameboy_t*x,uint8_t r,uint8_t gg,uint8_t b){return 0;}
static char*noi(GB_gameboy_t*x){return 0;}static void lg(GB_gameboy_t*x,const char*s,GB_log_attributes_t a){}
#define R(a) GB_safe_read_memory(g,a)
#define R2(a) (R(a)*256+R((a)+1))
static void W2(int a,int v){GB_write_memory(g,a,v>>8);GB_write_memory(g,a+1,v);}
static void fr(){vb=0;while(!vb)GB_run(g);}
int main(int c,char**v){ // rom st boot xstep ystep
 g=GB_alloc();GB_init(g,GB_MODEL_DMG_B);GB_load_boot_rom(g,v[3]);GB_load_rom(g,v[1]);GB_set_vblank_callback(g,v0);GB_set_rgb_encode_callback(g,enc);GB_set_pixels_output(g,px);GB_set_log_callback(g,lg);GB_set_async_input_callback(g,noi);GB_set_input_callback(g,noi);GB_set_turbo_mode(g,1,1);GB_set_rendering_disabled(g,1);
 GB_load_state(g,v[2]);fr();int lv=R(0xffa6);int mx=(R(0xc5f5)-5)*32,my=(R(0xc5f6)-4)*32;int xs=atoi(v[4]),ys=atoi(v[5]);
 printf("LV %02x max %d %d\n",lv,mx,my);
 for(int y=60;y<my+60;y+=ys)for(int x=48;x<mx+140;x+=xs){GB_load_state(g,v[2]);
  int cx=x-80,cy=y-84;if(cx<4)cx=4;if(cx>mx)cx=mx;if(cy<0)cy=0;if(cy>my)cy=my;
  for(int k=0;k<4;k++){W2(0xdf05,x);W2(0xdf07,y);W2(0xde80,cx);W2(0xde82,cy);GB_write_memory(g,0xdf13,0x86);W2(0xdf0e,0);W2(0xdf10,0);fr();}
  int ly=-1,same=0,mxd=0,f,res=0,st=0;int life=R(0xffaa);
  for(f=0;f<2500;f++){fr();int Y=R2(0xdf07);st=R(0xdf13)&127;int d=Y-R2(0xde82);if(d>mxd)mxd=d;if(R(0xffa6)!=lv||R(0xffaa)<life){res=2;break;}if(R(0xdf67)){res=1;break;}if(Y==ly)same++;else same=0;ly=Y;if(same>10){res=3;break;}}
  printf("%d %d %d %d %d %d %x\n",x,y,res,ly,mxd,f,st);}
}

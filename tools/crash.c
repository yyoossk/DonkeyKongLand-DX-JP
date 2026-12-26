// でたらめ操作で長時間動かし、暴走・フリーズを調べる
#include <stdio.h>
#include <stdlib.h>
#include <Core/gb.h>
static unsigned rb[256][3];static int rn;static GB_gameboy_t*g;static int vb;static uint32_t px[256*224];
static void v0(GB_gameboy_t*x,GB_vblank_type_t t){vb=1;}
static uint32_t enc(GB_gameboy_t*x,uint8_t r,uint8_t gg,uint8_t b){return (r<<16)|(gg<<8)|b;}
static char*noi(GB_gameboy_t*x){return 0;}static void lg(GB_gameboy_t*x,const char*s,GB_log_attributes_t a){}
int main(int c,char**v){g=GB_alloc();GB_init(g,GB_MODEL_CGB_E);GB_load_boot_rom(g,v[3]);GB_load_rom(g,v[1]);GB_set_vblank_callback(g,v0);GB_set_rgb_encode_callback(g,enc);GB_set_pixels_output(g,px);GB_set_log_callback(g,lg);GB_set_async_input_callback(g,noi);GB_set_input_callback(g,noi);GB_set_turbo_mode(g,1,1);GB_load_state(g,v[2]);
 srand(atoi(v[4]));int N=atoi(v[5]),hold=0,k=0,bad=0,lost=0,mm=0,stuck=0,mst=0,le=-1,lv=0;unsigned long long seen=0;uint32_t lh=0;
 for(int f=0;f<N&&!bad;f++){if(!hold){k=0;int r=rand()%10;if(r<5)k|=1;else if(r<7)k|=2;if(rand()%7==0)k|=4;if(rand()%6==0)k|=8;if(rand()%2)k|=16;if(rand()%2)k|=32;if(rand()%25==0)k|=64;if(rand()%40==0)k|=128;hold=3+rand()%40;}hold--;
  for(int i=0;i<8;i++)GB_set_key_state(g,(GB_key_t[]){GB_KEY_RIGHT,GB_KEY_LEFT,GB_KEY_UP,GB_KEY_DOWN,GB_KEY_A,GB_KEY_B,GB_KEY_START,GB_KEY_SELECT}[i],k>>i&1);
  if(GB_safe_read_memory(g,0xffaa)<3)GB_write_memory(g,0xffaa,5);
  if(rand()%600==0)GB_write_memory(g,0xffad,1);
  vb=0;long st=0;while(!vb){int p=g->pc;if((p>=0x8000&&p<0xc000)||(p>=0xe000&&p<0xff80)||p==0x38){bad=p;break;}rb[rn&255][0]=p;rb[rn&255][1]=g->mbc_rom_bank;rb[rn++&255][2]=g->registers[GB_REGISTER_SP];GB_run(g);if(++st>2000000){bad=1;break;}}
  uint32_t h=0;for(int i=0;i<160*144;i+=7)h=h*31+px[i];if(h==lh)stuck++;else stuck=0;lh=h;if(stuck>mst)mst=stuck;
  int l=GB_safe_read_memory(g,0xffa6);if(l<64&&!(seen>>l&1)){seen|=1ull<<l;lv++;}
 }
 if(bad&&getenv("TR"))for(int i=rn-120;i<rn;i++)printf("%04x:%x/%04x ",rb[i&255][0],rb[i&255][1],rb[i&255][2]);
 printf("%s seed %s bad %x lv %d maxstill %d pc %04x bank %x\n",v[2],v[4],bad,lv,mst,g->pc,g->mbc_rom_bank);}

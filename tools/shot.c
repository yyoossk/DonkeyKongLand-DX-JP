// タルからタルへ、待ち時間をでたらめに変えて飛び続け、カメラ遅れで落ちる回数を数える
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
int main(int c,char**v){ // rom st boot x y cam? n verbose
 g=GB_alloc();GB_init(g,GB_MODEL_DMG_B);GB_load_boot_rom(g,v[3]);GB_load_rom(g,v[1]);GB_set_vblank_callback(g,v0);GB_set_rgb_encode_callback(g,enc);GB_set_pixels_output(g,px);GB_set_log_callback(g,lg);GB_set_async_input_callback(g,noi);GB_set_input_callback(g,noi);GB_set_turbo_mode(g,1,1);GB_set_rendering_disabled(g,1);

 static char*st[400];static int sx[400],sy[400];int n=1,q=0;size_t sz=GB_get_save_state_size(g);
 GB_load_state(g,v[2]);fr(); for(int i=0;i<200&&(R(0xdf13)&127)!=0x17;i++){if(i%40<6){W2(0xdf05,atoi(v[4]));W2(0xdf07,atoi(v[5]));}fr();}
 for(int i=0;i<4;i++)fr();GB_set_key_state(g,GB_KEY_A,0);printf("start st %x %d %d\n",R(0xdf13)&127,R2(0xdf05),R2(0xdf07));
 st[0]=malloc(sz);GB_save_state_to_buffer(g,(void*)st[0]);sx[0]=R2(0xdf05);sy[0]=R2(0xdf07);
 for(q=0;q<n&&q<300;q++)for(int w=0;w<150;w+=(w<12?1:5)){GB_load_state_from_buffer(g,(void*)st[q],sz);for(int i=0;i<w;i++)fr();
  if((R(0xdf13)&127)!=0x17){printf("X %d,%d auto w%d st %x\n",sx[q],sy[q],w,R(0xdf13)&127);}
  GB_write_memory(g,0xffad,1);GB_set_key_state(g,GB_KEY_A,1);fr();fr();GB_set_key_state(g,GB_KEY_A,0);int f,ms=0,vx=0,vy=0,s18=0,s=0;
  for(f=0;f<500;f++){fr();s=R(0xdf13)&127;if(s==0x18){ if(!s18){vx=(signed char)R(0xdf10);vy=(signed char)R(0xdf11);s18=1;} int dx=R2(0xdf05)-R2(0xde80),dy=R2(0xdf07)-R2(0xde82);if(dx<0||dx>168||dy<0||dy>144)ms++;}
   else if(s!=0x17)break; else if(s18&&f>6)break;}
  int X=R2(0xdf05),Y=R2(0xdf07);printf("%s %d,%d v%d,%d w%d -> %s %d,%d off %d\n",v[1],sx[q],sy[q],vx,vy,w,s==0x17?"B":"F",s==0x17?X:0,s==0x17?Y:0,ms);
  if(s==0x17){int k;for(k=0;k<n;k++)if(abs(sx[k]-X)<12&&abs(sy[k]-Y)<12)break;if(k==n&&n<300){st[n]=malloc(sz);GB_save_state_to_buffer(g,(void*)st[n]);sx[n]=X;sy[n]=Y;n++;}}
 }
 printf("%s barrels %d\n",v[1],n);}

// 2つのROMを同じ操作で並べて動かし、画面がちがうコマをさがす
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <Core/gb.h>
static GB_gameboy_t*g[2];static uint32_t px[2][256*224];static int vb[2];
static void v0(GB_gameboy_t*x,GB_vblank_type_t t){vb[0]=1;}static void v1(GB_gameboy_t*x,GB_vblank_type_t t){vb[1]=1;}
static uint32_t enc(GB_gameboy_t*x,uint8_t r,uint8_t gg,uint8_t b){return (r<<16)|(gg<<8)|b;}
static char*noi(GB_gameboy_t*x){return 0;}static void lg(GB_gameboy_t*x,const char*s,GB_log_attributes_t a){}
static void fr(int i){vb[i]=0;while(!vb[i])GB_run(g[i]);}
static void shot(int i,const char*n){FILE*f=fopen(n,"wb");fprintf(f,"P6 160 144 255\n");for(int k=0;k<160*144;k++){uint8_t c[3]={px[i][k]>>16,px[i][k]>>8,px[i][k]};fwrite(c,1,3,f);}fclose(f);}
int main(int c,char**v){ // rom1 st1 rom2 st2 boot cgb seed frames outprefix
 int cg=atoi(v[6]);srand(atoi(v[7]));int N=atoi(v[8]);
 for(int i=0;i<2;i++){g[i]=GB_alloc();GB_init(g[i],cg?GB_MODEL_CGB_E:GB_MODEL_DMG_B);GB_load_boot_rom(g[i],v[5]);GB_load_rom(g[i],v[1+2*i]);
  GB_set_vblank_callback(g[i],i?v1:v0);GB_set_rgb_encode_callback(g[i],enc);GB_set_pixels_output(g[i],px[i]);GB_set_log_callback(g[i],lg);GB_set_async_input_callback(g[i],noi);GB_set_input_callback(g[i],noi);
  GB_set_color_correction_mode(g[i],GB_COLOR_CORRECTION_DISABLED);GB_set_turbo_mode(g[i],1,1);GB_load_state(g[i],v[2+2*i]);}
 int FLY=getenv("FLY")?atoi(getenv("FLY")):0,fx=-1,fy=0,dir=1,dy=1,lc=-1,st=0,cxm=0,cym=0,seen=0;static uint8_t vis[64][64];
#define R(a) GB_safe_read_memory(g[0],a)
 int lv=GB_safe_read_memory(g[0],0xffa6),nd=0,sh=0,f,hold=0,k=0,last=-9,runs=0;int tot=0,maxd=0,diecnt=0;
 fr(0);fr(1);
 for(f=0;f<N;f++){ if(!hold){k=0;int r=rand()%10;if(r<6)k|=1;else if(r<8)k|=2;if(rand()%8==0)k|=4;if(rand()%6==0)k|=8;if(rand()%2)k|=16;if(rand()%2)k|=32;hold=4+rand()%50;}
  hold--;
  for(int i=0;i<2;i++){GB_set_key_state(g[i],GB_KEY_RIGHT,k&1);GB_set_key_state(g[i],GB_KEY_LEFT,k>>1&1);GB_set_key_state(g[i],GB_KEY_UP,k>>2&1);GB_set_key_state(g[i],GB_KEY_DOWN,k>>3&1);GB_set_key_state(g[i],GB_KEY_A,k>>4&1);GB_set_key_state(g[i],GB_KEY_B,k>>5&1);fr(i);}
  if(FLY){ if(fx<0){fx=R(0xdf05)*256+R(0xdf06);fy=R(0xdf07)*256+R(0xdf08);}
   int cx=R(0xde80)*256+R(0xde81),cy=R(0xde82)*256+R(0xde83); fx+=dir*3; if(fx<16)fx=16; if(cx>cxm)cxm=cx;if(cy>cym)cym=cy; if(!vis[cy>>6&63][cx>>7&63]){vis[cy>>6&63][cx>>7&63]=1;seen++;}
   if(cx==lc)st++;else st=0;lc=cx; if(st>40||abs(fx-cx-80)>200){st=0;fx=cx+80;dir=-dir; fy+=dy*80; if(fy>cy+260||fy<24){dy=-dy;fy=cy+72;}}
   int yy=fy+(f/8%16<8?f/8%8:8-f/8%8)*4; if(yy<20)yy=20;
   for(int i=0;i<2;i++){GB_write_memory(g[i],0xdf05,fx>>8);GB_write_memory(g[i],0xdf06,fx);GB_write_memory(g[i],0xdf07,yy>>8);GB_write_memory(g[i],0xdf08,yy);GB_write_memory(g[i],0xffad,GB_safe_read_memory(g[i],0xffad)|1);} }
  if(GB_safe_read_memory(g[0],0xffa6)!=lv||GB_safe_read_memory(g[1],0xffa6)!=lv){break;}
  int d=0;for(int q=0;q<160*144;q++)d+=px[0][q]!=px[1][q];
  if(d){nd++;tot+=d;if(d>maxd)maxd=d;if(f>last+60&&sh<3){char n[300];for(int i=0;i<2;i++){sprintf(n,"%s_%d_%d.ppm",v[9],sh,i);shot(i,n);}printf("  diff f=%d px=%d\n",f,d);sh++;}last=f;}
 }
 printf("cam %d %d seen %d ",cxm,cym,seen);printf("lv %02x seed %s frames %d diffframes %d maxpx %d | hram %02x %02x pc %04x %04x\n",lv,v[7],f,nd,maxd,GB_safe_read_memory(g[0],0xffad),GB_safe_read_memory(g[1],0xffad),g[0]->pc,g[1]->pc);
 return 0;}

// 面の中を飛び回り、出てくる物の種類と場所を集める（種類ごとに画面写真も1枚）
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <Core/gb.h>
static GB_gameboy_t*g;static int vb;static uint32_t px[256*224];
static void v0(GB_gameboy_t*x,GB_vblank_type_t t){vb=1;}
static uint32_t enc(GB_gameboy_t*x,uint8_t r,uint8_t gg,uint8_t b){return (r<<16)|(gg<<8)|b;}
static char*noi(GB_gameboy_t*x){return 0;}static void lg(GB_gameboy_t*x,const char*s,GB_log_attributes_t a){}
#define R(a) GB_safe_read_memory(g,a)
#define R2(a) (R(a)*256+R((a)+1))
static void W(int a,int v){GB_write_memory(g,a,v);}
int main(int c,char**v){ // rom state boot frames shotprefix
 g=GB_alloc();GB_init(g,GB_MODEL_CGB_E);GB_load_boot_rom(g,v[3]);GB_load_rom(g,v[1]);GB_set_vblank_callback(g,v0);GB_set_rgb_encode_callback(g,enc);GB_set_pixels_output(g,px);GB_set_log_callback(g,lg);GB_set_async_input_callback(g,noi);GB_set_input_callback(g,noi);GB_set_turbo_mode(g,1,1);GB_load_state(g,v[2]);
 int lv=R(0xffa6),N=atoi(v[4]),fx=-1,fy=0,dir=1,dy=1,lc=-1,st=0,xm=0,ym=0;static int S[4096][3],n=0;static uint8_t vis[64][64];int seen=0,lastn=0;
 for(int f=0;f<N;f++){vb=0;while(!vb)GB_run(g);
  if(fx<0){fx=R2(0xdf05);fy=R2(0xdf07);printf("lv %02x start %d %d\n",lv,fx,fy);}
  int cx=R2(0xde80),cy=R2(0xde82);fx+=dir*3;if(fx<16)fx=16;if(cx>xm)xm=cx;if(cy>ym)ym=cy;if(!vis[cy>>6&63][cx>>7&63]){vis[cy>>6&63][cx>>7&63]=1;seen++;lastn=f;}
  if(cx==lc)st++;else st=0;lc=cx;if(st>40||abs(fx-cx-80)>200){st=0;fx=cx+80;dir=-dir;fy+=dy*70;if(fy>cy+260||fy<24){dy=-dy;fy=cy+72;}}
  int yy=fy<20?20:fy;W(0xdf05,fx>>8);W(0xdf06,fx);W(0xdf07,yy>>8);W(0xdf08,yy);W(0xffad,1);if(R(0xffaa)<5)W(0xffaa,5);
  if(R(0xffa6)!=lv){printf("left %02x f%d\n",R(0xffa6),f);break;}
  for(int i=0;i<8;i++){int o=0xc100+i*32;if(R(o)==0xff)continue;int t=R(o+0x1e),x=(int16_t)R2(o+9),y=(int16_t)R2(o+11);int k;for(k=0;k<n;k++)if(S[k][0]==t&&abs(S[k][1]-x)<48&&abs(S[k][2]-y)<48)break;
   if(k==n&&n<4096){S[n][0]=t;S[n][1]=x;S[n++][2]=y;}
   if(x-cx>16&&x-cx<144&&y-cy>16&&y-cy<120){char b[200];sprintf(b,"%s_%02x.ppm",v[5],t);FILE*q=fopen(b,"rb");if(q)fclose(q);else if((q=fopen(b,"wb"))){fprintf(q,"P6 160 144 255\n");for(int k=0;k<160*144;k++){int X=k%160,Y=k/160;uint32_t p=px[k];if((X==x-cx-12||X==x-cx+12)&&abs(Y-(y-cy)+12)<14)p=0xff0000;uint8_t C[3]={p>>16,p>>8,p};fwrite(C,1,3,q);}fclose(q);}}}
  if(f-lastn>9000)break;}
 printf("max %d %d seen %d\n",xm,ym,seen);for(int k=0;k<n;k++)printf("%02x %02x %d %d\n",lv,S[k][0],S[k][1],S[k][2]);}

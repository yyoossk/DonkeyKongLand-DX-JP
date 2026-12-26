// 面の一部をいろいろな速さ・高さで通りぬけ、置いてある物が出てきた割合を数える（出現もれの検査）
// spawn rom state boot x0 x1 ylo yhi 回数
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <Core/gb.h>
static GB_gameboy_t*g;static int vb;static uint32_t px[256*224];
static void v0(GB_gameboy_t*x,GB_vblank_type_t t){vb=1;}
static uint32_t enc(GB_gameboy_t*x,uint8_t r,uint8_t gg,uint8_t b){return 0;}
static char*noi(GB_gameboy_t*x){return 0;}static void lg(GB_gameboy_t*x,const char*s,GB_log_attributes_t a){}
#define R(a) GB_safe_read_memory(g,a)
#define R2(a) (int16_t)(R(a)*256+R((a)+1))
static void W2(int a,int v){GB_write_memory(g,a,v>>8);GB_write_memory(g,a+1,v);}
static void fr(void){vb=0;while(!vb)GB_run(g);}
static int X,Y;static void put(void){W2(0xdf05,X);W2(0xdf07,Y);GB_write_memory(g,0xffad,1);}
int main(int c,char**v){g=GB_alloc();GB_init(g,strstr(v[1],"gbc")?GB_MODEL_CGB_E:GB_MODEL_DMG_B);GB_load_boot_rom(g,v[3]);GB_load_rom(g,v[1]);GB_set_vblank_callback(g,v0);GB_set_rgb_encode_callback(g,enc);GB_set_pixels_output(g,px);GB_set_log_callback(g,lg);GB_set_async_input_callback(g,noi);GB_set_input_callback(g,noi);GB_set_turbo_mode(g,1,1);GB_set_rendering_disabled(g,1);
 int x0=atoi(v[4]),x1=atoi(v[5]),yl=atoi(v[6]),yh=atoi(v[7]),N=atoi(v[8]);GB_load_state(g,v[2]);X=R2(0xdf05);Y=R2(0xdf07);
 while(abs(X-x0)>3||abs(Y-yl)>3){X+=X<x0?3:-3*(X>x0+2);Y+=Y<yl?3:-3*(Y>yl+2);put();fr();}
 size_t sz=GB_get_save_state_size(g);uint8_t*S=malloc(sz);GB_save_state_to_buffer(g,S);
 static struct{int id,t,x,y,n;}O[256];int n=0;
 for(int k=0;k<N;k++){if(getenv("RUN"))k=atoi(getenv("RUN"));srand(k*77+5);GB_load_state_from_buffer(g,S,sz);X=x0;Y=yl;int J=getenv("JUMP")!=0;double vy=0,fy=Y;int sp=2+rand()%3,ty=yl+rand()%(yh-yl+1),w=rand()%8;static int seen[256];memset(seen,0,sizeof seen);
  for(int i=0;i<w;i++){put();fr();}
  while(X<x1){X+=sp-(sp>2&&rand()%3==0);if(rand()%50==0)ty=yl+rand()%(yh-yl+1);if(rand()%90==0)sp=2+rand()%3;if(J){vy+=0.3;if(vy>5.5)vy=5.5;fy+=vy;if(fy>=ty){fy=ty;vy=-(3+rand()%40/10.);}Y=fy;}else Y+=Y<ty?2:Y>ty?-2:0;put();fr();
   if(getenv("RUN")){printf("%d,%d cam %d,%d ring %d/%d vram",X,Y,R2(0xde80),R2(0xde82),R(0xded5),R(0xded6));for(int i=0;i<12;i++)printf(" %02x",R((0xc2e0)+i));for(int i=0;i<8;i++)if(R(0xc100+i*32)!=255)printf(" %02x",R((0xc11e)+i*32));puts("");}
   for(int i=0;i<8;i++){int o=0xc100+i*32;if(R(o)==255)continue;int id=R(o)<<16|R(o+1)<<8|R(o+2),t=R(o+0x1e),j;if(R(o)<0xa0||R(o)>0xbf)continue;for(j=0;j<n;j++)if(O[j].id==id)break;if(j==n&&n<256){O[n].id=id;O[n].t=t;O[n].x=R2(o+9);O[n++].y=R2(o+11);}if(!seen[j]){seen[j]=1;O[j].n++;}}}
  if(getenv("MISS"))for(int j=0;j<n;j++)if(!seen[j]&&O[j].x>x0+100&&O[j].x<x1)printf("miss run %d %02x@%d,%d\n",k,O[j].t,O[j].x,O[j].y);
 }
 printf("%s:",v[1]);for(int j=0;j<n;j++)if(O[j].x>x0+100&&O[j].x<x1)printf(" %02x@%d,%d=%d",O[j].t,O[j].x,O[j].y,O[j].n);puts("");}

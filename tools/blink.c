// ちらつき調べ：1画面だけ消える／変わる所を数える。blink rom boot state 操作 コマ数 [詳しく=1] [写真の前置き]
// カメラの動きを差し引いて、前後の画面では同じなのに、その画面だけ違う点を数える（24点以上を「ちらつき」とする）
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <Core/gb.h>
static GB_gameboy_t*g;static int vb;static uint32_t px[256*224];
static void v0(GB_gameboy_t*x,GB_vblank_type_t t){vb=1;}
static uint32_t enc(GB_gameboy_t*x,uint8_t r,uint8_t gg,uint8_t b){return (r<<16)|(gg<<8)|b;}
static char*noi(GB_gameboy_t*x){return 0;}static void lg(GB_gameboy_t*x,const char*s,GB_log_attributes_t a){}
#define R(a) GB_safe_read_memory(g,a)
#define H 120
#define QN 8
typedef struct{uint8_t s[H][160];uint32_t p[H][160];int x,y,n,ov;}F;static F q[QN];static GB_gameboy_t*g2;static uint32_t px2[256*224];static int vb2;
static void v2(GB_gameboy_t*x,GB_vblank_type_t t){vb2=1;}
static void K(int k){static const GB_key_t t[]={GB_KEY_RIGHT,GB_KEY_LEFT,GB_KEY_UP,GB_KEY_DOWN,GB_KEY_A,GB_KEY_B,GB_KEY_START,GB_KEY_SELECT};for(int i=0;i<8;i++){GB_set_key_state(g,t[i],k>>i&1);GB_set_key_state(g2,t[i],k>>i&1);}}
static void save(const char*fn,F*f){FILE*h=fopen(fn,"wb");fprintf(h,"P6 160 %d 255\n",H);for(int i=0;i<H*160;i++){uint32_t c=f->p[0][i];uint8_t C[3]={c>>16,c>>8,c};fwrite(C,1,3,h);}fclose(h);}
static GB_gameboy_t*mk(char**v,int dmg,uint32_t*p,GB_vblank_callback_t cb){GB_gameboy_t*g=GB_alloc();GB_init(g,dmg?GB_MODEL_DMG_B:GB_MODEL_CGB_E);GB_load_boot_rom(g,v[2]);GB_load_rom(g,v[1]);GB_set_vblank_callback(g,cb);GB_set_rgb_encode_callback(g,enc);GB_set_pixels_output(g,p);GB_set_log_callback(g,lg);GB_set_async_input_callback(g,noi);GB_set_input_callback(g,noi);GB_set_color_correction_mode(g,GB_COLOR_CORRECTION_DISABLED);GB_set_turbo_mode(g,1,1);if(GB_load_state(g,v[3])){puts("state");exit(1);}
 if(getenv("SOLO"))GB_write_memory(g,0xffad,0);else GB_write_memory(g,0xffad,1);if(getenv("NOFOL"))GB_write_memory(g,0xdcd0,0);return g;}
static int cnt(F*f,int x,int y){int n=0;for(int j=0;j<8;j++)for(int i=0;i<8;i++){int X=x+i,Y=y+j;if(X<0||X>159||Y<0||Y>=H)return -1;n+=f->s[Y][X];}return n;}
int main(int c,char**v){int dmg=!strstr(v[1],".gbc");g=mk(v,dmg,px,v0);g2=mk(v,dmg,px2,v2);GB_set_object_rendering_disabled(g2,1);
 static uint8_t p[200000];FILE*f=fopen(v[4],"rb");int n=0;if(f){n=fread(p,1,sizeof p,f);fclose(f);}int N=atoi(v[5]),det=c>6?atoi(v[6]):0,lv=R(0xffa6),bl=0,tot=0,ovf=0,sh=0,t,hist[5]={0},lines=0,ob=0;long area=0;
 for(t=0;t<N;t++){int k=n?p[t/4%n]:(t%90<70?33:49);if(k>=0xe0)k=33;K(k&~0xc0);vb=vb2=0;while(!vb)GB_run(g);while(!vb2)GB_run(g2);if(R(0xffa6)!=lv)break;if(R(0xffaa)<3){GB_write_memory(g,0xffaa,5);GB_write_memory(g2,0xffaa,5);}
  F*a=q+t%QN;for(int y=0;y<H;y++){memcpy(a->p[y],px+y*160,640);for(int x=0;x<160;x++)a->s[y][x]=px[y*160+x]!=px2[y*160+x];}a->x=R(0xde80)<<8|R(0xde81);a->y=R(0xde82)<<8|R(0xde83);a->n=0;a->ov=0;int ln[176]={0};for(int i=0;i<40;i++){int y=R(0xfe00+i*4);if(y&&y<160){a->n++;for(int j=y-16;j<y;j++)if(j>=0)ln[j]++;}}for(int y=0;y<H;y++)if(ln[y]>10)a->ov++;if(a->ov)ovf++;lines+=a->ov;
  tot++;if(t<QN)continue;int bw=0,bx=0,by=0,bg=0; // z=消える前 b=消えている間 a=今（また出た）
  for(int gap=1;gap<=4;gap++){F*z=q+(t-gap-1)%QN;int w=0;if(abs(z->x-a->x)>20||abs(z->y-a->y)>20)break;
   for(int y=0;y+8<=H;y+=8)for(int x=0;x+8<=160;x+=8){int A=cnt(a,x,y);if(A<20)continue;int m0=cnt(z,x-(z->x-a->x),y-(z->y-a->y));if(m0<20)continue;int ok=1;for(int k=1;k<=gap&&ok;k++){F*b=q+(t-k)%QN;int e=0;for(int dy=-4;dy<=4&&!e;dy+=4)for(int dx=-4;dx<=4;dx+=4){int u=cnt(b,x-(b->x-a->x)+dx,y-(b->y-a->y)+dy);if(u<0||u>5){e=1;break;}}if(e)ok=0;}if(ok){w++;bx=x;by=y;}}
   if(w){hist[gap]+=w;if(w>bw){bw=w;bg=gap;}}}
  if(bw){bl++;area+=bw;F*b=q+(t-1)%QN,*z=q+(t-bg-1)%QN;if(det)printf("  t%d %dコマ消える %d枚 (%d,%d) 絵の数 %d,%d,%d 11枚以上の行 %d,%d,%d\n",t,bg,bw,bx,by,z->n,b->n,a->n,z->ov,b->ov,a->ov);if(c>8&&sh<atoi(v[8])){char s[200];sprintf(s,"%s_%d_0.ppm",v[7],sh);save(s,z);sprintf(s,"%s_%d_1.ppm",v[7],sh);save(s,b);sprintf(s,"%s_%d_2.ppm",v[7],sh);save(s,a);sh++;}}}
 printf("%-8s 面%02x コマ%d 消えた回%d 枚%ld [1:%d 2:%d 3:%d 4:%d] 横11枚以上 %dコマ %d行\n",strrchr(v[1],'/')?strrchr(v[1],'/')+1:v[1],lv,tot,bl,area,hist[1],hist[2],hist[3],hist[4],ovf,lines);return 0;}

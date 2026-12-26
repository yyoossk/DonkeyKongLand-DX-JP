// キャラの色・絵が一瞬だけ変わる所：glitch rom boot state 操作 コマ数 [詳しく]
// OAM の1枚ずつを、カメラを差し引いた位置で前後の画面と対応させ、色番号・絵が A→B→A（1〜3画面）となった枚数を数える
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <Core/gb.h>
static GB_gameboy_t*g;static int vb;static uint32_t px[256*224];
static uint8_t dv[2][0x1800];static uint8_t doam[160];
static void v0(GB_gameboy_t*x,GB_vblank_type_t t){vb=1;}
static uint32_t enc(GB_gameboy_t*x,uint8_t r,uint8_t gg,uint8_t b){return (r<<16)|(gg<<8)|b;}
static char*noi(GB_gameboy_t*x){return 0;}static void lg(GB_gameboy_t*x,const char*s,GB_log_attributes_t a){}
#define R(a) GB_safe_read_memory(g,a)
#define QN 8
typedef struct{int x,y;uint8_t a,t,sl,sc;uint32_t h;uint16_t pal[3];}E;typedef struct{E e[40];int n,cx,cy;}F;static F q[QN];
static void K(int k){static const GB_key_t t[]={GB_KEY_RIGHT,GB_KEY_LEFT,GB_KEY_UP,GB_KEY_DOWN,GB_KEY_A,GB_KEY_B,GB_KEY_START,GB_KEY_SELECT};for(int i=0;i<8;i++)GB_set_key_state(g,t[i],k>>i&1);}
static int own(int t){return t<20?0:t>=0xe0?9:t>=0x80&&t<0x94?6:t>=0x78&&t<0x80?7:t/20;} // 絵の置き場は物ごとに20枚：0=主人公 1〜5=物 6=相棒 7=バナナ 9=数字
static E*find(F*f,E*e,F*a,int d){E*b=0;int bd=99;for(int i=0;i<f->n;i++){E*o=f->e+i;int k=abs(o->x-e->x-0)+abs(o->y-e->y);if((o->a^e->a)&0x60)continue;if(own(o->t)!=own(e->t))continue;if(k<bd){bd=k;b=o;}}return bd<=d?b:0;}
int main(int c,char**v){int dmg=!strstr(v[1],".gbc");g=GB_alloc();GB_init(g,dmg?GB_MODEL_DMG_B:GB_MODEL_CGB_E);GB_load_boot_rom(g,v[2]);GB_load_rom(g,v[1]);GB_set_vblank_callback(g,v0);GB_set_rgb_encode_callback(g,enc);GB_set_pixels_output(g,px);GB_set_log_callback(g,lg);GB_set_async_input_callback(g,noi);GB_set_input_callback(g,noi);GB_set_turbo_mode(g,1,1);if(GB_load_state(g,v[3])){puts("state");return 1;}
 GB_write_memory(g,0xffad,getenv("SOLO")?0:1);if(getenv("NOFOL"))GB_write_memory(g,0xdcd0,0);
 static uint8_t p[200000];FILE*f=fopen(v[4],"rb");int n=0;if(f){n=fread(p,1,sizeof p,f);fclose(f);}int N=atoi(v[5]),det=c>6?atoi(v[6]):0,lv=R(0xffa6),t,cb=0,gb=0,pb=0,tot=0,dr[10]={0},df[10]={0};size_t sz;uint16_t bk;uint8_t*vr=GB_get_direct_access(g,GB_DIRECT_ACCESS_VRAM,&sz,&bk);
 for(t=0;t<N;t++){int k=n?p[t/4%n]:33;if(k>=0xe0)k=33;K(k&~0xc0);vb=0;while(!vb)GB_run(g);if(R(0xffa6)!=lv)break;if(R(0xffaa)<3)GB_write_memory(g,0xffaa,5);
  F*a=q+t%QN;a->n=0;a->cx=R(0xde80)<<8|R(0xde81);a->cy=R(0xde82)<<8|R(0xde83);
  for(int i=0;i<40;i++){int y=R(0xfe00+i*4),x=R(0xfe01+i*4),tl=R(0xfe02+i*4)&0xfe,at=R(0xfe03+i*4);if(y<8||y>=136||x<4||x>=164)continue;E*e=a->e+a->n++;e->x=x+a->cx;e->y=y+a->cy;e->a=at;e->t=tl;e->sl=i;uint8_t*d=vr+(!dmg&&at&8?0x2000:0)+tl*16;uint32_t h=2166136261u;for(int j=0;j<32;j++)h=(h^d[j])*16777619u;e->h=h;for(int j=0;j<3;j++)e->pal[j]=dmg?0:g->object_palettes_data[(at&7)*8+2+j*2]|g->object_palettes_data[(at&7)*8+3+j*2]<<8;}
  int hit[10]={0};for(int y=16;y<136;y++){int m=0;for(int i=0;i<40;i++){int oy=R(0xfe00+i*4),ox=R(0xfe01+i*4);if(oy&&oy<=y&&y<oy+16){if(++m>10&&ox&&ox<168){int w=own(R(0xfe02+i*4)&0xfe);dr[w]++;hit[w]=1;}}}}for(int i=0;i<10;i++)df[i]+=hit[i];
  tot++;if(t<QN)continue;int w0=0,w1=0,w2=0;E*ex=0;int gp=0;char kind=0;
  for(int i=0;i<a->n;i++){E*e=a->e+i;for(int gap=1;gap<=3;gap++){E*z=find(q+(t-gap-1)%QN,e,a,6*(gap+1));if(!z||z->h!=e->h||(z->a&15)!=(e->a&15))continue;int bc=1,bh=1,bp=1;for(int j=1;j<=gap;j++){F*bf=q+(t-j)%QN;E*b=find(bf,e,a,6);if(!b){bc=bh=bp=0;break;}if(((b->a^e->a)&15)==0)bc=0;if(b->h==e->h)bh=0;if(!memcmp(b->pal,e->pal,6))bp=0;if(bh){for(int m=0;m<bf->n;m++)if(bf->e[m].h==e->h)bh=0;}}
     if(bc){w0++;kind='C';ex=e;gp=gap;}if(bh&&gap==1){w1++;if(!kind){kind='G';ex=e;gp=gap;}}if(bp&&!bc){w2++;kind='P';ex=e;gp=gap;}if(bc||bh||bp)break;}}
  cb+=w0;gb+=w1;pb+=w2;if(det&&ex){E*b=find(q+(t-1)%QN,ex,a,6);printf("  t%d %c 色%d 絵%d パレット%d 間%d (%d,%d) OAM%d tile%02x at%02x h%08x ← OAM%d tile%02x at%02x h%08x\n",t,kind,w0,w1,w2,gp,ex->x-a->cx,ex->y-a->cy,ex->sl,ex->t,ex->a,ex->h,b->sl,b->t,b->a,b->h);}}
 printf("%-8s 面%02x コマ%d 色%d 絵%d パレット%d 欠け(コマ)主%d 敵%d 相棒%d 他%d\n",strrchr(v[1],'/')?strrchr(v[1],'/')+1:v[1],lv,tot,cb,gb,pb,df[0],df[1]+df[2]+df[3]+df[4]+df[5],df[6],df[7]+df[8]+df[9]);return 0;}

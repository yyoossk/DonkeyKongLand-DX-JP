// libretro 版 Gambatte を動かす共通部分（GAMB=.so の場所）
#include <dlfcn.h>
#include <stdarg.h>
#include "libretro.h"
static int LV=-1; // 地図で選んだときに入る面（読みこんだROMの「場所→面番号」の1か所だけを差しかえる）
static uint8_t*W,*HRM,*SR;static int KK;static void(*p_run)(void);static size_t(*p_ss)(void);static bool(*p_ser)(void*,size_t);static bool(*p_un)(const void*,size_t);
static uint16_t FB[160*144];static int shoot=0,pf=0;
static void vid(const void*d,unsigned w,unsigned h,size_t p){if(d&&shoot)for(int y=0;y<144;y++)for(int x=0;x<160;x++){if(pf==1){uint32_t c=((uint32_t*)((char*)d+p*y))[x];FB[y*160+x]=(c>>19&31)<<11|(c>>10&63)<<5|(c>>3&31);}else FB[y*160+x]=((uint16_t*)((char*)d+p*y))[x];}}
static void as(int16_t l,int16_t r){}static size_t ab(const int16_t*d,size_t f){return f;}static void ip(void){}
static int16_t is(unsigned p,unsigned d,unsigned i,unsigned id){if(id==256)return 0;switch(id){case 7:return KK&1;case 6:return !!(KK&2);case 4:return !!(KK&4);case 5:return !!(KK&8);case 8:return !!(KK&16);case 0:return !!(KK&32);case 3:return !!(KK&64);case 2:return !!(KK&128);}return 0;}
static void lgf(enum retro_log_level l,const char*f,...){}
static bool env(unsigned c,void*d){switch(c){case RETRO_ENVIRONMENT_SET_MEMORY_MAPS:{const struct retro_memory_map*m=d;for(unsigned i=0;i<m->num_descriptors;i++)if(m->descriptors[i].start==0xff80)HRM=m->descriptors[i].ptr;return 1;}case RETRO_ENVIRONMENT_GET_CAN_DUPE:*(bool*)d=1;return 1;case RETRO_ENVIRONMENT_SET_PIXEL_FORMAT:pf=*(int*)d;return 1;case RETRO_ENVIRONMENT_GET_VARIABLE:{struct retro_variable*r=d;r->value=0;if(r->key&&strstr(r->key,"colorization")){r->value="disabled";return 1;}if(r->key&&strstr(r->key,"color_correction")&&!strstr(r->key,"mode")){r->value="disabled";return 1;}return 0;}case RETRO_ENVIRONMENT_GET_SYSTEM_DIRECTORY:case RETRO_ENVIRONMENT_GET_SAVE_DIRECTORY:*(const char**)d="/tmp";return 1;case RETRO_ENVIRONMENT_GET_LOG_INTERFACE:((struct retro_log_callback*)d)->log=lgf;return 1;case RETRO_ENVIRONMENT_GET_VARIABLE_UPDATE:*(bool*)d=0;return 1;}return 0;}
static void core(const char*rom){void*h=dlopen(getenv("GAMB")?getenv("GAMB"):"../sameboy-harness/deps/gambatte/gambatte_libretro.so",RTLD_NOW);if(!h){puts(dlerror());exit(1);}
#define S(n) dlsym(h,n)
((void(*)(retro_environment_t))S("retro_set_environment"))(env);((void(*)(retro_video_refresh_t))S("retro_set_video_refresh"))(vid);((void(*)(retro_audio_sample_t))S("retro_set_audio_sample"))(as);((void(*)(retro_audio_sample_batch_t))S("retro_set_audio_sample_batch"))(ab);((void(*)(retro_input_poll_t))S("retro_set_input_poll"))(ip);((void(*)(retro_input_state_t))S("retro_set_input_state"))(is);
((void(*)(void))S("retro_init"))();FILE*f=fopen(rom,"rb");fseek(f,0,2);long n=ftell(f);rewind(f);char*b=malloc(n);if(fread(b,1,n,f)!=n)exit(1);fclose(f);if(LV>=0&&!memcmp(b+0xaf4e,"\xfa\xb2\xc5",3)){b[0xaf4e]=0x3e;b[0xaf4f]=LV|(LV>=0x27?0x40:0);b[0xaf50]=0;}struct retro_game_info gi={rom,b,n,0};if(!((bool(*)(const struct retro_game_info*))S("retro_load_game"))(&gi)){puts("load fail");exit(1);}
p_run=S("retro_run");p_ss=S("retro_serialize_size");p_ser=S("retro_serialize");p_un=S("retro_unserialize");W=((void*(*)(unsigned))S("retro_get_memory_data"))(RETRO_MEMORY_SYSTEM_RAM);SR=((void*(*)(unsigned))S("retro_get_memory_data"))(RETRO_MEMORY_SAVE_RAM);if(!HRM){puts("no hram");exit(1);}}
#undef S
static void fr(int n){while(n--)p_run();}
static void keys(int k){KK=k;}
static void ppm(const char*fn){shoot=1;p_run();shoot=0;FILE*f=fopen(fn,"wb");fprintf(f,"P6 160 144 255\n");for(int i=0;i<160*144;i++){int c=FB[i];uint8_t o[3]={(c>>11&31)*255/31,(c>>5&63)*255/63,(c&31)*255/31};fwrite(o,1,3,f);}fclose(f);}
static void press(int k,int n,int w){keys(k);fr(n);keys(0);fr(w);}
#define M(a) (W[(a)-0xc000])
#define M2(a) (int16_t)(M(a)<<8|M((a)+1))
#define HR(a) (HRM[(a)-0xff80])
enum{KR=1,KL=2,KU=4,KD=8,KA=16,KB=32,KST=64,KSE=128};
static int PXD;static int px(void){return M2(0xdf05);}static int py(void){return M2(0xdf07);}
static int done(int lv){return SR[0x315+lv]&1;}
// 進めない所だけ使う「飛びこえ」：ゴールへの近さの表にそって、主人公を1画面3ドットずつ動かす（操作の記録では $F0+n、長さは n*32+32 ドット。$E0+n はとげや敵に当たってもやられない版）
static int FW,FH,GX,GY;static int*F;
static int field(const char*fn){FILE*f=fopen(fn,"r");if(!f||fscanf(f,"%d %d %d %d",&FW,&FH,&GX,&GY)!=4)return 0;F=malloc(FW*FH*4);for(int i=0;i<FW*FH;i++)if(fscanf(f,"%d",F+i)!=1)return 0;fclose(f);return 1;}
static void fly(int n,int inv){int x=px(),y=py(),go=n*32+32;keys(0);while(go>0){int a=x>>4,b=(y-6)>>5;if(a<0)a=0;if(b<0)b=0;if(a>=FW)a=FW-1;if(b>=FH)b=FH-1;int v=F[b*FW+a],dx=0,dy=0;
  if(b>0&&F[(b-1)*FW+a]<v){v=F[(b-1)*FW+a];dy=-1;}if(b+1<FH&&F[(b+1)*FW+a]<v){v=F[(b+1)*FW+a];dy=1;}if(a>0&&F[b*FW+a-1]<v){v=F[b*FW+a-1];dx=-1;dy=0;}if(a+1<FW&&F[b*FW+a+1]<v){v=F[b*FW+a+1];dx=1;dy=0;}
  if(!dx&&!dy)break;int tx=dx?((a+dx)*16+8):x,ty=dy?((b+dy)*32+20):y;while((x!=tx||y!=ty)&&go>0){int sx=tx>x?(tx-x>3?3:tx-x):(x-tx>3?-3:tx-x),sy=ty>y?(ty-y>3?3:ty-y):(y-ty>3?-3:ty-y);x+=sx;y+=sy;go-=abs(sx)+abs(sy);M(0xdf05)=x>>8;M(0xdf06)=x;M(0xdf07)=y>>8;M(0xdf08)=y;M(0xdf11)=0;if(inv){M(0xdf30)=0x4b;HR(0xffad)=1;}fr(1);}}}
static void step(int k){if((k&0xf0)==0xf0)fly(k&15,0);else if((k&0xf0)==0xe0)fly(k&15,1);else{keys(k);fr(4);}}
// 電源を入れてから、指定した面に入るまで
static int enter(int l){fr(750);press(KST,4,150);press(KST,4,200);if(getenv("WORLD"))HR(0xffae)=atoi(getenv("WORLD"));press(KST,4,340);return HR(0xffa6)==l;}

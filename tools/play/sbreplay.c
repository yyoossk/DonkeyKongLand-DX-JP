// 同じ操作を SameBoy で再生し、暴走したら直前の命令の流れを出す：sbreplay rom boot 面 操作 前の待ち 後の画面数 [写真]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <Core/gb.h>
static GB_gameboy_t*g;static int vb;static uint32_t px[256*224];
static void v0(GB_gameboy_t*x,GB_vblank_type_t t){vb=1;}
static uint32_t enc(GB_gameboy_t*x,uint8_t r,uint8_t gg,uint8_t b){return (r<<16)|(gg<<8)|b;}
static char*noi(GB_gameboy_t*x){return 0;}static void lg(GB_gameboy_t*x,const char*s,GB_log_attributes_t a){}
#define R(a) GB_safe_read_memory(g,a)
static unsigned rb[65536][6];static unsigned rn;static int bad=0,on=0;
static void K(int k){static const GB_key_t q[]={GB_KEY_RIGHT,GB_KEY_LEFT,GB_KEY_UP,GB_KEY_DOWN,GB_KEY_A,GB_KEY_B,GB_KEY_START,GB_KEY_SELECT};for(int i=0;i<8;i++)GB_set_key_state(g,q[i],k>>i&1);}
static void fr(int n){while(n--&&!bad){vb=0;long st=0;while(!vb){int p=g->pc;if((p>=0x8000&&p<0xc000)||(p>=0xe000&&p<0xff80)||(p==0x38&&on)){bad=p;break;}unsigned*r=rb[rn++&65535];r[0]=p;r[1]=g->mbc_rom_bank;r[2]=g->registers[GB_REGISTER_SP];r[3]=g->registers[GB_REGISTER_HL];r[4]=g->registers[GB_REGISTER_AF];r[5]=g->registers[GB_REGISTER_BC];GB_run(g);if(++st>3000000){bad=1;break;}}}}
static void press(int k,int n,int w){K(k);fr(n);K(0);fr(w);}
int main(int c,char**v){int lv=strtol(v[3],0,16);FILE*f=fopen(v[1],"rb");static uint8_t rom[2<<20];int n=fread(rom,1,sizeof rom,f);fclose(f);if(!memcmp(rom+0xaf4e,"\xfa\xb2\xc5",3)){rom[0xaf4e]=0x3e;rom[0xaf4f]=lv|(lv>=0x27?0x40:0);rom[0xaf50]=0;}
 g=GB_alloc();GB_init(g,GB_MODEL_CGB_E);GB_load_boot_rom(g,v[2]);GB_load_rom_from_buffer(g,rom,n);GB_set_vblank_callback(g,v0);GB_set_rgb_encode_callback(g,enc);GB_set_pixels_output(g,px);GB_set_log_callback(g,lg);GB_set_async_input_callback(g,noi);GB_set_input_callback(g,noi);GB_set_turbo_mode(g,1,1);
 fr(400);on=1;fr(atoi(v[5])-400);press(64,4,150);press(64,4,200);if(getenv("WORLD"))GB_write_memory(g,0xffae,atoi(getenv("WORLD")));press(64,4,340);if(getenv("XF"))fr(1);
 static uint8_t p[200000];f=fopen(v[4],"rb");n=fread(p,1,200000,f);fclose(f);int i,dn=-1;for(i=0;i<n&&!bad;i++){K(p[i]);fr(4);if(getenv("POS")&&i%50==0)printf("%d:%d,%d ",i,R(0xdf05)*256+R(0xdf06),R(0xdf07)*256+R(0xdf08));if(R(0xffa6)!=lv)break;}
 int e=i;K(0);int post=atoi(v[6]);for(int j=0;j<post&&!bad;j++)fr(1);if(c>7){f=fopen(v[7],"wb");fprintf(f,"P6 160 144 255\n");for(int k=0;k<160*144;k++){uint8_t C[3]={px[k]>>16,px[k]>>8,px[k]};fwrite(C,1,3,f);}fclose(f);}
 GB_write_memory(g,0,10);printf("%s 面%02x 待ち%s 操作%d/%d bad %x a6 %02x 残り%d クリア%d\n",v[1],lv,v[5],e,n,bad,R(0xffa6),R(0xffaa),R(0xa315+lv)&1);
 if(bad&&getenv("TR")){int m=atoi(getenv("TR"));for(unsigned j=rn-m;j<rn;j++){unsigned*r=rb[j&65535];printf("%x:%04x sp%04x hl%04x af%04x bc%04x\n",r[1],r[0],r[2],r[3],r[4],r[5]);}}
 return bad!=0;}

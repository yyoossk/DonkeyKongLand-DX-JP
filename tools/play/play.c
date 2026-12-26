// ボタン操作だけで面の最初からゴールまでの道を探す（面の中のメモリは読むだけ。書きかえない）
// play rom 面(16進) 表 出力 種 最大秒 ／ 環境変数 DEMO=写真の前置き
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include "core.h"
typedef struct{uint8_t*st;int par;uint8_t n;uint8_t q[24];uint32_t k;int t;float d;int vis;int x,y;int w;}Node;
#define MAXN 30000
static Node N[MAXN];static int nn;static int*hash;
#define HS (1<<20)
static uint32_t rs=1;static uint32_t rnd(){rs^=rs<<13;rs^=rs>>17;rs^=rs<<5;return rs;}
// ボス面：ボスの行動表をどこまで進めたか（たおすほど先へ進む）を近さの代わりに使う
static int BOSS,prog,bptr,bx;static void boss(void){for(int i=0;i<8;i++){int o=0xc100+i*32,t=M(o+0x1e);if(M(o)!=0xff&&(t==0x41||t==0x42||t==0x43||t==0x44||t==0x59)){int p=M(0xc2a0+i*8)<<8|M(0xc2a1+i*8);bptr=p;bx=M2(o+9)>>5;if(p>prog&&p<0x7c00)prog=p;return;}}}
static float dist0(void);static float dist(void){int s=M(0xdf13)&0x7f;return dist0()+(!BOSS&&(px()<4||s==0x14)?9000:0)+(!BOSS&&(s==5||s==6||s==0x15||s==0x18||(s>=0x1b&&s<=0x1e))?90:0);} // 空中にいる間は少し遠く数える
static float dist0(void){if(BOSS)return (0x7c00-prog)*30.f;int x=px(),y=py();float fx=x/16.f,fy=y/32.f;int a=x>>4,b=(y-6)>>5;if(a<0)a=0;if(b<0)b=0;if(a>=FW)a=FW-1;if(b>=FH)b=FH-1;float d=F[b*FW+a];int c=b+1<FH&&F[(b+1)*FW+a]<d,e=b>0&&F[(b-1)*FW+a]<d;float r=((y-6)&31)/32.f;if(c)d-=r*28;else if(e)d-=(1-r)*28;if(a+1<FW&&F[b*FW+a+1]<F[b*FW+a])d-=x&15;else if(a>0&&F[b*FW+a-1]<F[b*FW+a])d-=15-(x&15);if(d<400){float dd=hypotf(x-GX,y-GY);}return d;}
static int nowt;static uint32_t key(){int x=px()>>4,y=(py()+64)>>4,s=M(0xdf13)&0x7f;int c=(s==0||s==4||s==0x12)?0:(M(0xdf12)&0xc)?1:(s==0x17||s==0x18)?3:(s>=0x19&&s<=0x22)?4:2;return x*4099u+y*3u*65537u+c*7919u*13u+(HR(0xffad)&1)+M(0xdf00)*15485863u+((BOSS||getenv("TB"))?prog*2654435u+bptr*77351u+bx*9176263u+(nowt>>6)*50331653u:0);}
static int look(uint32_t k,int*slot){uint32_t h=(k*2654435761u)>>12;while(hash[h]>=0){if(N[hash[h]].k==k)return hash[h];h=(h+1)&(HS-1);}*slot=h;return -1;}
int main(int c,char**v){int lv=LV=strtol(v[2],0,16);core(v[1]);BOSS=lv>=0x27;FILE*f=0;if(BOSS){FW=16;FH=8;GX=GY=100;F=calloc(FW*FH,4);for(int i=0;i<128;i++)F[i]=abs(i%16-5)*0;}else if(!field(v[3]))return 1;
  rs=atoi(v[5])*7919+1;int maxs=atoi(v[6]);
  if(!enter(lv)){printf("%s 面に入れない a6=%02x\n",v[4],HR(0xffa6));if(getenv("DEMO"))ppm(getenv("DEMO"));return 3;}
  if(getenv("DEMO"))ppm(getenv("DEMO"));
  static uint8_t pre[200000];int npre=0;if(getenv("PRE")){FILE*q=fopen(getenv("PRE"),"rb");if(q){npre=fread(pre,1,200000,q);fclose(q);}if(getenv("CUT"))npre-=atoi(getenv("CUT"));if(npre<0)npre=0;for(int i=0;i<npre;i++)step(pre[i]);} // 途中までの操作の続きから探す
  hash=malloc(sizeof(int)*HS);memset(hash,255,sizeof(int)*HS);size_t ss=p_ss();int lives=HR(0xffaa);if(done(lv)){printf("%s ゴール 前の操作だけで\n",v[4]);FILE*q=fopen(v[4],"wb");fwrite(pre,1,npre,q);fclose(q);return 0;}if(HR(0xffa6)!=lv||(M(0xdf13)&0x7f)==0x14){printf("%s ミス\n",v[4]);return 4;}
  N[0].st=malloc(ss);p_ser(N[0].st,ss);if(BOSS)boss();N[0].w=prog;N[0].par=-1;N[0].d=dist();N[0].x=px();N[0].y=py();N[0].k=key();{int s;look(N[0].k,&s);hash[s]=0;}nn=1;
  int nov=getenv("NOV")?atoi(getenv("NOV")):0;time_t t0=time(0);long tf=0;int best=0,goal=-1,gp=0,gn=0,lastp=0;uint8_t gq[24];
  while(goal<0&&time(0)-t0<maxs){int p=-1;float bs=1e18;int T=(rnd()%4==0)?3:(rnd()%3==0?200:24);
    for(int i=0;i<T;i++){int k=(rnd()%3==0&&nn>200)?nn-1-rnd()%200:rnd()%nn;float s=N[k].d+N[k].vis*55.f+(rnd()%60);if(s<bs){bs=s;p=k;}}
    if(rnd()%6==0){float s=N[best].d+N[best].vis*18.f;if(s<bs)p=best;}
    if((int)(rnd()%100)<nov){static int bl[4096],bn[4096];static uint16_t bi[4096];int nb=0;memset(bn,0,sizeof bn);memset(bl,0,sizeof bl); // 面を区画に分け、あまり試していない区画から選ぶ
      for(int i=0;i<nn;i++){int b=((N[i].x>>7)&63)|(((N[i].y+128)>>6)&63)<<6;if(!bn[b])bi[nb++]=b;bn[b]++;bl[b]+=N[i].vis;}
      float bb=1e18;int sb=0;for(int i=0;i<nb;i++){int b=bi[i];float s=bl[b]+(rnd()%16);if(s<bb){bb=s;sb=b;}}
      int bv=1<<30;for(int i=0;i<nn;i++){int b=((N[i].x>>7)&63)|(((N[i].y+128)>>6)&63)<<6;if(b==sb){int s=N[i].vis*8+rnd()%8;if(s<bv){bv=s;p=i;}}}}
    N[p].vis++;p_un(N[p].st,ss);prog=N[p].w;if(BOSS)boss();int X=N[p].x,Y=N[p].y,a=X>>4,b=(Y-6)>>5;if(b<0)b=0;if(b>=FH)b=FH-1;if(a>=FW-1)a=FW-2;if(a<1)a=1;
    int r0=0;float dl=1e9,dr=1e9;for(int k=1;k<4;k++){if(a-k>=0&&F[b*FW+a-k]<dl)dl=F[b*FW+a-k];if(a+k<FW&&F[b*FW+a+k]<dr)dr=F[b*FW+a+k];}
    float du=b>0?F[(b-1)*FW+a]:1e9,dd=b+1<FH?F[(b+1)*FW+a]:1e9;int toward=dr<=dl?KR:KL,away=toward^3,ud=du<dd?KU:KD;float hv=fminf(dl,dr)-fminf(du,dd);int vert=hv>0;if(BOSS){vert=0;toward=rnd()%2?KR:KL;away=toward^3;}
    int cur=p,n=0,seg=2+rnd()%5,t=N[p].t;uint8_t q[24];
    for(int g=0;g<seg&&goal<0;g++){int r=rnd()%100,h=r<62?toward:r<78?away:r<88?0:(r<94?KU:KD);if(rnd()%14==0&&(h&3))h|=rnd()%2?KU:KD;if(vert&&rnd()%3==0)h=ud|(rnd()%2?toward:0);
      int bb=rnd()%10,bt=bb<3?0:bb<7?KA:bb<8?KB:bb<9?(KA|KB):0,tap=(rnd()%5==0),run=(rnd()%3==0)?KB:0,dur=1+rnd()%(rnd()%3?7:16);if(rnd()%12==0){h=bt=run=tap=0;dur=4+rnd()%12;}if(!BOSS&&rnd()%6==0){bt=KA;tap=1;run=0;h=(vert&&rnd()%4)?ud|(rnd()%3?0:toward):toward|(rnd()%2?ud:0);dur=8+rnd()%12;} // 泳ぐ・飛ぶときの連打
      if(rnd()%40==0){bt=KST<<1;run=0;h=0;dur=1;}
      for(int i=0;i<dur;i++){int k=h|bt|run;if(tap&&(i&1))k&=~KA;if(!tap&&i==dur-1)k&=~KA;q[n++]=k;keys(k);fr(4);tf+=4;t+=4;
        if(done(lv)){goal=1;gp=cur;memcpy(gq,q,n);gn=n;break;}
        int s=M(0xdf13)&0x7f;if(HR(0xffaa)<lives||HR(0xffa6)!=lv||s==0x14||M(0xdf67)){ // ゴールの後は操作できないので、少し待って確かめる
          int ok=0;if(s!=0x14||1){keys(0);for(int w=0;w<200;w++){fr(4);if(done(lv)){ok=1;break;}if(HR(0xffaa)<lives)break;}}
          if(ok){goal=1;gp=cur;memcpy(gq,q,n);gn=n;}g=99;break;}
        nowt=t;if(BOSS)boss();uint32_t kk=key();int slot,e=look(kk,&slot);
        if(e<0&&nn<MAXN){Node*z=&N[nn];z->st=malloc(ss);p_ser(z->st,ss);z->par=cur;z->n=n;memcpy(z->q,q,n);z->k=kk;z->t=t;z->d=dist();z->x=px();z->y=py();z->vis=0;z->w=prog;hash[slot]=nn;if(z->d<N[best].d)best=nn;cur=nn;nn++;n=0;}
        else if(n>=22){g=99;break;}}}
    if(time(0)-lastp>=30){lastp=time(0);fprintf(stderr,"%s %lds 節%d 残り%.0f 行動%04x (%d,%d) %ldk画面\n",v[4],(long)(time(0)-t0),nn,N[best].d,N[best].w,N[best].x,N[best].y,tf/1000);}
    if(nn>=MAXN-40)break;}
  int last=goal<0?best:gp;static uint8_t path[400000];int L=npre;memcpy(path,pre,npre);static int st[MAXN];int sn=0;for(int i=last;i>0;i=N[i].par)st[sn++]=i;while(sn--){Node*z=&N[st[sn]];memcpy(path+L,z->q,z->n);L+=z->n;}if(goal>0){memcpy(path+L,gq,gn);L+=gn;}
  char b[200];sprintf(b,goal<0?"%s.part":"%s",v[4]);f=fopen(b,"wb");fwrite(path,1,L,f);fclose(f);
  if(goal<0){p_un(N[best].st,ss);sprintf(b,"%s.ppm",v[4]);ppm(b);printf("%s 届かず 残り %.0f (%d,%d) 節%d %lds %ldk画面\n",v[4],N[best].d,N[best].x,N[best].y,nn,(long)(time(0)-t0),tf/1000);return 2;}
  printf("%s ゴール %d画面(%.0f秒) 探索%lds 節%d %ldk画面\n",v[4],L*4,L*4/60.,(long)(time(0)-t0),nn,tf/1000);return 0;}

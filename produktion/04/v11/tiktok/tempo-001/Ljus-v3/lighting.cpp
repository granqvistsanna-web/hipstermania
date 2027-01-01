// Scene lighting in the 720 x 1280 stage space. Channel order is BGR.
#include <cmath>
#include <algorithm>
#include <cstdint>
using namespace std;
constexpr int W=720,H=1280;
inline float unit(float x){return min(1.f,max(0.f,x));}
inline float sq(float x){return x*x;}
inline float pool(float x,float y,float a,float b,float w,float h,float roll=0){
    float d=sq((x-a+roll*(y-b))/w)+sq((y-b)/h);
    return d>7.f ? 0.f : expf(-d);
}
inline int pos(int x,int y){return clamp(y,0,H-1)*W+clamp(x,0,W-1);}
inline float glow(float c,float f){return c+(255-c)*f;}
inline unsigned char pack(float a){return (unsigned char)clamp(a+.5f,0.f,255.f);}
extern "C" void relight(const unsigned char *src, unsigned char *dst,
 const float *mask,const float *edge,const float *blur,const float *skin,const float *contact,
 const float *detail,const float *paper,const float *wall,const unsigned char *id,
 const float *actors,int scene,float cool,float time,int pair,float phone,int polish) {
 // 0 queue, 1 street, 2 pub, 3 inserts, 4 entrance
 const float pulse=1.f+.037f*sinf(time*1.52f)+.024f*sinf(time*2.7f+.17f);
 const float candle=1.f+.038f*sinf(time*5.7f)+.019f*sinf(time*11.4f);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
  int i=y*W+x;
  float b=src[3*i],g=src[3*i+1],r=src[3*i+2];
  float bb,gg,rr,m=mask[i],grain=wall[i]*unit(r/75);
  if(scene==4 || scene==1){
   float neon=pool(x,y,350,164,309,94), lamp=pool(x,y,245,562,196,254,-.1f);
   float dark=unit((107-r)/80);
   bb=b*(1.025f-.08f*lamp)+dark*6+neon*6;
   gg=g*(.964f+.13f*lamp)-neon*2;
   rr=r*(.954f+.12f*lamp)+neon*19+lamp*7-dark*4;
   if(scene==1){bb+=3;gg+=lamp*3;rr+=neon*8;}
  }else if(scene==2){
   // Honey-coloured light on the faces, two glasses and table. Preserve the joke in the window.
   float flame=pool(x,y,359,857,197,173)*candle;
   float glasses=pool(x,y,250,810,68,95)+pool(x,y,472,810,68,95);
   float faces=pool(x,y,191,650,115,142)+pool(x,y,509,610,121,140);
   float high=pool(x,y,354,374,171,122),room=pool(x,y,360,745,421,433);
   float gain=.795f+.145f*room+.16f*high+.087f*faces;
   bb=b*gain+grain*1.3f+3;
   gg=g*(gain+.035f*room)+grain*1.3f;
   rr=r*(gain+.076f*room)+grain*1.3f+6*room;
   float sun=flame*.24f+glasses*.13f+faces*.042f*candle;
   bb=glow(bb,.12f*sun);gg=glow(gg,.58f*sun);rr=glow(rr,sun);
  }else if(scene==3){
   float pool1=pool(x,y,341,619,335,462);
   float gain=.815f+.195f*pool1;
   bb=b*gain+cool*10+grain;gg=g*gain+cool*4+grain;
   rr=r*gain+grain+pool1*6-cool*6;
  }else{
   float l=pool(x,y,pair?106:41,412,200,301,-.36f)*pulse*(1-.63f*cool);
   float h=pool(x,y,703-71*cool,512,195+65*cool,361,.37f);
   float top=pool(x,y,396,190,224,154,.25f)*(1-.66f*cool);
   float beam=pool(x,y,628,680,168,424,.14f)*cool;
   float gain=.59f+.36f*l+.34f*h+.24f*top+.11f*beam;
   bb=gain*b+l+18*h+1.24f*grain+beam*13+cool*4;
   gg=gain*g+7*l+12*h+9*top+1.24f*grain+beam*9;
   rr=gain*r+33*l-4*h+23*top+1.24f*grain-6*beam;
  }
  if(m>.001f){
   const float *a=actors+5*id[i];
   float cx=a[0],cy=a[1],s=a[2],em=a[3],face=a[4];
   float U=(x-cx)/s,V=(y-cy)/s;
   float warm=pool(U,V,-95,-99,176,245,-.31f)*pulse;
   float blue=pool(U,V,143,4,110,284,.19f);
   float soft=pool(U,V,0,0,187,161);
   float low=unit((V-105)/365);
   float key=.925f+.145f*warm+.043f*soft-.13f*low;
   float side=warm*(1-.68f*cool),sky=blue*(1+.41f*cool);
   float B=b*key+2*side+16*sky+cool*(4+4*soft);
   float G=g*key+6*side+8*sky+cool*(2+3*soft);
   float R=r*key+12*side-4*sky-cool*(4+6*warm);
   float sh=1.f-.20f*skin[i]*(1-contact[pos(x-roundf(2*s),y-roundf(4*s))]);
   float speck=em*.69f*unit((88-r)/22)*unit((r-g-17)/22)*unit((127-V)/38)*max(0.f,r-detail[i]-3);
   B=B*sh-speck;G=G*sh-speck;R=R*sh-speck;
   float sun=unit(m-edge[pos(x-roundf(3*s),y-roundf(3.8f*s))])*(.07f+.385f*warm);
   float ice=unit(m-edge[pos(x+roundf(2.4f*s),y-roundf(1.6f*s))])*(.035f+.34f*sky);
   float wrap=unit(m-blur[pos(x-roundf(12*s),y-roundf(10*s))])*(.055f+.20f*warm);
   float bounce=unit(m-blur[pos(x+roundf(10*s),y-roundf(s))])*(.038f+.13f*sky);
   B=glow(glow(glow(glow(B,wrap*(.16f+.57f*cool)),bounce),sun*(.29f+.60f*cool)),ice);
   G=glow(glow(glow(glow(G,wrap*(.40f+.24f*cool)),bounce*.67f),sun*(.63f+.20f*cool)),ice*.86f);
   R=glow(glow(glow(glow(R,wrap*(1-.60f*cool)),bounce*.37f),sun*(1-.48f*cool)),ice*.50f);
   float texture=paper[i]*(1.68f+.72f*soft)*unit(r/39);
   float ph=phone*pool(U,V,-35,115,129,117)*face;
   B=glow(B,.14f*ph);G=glow(G,.078f*ph);R=glow(R,.028f*ph);
   if(polish){
    // Work in the actor's coordinates so highlights move with the head.
    float gold=unit((g-b-47)/35)*unit((r-143)/45)*unit((68-r+g)/34);
    float peach=skin[i]*(1-gold);
    float plum=unit((r-g-14)/27)*unit((113-r)/34)*unit((r-b)/22);
    float navy=unit((b-r-4)/28)*unit((b-g)/22)*unit((b-35)/36);
    float keylight=warm*(1-.38f*cool);
    float cheek=peach*(.44f+.36f*soft);
    float crown=gold*pool(U,V,-44,-122,159,93,-.26f);
    float shade=unit((110-r)/90);
    float silk=plum*em*pool(U,V,-102,-82,139,56,-.39f);
    // Warm skin midtones, ivory lights on yellow hair and a subtle wine sheen.
    R+=cheek*(5+10*keylight)+gold*10+plum*(3+7*warm)+12*silk-3*navy;
    G+=cheek*(7+11*keylight)+gold*(18*warm-9)+11*crown+5*silk+navy*(3+6*sky)-2*shade;
    B+=cheek*(3+6*keylight)+gold*(4+17*warm)+19*crown+8*silk+navy*(7+7*sky)+shade*2;
    // Restore edge contrast on ink strokes without lifting the fine grain.
    float d=r-detail[i];
    float ink=clamp(d*.16f,-4.f,4.f)*unit((fabsf(d)-6)/10);
    float contrast=ink+(.036f*(.30f*R+.59f*G+.11f*B-98));
    B+=contrast;G+=contrast;R+=contrast;
   }
   bb+=m*(B+texture-bb);gg+=m*(G+texture-gg);rr+=m*(R+texture-rr);
  }
  dst[3*i]=pack(bb);dst[3*i+1]=pack(gg);dst[3*i+2]=pack(rr);
 }
}

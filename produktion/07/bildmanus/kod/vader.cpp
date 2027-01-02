#include <cmath>
#include <algorithm>
#include <cstdint>
using namespace std;
using Pixel=unsigned char;
constexpr int W=1080,H=1920;
static double sat(double v){return clamp(v,0.,1.);}
static double smooth(double v){v=sat(v);return v*v*(3-2*v);}
static double rnd(unsigned x){
 x^=x>>16; x*=0x7feb352du; x^=x>>15; x*=0x846ca68bu; x^=x>>16;
 return (x+0.5)/4294967296.;
}
static double wrap(double v, double m){return v-m*floor(v/m);}
static void veil(Pixel *p, double amount){
 if(!(amount>=.0019))return;
 for(int k=0;k<3;k++){
   double a=(k==0?241:k==1?230:224);
   p[k]=int(p[k]+(a-p[k])*amount+.5);
 }
}
// Två regnplan, med rörelseoskärpa längs fallriktningen och små, gemensamma vindbyar.
extern "C" void rain(Pixel *img,const Pixel *mask,double sec,double zoom,int ext){
 const double gust=0.052*sin(sec*1.52)+0.029*sin(sec*.83+.9);
 const double drift=0.052/1.52*cos(sec*1.52)+.029/.83*cos(sec*.83+.9);
 const int count=ext?490:round(193/zoom);
 for(int j=0;j<count;j++){
  const unsigned q=1301+j*11;
  bool near=rnd(q)<.30;
  double speed=(near?1480:856)*(rnd(q+1)*.52+.72)*zoom;
  double dx=.65+.13*rnd(q+2);
  double y=wrap(rnd(q+3)*2180+sec*speed,2180)-140;
  double x=wrap(1380*rnd(q+4)-speed*(dx*sec+drift),1380)-155;
  dx+=gust;
  double l=speed*(.019+.014*rnd(q+5)),width=(near?1.42:.81)*zoom;
  double opacity=(near?.265:.138)*(.56+.62*rnd(q+6))*(.92+.19*sin(sec*2.7+q));
  if(!ext)opacity*=.72+.28*smooth(abs(x-540)/490.);
  if(x<-10||x>W+l+10||y>H+5||y<-l-5)continue;
  for(int row=max(0,(int)y);row<min(H,(int)(y+l+1));row++){
   double f=(row-y)/l;
   double center=x-(row-y)*dx;
   double alpha=opacity*smooth(f*5)*smooth((1-f)*5);
   if(alpha<.001)continue;
   for(int col=max(0,(int)(center-2.7*width));col<min(W,int(center+2.7*width+1));col++){
    int at=row*W+col;
    if(!mask[at])continue;
    double d=(col-center)/width;
    veil(img+3*at,alpha*(mask[at]/255.)*exp(-.5*d*d));
   }
  }
 }
}
// En tunn kärna lämnar glöden. Små virvlar vidgar sig på väg upp i draget.
// De båda cigaretterna får varsin fas men blåser åt samma håll.
extern "C" void smoke(Pixel *img,double sec,double x,double y,double z,int id,int close){
 if (x<-70*z || x>W+165*z)return;
 const double seed=id?3.72:.73;
 const double speed=id?70:61;
 const double L=(close?116:157)*(1+.077*sin(sec*1.92+seed));
 const double pressure=1+.22*sin(sec*1.45+seed)+.09*sin(sec*2.48+3*seed);
 for(int row=min(H-1,int(y));row>=max(0,int(y-L*z));row--){
  double h=(y-row)/z,t=h/L,birth=sec-h/speed;
  const double wave=seed+birth*3.23;
  const double air=.92+.18*sin(1.38*(sec-.005*h))+.1*sin(1.95*birth);
  double curl=(1.44*(1-exp(-h*.055)))*(sin(wave)*(.8+.067*h)+sin(1.63*wave+seed)*(1.33+.022*h));
  const double center=x+z*(curl-air*(.032*h+.00253*h*h));
  double density=.32*pressure*smooth(h/6)*pow(sat(1-t),1.37)*(.85+.15*sin(wave*1.43));
  if(close)density*=.81;
  for(int k=0;k<2;k++){
   double u=center+(k?z*.133*h*sin(.85*wave+seed):0);
   double w=max(.67,z*(1.06+h*(.013+.011*sin(wave*.84))+h*h*.00021))*(k?1.82:1);
   double a=density*(k?.32:.93);
   for(int col=max(0,int(u-w*2.85));col<min(W,int(u+w*2.85+1));col++){
    double d=(col-u)/w;
    veil(img+3*(row*W+col),a*exp(-.5*d*d));
   }
  }
 }
}

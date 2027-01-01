#include <algorithm>
#include <array>
#include <fstream>
#include <cmath>
#include <vector>
#include <cstdio>
using namespace std;
using pixel=unsigned char;
constexpr int W=720,H=1280;
struct Event {int f,k,id;};
struct Light{float warm,cool,shade;};
vector<pixel> rgb(W*H*3),dst(W*H*3),sub(W*480*4);
vector<Light> mapL(W*H);
float sat(float v){return min(1.f,max(0.f,v));}
float ease(float u){u=sat(u);return u*u*(3-2*u);}
float spot(float x,float y,float a,float b,float w,float h){return expf(-powf((x-a)/w,2)-powf((y-b)/h,2));}
void readfile(string name, vector<pixel>& v){ifstream in(name,ios::binary);if(!in.read((char*)v.data(),v.size())){fprintf(stderr,"Saknar %s\n",name.c_str());exit(1);}}
int main(int argc,char** argv){
 vector<Event> ev;Event m;ifstream f("text");while(f>>m.f>>m.k>>m.id)ev.push_back(m);
 if(ev.empty()||ev.back().f!=3480)return 1;
 int first=argc>1?atoi(argv[1]):0,last=argc>2?atoi(argv[2]):3480;
 int ix=-1,old=-1,start=0,end=0;
 for(int n=first;n<last;n++){
  while(ev[ix+1].f<=n){ix++;if(ev[ix].id>=0)readfile("sub"+to_string(ev[ix].id),sub);}
  int k=ev[ix].k;
  bool insert=k==3||k==15||k==17||k==20||k==21||k==23;
  if(k!=old){
   old=k;int a=ix,b=ix;while(a>0&&ev[a-1].k==k)a--;while(ev[b].k==k)b++;
   start=ev[a].f;end=ev[b].f;
   readfile("im"+to_string(k==3&&n>300?25:k),rgb);
   for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float u=x/720.f,v=y/1280.f;
    float warm=insert?0:k==1?spot(u,v,.18,.39,.25,.24):spot(u,v,.36,.175,.44,.28)+.22*spot(u,v,.38,.82,.4,.15);
    float cool=insert?0:spot(u,v,(k==4||k==6||k==16)?.64:.39,.60,.37,.31);
    float shade=1-(insert?.045:.115)*(powf((u-.5)*2,2)+powf((v-.43)*1.8,2));
    mapL[y*W+x]={warm,cool,shade};
   }
  }
  float t=n/24.f,p=ease((n-start)/float(end-start)),z=1.006f+.054f*p,ax=.48,ay=.43;
  if(k==1){z=1.013+.105*p;ay=.31;}
  if(k==2){z=1.01+.045*p;ay=.6;}
  if(k==8||k==9||k==12||k==13){z=1.01+.094*p;ax=k==8?.33:k==13?.63:.54;}
  if(k==11){z=1.03+.25*p;ay=.92;ax=.59;}
  if(k==24){z=1.09-.078*p;ay=.44;}
  if(insert){z=(k==3?1.06:k==23?1.01:1.13)+.03*p;ay=k==3?(t<11.2?.14:.96):.48;}
  float inv=1/z,dx=W*ax*(1-inv),dy=H*ay*(1-inv);
  float glow=15+1.6f*sinf(t*1.13f)+1.4f*sinf(t*2.7f);
  float screen=0;
  if(k==2||k==4||k==6||k==7||k==16||k==18||k==19||k==22)screen=13;
  if(k==18||k==19)screen=30;
  if(k==14)screen=25*ease((t-116.15f)*5);
  if(k==22)screen*=1-p;
  float fade=1-ease((t-144.48f)/.46f);
  int xx[W];float fx[W],pass[W];
  for(int x=0;x<W;x++){
   float X=min(float(W-1.001),dx+x*inv);xx[x]=int(X)*3;fx[x]=X-int(X);
   float phase=fmodf(t+1,19.1);pass[x]=1-(insert?0:.095)*expf(-powf((x/720.f-phase*.67f+.48f)/.33f,2));
  }
  for(int y=0;y<H;y++){
   float Y=min(float(H-1.001),dy+y*inv);int y0=int(Y);float fy=Y-y0;
   const pixel *src=rgb.data()+y0*W*3;
   bool show=ev[ix].id>=0&&y>=620&&y<1100;
   for(int x=0;x<W;x++){
    int j=y*W+x;const pixel *s=src+xx[x];auto l=mapL[j];
    float g=glow*l.warm,b=screen*l.cool,mul=pass[x]*l.shade;
    float tint[3]={g+.22f*b,g*.55f+.59f*b,.18f*g+b};
    int u=((y-620)*W+x)*4;
    float alpha=show?sub[u+3]*(1.f/255.f):0.f;
    for(int c=0;c<3;c++){
     float upper=s[c]+fx[x]*(s[3+c]-s[c]),lower=s[c+W*3]+fx[x]*(s[3+c+W*3]-s[c+W*3]);
     float result=(upper+fy*(lower-upper))*mul+tint[c];
     if(show)result+=(sub[u+c]-result)*alpha;
     dst[j*3+c]=min(255.f,result*fade+.5f);
    }
   }
  }
  if(fwrite(dst.data(),1,dst.size(),stdout)!=dst.size())return 2;
 }
}

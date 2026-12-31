"""Compose both Spine captures on a shared stage, then expose a three-shot photo strip."""
from PIL import Image,ImageFont,ImageDraw,ImageFilter
import numpy as np,sys,subprocess
from pathlib import Path
w=Path(sys.argv[1])
out=Path(__file__).parent
rnd=np.random.default_rng(42)
def rgb(a):
 return Image.fromarray(np.uint8(np.clip(a+rnd.normal(0,3.8,(*a.shape[:2],1)),0,255)))
def velvet(W,H):
 y,x=np.mgrid[:H,:W]
 u=x+.000008*(y-H*.6)**2+15*np.sin(x*.021+y*.0008)
 f=(.69+.22*np.cos(u*.042)+.08*np.cos(u*.082+1.1)+.09*np.cos(x*.113+y*.002))
 return rgb(f[:,:,None]*np.array([132,38,56])+(1-(y/H-.38)**2)[:,:,None]*[18,6,9])
def studio():
 y,x=np.mgrid[:1080,:1200]
 r=((x-600)/820)**2+((y-435)/960)**2
 a=np.exp(-1.6*r)
 wall=np.array([80,101,103])+a[:,:,None]*[106,97,62]
 gradient=np.clip((y-836)/105,0,1)
 floor=np.array([122,101,83])+a[:,:,None]*[115,112,97]
 scene=wall+(floor-wall)*gradient[:,:,None]
 for X in (239,961):
  scene-=(np.exp(-(((x-X)/168)**2+((y-1011)/17)**2))*50)[:,:,None]
 return rgb(scene)
back=studio()
def pose(clip,f,spread=361):
 bg=back.copy()
 for role,sign in [('e',-1),('i',1)]:
  im=Image.open(w/f'duo-{role}-2'/clip/'frames'/f'{f}.png')
  if sign==1:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
  pos=(600+sign*spread-(235 if sign==-1 else 485),0)
  alpha=im.getchannel('A')
  shade=alpha.resize((144,216)).filter(ImageFilter.GaussianBlur(3)).point(lambda p:p*.17).resize(im.size)
  bg.paste((50,29,37),(pos[0]+14*sign,17,pos[0]+14*sign+720,1097),shade)
  bg.paste(im,pos,alpha)
 return bg
clips=['wave','point','peace']
def encoder(file,W,H):
 return subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(file)],stdin=subprocess.PIPE)
def close(proc):
 proc.stdin.close()
 assert proc.wait()==0
def stage():
 video=encoder(out/'Emma-Ingrid.mp4',1200,1080)
 wave=encoder(out/'Emma-Ingrid-wave.mp4',1200,1080)
 for clip in clips:
  for f in range(72):
   data=pose(clip,f).tobytes()
   video.stdin.write(data)
   if clip=='wave':wave.stdin.write(data)
 close(video);close(wave)
def paper():
 base=rgb(np.broadcast_to(np.array([252,238,210]),(1820,932,3)))
 d=ImageDraw.Draw(base)
 ink='#742333'
 d.text((466,63),'HIPSTERMANIA',anchor='mm',font=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',75,index=9),fill=ink)
 for x in [85,847]:
  for dx,h in [(0,22),(-35,10),(35,10)]:
   u=x+dx;l=round(h*.23)
   d.polygon([(u,61-h),(u+l,61-l),(u+h,61),(u+l,61+l),(u,61+h),(u-l,61+l),(u-h,61),(u-l,61-l)],fill=ink)
 for text,x,anchor in [('EMMA  +  INGRID',33,'lm'),('SEJDELN  /  GÖTEBORG',899,'rm')]:
  d.text((x,1780),text,anchor=anchor,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Courier New Bold.ttf',30),fill=ink)
 return base
def ease(t):
 t=min(1,max(0,t));return t*t*(3-2*t)
def booth():
 bg=velvet(1080,1920)
 base=paper()
 enc=encoder(w/'booth.mp4',1080,1920)
 stills={}
 for f in range(216):
  grow=ease((f-52)/15)+ease((f-118)/15)
  height=724+round(548*grow)
  strip=base.copy()
  for j,(start,freeze) in enumerate([(0,47),(66,41),(132,46)]):
   if f<start-14:continue
   n=max(0,min(f-start,freeze))
   if (j,n) not in stills:
    spread=[274,361,277][j]
    shot=pose(clips[j],n,spread)
    widths=[954,1170,939]
    a=widths[j]
    shot=shot.crop((600-a//2,13,600-a//2+a,13+round(a*524/868))).resize((868,524),Image.Resampling.LANCZOS)
    stills[j,n]=shot
   shot=stills[j,n]
   t=f-start-freeze
   if 0<=t<6:shot=Image.blend(shot,Image.new('RGB',shot.size,'#fff7e2'),.70*(1-t/6)**2)
   strip.paste(shot,(32,118+548*j))
  strip=strip.crop((0,0,932,height))
  strip.paste(base.crop((0,1744,932,1820)),(0,height-76))
  frame=bg.copy()
  y=(1920-height)//2
  frame.paste((34,8,19),(88,y+14,1020,y+height+14))
  frame.paste(strip,(74,y))
  if f in [33,99,194]:frame.save(w/f'booth{f}.jpg',quality=93)
  if f==194:frame.save(out/'Fotoremsa.jpg',quality=96)
  enc.stdin.write(frame.tobytes())
 close(enc)
if __name__=='__main__':
 if 'stage' in sys.argv: stage()
 if 'booth' in sys.argv: booth()

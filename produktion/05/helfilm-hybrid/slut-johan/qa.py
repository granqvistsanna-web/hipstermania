"""Visuell förkontroll, ljudmatchning och kontaktkarta från färdig master."""
from pathlib import Path
import numpy as np,json,subprocess as sp,os,sys
from PIL import Image,ImageDraw,ImageFont
from scipy.io import wavfile
from importlib import import_module
probe=import_module('export').probe
name='Hipstermania-Balkongen'
d=Path(os.environ['D'])
edit=json.load(open('klipp.json'))
cuts=edit['cuts'];n=cuts[-1]
def read(src,*opts):
 return sp.check_output(['ffmpeg','-v','error','-i',src,*opts])
def gray(src):
 return np.frombuffer(read(src,'-an','-vf','scale=192:108,format=gray','-f','rawvideo','-'),np.uint8).reshape(-1,108,192)
def contact(src):
 picks=[33,108,252,397,557,711,894,1012,1198,1313,1414,1555,1753,1947,2094,2416,2502,2566,2649,2732,2840,2928,3003,3090]
 ids=[v+(12-edit['skip'] if v>=2568 else 0) for v in picks]
 ids[20:]=[2785,2950,cuts[22]+16,cuts[22]+102]
 assert all(a<=v<b for a,v,b in zip(cuts,ids,cuts[1:]))
 filt="select='"+'+'.join(f'eq(n,{i})' for i in ids)+"',scale=640:360"
 b=read(src,'-vf',filt,'-fps_mode','passthrough','-an','-f','rawvideo','-pix_fmt','rgb24','-')
 sheet=Image.new('RGB',(2672,2704),'#111924')
 draw=ImageDraw.Draw(sheet)
 def font(size):return ImageFont.truetype(os.getenv('FONT','/System/Library/Fonts/Supplemental/Arial Bold.ttf'),size)
 draw.text((40,26),'HIPSTERMANIA    /    Balkongen',font=font(46),fill='#ffe4c1')
 draw.text((2632,44),'SCEN 05     •     24 BILDER     /     24 B/S',font=font(24),anchor='ra',fill='#dbac80')
 for i,(f,title) in enumerate(zip(cuts,edit['names'])):
  stride=640*360*3
  im=Image.frombytes('RGB',(640,360),b[i*stride:(i+1)*stride])
  x=32+(i%4)*656;y=112+(i//4)*430
  sheet.paste(im,(x,y))
  draw.text((x+3,y+374),f'{i+1:02}',font=font(25),fill='#f0b07e')
  draw.text((x+56,y+374),title,font=font(25),fill='#f7e5cd')
  draw.text((x+637,y+378),'%02d:%02d:%02d'%(f//1440,f//24%60,f%24),anchor='ra',font=font(20),fill='#9caebf')
 sheet.save('Kontaktkarta.jpg',quality=94,subsampling=0)
 sheet.thumbnail((1336,1352));sheet.save(d/'proof.jpg',quality=91)
def check(src):
 v,a=probe(src)
 assert (v['codec_name'],v['width'],v['height'],v['avg_frame_rate'],int(v['nb_frames']))==('h264',1920,1080,'24/1',n)
 assert a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==2
 assert all(abs(float(s['duration'])-n/24)<.0001 for s in [a,v])
 sr,w=wavfile.read(name+'.wav')
 assert sr==48000 and w.shape==(n*2000,2)
 y=np.frombuffer(read(src,'-vn','-f','f32le','-'),'<f4').reshape(-1,2)[:len(w)]
 score=np.corrcoef(y[::17,0],w[::17,0])[0,1]
 assert score>.97
 x=gray(src);assert len(x)==n
 dark=np.flatnonzero(x.mean((1,2))<5)
 assert np.array_equal(dark,np.arange(n-7,n)),dark
 dif=np.abs(np.diff(x.astype('i2'),axis=0)).mean((1,2))
 for j,(u,vv) in enumerate(zip(cuts,cuts[1:])):
  assert np.max(dif[u:vv-1])>.03,(j+1,'statisk')
 print(src,len(x),'slut',dark,'ljudkorrelation',round(score,5))
 print('största ändringar inom bilder',[(int(i+1),round(float(dif[i]),1)) for i in np.argsort(dif)[::-1] if i+1 not in cuts and dif[i]>4][:24])
 assert cuts[19]-cuts[18]==96
 sms=x[cuts[18]:cuts[19],26:75,80:116]
 print('sms medelvariation',round(sms.std(axis=0).mean(),2))
 assert sms.std(axis=0).mean()<2.5
 if '-textad' not in src:
  np.save(d/'clean',x)
 else:
  base=np.load(d/'clean.npy')
  delta=np.abs(x.astype('i2')-base).mean((1,2))
  assert np.mean(delta[80:120])>.45 and np.mean(delta[0:65])<.5
if __name__=='__main__':
 if 'sub' not in sys.argv:
  contact(name+'.mp4')
  check(name+'.mp4')
 if 'main' not in sys.argv:check(name+'-textad.mp4')

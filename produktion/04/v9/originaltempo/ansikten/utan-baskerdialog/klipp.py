"""Hoppa från Ingrids fråga till handtaget, med bibehållna bildrutor och taltempo."""
from pathlib import Path
import subprocess as sp, json, re, wave
import numpy as np
D=Path(__file__).resolve().parent
P=D.parent
work=D.parents[5]/'renders/kort04'
work.mkdir(exist_ok=True,parents=True)
a,b,total=3803,4081,6027
after=total-(b-a)
def ff(*opts):
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-xerror',*map(str,opts)],cwd=work,check=True)
def n(i):return round(i*44100/24)
def timecode(i):
 s,m=divmod(round(i*1000/24),1000)
 return f'00:{s//60:02d}:{s%60:02d},{m:03d}'
def frame(t):
 h,m,s,ms=map(int,re.split('[:,]',t))
 return round((h*3600+m*60+s+ms/1000)*24)
def manuscripts():
 v10=D.parents[3]/'v10'
 out=v10/'utan-baskerdialog'
 out.mkdir(exist_ok=True)
 for name in ['manus.txt','manus-Emma1.txt']:
  src=(v10/name).read_text()
  if 'En TJEJ I BASKER' in src:
   i=src.index('En TJEJ I BASKER')
   j=src.index('Ingrid rycker i handtaget.',i)
   src=src[:i]+src[j:]
  assert 'standby' not in src and 'basker' not in src.lower()
  (out/name).write_text(src)
def subs():
 rows=[]
 for block in (P.parent/'Toalettkon-04-originaltempo.srt').read_text().strip().split('\n\n'):
  k,t,*text=block.splitlines()
  l,r=map(frame,t.split(' --> '))
  if 51<=int(k)<=54:
   assert l>=a and r<=b
   continue
  assert r<=a or l>=b
  if l>=b:l-=b-a;r-=b-a
  rows.append(f'{len(rows)+1}\n{timecode(l)} --> {timecode(r)}\n'+'\n'.join(text))
 assert len(rows)==83
 sub=D/'Toalettkon-04-kort.srt'
 sub.write_text('\n\n'.join(rows)+'\n')
 return sub
def mix():
 with wave.open(str(work.parent/'tempo04/dialog.wav'),'rb') as f:
  assert (f.getframerate(),f.getsampwidth(),f.getnchannels())==(44100,2,1)
  x=np.frombuffer(f.readframes(f.getnframes()),'<i2')
 assert len(x)==n(total)
 join=n(a)+n(total)-n(after)
 cut=np.r_[x[:n(a)],x[join:]]
 assert abs(len(cut)-n(after))<=1
 # En kort övertoning i korridorsorlet före handtagsljudet, utan tal.
 h=round(.038*44100)
 t=np.linspace(0,np.pi/2,2*h)
 cut[n(a)-h:n(a)+h]=np.rint(x[n(a)-h:n(a)+h]*np.cos(t)+x[join-h:join+h]*np.sin(t))
 with wave.open(str(work/'kort.wav'),'wb') as f:
  f.setparams((1,2,44100,len(cut),'NONE','NONE'))
  f.writeframes(cut.tobytes())
 return cut
def packets(f):
 data=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,flags,data_hash','-show_data_hash','SHA256','-of','json',f])
 packets=sorted(json.loads(data)['packets'],key=lambda x:float(x['pts_time']))
 assert max(abs(j/24-float(p['pts_time'])) for j,p in enumerate(packets))<.00005
 return packets
def publish(stem,tag,vertical,sub,sound):
 src=P/(stem+'.mp4')
 orig=packets(src)
 assert len(orig)==total and all('K' in orig[j]['flags'] for j in (a,b))
 ff('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_frames',f'{a},{b}','-reset_timestamps','1',tag+'-%02d.mp4')
 (work/(tag+'.txt')).write_text(f"file '{tag}-00.mp4'\nduration {a/24:.9f}\nfile '{tag}-02.mp4'\n")
 dst=D/(stem.replace('04','04-kort')+'.mp4')
 temp=work/(tag+'-klar.mp4')
 ff('-f','concat','-safe','0','-i',tag+'.txt','-i','kort.wav',*([] if vertical else ['-i',sub]),'-map','0:v','-map','1:a',*([] if vertical else ['-map','2:s','-c:s','mov_text','-metadata:s:s:0','language=swe','-disposition:s:0','0']),'-c:v','copy','-c:a','aac','-b:a','192k','-metadata:s:a:0','language=swe','-metadata','title=Toalettkön 04 • Kortversion','-movie_timescale',352800,'-movflags','+faststart',temp)
 new=packets(temp)
 assert len(new)==after
 unequal=[i for i,(p,q) in enumerate(zip(orig[:a]+orig[b:],new)) if p['data_hash']!=q['data_hash']]
 assert all('K' in new[i]['flags'] for i in unequal),unequal[:10]
 pcm=np.frombuffer(sp.check_output(['ffmpeg','-xerror','-v','error','-i',temp,'-map','0:a','-f','f32le','-']),'<f4')
 assert abs(len(pcm)-len(sound))<45
 size=min(len(pcm),len(sound))
 rho=np.corrcoef(pcm[:size],sound[:size])[0,1]
 assert rho>.99
 temp.replace(dst)
 print(dst.name,len(new),'rutor',len(unequal),'I-rutor med ny metadata, ljudkorrelation',round(rho,6),flush=True)
 if vertical:
  ff('-ss',153.125,'-i',dst,'-t',9,'-map','0:v','-map','0:a','-vf','scale=720:1280','-threads',4,'-c:v','libx264','-preset','veryfast','-crf',15,'-c:a','aac','-b:a','192k','-movflags','+faststart',D/'Handtaget-9s.mp4')
if __name__=='__main__':
 manuscripts()
 sub=subs()
 sound=mix()
 publish('Toalettkon-04-9x16-text','v',True,sub,sound)
 publish('Toalettkon-04','h',False,sub,sound)

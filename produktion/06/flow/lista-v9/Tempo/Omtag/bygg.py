"""Bygg Lista C från B och de fem nya inspelningarna, utan nätåtkomst."""
from pathlib import Path
import json,sys,os,tempfile,shutil
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
here=Path(__file__).resolve().parent
root=here.parent
code=root/'Anton/Kod'
sys.path[:0]=[str(code),str(root.parents[3]/'05/helfilm-flow/oppning')]
from polish import planes,frames,encode,join,cut,paste,ff,sp,cv,hashstream
from fonem import shapes
src=root/'003-Lista-B.mp4'
clean=root/'003-Lista-utan-text.mp4'
look=json.loads((root.parents[3]/'character-look.json').read_text())
assert look['default']=='polished' and look['emmaNeckShadow']['tracking']=='auto'
# Färdig graderad B. Skugga och papperskorn finns redan på bildrutorna.
R=48000
insert=2246
extra=106
total=3297+extra
def read(name,parts):
 data=sp.check_output(['ffmpeg','-v','error','-i',here/(name+'.mp3'),'-ac','1','-ar',str(R),'-f','f32le','-'])
 raw=np.frombuffer(data,'<f4')
 clips=[]
 for a,b in parts:
  x=raw[round(a*R):round(b*R)].astype(float)
  fade=np.linspace(0,1,480)
  x[:480]*=fade
  x[-480:]*=fade[::-1]
  clips.append(x)
 return np.concatenate(clips)

def animated(x):
 def shape(op,w,teeth,v,rnd):
  if op<.72:return '-'
  if op<1.6 or teeth>.73:return 'f'
  if rnd>.48:return 'o' if op>3.5 else 'r'
  if op>4.5 and v>.32:return 'a'
  return 'b' if op>2.65 else 'f'
 result=[shape(*s) for s in shapes(np.pad(x,(0,(-len(x))%2000)))]
 for i in range(1,len(result)-1):
  if result[i]!='-' and result[i-1]==result[i+1]:result[i]=result[i-1]
 return ''.join(result)

def soundtrack():
 a=wavfile.read('mix.wav')[1]
 room=wavfile.read('pub.wav')[1]
 assert room.shape==a.shape==(3297*2000,2)
 # En obruten bit av samma publik utan tal eller telefonanslag. Två korta
 # övertoningar utanför talet. Ögonbrynslyftet och pausen följer sista meningen.
 k=insert*2000
 length=extra*2000
 fade=4800
 u=np.linspace(0,np.pi/2,fade)[:,None]
 start=2061*2000
 ext=room[start:start+length+2*fade].copy()
 ext[:fade]=ext[:fade]*np.sin(u)+room[k-fade:k]*np.cos(u)
 ext[-fade:]=ext[-fade:]*np.cos(u)+room[k:k+fade]*np.sin(u)
 room=np.concatenate([room[:k-fade],ext,room[k+fade:]])
 a=np.concatenate([a[:k],ext[fade:-fade],a[k:]])
 words={}
 def replace(name,parts,l,r,at):
  x=read(name,parts)
  x*=min(.098/x.std(),.78/np.max(abs(x)))
  j=at*2000
  assert l<=at and j+len(x)+1132<=r*2000,(name,len(x))
  a[l*2000:r*2000]=room[l*2000:r*2000]
  echo=.038*sosfilt(butter(2,[150,5400],fs=R,btype='bandpass',output='sos'),x)
  for ch,delay in enumerate((765,1132)):
   a[j:j+len(x),ch]+=x
   a[j+delay:j+delay+len(x),ch]+=echo
  vis=animated(x)
  words.update(enumerate(vis,at))
  print(name,at,at+len(vis),vis,flush=True)
 # Lägg slutvokalen på klippet in till Ingrid.
 replace('Ingrid-1-111832',[(.34,1.81)],9,68,28)
 replace('Emma-1-111944',[(1.1,1.63),(2.035,4.73)],273,352,274)
 replace('Ingrid-1-112108',[(1.39,2.14)],1410,1431,1411)
 replace('Emma-1-112312',[(1.12,1.863),(1.995,6.37)],1900,2032,1900)
 replace('Emma-1-112413',[(.815,8.35)],insert-3,2333+extra,insert)
 # Sluten mun på det tonande m:et. Avsluta på Emmas befintliga leende.
 words.update(dict.fromkeys(range(274,294),'-'))
 assert a.shape==(total*2000,2) and abs(a).max()<.99
 wavfile.write('ny.wav',R,a)
 ff('-i','ny.wav','-c:a','aac','-b:a','320k','ny.m4a')
 return words

def tc(i):
 s,m=divmod(round(i*1000/24),1000)
 return f'00:{s//60:02}:{s%60:02},{m:03}'
def frame(t):
 h,m,s,ms=map(int,t.replace(',',':').split(':'))
 return round((h*3600+m*60+s+ms/1000)*24)
def texts():
 cues=[]
 for item in (root/'Anton/Lista.srt').read_text().strip().split('\n\n'):
  n,ts,body=item.split('\n',2)
  n=int(n)
  a,b=map(frame,ts.split(' --> '))
  if n==1:body='Var vill du helst\ngå ikväll då?'
  if n==5:body='Hm. Cardboard kör på\nSkjul Fyra Sex ikväll.'
  if n==29:body='Aa.'
  if n==39:
   cues.extend([(a,1926,'Det är typ så här…'),(1926,1980,'Hur ska en kunna\nkrossa patriarkatet')])
   continue
  if n==40:a=1980
  if n==45:
   cues.extend([(a,2292,'Ja, det är väl en annan\ngrej, och det är att'),
                (2292,2352,'han ställer inga frågor.'),
                (2352,2391,'Han ställde nog inte mig'),
                (2391,b+extra,'en enda fråga\npå hela kvällen.')])
   continue
  if n>45:a+=extra;b+=extra
  cues.append((a,b,body))
 assert all(a<b<=c for (a,b,_),(c,_,_) in zip(cues,cues[1:]))
 d=Path('nya');d.mkdir(exist_ok=True)
 (d/'003-Lista.srt').write_text('\n\n'.join(f'{i}\n{tc(a)} --> {tc(b)}\n{t}' for i,(a,b,t) in enumerate(cues,1))+'\n')
 sp.run(['node',root/'High-five-bred/Kod/text.cjs',d.resolve()],check=True)
 return {j:i for i,(a,b,_) in enumerate(cues,1) for j in range(a,b)}

from functools import lru_cache
@lru_cache(None)
def plate(i):
 return cv.imread(f'nya/platta{i}.png',-1)

# Rutor med identiskt ljus och samma pose från respektive närbild.
# Bara munnen från originalriggen läggs tillbaka på det befintliga ansiktet.
def crop(pic,x,y,w,h):
 return [p[y//k:(y+h)//k,x//k:(x+w)//k] for p,k in zip(planes(pic),(1,2,2))]
def sample(pic,box):
 return [p.copy() for p in crop(pic,*box)]
def blend(pic,box,donor,rx,ry,dx=0.,dy=0.,scale=1.):
 for k,d,s in zip((1,2,2),crop(pic,*box),donor):
  h,w=d.shape
  y,x=np.mgrid[:h,:w].astype('f')
  x=x-(w-1)*.5-dx/k;y=y-(h-1)*.5-dy/k
  if dx or dy or scale!=1:
   s=cv.remap(s,x/scale+(w-1)*.5,y/scale+(h-1)*.5,cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)
  a=np.clip((1.-np.maximum(abs(x)*k/rx,abs(y)*k/ry))*4,0,1)
  d[:]=np.rint(d+(s.astype('f')-d)*a)
groups=[(0,106),(274,352),(1394,1433),(1898,2019),(2246,2366)]
def section(a,b,words,titles):
 if a==274:
  box=(660,862,120,80)
  poses={'-':289,'f':305,'a':307,'r':316,'o':313,'b':307}
 if a==1898:
  box=(660,866,126,70)
  poses={'-':1933,'f':1938,'a':1940,'r':1941,'o':1947,'b':1969}
 if a==2246:
  box=(646,996,118,78)
  poses={'-':2246,'f':2250,'a':2303,'r':2263,'o':2256,'b':2267}
 if a in (274,1898,2246):
  bank={i:sample(im,box) for i,im in enumerate(frames(src,min(poses.values()),max(poses.values())+1),min(poses.values())) if i in poses.values()}
 if a==1394:
  # Samma a och b som i ”Ja, vadå då?”. Följ hakan i den lilla nickningen.
  ibox=(334,1204,110,84)
  vowels={i:sample(im,ibox) for i,im in enumerate(frames(src,1243,1261),1243) if i in (1243,1260)}
 if a==0:
  last=sample(list(frames(src,59,60))[0],(660,772,98,60))
 def draw(i,n,pic,back):
  if i in titles and (a!=0 or i<72) and (a!=1394 or i>=1410) and (a!=2246 or n<2334):
   for dst,base in zip(crop(pic,0,162,1080,280),crop(back,0,162,1080,280)):
    dst[:]=base
   paste(pic,plate(titles[i]),0,162)
  if i==60:blend(pic,(660,772,98,60),last,29,20)
  if 1413<=i<=1423:
   # Källans mitt ligger på (389,1246). Samma porträtt i 94 procent.
   target=(358,1138,110,84)
   shape=1260 if 1414<=i<=1419 else 1243
   blend(pic,target,vowels[shape],47,32,.5,min(i-1413,9)-1,.94)
  if 274<=i<352 or 1933<=i<2019 or (a==2246 and n<2323):
   v=words.get(i,'-')
   if 274<=i<=277:v0=sample(pic,box) if i<276 else flat
   else:v0=bank[poses[v]]
   blend(pic,box,v0,49,32)
  return pic
 # B har åtta färre rutor än den textfria filmen efter patriarkatet.
 shift=8 if a==insert else 0
 for n,(pic,back) in enumerate(zip(frames(src,a,b),frames(clean,a+shift,b+shift)),a):
  if n==274:flat=sample(pic,box)
  if n==insert:
   # Behåll handen och huvudet stilla under den nya första meningen.
   # En blinkning före ”han ställer”. Blicken går mot Ingrid i andra meningen.
   blink=list(frames(src,2277,2281))
   for j in range(extra):
    hold=pic.copy()
    if 43<=j<47:
     for dst,eye in zip(crop(hold,450,746,444,208),crop(blink[j-43],450,746,444,208)):dst[:]=eye
    yield draw(n+j,n,hold,back)
  yield draw(n+extra*(n>=insert),n,pic,back)
 assert n==b-1

def film(words,titles):
 parts=[];prev=0
 for a,b in groups:
  if a>prev:parts.append(cut(prev,a,src))
  name=f'omtag{a}.mp4'
  print(name,flush=True)
  encode(name,section(a,b,words,titles))
  parts.append(name);prev=b
 parts.append(cut(prev,3297,src))
 join('Lista-C',parts,'ny.m4a')

def run():
 titles=texts()
 words=soundtrack()
 film(words,titles)

def verify(movie):
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',movie]))
 v,s=info['streams']
 assert (v['width'],v['height'],v['avg_frame_rate'],v['color_space'],int(v['nb_frames']))==(1080,1920,'24/1','bt709',total)
 assert s['channels']==2 and s['sample_rate']=='48000'
 assert all(abs(float(c['duration'])-total/24)<.00003 and float(c['start_time'])==0 for c in (v,s))
 h=hashstream(movie,'v')
 assert sorted(int(row.split(',')[0]) for row in h)==list(range(0,total*512,512))
 original=hashstream(src,'v')
 same=0
 for i,row in enumerate(original):
  if any(a<=i<b for a,b in groups):continue
  assert row.split('SHA256:')[-1]==h[i+(extra if i>=insert else 0)].split('SHA256:')[-1],i
  same+=1
 print('Identiska videopaket utanför omtag',same,flush=True)
 ff('-xerror','-i',movie,'-map','0:v','-f','null','-','-map','0:a','-f','f32le','export.raw')
 ref=wavfile.read('ny.wav')[1]
 sound=np.fromfile('export.raw','<f4').reshape(-1,2)[:len(ref)]
 assert sound.shape==ref.shape and abs(sound).max()<.995
 from scipy.signal import correlate
 for n in [30,58,79,280,318,351,1416,1436,1904,1951,2001,2035,2246,2292,2356,2422,2440,2541,3172,3316,3370]:
  x=ref[(n-4)*2000:(n+4)*2000].mean(1)
  y=sound[(n-4)*2000:(n+4)*2000].mean(1)
  assert np.corrcoef(x,y)[0,1]>.98 and np.argmax(correlate(y,x[300:-300],'valid'))==300,n
 print('Ljud och bild i synk. Högsta topp',round(20*np.log10(abs(sound).max()),2),'dBFS',flush=True)
 # Kontrollera varje textruta mot motsvarande brända text.
 cues=(Path('nya')/'003-Lista.srt').read_text().strip().split('\n\n')
 marks={}
 for item in cues:
  num,ts,_=item.split('\n',2)
  l,r=map(frame,ts.split(' --> '))
  p=plate(int(num))
  marks.update(dict.fromkeys(range(l,r),((p[:,:,3]>250)&(p[:,:,1]>230),(p[:,:,3]>225)&(p[:,:,1]<35))))
 proc=sp.Popen(['ffmpeg','-v','error','-i',movie,'-vf','crop=1080:280:0:162,extractplanes=y','-an','-f','rawvideo','-'],stdout=sp.PIPE)
 for i in range(total):
  y=np.frombuffer(proc.stdout.read(302400),'uint8').reshape(280,1080)
  if i in marks:
   light,dark=marks[i]
   assert y[light].mean()>203 and y[dark].mean()<69,i
 assert proc.wait()==0
 print(len(cues),'texter kontrollerade i',len(marks),'bildrutor')

def preview(movie):
 # Korta utdrag med bibehållna bildpaket och mjuka ljudkanter.
 spans=[(0,400),(1346,1433),(1840,2019),(2186,2472)]
 videos=[cut(l,r,Path(movie)) for l,r in spans]
 x=wavfile.read('ny.wav')[1];parts=[]
 for l,r in spans:
  clip=x[l*2000:r*2000].copy()
  fade=np.linspace(0,1,1600)[:,None]
  clip[:len(fade)]*=fade;clip[-len(fade):]*=fade[::-1]
  parts.append(clip)
 wavfile.write('utdrag.wav',R,np.concatenate(parts))
 ff('-i','utdrag.wav','-c:a','aac','-b:a','320k','utdrag.m4a')
 join('Omtag',videos,'utdrag.m4a')
 assert len(hashstream('Omtag.mp4','v'))==sum(r-l for l,r in spans)

def main():
 output=Path(sys.argv[1]).resolve()
 if output.suffix!='.mp4':raise ValueError('Ange sökväg för ny film')
 targets=[output,output.with_suffix('.srt'),output.with_name(output.stem+'-omtag.mp4')]
 if any(x.exists() for x in targets):raise FileExistsError('Välj lediga filnamn.')
 with tempfile.TemporaryDirectory(prefix='ListaC-') as tmp:
  os.chdir(tmp)
  for step in ('plate','isolate','ljudmix'):
   sp.run([sys.executable,'-B',code/(step+'.py')],check=True)
  run()
  verify('Lista-C.mp4')
  preview('Lista-C.mp4')
  for source,dest in zip(['Lista-C.mp4','nya/003-Lista.srt','Omtag.mp4'],targets):
   with open(source,'rb') as f,open(dest,'xb') as out:shutil.copyfileobj(f,out)
  os.chdir(here)
if __name__=='__main__':main()

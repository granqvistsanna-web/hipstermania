"""Klipp nya 5C på en separat tidslinje. Ljudet före omklippningen har redan fått 12 rutors avdrag."""
from pathlib import Path
import numpy as np, json,subprocess as sp,os
from scipy.io import wavfile
sr=48000
def read(p,ch):
 return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',str(p),'-f','f32le','-ac',str(ch),'-ar','48000','-']),'<f4').reshape(-1,ch)
title='Hipstermania-Balkongen'
base=json.load(open('../klipp.json'))
script=Path('../../manus.txt').read_text().split('5C. Hälsa')[-1].strip()
Path('5C.txt').write_text('5C. Hälsa\n\n'+script+'\n')
new=script.split('JOHAN\n')[-1].split('\n')[0]
assert new.startswith('Nä, han skulle') and new.endswith('for the road.')
line=next((x for x in Path('../../ljud/repliker').glob('36-Johan.*') if x.suffix in ('.mp3','.m4a','.wav','.aiff')),None)
if line:
 a=read(line,1).ravel()
 keep=np.flatnonzero(abs(a)>.012)
 a=a[max(0,keep[0]-1440):keep[-1]+2160].copy()
 a*=min(.84/max(abs(a)),.105/np.sqrt(np.mean(a[abs(a)>.006]**2)))
 a[:240]*=np.linspace(0,1,240);a[-720:]*=np.linspace(1,0,720)
 n=int(np.ceil(len(a)/2000))
 env=[round(float(np.sqrt(np.mean(a[k:k+2000]**2))),4) for k in range(0,len(a),2000)]
else:n=110;env=[]
start=2890;r=start+n+8;w=r+22;hand=w+34;offset=hand-2988
units=[[20,2700,2772,20],[21,2772,2804,21],[22,2804,2876,22],[25,2876,r,21],[26,r,w,22],[27,w,hand,20]]
plan=dict(units=units,start=start,phrase=start+round(n*.58),end=start+n,hand=hand,env=env,voice=str(line) if line else None)
Path('plan.json').write_text(json.dumps(plan,indent=2))
subs=base['subs'][:-5]
subs+=[[2815,2875,'Eller du, han kan väl\nkomma ut och ta den själv?'],[start,plan['phrase'],'Nä, han skulle bara hämta\nsin pedal och dra.'],[plan['phrase'],start+n,'Han ville ha en cigg for the road.']]
subs+=[[x+offset,y+offset,s] for x,y,s in base['subs'][-3:]]
def tc(f):
 s=round(f*1000/24)
 return '00:%02d:%02d,%03d'%(s//60000,s//1000%60,s%1000)
Path(title+'.srt').write_text(''.join(f'{i}\n{tc(x)} --> {tc(y)}\n{s}\n\n' for i,(x,y,s) in enumerate(subs,1)))
base['subs']=subs
base['cuts']=base['cuts'][:21]+[2804,hand,hand+47,hand+120]
base['names'][21]='Pedalen'
base.pop('source')
Path('klipp.json').write_text(json.dumps(base,ensure_ascii=False,indent=1))
mix=read('../'+title+'.wav',2)
voice=read('../../ljud/Balkongen-dialog.wav',1)
def sl(a,b):return slice(a*2000,b*2000)
buf=np.zeros(((hand+120)*2000,2),'f')
buf[:2772*2000]=mix[:2772*2000]
# Lägg om öppningen efter Emmas samlade fråga. Återanvänd rumsljud utan dialog.
def add_bed(x,y,u,v):
 k=x
 while k<y:
  l=min(v-u,y-k)
  bed=mix[sl(u,u+l)].copy()
  if k>0:
   fade=np.linspace(0,1,2000)[:,None]
   bed[:2000]=bed[:2000]*fade+(1-fade)*buf[sl(k-1,k)][::-1]
  buf[sl(k,k+l)]=bed
  k+=l
add_bed(2772,2876,2610,2684)
for src,dest,length in [(2772,2772,25),(2844,2804,72)]:
 clip=voice[sl(src+12,src+12+length)]
 buf[sl(dest,dest+length)]+=clip
add_bed(2876,2935,2795,2854)
add_bed(2935,hand,2938,2985)
buf[sl(hand,hand+120)]=mix[sl(2988,3108)]
if line:buf[start*2000:start*2000+len(a)]+=a[:,None]
assert np.max(abs(buf))<1
wavfile.write(title+'.wav',sr,np.rint(buf*32767).astype('<i2'))
print(len(buf)//2000,plan['voice'],subs[-7:])

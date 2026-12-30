import json,numpy as np,subprocess as sp
from pathlib import Path
from scipy.io import wavfile
w=Path('renders/spel11')
d=Path('produktion/04/v11/spel')
def n(i):return round(i*44100/24)
def read(k):return json.load(open(w/(k+'.json')))
x=wavfile.read(w/'mix.wav')[1].astype(float)/32768
old=wavfile.read(w.parent/'v11/mix.wav')[1].astype(float)/32768
ed=read('klipp');cues=read('text');t=read('tid');cap=read('captionY')
positions=[cap[row[0]] if not 2527<=i<2588 else 294 for i,row in enumerate(t)]
for a,b,txt in cues:assert len(set(positions[a:b]))==1,(a,b,txt)
print(len(cues),'captions. Peak dB',20*np.log10(abs(x).max()))
for a,b,tag,g,h in ed:
 if tag in ['19','20','21','28','41','48','Blick','Sejdeln','Efter Mm']:
  snd=x[n(a):n(b),0]
  print(tag,a,b,len(snd),round(20*np.log10(snd.std()),2))
  if tag.isdecimal():
   p=next((d if tag not in ['41','48'] else d.parent).glob('repliker/'+tag+'-*.wav'))
   q=wavfile.read(p)[1].astype(float)
   L=min(len(snd),len(q))
   c=max(np.corrcoef(snd[j:j+L-3],q[1:L-2])[0,1] for j in [0,1,2])
   print('  corr',round(c,4),'mouth open',sum(row[2][0]>0 for row in t[a:b] if row[2]))
   assert c>.92
  continue
 if tag=='Duo' or tag=='room':continue
 start=next(z[0]for z in json.load(open(w.parent/'v11/klipp.json')) if z[2]==tag)
 l=n(b-a)-1000
 a0=x[n(a)+500:n(a)+500+l,0]
 c=max(np.corrcoef(a0,old[n(start)+j:n(start)+j+l,0])[0,1] for j in [499,500,501])
 assert c>.9999,(tag,c)
print('All other dialogue takes verified.')
snips=[x[n(a):n(b)] for a,b in [(1593,1639),(1670,1753),(2272,2336)]]
for clip in snips:
 ramp=np.linspace(0,1,400)[:,None]
 clip[:400]*=ramp;clip[-400:]*=ramp[::-1]
sil=np.zeros((n(9),2))
wavfile.write(w/'emma.wav',44100,(np.concatenate([snips[0],sil,snips[1],sil,snips[2]])*32767).astype('<i2'))
sp.run(['ffmpeg','-v','error','-y','-i',w/'emma.wav','-b:a','224k',d/'Emma-1-omtag.mp3'],check=True)

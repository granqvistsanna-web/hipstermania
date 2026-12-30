"""Bygg arbetsdialogen från lokala inspelningar. Tid i rutor vid 24 b/s."""
from pathlib import Path
import numpy as np, os, json
from scipy.io import wavfile
from scipy import signal
d=Path(os.environ['D'])
src=Path('../../ljud')
def read(path):
 r,x=wavfile.read(path)
 return signal.resample_poly(x.astype('f')/32768,48000,r,axis=0)
m=read(d/'effekter.wav')
def seg(a,b):return slice(a*2000,b*2000)
def patch(a,b,y):
 v=m[seg(a,b)];w=np.ones(len(v),'f')
 w[:900]=np.linspace(0,1,900);w[-900:]=w[:900][::-1]
 v+=(y-v)*w[:,None]
def voice(x):
 y=np.column_stack([x,x])
 ref=signal.sosfilt(signal.butter(2,[150,5400],fs=48000,btype='bandpass',output='sos'),x)*.038
 for i,j in enumerate((765,1132)):y[j:,i]+=ref[:-j]
 return y
# Varmt åh ur en äldre Emma-tagning. Förläng bara den tonande delen, hela ansatsen bevaras.
def reaction():
 x=read(Path('../../../04/storyboard/roster/50.wav'))[:24000]
 t=np.arange(len(x))/48000
 f=np.interp(t,[.16,.19,.22,.26,.30,.32,.34,.36,.4],[230,231,224,223,217,216,204,193,195])
 phase=np.cumsum(f)/48000
 marks=np.searchsorted(phase,np.arange(1,phase[-1]))
 out=np.zeros(36000);weight=out.copy()
 u=0
 while u<len(out):
  a=u/48000;v=np.interp(a,[0,.16,.53,.75],[0,.16,.32,.54])
  mid=marks[np.abs(marks-v*48000).argmin()]
  h=round(48000/f[mid]*1.18)
  if u>h and u+h<len(out) and mid+h<len(x) and mid>h:
   w=np.hanning(2*h+1)
   out[u-h:u+h+1]+=x[mid-h:mid+h+1]*w
   weight[u-h:u+h+1]+=w
  u+=round(48000/np.interp(a,[0,.15,.25,.32,.5,.61,.7],[230,230,263,259,218,191,185]))
 out=out[4800:33000]/np.maximum(.2,weight[4800:33000])
 out[:960]*=np.linspace(0,1,960);out[-8400:]*=np.linspace(1,0,8400)
 return out*min(.65/max(abs(out)),.091/out.std())
aww=reaction()
m[491*2000:491*2000+len(aww)]+=voice(aww)
wavfile.write(d/'Ah.wav',48000,np.rint(aww*32767).astype('<i2'))
# Byt hela Emmas svar så att båda meningarna har samma intonation.
old=read(src/'emma-002/Emma-synk.wav')[seg(611,725)]
new=read(src/'002-v3/Emma-synk.wav')
bed=read('Balkongton.wav')
extra=bed[seg(0,114)]+voice(old)
original=m[seg(795,1084)].copy()
patch(733,847,extra)
patch(846,1135,original)
patch(1134,1146,bed[seg(112,124)])
# Behåll spårvagnsljudet och zoomningen. Klipp bort lajken och förklaringen.
for name,a,b in [('Emma',1590,1626),('Ingrid',1626,1684)]:
 x=read(src/'002-v3'/(name+'-synk.wav'))[seg(a,b)]
 t=np.arange(a*2000,b*2000)/2000
 def ease(a,b):
  v=np.clip((t-a)/(b-a),0,1)
  return v*v*(3-2*v)
 gain=1-.87*(ease(1607,1615)-ease(1627,1634))
 m[seg(a,b)]-=x[:,None]+(voice(x)-x[:,None])*gain[:,None]
# Ingrids reaktion följs av klipp till burken.
m=np.concatenate([m[:1640*2000],m[1671*2000:]])
fade=np.linspace(0,1,800)[:,None]
i=1640*2000
m[i-800:i]*=1-fade;m[i:i+800]*=fade
assert np.max(abs(m))<1,abs(m).max()
wavfile.write(d/'mix.wav',48000,np.rint(m*32767).astype('<i2'))
# Samma fonetiska mätning som i dialog-v3.
from fonem import shapes
e=new[seg(733,1254)].copy()
e[:114*2000]=old;e[seg(113,402)]=new[seg(795,1084)];e[seg(402,413)]=0
ed=json.loads(Path('../dialog-v3/klipp.json').read_text())
subs=[]
for a,b,s in ed['subs']:
 if a in (1081,1630):continue
 if a==734:
  subs.extend([[734,775,'Nä, jag har ju skitkul.'],[775,837,'Men det blir alltid såna diskussioner.']]);continue
 if 800<=a<=1031:a+=51;b+=51
 if a==1567:b=1593;s='På Instagram.'
 subs.append([a,b,s])
subs.append([492,515,'Åh!'])
(d/'redigering.json').write_text(json.dumps(dict(subs=sorted(subs),mouth=shapes(e)),ensure_ascii=False))
print('rutor',len(m)/2000,'peak',abs(m).max())

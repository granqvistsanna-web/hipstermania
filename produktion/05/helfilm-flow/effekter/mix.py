"""Lägg bara effekter på v3-mixen. Tidsenhet 1/24 s."""
import os,wave
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
d=Path(os.environ['D'])
src=Path(__file__).resolve().parents[2]/'ljud/002-v3'
sr=48000
def read(n):
 rate,x=wavfile.read(src/(n+'.wav'))
 assert rate==sr and len(x)==3784*2000
 return x.astype('f')/32768
m=read('002')
rng=np.random.default_rng(42)
def fade(t,a,b):
 u=np.clip((t-a)/(b-a),0,1)
 return u*u*(3-2*u)
# Låt enbart rösterna höras i pauserna och lyft tillbaka miljön efteråt.
for a,b,c,e,g in [(648,678,732,735,0),(1607,1615,1627,1634,.13),(2580,2584,2593,2603,0),(3131,3143,3163,3170,.38),(3257,3264,3568,3572,.42)]:
 t=np.arange(a*2000,e*2000)/2000
 dry=np.zeros(len(t),'f')
 for n in ('Johan','Emma','Ingrid'):
  with wave.open(str(src/(n+'-synk.wav'))) as f:
   f.setpos(a*2000);dry+=np.frombuffer(f.readframes(len(t)),dtype='<i2')/32768
 segment=m[a*2000:e*2000]
 segment+=(dry[:,None]-segment)*((1-g)*(fade(t,a,b)-fade(t,c,e)))[:,None]
def clock(s):return np.arange(int(sr*s))/sr
def put(f,x,pk,pan=0):
 i=round(f*2000)
 m[i:i+len(x)]+=x[:,None]*(pk/np.max(np.abs(x)))*np.array([1-pan,1+pan])
def hiss(t,lo,hi):
 return signal.sosfilt(signal.butter(2,[lo,hi],'bandpass',fs=sr,output='sos'),rng.normal(size=len(t)))
def impact(f,freq,parts,v,pan=0):
 t=clock(1.42)
 ring=sum(a*np.sin(2*np.pi*freq*r*t)*np.exp(-t/decay) for r,a,decay in parts)
 put(f,(ring+.38*hiss(t,350,4900)*np.exp(-t/.004))*fade(t,0,.001),v,pan)
def swish(f,d,lo,hi,v,pan):
 t=clock(d);put(f,hiss(t,lo,hi)*np.sin(np.pi*t/d)**2,v,pan)
# En dämpad mobil inifrån köket. Ingrid tittar till, skärmen förblir mörk.
t=clock(.31)
for f in (1390,1398.5):
 phase=2*np.pi*(122*t+11*t*t)
 put(f,(np.sin(phase)+.65*np.sin(2*phase)+.36*np.sin(3*phase))*fade(t,0,.03)*(1-fade(t,.15,.28)),.039,.38)
swish(1406,.51,450,1900,.024,-.15)
swish(1610,.22,170,1750,.081,0)
swish(1184,.51,4100,9300,.033,-.18)
# Dubbelslag från spårvagnen och plåtklang från burken.
gong=[(1,1,.32),(1.004,.64,.34),(2.51,.49,.19),(3.91,.25,.13),(5.31,.13,.06)]
for f,v in [(1674,.091),(1681,.062)]:impact(f,785,gong,v,-.27)
for f in (1701,1724,2909,2920):
 impact(f,327,[(1,1,.07),(2.23,.61,.038),(4.13,.49,.047),(7.7,.26,.061)],.049 if f<2000 else .094,-.08)
for i,f in enumerate((1771,1778,1784)):
 impact(f,1290-i*260,[(1,1,.014),(1.57,.54,.016),(3.91,.25,.009)],.051)
# Ljusets mjuka sus, ett till vibrerande meddelande och sedan kallt regn.
swish(3133,.94,920,8100,.038,.12)
m[3196*2000:3204*2000]+=m[3133*2000:3141*2000].copy()*.48
swish(3256,1.04,240,4800,.048,.12)
swish(3568,.16,190,1030,.032,0)
swish(3570,2.4,810,7600,.029,-.05)
t=clock(.41)
put(3632,hiss(t,1300,6700)*np.sin(t*np.pi/.41)**1.5*(1+.86*np.cos(2*np.pi*(48*t+163*t*t))),.064,.06)
impact(3641,1200,[(1,1,.017),(1.8,.85,.009)],.042)
# Extra blick innan svaret och en lång slutbild med kvarvarande regn.
pause=np.zeros((9*2000,2),'f')
rain=np.empty((sr,2),'f')
# Generera en ren regnsvans utan dialog.
t=clock(1)
for i in range(2):rain[:,i]=.003*hiss(t,580,6000)+.004*hiss(t,120,1250)
rain*=np.sin(np.pi*t[:,None])**.38
m[3776*2000:]*=np.linspace(1,0,8*2000)[:,None]
m=np.concatenate([m[:2592*2000],pause,m[2592*2000:3777*2000],rain,m[3777*2000:]])
print('Peak',abs(m).max(),'rms',m.std(),'frames',len(m)/2000)
assert len(m)==3817*2000 and abs(m).max()<1
wavfile.write(d/'effekter.wav',sr,np.rint(m*32767).astype('<i2'))

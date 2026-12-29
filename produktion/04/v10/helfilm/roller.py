"""Rollfördelning i den tajta klippningen. Tidpunkter avser den långa filmen."""
import numpy as np

def lagg_roster(k,z,roommix):
 d=k.D/'tajt/roster'
 n=k.n
 # Voice Changer behåller längden. Ta bort MP3-filens gemensamma startfördröjning.
 takes={}
 for who,name in [('I','Ingrid-Emma2'),('E','Emma-Emma1')]:
  sound=k.src(d/(name+'.mp3'))[1152:]
  for f,(a,length,at) in k.read(d/(who+'.json')).items():
   takes[int(f)]=sound[a:a+length]
 # 23.53-tagningarna har samma betoningar och tidskoder som de tidigare.
 for f,x,y in [(1997,2.51,5.51),(2162,9.40,15.23),(2406,17.17,20.56),
               (2520,23.72,28.04),(2631,28.80,30.90),(2799,32.86,35.42)]:
  if f==1997:emma=k.src(d/'Emma-1-235327.mp3')
  takes[f]=emma[round(44100*x):round(44100*y)]
 takes[3514]=k.src(d/'Emma-1-235331.mp3')[:round(8.35*44100)]
 takes[3371]=k.src(d/'Emma-1-svimmat.wav')
 takes[5799]=k.src(d/'Emma-1-enda.wav')
 takes[5514]=k.src(k.G/'ingrid-emma2/repliker/57-Ingrid.wav')
 # Samma framförande som respektive bildtagning. Kapade pauser appliceras efter bytet.
 ends={179:233,346:427,481:505,776:800,1115:1204,1260:1311,1337:1448,
       1660:1707,1997:2069,2162:2302,2406:2488,2520:2631,2631:2682,2799:2861,
       2889:2946,2982:3166,3218:3271,3371:3472,3478:3509,3514:3715,
       3859:3947,4064:4138,4217:4316,4579:4636,4982:5052,5299:5332,
       5406:5437,5514:5540,5605:5654,5678:5763,5799:5879}
 for a,b in ends.items():
  voice=takes[a]
  if a==1260:voice=np.pad(voice,((n(2),0),(0,0)))
  if a==4064:voice[:n(6)]=0
  l=n(b)-n(a)
  assert len(voice)<=l+n(1)
  new,_=roommix(a,b,voice[:l],'',[],quiet=a in (3371,3478,3514,3859))
  z[n(a):n(b)]=new
 # Sejdeln behåller trafik, steg och glas. Byt alla fyra röster på sina ursprungliga tider.
 pub=k.src(k.P/'roster/Emma-2-152513.mp3')
 ambience=k.src(d/'Sejdeln-miljo.flac').astype(float)
 for a,b,at,rms in [(13,62,13,.097),(78,125,78,.104),(151,217,151,.096),(260,279,231,.063)]:
  x=(pub[n(a):n(b)] if a in (13,260) else takes[5925+24+a]).copy()
  if a==78:x*=np.interp(np.arange(len(x))*24/44100+a,[88,100,107,116,124],[.85,1.22,1.72,1.27,1.57])[:,None]
  if a==151:x*=np.interp(np.arange(len(x))*24/44100+a,[157,171,184,199,210],[1,.85,1,1.42,1.56])[:,None]
  x*=min(rms/np.std(x[abs(x)>.008]),.78/np.max(abs(x)))
  x=k.fade(x,260)
  for lag,gain in [(0,1),(.029,.053),(.067,.029),(.107,.013)]:
   off=n(at+24)+round(lag*44100)
   ambience[off:off+len(x)]+=x*gain
 z[n(5925):]=k.pad(ambience,len(z)-n(5925))
 return takes[4481]

from pathlib import Path
import numpy as np,subprocess as sp,wave,json
d=Path(__file__).resolve().parent
v=d.parent
work=d.parents[3]/'renders/social-v9'
work.mkdir(exist_ok=True,parents=True)
sr=44100
def frame(n):return round(n*sr/24)
def audio(f):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-ar',str(sr),'-ac','1','-f','f32le','-']),'f').astype(float)
def wav(f,x):
 assert abs(x).max()<1
 with wave.open(str(f),'wb') as w:
  w.setparams((1,2,sr,0,'NONE','NONE'))
  w.writeframes((x*32767).round().astype('<i2').tobytes())
def mp3(f,x):
 sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-b:a','192k',f],input=x.astype('<f4').tobytes(),check=True)
def fadeinout(x):
 ramp=np.sin(np.linspace(0,np.pi/2,360))**2
 x[:360]*=ramp;x[-360:]*=ramp[::-1]
 return x
def level(x,target):return x*min(.88/abs(x).max(),target/np.std(x))
# Klökningsljudet ligger redan klippt i projektmappen.
fx=audio(d/'Klojning.wav')
ing=audio(v.parent/'v5/repliker/13-Ingrid.wav')
emma=audio(v/'repliker/21-Emma.wav')
# Håll kvar fingrarna i bild under kväljningens första stavelse.
rx=[1860,1861,1862,1863,1864,1865,1866,1867,1868,1869,1870,1871,1871,1872,1872,1873,1873,1874,1874,1875,1876,1877,1878,1879,1880,1881,1882,1883,1884,1885,1886,1887,1888,1889]
pause=60+len(rx)
N=pause+int(np.ceil(len(emma)*24/sr))
take=np.zeros(frame(N))
def put(n,x):take[frame(n):frame(n)+len(x)]+=x
put(0,ing);put(67,fx);put(pause,emma)
room=audio(d.parents[3]/'scenes/film/korridor.wav')
bed=np.resize(room,len(take))
bed*=.009/max(.001,np.std(bed))
film=take+bed
for ms,g in [(29,.052),(51,.044),(85,.026),(131,.017)]:
 offset=round(ms*44.1)
 film[offset:]+=take[:-offset]*g
wav(work/'mix.wav',fadeinout(film))
wav(d/'20-Ingrid-med-gest.wav',take[:frame(pause)])
def lips(x,who):
 env=np.array([np.sqrt(np.mean(x[frame(j):frame(j+1)]**2)) for j in range(round(len(x)*24/sr))])
 env=np.minimum(1,env/np.percentile(env,83))**.68
 env=np.convolve(env,[.18,.66,.16],'same')
 for j,h in enumerate(env):
  t=j/24
  closed=who=='E' and any(a<=t<b for a,b in [(.5,.58),(3.3,3.38),(4.5,4.59)])
  rounded=who=='E' and (1.42<t<1.88 or 5.2<t<5.55) or who=='I' and 1.24<t<1.46
  yield dict(who=who,mouth=[0,6,0,0] if h<.13 or closed else [round(7.7*h,2),5 if rounded else 8.6,.1 if rounded else .54,.25])
rows=[[1800+n,s] for n,s in enumerate(lips(take[:frame(60)],'I'))]
rows.extend([f,dict(who='',mouth=[0,6,0,0])] for f in rx)
rows.extend([1890+round(n*189/(N-pause-1)),s] for n,s in enumerate(lips(take[frame(pause):],'E')))
assert len(rows)==N
(work/'tider.json').write_text(json.dumps(rows))
# Bevara samma pauser och samma tagningar i resten av dialogprovet.
parts=[]
for n in range(1,24):
 if n==20:parts.append(take[:frame(pause)]);continue
 p=next((v/'repliker').glob(f'{n:02}-*.wav'))
 alt=v/'ingrid-emma2/repliker'/p.name
 parts.append(audio(alt if alt.exists() else p))
 if n in (5,14,17,18):parts.append(np.zeros(round(sr*{5:.9,14:.4,17:.6,18:.3}[n])))
mp3(d/'Dialog-4A-4B.mp3',np.concatenate(parts))
print(N,round(np.sum([len(f) for f in parts[:-4]])/sr,2),abs(take).max())
# Lyssningskopian i v9 behåller den nya tagningen med rösten Emma 2.
ny=audio(v/'ingrid-emma2/repliker/20-Ingrid.wav')
infogad=np.zeros(frame(101))
infogad[:len(ny)]=ny
infogad[frame(74):frame(74)+len(fx)]+=fx
parts[-4]=infogad
mp3(v/'Dialog-4A-4B-Emma1.mp3',np.concatenate(parts))

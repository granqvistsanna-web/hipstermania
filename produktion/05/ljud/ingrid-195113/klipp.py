from pathlib import Path
import numpy as np, json,subprocess as sp,os
from scipy.io import wavfile
os.chdir(Path(__file__).parent)
def read(p,sr=48000):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(sr),'-']),'<f4')
# Replik, talstart och slut i råtagningen, startbild i klippningen före förlängning, munföljd.
takes=[
(2,1.701,1.995,138,'B'),
(4,3.326,4.71,290,'ajatrodeathanskuleFata'),
(6,6.157,6.79,551,'Fildugo'),
(9,9.295,11.34,851,'sistagongenjordehanjusoher'),
(12,13.019,14.15,1038,'ahanreBar'),
(14,15.792,16.5,1213,'aha'),
(16,17.998,19.97,1282,''),
(17,23.73,25.93,1374,''),
(19,27.23,31.87,1454,''),
(21,34.116,35.73,1539,'ja___BendeFetjuintehan'),
(23,37.972,38.77,1791,''),
(25,40.715,41.39,2021,''),
(28,43.494,44.50,2281,'guFaduholerBo'),
(30,46.111,47.19,2396,''),
(32,48.712,49.10,2520,'Bei'),
(33,50.035,50.29,2587,'nu'),
(38,51.937,52.30,3115,'du'),
(39,53.555,53.99,3164,'helsa')]
extra=68
src=read('Ingrid-1-195113.mp3')
def take(a,b):
 x=src[round((a-.055)*48000):round((b+.072)*48000)].copy()
 if a==1.701:x[-5376:-3456]*=np.linspace(1,0,1920);x[-3456:]=0
 x[:1200]*=np.linspace(0,1,1200)
 x[-1920:]*=np.linspace(1,0,1920)
 return x
if __name__=='__main__':
 mouth=json.load(open('../../helfilm-hybrid/mun.json'))
 mouth={k:v for k,v in mouth.items() if v[0]!='I'}
 lib={'a':[7.6,9,.31,.89],'e':[5.7,10,.63,.54],'i':[3.7,10,.81,.2],'o':[6.4,5.4,.16,.41],'u':[4.8,4.7,.12,.19],'B':[0,7,0,0],'F':[1.8,8,1,.04],'s':[1.7,9,1,0],'_':[0,6,0,0]}
 Path('repliker').mkdir(exist_ok=True)
 for n,a,b,f,s in takes:
  x=take(a,b)
  wavfile.write(f'repliker/{n:02}-Ingrid.wav',48000,np.rint(x*32767).astype('<i2'))
  if not s:continue
  start=f+(12 if n==33 else -64 if n>33 else 0)
  lengths=np.array([1.7 if c in 'aeiou' else 1.12 if c in 'BsF' else 2 if c=='_' else .7 for c in s])
  frames=round((b-a)*24)
  pos=(lengths.cumsum()-.5*lengths)/lengths.sum()*frames
  for j in range(frames):
   phon=s[np.argmin(abs(pos-j-.5))]
   h,w,d,l=lib.get(phon,[2.6,8.4,.66,.28])
   amp=x[2640+j*2000:4640+j*2000].std()
   h*=min(1.13,.64+amp*7) if amp>.002 else 0
   key=str(start+j)
   assert key not in mouth
   mouth[key]=['I',round(float(h),2),w,d,l]
 Path('mun.json').write_text(json.dumps(mouth,separators=(',',':')))

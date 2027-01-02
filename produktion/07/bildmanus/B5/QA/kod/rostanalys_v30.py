"""Mät klippgränser på avkodad originalfil. Tider i sekunder från varje tagning."""
from pathlib import Path
import numpy as np,subprocess as sp,sys
QA=Path(__file__).resolve().parents[1]
ROOT=QA/'Rost-v01'
NAMES=['Emma-1-104834','Ingrid-1-105103','Elin-1-105127']
RATE=48000
def pull(i):
 return ROOT/'Kallor'/(NAMES[i]+'.mp3')
def readwav(f,stereo=False):
 a=sp.check_output(['ffmpeg','-nostdin','-v','error','-i',str(f),'-ac',str(1+int(stereo)),'-ar',str(RATE),'-c:a','pcm_f32le','-f','f32le','-'])
 return np.frombuffer(a,'<f').copy().reshape(-1,2) if stereo else np.frombuffer(a,'<f').copy()
def db(x):return np.log10(np.maximum(x,1e-8))*20
def energy(w,step=480):
 s=w[:len(w)//step*step].reshape(-1,step)
 return db(np.sqrt(np.mean(s**2,axis=1)))
def regions(w,thr=-43,gap=20):
 m=energy(w); nz=np.nonzero(m>thr)[0]
 if len(nz)==0:return []
 r=np.split(nz,np.nonzero(np.diff(nz)>gap)[0]+1)
 return [(v[0]*.01,(v[-1]+1)*.01,float(m[v].max()),float(np.mean(m[v]))) for v in r]
def report(i,thr,gap,st=0,en=200):
 w=readwav(pull(i))
 print(NAMES[i],len(w),round(len(w)/RATE,4),round(db(abs(w).max()),2))
 print(' '.join(f'{a:.2f}–{z:.2f}({p:.0f}/{m:.0f})' for a,z,p,m in regions(w,thr,gap) if st<z and a<en))
if __name__=='__main__':
 for i in [*range(3)] if len(sys.argv)==1 else [int(sys.argv[1])]:
  report(i,*([float(x) for x in sys.argv[2:]] or [-44,21]))


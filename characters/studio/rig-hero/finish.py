"""Mechanical shutter double clicks and paper advance. Original movie is read-only."""
from pathlib import Path
import numpy as np,sys,wave,subprocess
from scipy import signal
w=Path(sys.argv[1]).resolve()
out=Path(__file__).resolve().parent
film=Path('produktion/04/v10/helfilm/acting/Toalettkon-Acting-9x16.mp4').resolve()
sr=44100
rng=np.random.default_rng(4332)
snd=np.zeros(9*sr)
def burst(start,duration,band,amp,decay=0):
 t=np.arange(round(sr*duration))/sr
 a=signal.sosfilt(signal.butter(2,band,fs=sr,btype='bandpass',output='sos'),rng.normal(size=len(t)))
 env=np.minimum(t/.0008,1)*np.minimum((duration-t)/.004,1)*np.exp(-decay*t)
 if not decay:env*=np.sin(np.pi*t/duration)**.55*(.78+.22*np.cos(2*np.pi*(44*t-7*t*t)))
 i=round(start*sr);snd[i:i+len(t)]+=amp*a*env
for frame in [47,107,178]:
 t=frame/24
 burst(t-.024,.055,[1750,6300],.08,74)
 burst(t,.09,[370,1650],.44,53)
 burst(t+.012,.06,[2800,5700],.22,71)
 burst(t+.069,.14,[610,1200],.42,42)
 burst(t+.075,.07,[1300,6200],.19,64)
 dt=.21 if frame==47 else .46
 burst(t+dt,.6,[390,640],.095)
 burst(t+dt,.54,[1400,3200],.019)
 burst(t+dt+.5,.095,[250,840],.25,43)
channels=[]
for offset in (0,1):
 ir=np.exp(-np.arange(16100)/3120)*rng.normal(size=16100)*.004
 ir[0]=1;ir[812+offset*101]=.12
 channels.append(signal.fftconvolve(snd,ir)[:len(snd)])
audio=np.stack(channels,axis=1)
with wave.open(str(w/'shutter.wav'),'wb') as f:
 f.setparams((2,2,sr,0,'NONE',''))
 f.writeframes(np.int16(15900*audio/np.abs(audio).max()).tobytes())
def ff(*args):subprocess.run(['ffmpeg','-hide_banner','-loglevel','warning','-y',*map(str,args)],check=True)
booth=out/'Fotoautomat.mp4'
ff('-i',w/'booth.mp4','-i',w/'shutter.wav','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',booth)
lst=w/'film.ffconcat'
lst.write_text(f"ffconcat version 1.0\nfile '{film}'\nduration 224.041667\nfile '{booth}'\n")
ff('-itsoffset','-0.023220','-f','concat','-safe','0','-i',lst,'-i',film,'-i',w/'shutter.wav','-filter_complex','[1:a]atrim=end_sample=9880238,asetpts=PTS-STARTPTS[orig];[orig][2:a]concat=n=2:v=0:a=1[a]','-map','0:v:0','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out/'Toalettkon-Fotoautomat-9x16.mp4')

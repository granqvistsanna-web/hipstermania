"""Klipp ut enbart kväljningen i Emma 2-tagningen, med 75 ms förljud."""
from pathlib import Path
import numpy as np, wave, subprocess
d=Path(__file__).resolve().parent
sr=44100
raw=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',d.parent/'roster/Emma-2-224351.mp3','-ac','1','-ar',str(sr),'-f','f32le','-']),'f')
x=raw[round(2.044*sr):round(2.538*sr)].copy()*.68
fade=np.sin(np.linspace(0,np.pi/2,600))**2
x[:600]*=fade
x[-600:]*=fade[::-1]
with wave.open(str(d/'Klojning.wav'),'wb') as f:
 f.setparams((1,2,sr,0,'NONE','NONE'))
 f.writeframes(np.rint(x*32767).astype('<i2').tobytes())

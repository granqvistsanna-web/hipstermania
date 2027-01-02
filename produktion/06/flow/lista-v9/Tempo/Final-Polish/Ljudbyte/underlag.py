"""Frilägg originalröst och sorl ur Tempos PCM-mix. Skriv aldrig till filmen."""
from pathlib import Path
import numpy as np,sys,subprocess
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]))
from klipp import src,keep,pos
rate,mix=wavfile.read(Path(sys.argv[1])/'mix.wav',mmap=True)
assert rate==48000
start,stop=1899,2028
frames=np.flatnonzero(keep)[start:stop]
assert (np.diff(frames)==1).all()
first=frames[0]*2000
length=(stop-start)*2000
clip=mix[first:first+length].astype(np.int32)
path=src/'ljud/Emma-1-155541.mp3'
raw=subprocess.check_output(['ffmpeg','-v','error','-i',path,'-ar','48000','-ac','1','-f','f32le','-'])
x=np.frombuffer(raw,'<f4')[rate:round(20.43*rate)].astype(float)
fade=np.linspace(0,1,480)
x[:480]*=fade;x[-480:]*=fade[::-1]
x*=min(.098/x.std(),.78/np.max(abs(x)))
echo=.038*sosfilt(butter(2,[150,5400],fs=rate,btype='bandpass',output='sos'),x)
i=first-1813*2000
voice=np.rint(np.stack([(x[i:i+length]+echo[i-d:i-d+length])*32767 for d in [765,1132]],axis=1)).astype(np.int32)
bed=clip-voice
assert abs(bed).max()<32768 and abs(voice).max()<32768
for name,data in [('Emma-original',voice),('Publik-utan-Emma',bed),('Referens',clip)]:
 wavfile.write(here/(name+'.wav'),rate,data.astype('int16'))
print(start,stop,first,length,clip.std(),bed.std(),voice.std(),abs(bed).max())
assert np.array_equal(clip,bed+voice)

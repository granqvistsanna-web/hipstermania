"""Lägg bara till Johan i utrymmet för replik 36 i arbetskopian av 5C."""
from pathlib import Path
import numpy as np, json,subprocess as sp,hashlib
from scipy.io import wavfile
from scipy import signal
sr=48000
def dump(p,data):
 Path(p).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def tc(f):
 ms=round(f*1000/24)
 return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
title='Hipstermania-Balkongen'
base=Path('../nytt-slut')
edit=json.loads((base/'klipp.json').read_text())
assert not json.loads((base/'plan.json').read_text())['voice'], 'Utgångspunkten ska vara arbetskopian av 5C utan Johans svar.'
assert edit['cuts'][-1]==3184
meta=json.loads(Path('36-Johan.json').read_text())
line=Path('../../ljud/repliker/36-Johan.mp3')
assert hashlib.sha256(line.read_bytes()).hexdigest()==meta['audio_sha256']
assert meta['text']==Path('5C.txt').read_text().split('JOHAN\n')[-1].splitlines()[0]
alignment=meta['alignment']
assert ''.join(alignment['characters'])==meta['text']
start=2893
phrase=start+round(24*alignment['character_start_times_seconds'][meta['text'].index('Han ville')])
end=start+round(24*alignment['character_end_times_seconds'][-2])
assert (phrase,end)==(2958,2993)
left,right=2876,3008
cues=edit['subs']
assert 'sin pedal' in cues[51][2] and 'for the road' in cues[52][2]
cues[51][0:2]=[start,phrase-2]
cues[52][0:2]=[phrase,end+6]
assert all(a<b<=c for (a,b,_),(c,_,_) in zip(cues,cues[1:]))
Path(title+'.srt').write_text(''.join(f'{i}\n{tc(x)} --> {tc(y)}\n{s}\n\n' for i,(x,y,s) in enumerate(cues,1)))
dump('klipp.json',edit)
dump('plan.json',dict(units=[[25,left,right,21]],start=start,phrase=phrase,end=end,hand=edit['cuts'][22],voice=str(line),text=meta['text']))
rate,buf=wavfile.read(base/(title+'.wav'))
assert rate==sr and buf.shape==(3184*2000,2) and buf.dtype==np.int16
# Helt orörd hastighet och tonhöjd. Samma rumsklang från glaset som i Johans första replik.
x=np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',str(line),'-ac','1','-ar',str(sr),'-f','f32le','-']),'<f4').copy()
assert 108*2000<=len(x)<109*2000
x*=10**(6.4/20)
x[:96]*=np.linspace(0,1,96)
x[-960:]*=np.linspace(1,0,960)
reflex=signal.sosfilt(signal.butter(2,[150,5400],fs=sr,btype='bandpass',output='sos'),x)*.038
stereo=np.column_stack((x,x))
for ch,lag in [(0,765),(1,1132)]:stereo[lag:,ch]+=reflex[:-lag]
sl=slice(2000*start,2000*start+len(x))
mixed=buf[sl]/32768.+stereo
assert np.max(abs(mixed))<.96
buf[sl]=np.rint(mixed*32768).astype('<i2')
wavfile.write(title+'.wav',sr,buf)
print('Replik',start,phrase,end,'topp i mixen',round(float(np.max(abs(mixed))),3))

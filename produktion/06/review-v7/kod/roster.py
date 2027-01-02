"""Källtider (sekunder i respektive original) och placering i v6-bildklippet."""
from pathlib import Path
import numpy as np, subprocess, sys, json
from scipy.signal import butter,sosfilt
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base.parents[1]/'05/helfilm-flow/oppning'))
from fonem import shapes
rate=48000
takes=[
('Emma-1-152301',0,[
 (0.25,4.87,3.32),
 (6.09,6.91,12.16),
 (7.55,10.81,14.18),
 (11.43,16.04,19.09),
 (16.83,20.64,30.05),
 (21.05,23.01,34.53),
 (23.81,25.61,41.45),
 (26.51,28.76,46.90),
 (29.98,33.10,53.08),
 (34.55,37.4,58.12),
 (38.57,41.54,60.98)
])]
def dialogue(bed,out):
 # Lämna plats för talet. Behåll sorl mellan repliker och alla effektmarkeringar.
 gain=np.ones(len(bed),np.float32)
 for _,_,clips in takes:
  for a,b,start in clips:
   lo=round(start*24)*2000
   hi=lo+round((b-a)*rate)
   left=max(0,lo-16800);right=min(len(bed),hi+28800)
   env=np.interp(np.arange(left,right),[left,lo,hi,right],[1,.49,.49,1])
   gain[left:right]=np.minimum(gain[left:right],env)
 bed*=gain[:,None]
 mouths=[{},{}]
 for stem,who,clips in takes:
  data=subprocess.check_output(['ffmpeg','-v','error','-i',base/'ljud'/(stem+'.mp3'),'-ar','48000','-ac','1','-f','f32le','-'])
  audio=np.frombuffer(data,'<f4')
  for a,b,start in clips:
   x=audio[round(a*rate):round(b*rate)].astype(float)
   assert abs(len(x)-(b-a)*rate)<2
   fade=np.linspace(0,1,480)
   x[:480]*=fade
   x[-480:]*=fade[::-1]
   x*=min(.098/x.std(),.78/np.max(abs(x)))
   i=round(start*24);n=(len(x)+1999)//2000
   x=np.pad(x,(0,2000*n-len(x)))
   # Samma korta rumsreflex som i 002.
   echo=.038*sosfilt(butter(2,[150,5400],fs=rate,btype='bandpass',output='sos'),x)
   for ch,delay in enumerate([765,1132]):
    j=i*2000
    bed[j:j+len(x),ch]+=x
    bed[j+delay:j+delay+len(x),ch]+=echo
   # Välj bland de målade munformerna. Ta bort ensamma hopp mellan två lika former.
   def mouth(op,w,teeth,v,rnd):
    if op<.72:return '-'
    if op<1.6 or teeth>.73:return 'f'
    if rnd>.48:return 'o' if op>3.5 else 'r'
    if op>4.5 and v>.32:return 'a'
    return 'b' if op>2.65 else 'f'
   vis=[mouth(*s) for s in shapes(x)]
   for k,v in enumerate(vis):
    if v!='-' and 0<k<n-1 and vis[k-1]==vis[k+1]:v=vis[k-1]
    assert i+k not in mouths[who]
    mouths[who][i+k]=v
   print(stem, i, i+n, ''.join(vis))
 assert abs(bed).max()<.99
 (out/'mun.json').write_text(json.dumps(mouths))

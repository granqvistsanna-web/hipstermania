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
 ]),
('Emma-1-153005',0,[
 (5.66,7.83,61.25),
 (8.78,12.25,65.14),
 (12.52,16.05,69.10),

 (24.78,28.02,86.86),
 (32.53,33.55,92.07),
 (36.94,38.67,93.41),
 (39.03,41.02,96.10),
 (42.04,44.22,99.22),
 (44.84,48.32,103.54),
 (49.23,51.25,109.58),
 (52.22,52.92,114.72),
 (53.39,55.42,115.5),
 (57.4,58.24,121.88)
]),
('Ingrid-1-152819',1,[
 (1.20,3.54,.65),
 (4.39,5.83,10),
 (6.64,7.90,17.45),
 (8.86,11.27,24.55),
 (12.71,14.77,27.92),
 (15.27,18.86,37.45),
 (19.39,22.29,43.32),
 (23.45,25.99,50.08),
 (27.13,27.87,57.14),
 (28.61,29.42,64.15),
 (32.81,34.77,73.26),
 (35.73,36.86,82.13),
 (37.28,39.47,84.37),
 (40.24,41.53,90.71),
 (42.64,43.43,98.20),
 (43.79,45.46,101.58),
 (46.78,47.73,107.38),
 (48.5,50.48,112.33),
 (51.73,52.96,118.17),
 (53.83,54.76,127.13),
 (54.89,55.76,128.09),
 (56.11,56.99,129.14)
])]
from tider import new
takes.append(('Emma-1-155541',0,[(1.00,20.43,75.54)]))
def dialogue(bed,out):
 # Lämna plats för talet. Behåll sorl mellan repliker och alla effektmarkeringar.
 gain=np.ones(len(bed),np.float32)
 for _,_,clips in takes:
  for a,b,start in clips:
   lo=new(round(start*24))*2000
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
   def part(lo,hi):
    return audio[round(lo*rate):round(hi*rate)].astype(float)
   x=part(a,b)
   # Återanvänd tydligare ord ur respektive originaltagning utan att flytta efterföljande tal.
   def splice(begin,stop,lo,hi):
    i=round((begin-a)*rate);j=round((stop-a)*rate)
    word=part(lo,hi)
    m=round(.005*rate)
    ramp=np.linspace(0,1,m)
    word[:m]*=ramp;word[-m:]*=ramp[::-1]
    assert len(word)<=j-i
    x[i-m:i]*=ramp[::-1];x[j:j+m]*=ramp
    x[i:j]=0
    x[i:i+len(word)]=word
   if who==1 and start==27.92: # Var vill ... du näst helst gå?
    splice(12.791,13.095,1.91,2.201)
   if who==0 and start==69.10: # ett band ... med tjejer i
    splice(13.852,14.313,3.588,4.047)
   if who==1 and start in (112.33,118.17):
    # Ta bort små klick före inandningen.
    k=round((48.679 if start==112.33 else 51.959)-a,5)
    x[:round(k*rate)]=0
   assert abs(len(x)-(b-a)*rate)<2
   fade=np.linspace(0,1,480)
   x[:480]*=fade
   x[-480:]*=fade[::-1]
   x*=min(.098/x.std(),.78/np.max(abs(x)))
   i=new(round(start*24));n=(len(x)+1999)//2000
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

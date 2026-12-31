"""Alla regianvisningar i originalets klocka. Gör B-snittet sist."""
import csv,json,os,subprocess,textwrap
import numpy as np
from pathlib import Path
src=Path('../ljud')
raw=json.loads((src/'Tidslinje.json').read_text())
assert raw['fps']==24 and raw['sample_rate']==48000 and raw['frames']==3120
clips=raw['clips']
assert len(clips)==40 and all((src/a['file']).exists() for a in clips)
title='Hipstermania-Balkongen'
def read(path,ch=1):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ar','48000','-ac',str(ch),'-f','f32le','-']),'<f4').reshape(-1,ch)
voice=read(src/'Balkongen-dialog.wav')
assert voice.shape==(6240000,1)
skip=0 if os.getenv('PAUS','B')=='A' else 12
splice=2472+96
assert not voice[splice*2000:(splice+skip)*2000].any()
def out(f):return f-skip*(f>=splice)
def tc(f):
 s=round(f*1000/24)
 return '00:%02d:%02d,%03d'%(s//60000,s//1000%60,s%1000)
cuts=list(csv.reader(open('../Klipplista.csv',encoding='utf-8-sig'),delimiter=';'))[1:]
starts=[int(r[4]) for r in cuts]+[3120]
for k,v in {8:919,11:1368,12:1503,14:1826,15:2079,24:3047}.items():starts[k-1]=v
names=[r[8] for r in cuts]
for k,v in {8:'Hans öl',14:'Vad skickade du?',15:'P3-klippet',18:'Leendet',22:'Han kan väl komma ut?'}.items():names[k-1]=v
# Dela långa repliker i fraser. Antal ord före nästa cue och källruta.
parts={3:[(6,197)],5:[(8,488)],7:[(5,615)],8:[(11,761),(15,796)],13:[(7,1124),(16,1174)],19:[(5,1465)],22:[(8,1647),(18,1706)],24:[(2,1860),(9,1903),(15,1964)],27:[(7,2154),(11,2182),(20,2226)]}
texts=[p.split('\n',2)[2] for p in (src/'Balkongen.srt').read_text().strip().split('\n\n')]
assert len(texts)==39
def cues():
 seq=[]
 for n,s in enumerate(texts,1):
  a=[r for r in clips if r['n']==n]; words=s.split()
  assert s==a[0]['text']
  keys=[(0,a[0]['voice_frame'])]+parts.get(n,[])+[(len(words),int(np.ceil(max(r['end_sample_exclusive'] for r in a)/2000)))]
  for (i,u),(j,v) in zip(keys,keys[1:]):
   line=' '.join(words[i:j])
   if len(line)>39:
    m=min(range(i+1,j),key=lambda q:abs(len(' '.join(words[i:q]))-len(line)/2))
    line=' '.join(words[i:m])+'\n'+' '.join(words[m:j])
   seq.append([out(u),out(v),line])
 for i,x in enumerate(seq):
  end=seq[i+1][0] if i+1<len(seq) else out(3120)
  x[1]=min(end,max(x[0]+22,x[1]+3))
  if i==len(seq)-1:x[1]=out(3113)
 return seq
if __name__=='__main__':
 seq=cues()
 Path(title+'.srt').write_text(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{s}\n\n' for i,(a,b,s) in enumerate(seq,1)))
 data=dict(skip=skip,splice=splice,names=names,cuts=list(map(out,starts)),source=starts,subs=seq)
 Path('klipp.json').write_text(json.dumps(data,ensure_ascii=False,indent=1))
 print(data['cuts'])

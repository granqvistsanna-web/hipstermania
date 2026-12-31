"""Ljud, timing och källor. Energi är en tidskontroll, enstaka fonem måste också bedömas visuellt."""
from pathlib import Path
import numpy as np,subprocess as sp,os,json,hashlib,wave
from kontroll import shots,d,new,old,root
def sha(file):return hashlib.sha256(file.read_bytes()).hexdigest()
def audio(file):return sp.check_output(['ffmpeg','-nostdin','-v','error','-i',file,'-map','0:a','-c:a','copy','-f','hash','-']).decode().strip()
def best(mouth,levels,mask):
 values={lag:round(float(np.corrcoef(mouth[mask],np.roll(levels,lag)[mask])[0,1]),4) for lag in range(-4,5)}
 return {'lag_frames':max(values,key=values.get),'correlation':values}
rows=[x for f in range(1,28) for x in json.load(open(d/f'data{f}.json'))]
assert [r['t'] for r in rows]==list(range(3348))
cuts=[x['t'] for i,x in enumerate(rows) if i==0 or x['shot']!=rows[i-1]['shot'] or x['view']!=rows[i-1]['view']]
assert cuts==[x[0] for x in shots]
assert audio(new)==audio(old)==audio(root/'002-Balkongen-Flow.mp4')
# Jämför avkodad stereo med den okomprimerade 48 kHz-mixen.
with wave.open('../../ljud/emma-002/002.wav') as f:
 assert (f.getframerate(),f.getnchannels(),f.getnframes())==(48000,2,6696000)
 mix=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('f')/32768
decoded=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',new,'-map','0:a','-f','f32le','-']),'<f4')[:len(mix)]
corr=float(np.corrcoef(mix[::7],decoded[::7])[0,1])
assert corr>.98
report={'film':sha(new),'stereo':audio(new),'wav_cc':round(corr,6),'srt':sha(new.with_suffix('.srt')),'cuts':cuts[1:],'subtitles':56,'frames':len(rows)}
for k in 'IEJ':
 if k=='J':
  mouth=np.array([r['J'][0] if 'J' in r else 0 for r in rows])
  levels=np.sqrt(np.mean(decoded.reshape(-1,4000)**2,axis=1))
  mask=np.zeros(len(rows),bool);mask[2645:2676]=True;mask[3049:3172]=True
 else:
  levels=np.array(json.load(open(d/'tracks.json'))['rms'][k])
  mask=np.array([('mun'+k) in r for r in rows])
  mouth=np.array([r.get('mun'+k,[0])[0] for r in rows])
 report[k]=best(mouth,levels,mask)
report['code']={p.name:sha(p) for p in Path('.').glob('*') if p.suffix in ('.js','.cjs','.sh','.py')}
print(report)
Path('kontroll.json').write_text(json.dumps(report,indent=2))

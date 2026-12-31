"""Bygg arbetsmixen lokalt från de sparade tagningarna. Inga anrop till ElevenLabs."""
import numpy as np, soundfile as sf, json,subprocess,os
from pathlib import Path
os.chdir(Path(__file__).parent)
sr=48000
frames=[None,3.05,5.75,7.05,12.1,18,22.95,23.98,27.67,35.65,38.44,41.18,43.23,45,50.55,51.92,53.42,57,58.8,59.45,62.76,64.14,67.1,74.62,76.37,84.12,85.27,87.6,95.03,96.97,99.85,103.62,105,108.31,116.25,119.45,122.34,125.06,127.13,129.18]
buf=np.zeros(130*sr)
clips=[]
def stamp(n):
 ms=round(n*1000)
 return f'{ms//60000:02d}:{ms//1000%60:02d},{ms%1000:03d}'
subs=[]
for r in json.load(open('repliker.json')):
 n=r['n']
 offset=round(frames[n]*24)*2000
 ends=[]
 for role in r['roles']:
  path=f'repliker/{n:02d}-{role}.mp3'
  x,s=sf.read(path)
  if n==36:x=x[:int(.555*s)]
  a,b=np.flatnonzero(abs(x)>.01)[[0,-1]]
  x=x[max(0,a-int(.075*s)):min(len(x),b+int(.125*s))]
  x=np.interp(np.arange(0,len(x)-1,s/sr),np.arange(len(x)),x)
  x[-480:]*=np.linspace(1,0,480)
  x[:96]*=np.linspace(0,1,96)
  rms=np.sqrt(np.mean(x[abs(x)>.006]**2))
  x*=min(2,.13/rms,.9/max(abs(x)))
  if n==36:x*=.6
  if n==32:x*=.74
  start=offset-min(round(a/s*sr),3600)
  end=start+len(x)
  assert end<len(buf)
  buf[start:end]+=x
  clips.append(dict(n=n,role=role,file=path,start_sample=start,end_sample_exclusive=end,voice_frame=offset//2000,text=r['text']))
  ends.append(end)
 subs.append(f"{n}\n{stamp(offset/sr)} --> {stamp(max(ends)/sr)}\n{r['text']}\n")
buf*=.91/max(abs(buf))
Path('Tidslinje.json').write_text(json.dumps(dict(fps=24,sample_rate=sr,frames=3120,clips=clips),ensure_ascii=False,indent=2))
Path('Balkongen.srt').write_text('\n'.join(subs))
sf.write('Balkongen-dialog.wav',buf,sr,subtype='PCM_24')
sf.write('17-19-dialog.wav',buf[103*sr:113*sr],sr,subtype='PCM_24')
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','Balkongen-dialog.wav','-b:a','192k','Balkongen-dialog.mp3'],check=True)

from pathlib import Path
import numpy as np,json,re,wave,subprocess as sp
D=Path(__file__).resolve().parent
R=D.parents[3]; W=R/'renders/regi9'; O=D.parent/'originaltempo'
W.mkdir(parents=True,exist_ok=True)
sr=44100
def n(f):return round(f*sr/24)
def read(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-']),'f').copy()
def fade(x,k=300):
 x=x.copy(); y=np.linspace(0,1,min(k,len(x)//2))
 if x.ndim==2:y=y[:,None]
 x[:len(y)]*=y;x[-len(y):]*=y[::-1];return x
def save(p,x):
 with wave.open(str(p),'wb') as w:
  w.setparams((1 if x.ndim==1 else 2,2,sr,0,'NONE','NONE'))
  w.writeframes((np.clip(x,-.998,.998)*32767).astype('<i2').tobytes())
at=5670;added=120
def join():
 # Overlap the two nasals. Keep the original inflection and speed.
 def piece(id,a,b):return read(D.parent/f'repliker/{id}-Emma.wav')[round(a*sr):round(b*sr)]
 x=piece(15,1.688,1.895);y=2.7*piece(18,1.655,1.784)
 k=330
 z=np.r_[fade(x,k),np.zeros(len(y)-k)]
 z[-len(y):]+=fade(y,k)
 return z
def lines():
 # Reinforce the weak initial V with the same guard's 'Var har ni ...'.
 q=read(D.parent/'roster/Vakten-224108/Vems-ar-dom.wav')[int(.08*sr):int(1.38*sr)]
 start=n(5423)
 v=read(W.parent/'tempo04/dialog.wav')[start+round(.94*sr):start+round(1.065*sr)]
 k=310;v=fade(v*1.35,k);tail=fade(q[round(.247*sr):],k)
 q=np.r_[np.zeros(round(.127*sr)),v[:-k],v[-k:]+tail[:k],tail[k:]]
 return [(3,'V',q),(43,'E',join()),(66,'I',read(D.parent/'repliker/57-Ingrid.wav'))]
def prep():
 def get(f):return json.loads((W.parent/f).read_text())
 a=get('tagning/hela.json');b=get('tempo04/tider.json')
 for x,y,i,j in reversed(get('tempo04/klipp.json')):a[x:y]=b[i:j]
 assert len(a)==6027
 # time in original edit, rig frame, dialogue
 rows=[[f,*row] for f,row in enumerate(a)]
 inserts=[[at+j,4788+j if j<37 else 4861,dict(who='',mouth=[0,6,0,0])] for j in range(added)]
 for first,role,x in lines():
  for j in range(int(np.ceil(len(x)*24/sr))):
   amp=np.sqrt(np.mean(x[n(j):n(j+1)]**2))
   h=min(1,max(0,(amp-.009)*10))
   if role=='E' and j<2:h=0
   wide=role=='E' and j<5 or role=='V' and j<16
   inserts[first+j][2]=dict(who=role,mouth=[round((5.5 if wide else 7.6)*h,2),9 if wide else 6,.42*h,.18*h])
 rows[at:at]=inserts
 spans=[(1880,2035),(2164,2242),(3334,3520),(4304,4365),(4868,5084),(at,at+added),(5790,6124)]
 for lo,hi in spans:
  for f in range(lo,hi):
   rows[f][0]=f
 (W/'tider.json').write_text(json.dumps(rows,default=float))
 (W/'spans.json').write_text(json.dumps(spans))
 save(W/'mina.wav',join())
 def tc(f):
  s,ms=divmod(round(f*1000/24),1000)
  return '00:%02d:%02d,%03d'%(s//60,s%60,ms)
 cues=[]
 for s in next(O.glob('*.srt')).read_text().strip().split('\n\n'):
  _,stamp,*t=s.splitlines()
  l,r=[round((int(m)*60+int(ss)+int(ms)*.001)*24) for m,ss,ms in re.findall(r'00:(\d+):(\d+),(\d+)',stamp)]
  assert not l<at<r
  shift=added if l>=at else 0
  cues.append((l+shift,r+shift,'\n'.join(t)))
 cues+= [(at+4,at+37,'Vems är dom?'),(at+41,at+63,'Mina.'),(at+66,at+92,'Våra.')]
 cues.sort()
 assert all(i[1]<=j[0] for i,j in zip(cues,cues[1:]))
 (D/'Toalettkon-regi.srt').write_text(''.join(f'{i}\n{tc(x)} --> {tc(y)}\n{t}\n\n' for i,(x,y,t) in enumerate(cues,1)))
if __name__=='__main__':prep()

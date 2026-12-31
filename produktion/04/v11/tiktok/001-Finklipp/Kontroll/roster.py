"""Replikkanter, pauser och klippkontroll mot både 001 och den färdiga Tempo 2-mixen."""
from pathlib import Path
import numpy as np,sys,subprocess as sp,os,csv
from scipy.io import wavfile
film=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(exist_ok=True,parents=True)
os.chdir(Path(__file__).resolve().parents[1]/'Montage');sys.path.insert(0,str(Path.cwd()))
from typotempo import dest,cues,ms,sm,rows,keep,N,gaps
from read import parse
from cache import root
def mono(path):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),'-vn','-ar','44100','-ac','1','-f','f32le','-']),'<f4')
raw=mono('../../../../../001.mp4')
ref=np.concatenate([raw[sm(u):sm(v)] for u,v in keep])
mix=mono(root/'ny.wav' if (root/'ny.wav').exists()else 'tempo/Toalettkon.m4a')[:sm(N)]
final=mono(film)[:sm(N)]
assert len(final)==len(mix)==len(ref)==sm(N)
stem=np.load(root/'tempo/voice.npy',mmap_mode='r')
def corr(x,y):
 return round(float(np.sum(x*y)/np.sqrt(max(1.e-20,np.sum(x*x)*np.sum(y*y)))),5)
def lev(x):return round(float(20*np.log10(1.e-9+np.max(np.abs(x)))),2)
def match(a,b,base=mix):return corr(final[sm(a):sm(b)],base[sm(a):sm(b)])
assert parse(film.with_suffix('.srt'))==cues
with open(out/'Stavelser.csv','w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Nummer','Original in','Original ut','Tempo in','Tempo ut','Text','Korrelation med 001','Korrelation med slutmix','Första 125 ms mot slutmix','Sista 125 ms mot slutmix','Första 125 ms mot 001','Sista 125 ms mot 001'])
 data=[]
 for (n,u,v,s),(k,a,b,txt) in zip(rows,cues):
  assert (n,s)==(k,txt)
  checks=[match(a,b,ref),match(a,b),match(a,a+3),match(b-3,b),match(a,a+3,ref),match(b-3,b,ref)]
  w.writerow([n,ms(u),ms(v),ms(a),ms(b),txt.replace('\n',' ')]+checks);data.append(checks)
 print('antal',len(data),'min',np.min(data,axis=0),'median',np.median(data,axis=0))
 print('svagast',sorted(enumerate(data,1),key=lambda p:min(p[1][4:]))[:8])
def pad(p):
 m=np.minimum(1,np.arange(len(p))/385)
 return np.concatenate([p*m*m[::-1],np.zeros(5200)])
def save(name,clips):
 y=np.concatenate(clips);wavfile.write(root/(name+'.wav'),44100,(np.clip(y,-1,1)*32767).round().astype('<i2'))
with open(out/'Ljudskarvar.csv','w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Från 001 ruta','Till 001 ruta (exkl.)','Klipp i Tempo','Borttagen rösttopp dBFS','Före klipp mot mix','Efter klipp mot mix'])
 levels=[];clips=[];master=[]
 for num,(a,b) in enumerate(gaps):
  q=dest(a);db=lev(stem[sm(a):sm(b)]);levels.append(db)
  w.writerow([a,b,ms(q),db,match(q-3,q),match(q,q+3)])
  clips+=[pad(raw[sm(a-15):sm(b+15)]),pad(final[sm(q-15):sm(q+15)])]
  master+=[pad(final[sm(q-17):sm(q+17)])]
 print('borttaget',len(gaps),5529-N,max(levels))
 assert max(levels)<-50
 for i in range(0,len(master),12):
  save('gap'+str(i//12),master[i:i+12])
  save('par'+str(i//12),clips[2*i:2*i+24])
 save('funktion',[pad(ref[sm(3914):sm(3992)]),pad(final[sm(3914):sm(3992)])])
 save('mm',[pad(ref[sm(4970):]),pad(final[sm(4970):])])
 for k in range(0,110,10):
  save('kant'+str(k//10),[pad(final[sm(a-6):sm(b+6)])for n,a,b,t in cues[k:k+10]])

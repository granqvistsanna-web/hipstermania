from typotempo import *
from read import parse
import csv, subprocess as sp
os.chdir('tempo')
new=parse('001-TikTok-Tempo.srt')
assert new==cues and len(new)==len(rows)==110
def mono(path):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',path,'-vn','-ar','44100','-ac','1','-f','f32le','-']),'<f4')
raw=mono('../../../../../../001.mp4')
ref=np.concatenate([raw[sm(u):sm(v)] for u,v in keep])
mix=mono('tempo.wav'); final=mono('001-TikTok-Tempo.mp4')[:sm(N)]
assert len(final)==len(mix)==len(ref)==sm(N)
stem=np.load('voice.npy',mmap_mode='r')
def corr(x,y):
 return round(float(np.sum(x*y)/np.sqrt(max(1.e-20,np.sum(x*x)*np.sum(y*y)))),5)
lev=lambda x:round(float(20*np.log10(1.e-9+np.max(np.abs(x)))),2)
def match(a,b,base=mix):return corr(final[sm(a):sm(b)],base[sm(a):sm(b)])
with open('Kontroll.csv','w',encoding='utf-8-sig')as f:
 t=csv.writer(f,delimiter=';');t.writerow(['Nummer','Original in','Original ut','Tempo in','Tempo ut','Text','Korrelation med 001','Korrelation med slutmix','Första 125 ms mot slutmix','Sista 125 ms mot slutmix'])
 data=[]
 for (n,u,v,s),(k,a,b,txt) in zip(rows,new):
  assert (n,s)==(k,txt)
  checks=[match(a,b,ref),match(a,b),match(a,a+3),match(b-3,b)]
  t.writerow([n,ms(u),ms(v),ms(a),ms(b),txt.replace('\n',' ')]+checks);data.append(checks)
 print('min',np.min(data,axis=0),'median',np.median(data,axis=0))
 print('svagast',sorted(enumerate(data,1),key=lambda p:p[1][0])[:6])
with open('Klipp.csv','w',encoding='utf-8-sig')as f:
 t=csv.writer(f,delimiter=';');t.writerow(['Från 001 ruta','Till 001 ruta (exkl.)','Klipp i Tempo','Borttagen rösttopp dBFS','Före klipp mot mix','Efter klipp mot mix'])
 levels=[]
 for a,b in gaps:
  q=dest(a);db=lev(stem[sm(a):sm(b)]);levels.append(db)
  t.writerow([a,b,ms(q),db,match(q-3,q),match(q,q+3)])
 print('borttaget',len(gaps),5529-N,max(levels))

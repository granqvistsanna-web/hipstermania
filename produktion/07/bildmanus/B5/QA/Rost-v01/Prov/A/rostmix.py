"""004. Klipp, språkbalans och korta reflexer i kuren. Kör från QA."""
from rostanalys_v30 import *
from klipplista_v30 import takes
from scipy.signal import butter,sosfilt
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
import json,csv,hashlib
T=3476*2000
bedpath=QA/'Ljud-v01/Kostymbyxorna-004-effektskiss-v01.wav'
def savewav(f,data):
 assert not f.exists() and np.abs(data).max()<1 and len(data)==T
 sp.run(['ffmpeg','-nostdin','-v','error','-n','-f','f32le','-ar',str(RATE),'-ac',str(1 if data.ndim==1 else 2),'-i','-','-acodec','pcm_s24le',str(f)],check=True,input=data.astype('<f4').tobytes())
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def measure(w):
 # ITU-R BS.1770 K-vägning vid 48 kHz. Korta klipp mäts med 100 ms överlappande fönster.
 hi=np.array([[1.53512485958697,-2.69169618940638,1.19839281085285,1,-1.69065929318241,.73248077421585],
              [1,-2,1,1,-1.99004745483398,.99007225036621]])
 s=sosfilt(hi,w)**2
 h=np.cumsum(np.pad(s,(1,0)))
 m=(h[4800::720]-h[:-4800:720])/4800
 active=m[m>max(1e-5,np.mean(m)*.112,np.max(m)*.0063)]
 return float(db(np.sqrt(np.mean(active)))-.691)
def light(w,ceiling=-2.65):
 # Stereo bevaras. Reducera de kortaste topparna med samma kurva på alla stammar.
 y=np.abs(w[:(len(w)//48)*48]).reshape(len(w)//48,48,-1).max((1,2))
 m=maximum_filter1d(y,17)
 cut=np.maximum(0.,db(m)-ceiling)
 cut=np.maximum(cut,gaussian_filter1d(cut,9)*.86)
 smooth=gaussian_filter1d(cut,2.1)
 gain=10**(-np.interp(np.arange(len(w),dtype='f')/48,np.arange(len(y)),smooth)/20)
 return gain.astype('f')
def smooth(n=480):return np.sin(np.linspace(0,np.pi/2,n,dtype='f'))**2
def matching(t):
 return 10**(t/20)
def mix(name):
 dest=ROOT/name
 dest.mkdir(parents=True,exist_ok=False)
 assert sha(bedpath)=='5ffdb406e2965d5b0d3cc828ec26812fab2f3e00050e8def7c713827e6ee0c6e'
 bed=readwav(bedpath,True)
 data=[readwav(pull(i)) for i in range(3)]
 assert bed.shape==(T,2)
 actors=np.zeros((3,T),'f')
 cue=[];p=0
 bedctl=np.zeros(T//48,'f')
 for t,(n,i,a,z,k,trim,label) in enumerate(takes):
  u=round(k*2000);h=round(a*RATE);x=data[i][h:round(z*RATE)].copy()
  v=u+len(x)
  assert u>=p and v<=3464*2000
  join=lambda j,off: (0<=j<len(takes) and takes[j][1]==i and abs((takes[j][3] if off else takes[j][2])-(a if off else z))<.00001)
  if not join(t-1,True):x[:480]*=smooth()
  if not join(t+1,False):x[-576:]*=smooth(576)[::-1]
  actors[i,u:v]=x
  cue.append(dict(n=n,take=NAMES[i],src=[h,h+len(x)],dst=[u,v],k=[round(u/2000,3),round(v/2000,3)],paus=round((u-p)/2000,3),trim=trim,text=label))
  bedctl[u//48:(v+47)//48]=1.
  p=v
 assert [cue[j]['paus'] for j in [-4,-3,-1]]==[17,5,22]
 for i in range(3):
  v=actors[i]
  # Endast en mild basavskärning. Inget brusfilter över ordslut eller andetag.
  hp=butter(2,66,fs=RATE,btype='highpass',output='sos')
  v[:]=sosfilt(hp,v)
  v[3464*2000:]=0
  for c in [c for c in cue if c['take']==NAMES[i]]:
   left,right=c['dst'];x=v[left:right]
   ref=measure(x);gain=np.clip((-19.85+c['trim']-ref)*.82, -4.5, 6.8)
   # Håll ihop tempot i Powerpointen och citatet från Instagram.
   if c['n'] in (11,18) and ref>-25.:
    gain=.66*gain+.34*(.45 if c['n']==11 else -.15)
   c.update(lufs_in=round(ref,2),gain=round(float(gain),2))
   x*=matching(gain)
   c.update(peak=round(float(db(abs(x).max())),2))
  for c in [c for c in cue if c['take']==NAMES[i]]:
   a,b=c['dst']
   c['lufs']=round(measure(v[a:b]),2)
 dry=actors.sum(axis=0)
 # Kort träff i busskurens glas. Liknande djup som i 003.
 wall=sosfilt(butter(2,[195,5300],fs=RATE,btype='bandpass',output='sos'),dry).astype('f')*.035
 dialog=np.stack([dry,dry],axis=1)
 for ch,d in enumerate((765,1132)):dialog[d:,ch]+=wall[:-d]
 dialog[3464*2000:]=0
 # Sänk bara lite i kuren. Mer om hjulens gnissel riskerar maskera Ingrid.
 soft=gaussian_filter1d(maximum_filter1d(bedctl,235),94.)
 tick=np.arange(len(soft))*.024
 room=np.interp(tick,[0,45,65,1915,2005,2075,2110,2889,2939,2959,2995,3080,3098,3464],[0,0,.7,.7,.9,1.1,.7,.7,0,-1.4,-1.6,.4,1.1,1.1])
 down=np.interp(tick,[0,52,120,1965,2030,2925,2948,2970,3010,3050,3098,3464],[1.7,1.7,1.25,1.25,1.85,1.6,2.3,4.6,4.1,2.1,1.1,1.1])
 curve=matching(room-soft*down)
 bed*=np.interp(np.arange(T,dtype='f')/48,np.arange(len(curve)),curve).astype('f')[:,None]
 g=light(dialog+bed)
 bed*=g[:,None];dialog*=g[:,None]
 actors*=g[None,:]
 result=dialog+bed
 assert not np.any(result[3464*2000:])
 assert np.all(np.sum(np.abs(actors)>.0005,axis=0)<=1)
 for i,label in enumerate(['Emma','Ingrid','Lovisa-Elin']):savewav(dest/(label+'.wav'),actors[i])
 savewav(dest/'Dialog.wav',dialog)
 savewav(dest/'Effekter.wav',bed)
 savewav(dest/'Mix.wav',result)
 with (dest/'klipp.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['Replik','Tagning','In i källan','Ut ur källan','In i filmen','Ut i filmen','Första ruta','Första utanför','Paus i rutor','Nivåjustering dB','Klipp'])
  for c in cue:w.writerow([c['n'],c['take'],*[round(s/RATE,5) for s in c['src']+c['dst']],*c['k'],c['paus'],c['gain'],c['text']])
 report={'fps':24,'Hz':RATE,'samples':T,'klipp':cue,'sha256':{f.name:sha(f) for f in [*(pull(i) for i in range(3)),bedpath,*dest.glob('*.wav')]},
         'peak':round(float(db(np.max(np.abs(result)))),2),'reduktion':round(float(-db(g.min())),2),'begransad_andel':round(float(np.mean(g<.9886)),4)}
 (dest/'mix.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
 print(name,len(cue),'klipp',report['peak'],'dBFS',report['reduktion'],'dB maxreduktion',report['begransad_andel'])
 print('Avvikande talstyrka',[[x['n'],x['lufs_in'],x['gain'],x['lufs']] for x in cue if not (-22.1<x['lufs']<-18.5)])
if __name__=='__main__':mix(sys.argv[1])

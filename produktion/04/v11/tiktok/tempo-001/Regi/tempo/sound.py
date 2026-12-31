from clock001 import *
from scipy.ndimage import uniform_filter1d,maximum_filter1d
from scipy.io import wavfile
def db(n):return 10**(n/20)
def level(x):return 20*np.log10(1e-8+np.max(np.abs(x)))
V,P,B=[np.load(f+'.npy')for f in ['voice','props','bed']]
assert min(len(q)for q in (V,P,B))>=sm(5529)
# Klirret när burkarna möts, hämtat ur avsnittets rekvisitakanal.
clink=P[sm(501):sm(509)].copy()
def fade(x,n):
 w=np.sin(np.linspace(0,np.pi/2,n,dtype='f'))[:,None]**2
 x[:n]*=w;x[-n:]*=w[::-1]
fade(clink,820)
for j,g in [(216,-6.8),(4510,-4.1)]:
 P[sm(j-3):sm(j-3)+len(clink)]+=clink*db(g)
# Renodla den vänliga enkla knackningen. Två korta, tydligare par följer senare.
P[sm(2427):sm(2438)]*=0
fade(P[sm(2438):sm(2447)],720)
P[sm(2438):sm(2447)]*=db(-1.6)
# Telefonen byter läge under tummen.
P[sm(1631):sm(1651)]=np.roll(P[sm(1631):sm(1651)].copy(),sm(1),axis=0)
# Minska bakgrunden under tal. Bevara konsonanterna och alla andetag i röstspåret.
def env(k):return np.interp(np.arange(len(B)),[sm(a)for a,b in k],[db(b)for a,b in k]).astype('f')[:,None]
B*=env([(0,0),(60,0),(132,-1.7),(2915,-1.7),(3025,-3),(3185,-3),(3232,-4.7),(3279,-4),(3390,-1.9),(3890,-2.1),(4025,-3.6),(4130,-2.1),(4838,-2.1),(5147,-.9),(5179,0),(5325,0),(5365,-2),(5459,-2),(5482,0)])
P*=db(-.55)
def cut(x,bed=False):
 y=np.zeros((sm(N),2),'f')
 for a,b in keep:
  y[sm(dest(a)):sm(dest(b))]=x[sm(a):sm(b)]
 for a,b in gaps:
  t=sm(dest(a));n=1120 if bed else 92
  if bed:
   w=np.linspace(0,np.pi/2,2*n,dtype='f')[:,None]
   y[t-n:t+n]=x[sm(a)-n:sm(a)+n]*np.cos(w)+x[sm(b)-n:sm(b)+n]*np.sin(w)
  else:
   ramp=np.linspace(0,1,n,dtype='f')[:,None];y[t-n:t]*=ramp[::-1];y[t:t+n]*=ramp
 return y
for a,b in gaps:
 assert level(V[sm(a):sm(b)])<-50,(a,b,level(V[sm(a):sm(b)]))
voice=cut(V);mix=voice+cut(P)+cut(B,True)
mix[:1850]*=np.linspace(0,1,1850,dtype='f')[:,None]
mix[-sm(19):]*=np.linspace(1,0,sm(19),dtype='f')[:,None]
meter=lambda x:sp.run('ffmpeg -hide_banner -nostats -f f32le -ar 44100 -ac 2 -i - -af ebur128=peak=true:framelog=verbose -f null -'.split(),input=x.tobytes(),stderr=sp.PIPE).stderr.decode().split('Summary:')[-1]
g=-16-float(re.search(r'I:\s+(-?[0-9.]+)',meter(mix)).group(1))
for _ in range(2):
 y=mix*db(g)
 peak=maximum_filter1d(np.max(np.abs(y),axis=1),625)
 gain=np.minimum(1,db(-1.8)/np.maximum(peak,1.e-6))
 y*=uniform_filter1d(1-maximum_filter1d(1-gain,2101,origin=1050),437)[:,None]
 check=meter(y);print(check,flush=True)
 g+=-16-float(re.search(r'I:\s+(-?[0-9.]+)',check).group(1))
wavfile.write('tempo.wav',44100,(np.clip(y,-1,1)*32767).round().astype('<i2'))

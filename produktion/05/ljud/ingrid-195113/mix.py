from klipp import *
from scipy import signal
base=Path('../../helfilm-hybrid/slut-johan')
master=base/'Hipstermania-Balkongen.wav'
sr,buf=wavfile.read(master)
assert sr==48000
buf=buf/32767.
v=read('../Balkongen-dialog.wav')
old=np.zeros_like(v)
clips=json.load(open('../Tidslinje.json'))['clips']
for c in clips:
 if c['role']!='Ingrid' or c['n'] in (32,36):continue
 sl=slice(c['start_sample'],c['end_sample_exclusive'])
 old[sl]=v[sl]
# Återskapa båda rösterna separat i replik 32 med samma sampling som i ljud/mix.py.
sl=slice(2517*2000,2533*2000)
x=np.zeros((sl.stop-sl.start,2))
for i,c in enumerate([i for i in clips if i['n']==32]):
 z=read('../'+c['file'],44100)
 a,b=np.flatnonzero(abs(z)>.01)[[0,-1]]
 z=z[max(0,a-int(.075*44100)):min(len(z),b+int(.125*44100))]
 z=np.interp(np.arange(0,len(z)-1,44100/48000),np.arange(len(z)),z)
 z[-480:]*=np.linspace(1,0,480);z[:96]*=np.linspace(0,1,96)
 x[c['start_sample']-sl.start:c['end_sample_exclusive']-sl.start,i]=z
w=np.linalg.lstsq(x,v[sl],rcond=None)[0]
assert (v[sl]-x@w).std()<1e-6
old[sl]=x[:,1]*w[1]
def ramp(a,b):
 t=np.clip((np.arange(len(old))/2000-a)/(b-a),0,1)
 return t*t*(3-2*t)
def room(x):
 stereo=np.column_stack([x,x])
 y=signal.sosfilt(signal.butter(2,[150,5400],fs=48000,btype='bandpass',output='sos'),x)*.038
 for i,j in enumerate((765,1132)):stereo[j:,i]+=y[:-j]
 return stereo
z=room(old*(1-.18*ramp(3085,3097)))*(1-ramp(3116.6,3119.98))[:,None]
for a,b,off in [(0,2568,0),(2580,2700,-12),(3000,3120,64)]:
 buf[(a+off)*2000:(b+off)*2000]-=z[a*2000:b*2000]
# Förläng rumstonen under telefonen utan att ändra hastighet på rösterna.
def extend(at,count,source):
 global buf
 pos=at*2000
 u=source*2000
 bed=buf[u-2400:u+count*2000+2400].copy()
 g=np.linspace(0,1,2400)[:,None]
 bed[:2400]=buf[pos-2400:pos]*(1-g)+bed[:2400]*g
 bed[-2400:]=bed[-2400:]*(1-g)+buf[pos:pos+2400]*g
 buf=np.vstack((buf[:pos-2400],bed,buf[pos+2400:]))
extend(1425,extra-27,369)
extend(1408,27,328)
stem=np.zeros(len(buf))
log=[]
for n,a,b,f,s in takes:
 x=take(a,b)
 gain=min(.84/max(abs(x)),.142/np.sqrt(np.mean(x[abs(x)>.006]**2)))
 gain*=.74 if n==32 else .82 if n==39 else 1
 start=f+(extra if n>19 else 0)
 k=start*2000-2640
 stem[k:k+len(x)]=x*gain
 log.append(dict(n=n,start=a,end=b,frame=start,gain_dB=round(float(20*np.log10(gain)),2)))
buf+=room(stem)
assert len(buf)==(3184+extra)*2000 and np.abs(buf).max()<1
Path('Ingrid-klipp.json').write_text(json.dumps(log,indent=2))
for path,z in [('002-Ingrid.wav',buf),('Ingrid-synk.wav',stem)]:
 wavfile.write(path,sr,np.rint(z*32767).astype('<i2'))
edit=json.loads((base/'klipp.json').read_text())
for i,f in enumerate(edit['cuts']):
 if f>=1503:edit['cuts'][i]+=extra
subs=edit['subs']
for a in subs:
 if a[0]>=1506:a[0]+=extra;a[1]+=extra
def sub(i,a,b,s=None):
 subs[i-1]=[a,b,s or subs[i-1][2]]
sub(5,290,328,'Ja, jag trodde att han skulle fatta.')
sub(14,851,905)
sub(17,1038,1070,'Ja, han repar.')
sub(21,1213,1236,'Aha.')
sub(23,1282,1335,'Ja, jag såg inte att dom var\npå en spårvagn.')
sub(24,1374,1435,'Åh, skulle jag skippat frågetecknet?')
sub(25,1438,1454)
sub(26,1454,1494)
sub(27,1494,1572,'Det låter ju som att jag undrar\ntyp jättegärna.')
sub(29,1539+extra,1583+extra)
sub(55,3115+extra,3137+extra,'Du?')
assert all(a<b<=c for (a,b,_),(c,_,_) in zip(subs,subs[1:]))
def tc(f):
 ms=round(f*1000/24)
 return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
Path('002-Ingrid.srt').write_text(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{s}\n\n' for i,(a,b,s) in enumerate(subs,1)))
Path('klipp.json').write_text(json.dumps(edit,ensure_ascii=False,indent=1))
print('Längd',len(buf)/sr,'topp',np.abs(buf).max())

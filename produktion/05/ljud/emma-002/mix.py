from klipp import *
from scipy import signal
prev=Path('../ingrid-195113')
edit=json.loads((prev/'klipp.json').read_text())
sr,buf=wavfile.read(prev/'002-Ingrid.wav')
assert sr==48000
buf=buf/32767.
v=read('../Balkongen-dialog.wav')
old=np.zeros_like(v)
clips=json.load(open('../Tidslinje.json'))['clips']
for c in clips:
 if c['role']!='Emma' or c['n'] in (32,34,35):continue
 sl=slice(c['start_sample'],c['end_sample_exclusive'])
 old[sl]=v[sl]
# Återskapa Emmas del av replik 32 ur de två originalen.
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
old[sl]=x[:,0]*w[0]
def ramp(a,b):
 t=np.clip((np.arange(len(old))/2000-a)/(b-a),0,1)
 return t*t*(3-2*t)
def room(x):
 stereo=np.column_stack([x,x])
 y=signal.sosfilt(signal.butter(2,[150,5400],fs=48000,btype='bandpass',output='sos'),x)*.038
 for i,j in enumerate((765,1132)):stereo[j:,i]+=y[:-j]
 return stereo
z=room(old*(1-.18*ramp(3085,3097)))*(1-ramp(3116.6,3119.98))[:,None]
for a,b,off in [(0,1408,0),(1408,1425,27),(1425,2568,68),(3000,3120,132)]:
 buf[(a+off)*2000:(b+off)*2000]-=z[a*2000:b*2000]
for src,dest,length in [(2772,2772,25),(2844,2804,72)]:
 buf[(dest+68)*2000:(dest+68+length)*2000]-=v[(src+12)*2000:(src+12+length)*2000,None]
def extend(at,count,source):
 global buf
 pos=at*2000
 u=source*2000
 bed=buf[u-2400:u+count*2000+2400].copy()
 g=np.linspace(0,1,2400)[:,None]
 bed[:2400]=buf[pos-2400:pos]*(1-g)+bed[:2400]*g
 bed[-2400:]=bed[-2400:]*(1-g)+buf[pos:pos+2400]*g
 buf=np.vstack((buf[:pos-2400],bed,buf[pos+2400:]))
# Bevara blosset i pausen och ge det nya anslaget plats.
extend(713,36,370)
extend(614,24,369)
extend(104,36,335)
def shift(f):return f+36*(f>=104)+24*(f>=614)+36*(f>=713)
assert len(buf)==3348*2000
stem=np.zeros(len(buf))
log=[]
for n,t,a,b,f,s in takes:
 x=take(t,a,b)
 if n in [11,27]:
  x[:6300]*=np.clip((np.arange(6300)-4900)/1400,0,1)
 gain=min(.855/max(abs(x)),.142/np.sqrt(np.mean(x[abs(x)>.006]**2)))
 gain*=.74 if n==32 else 1
 start=f+(0 if n==1 else 36 if n<=8 else 96)+(68 if n>19 else 0)
 k=start*2000-2640
 stem[k:k+len(x)]=x*gain
 log.append(dict(n=n,take=t,start=a,end=b,frame=start,gain_dB=round(float(20*np.log10(gain)),2)))
buf+=room(stem)
assert np.abs(buf).max()<1
Path('Emma-klipp.json').write_text(json.dumps(log,indent=2))
for path,z in [('002.wav',buf),('Emma-synk.wav',stem)]:
 wavfile.write(path,sr,np.rint(z*32767).astype('<i2'))
edit['cuts']=list(map(shift,edit['cuts']))
subs=edit['subs']
for cue in subs:cue[:2]=map(shift,cue[:2])
def sub(i,a,b,s=None):
 off=0 if i==1 else 36 if i<=13 else 96 if i<=27 else 164
 subs[i-1]=[a+off,b+off,s or subs[i-1][2]]
sub(1,73,167,'Du, om Johan frågar, då är dom slut nu.')
sub(3,169,198)
sub(4,198,278)
sub(6,434,507)
sub(7,507,542)
sub(9,576,616,'Nej, jag har ju skitkul.')
sub(10,616,680)
sub(11,699,800,'Och varför fortsätter han att säga\n”eskimåer” när jag har rättat honom?')
sub(12,810,842)
sub(13,844,903,'Är det svårt att vara en antirasist?')
sub(15,923,970)
sub(16,988,1028)
sub(18,1081,1116,'Nej, dom är ju på väg hit.')
sub(19,1116,1161,'Maja visade en bild som han\nla upp på Instagram')
sub(20,1161,1198,'där dom satt på elvan.')
sub(22,1241,1277,'Fast du hade lajkat den.')
sub(28,1506,1536,'Ja, men du undrar ju.')
sub(30,1609,1667)
sub(31,1675,1728)
sub(32,1728,1790,'För han tycker du är så\nhimla bra på att förklara.”')
sub(34,1831,1851)
sub(35,1851,1891)
sub(36,1891,1958)
sub(37,1958,2014)
sub(39,2044,2080,'Nej, men en grej från Rummet.')
sub(38,2021,2044)
sub(40,2103,2173,'Och så hittade jag nåt\njättebra PR-klipp')
sub(41,2173,2206)
sub(42,2206,2245)
sub(43,2245,2279)
sub(45,2327,2349)
sub(48,2520,2542,'Nej.')
sub(51,2815,2875,'Eller du, han kan väl\nkomma ut själv och ta den?')
for i,((a,b,_),(c,_,_)) in enumerate(zip(subs,subs[1:]),1):assert a<b<=c,(i,a,b,c)
def tc(f):
 ms=round(f*1000/24)
 return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
Path('002.srt').write_text(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{s}\n\n' for i,(a,b,s) in enumerate(subs,1)))
Path('klipp.json').write_text(json.dumps(edit,ensure_ascii=False,indent=1))
print('Längd',len(buf)/sr,'topp',np.abs(buf).max())

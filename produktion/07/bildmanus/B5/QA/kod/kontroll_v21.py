"""Läs ALLA rutor i en monterad kandidat utan att skala om. Kör från QA.
   Endast ett bildpar i minnet. Ingen bildström lagras på disk. Spara avvikelser per ruta.
"""
import json,numpy as np,subprocess as sp,cv2 as cv,zlib,hashlib,time,sys,os
from pathlib import Path
from functools import lru_cache
import montage_v21 as m
from manus_v21 import new,oldform,newform,folder
QA=m.QA
sys.path.insert(0,str(QA/'kod/bas'))
os.environ['KUR']='1'
import manus as s
os.chdir(QA)
cv.setNumThreads(2)
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def dec(p,a=0,z=None):
 assert Path(p).exists()
 args=['ffmpeg','-hide_banner','-threads','3','-v','error','-xerror','-nostdin','-ss',str(a/24),'-i',str(p),'-map','0:v:0','-an']
 if z is not None:args+=['-frames:v',str(z-a)]
 args+='-pix_fmt yuv420p -f rawvideo pipe:1'.split()
 proc=sp.Popen(args,stdout=sp.PIPE)
 try:
  while True:
   data=proc.stdout.read(1080*1920*3//2)
   if not data:break
   assert len(data)==3110400
   raw=np.frombuffer(data,'uint8')
   yield raw,raw[:2073600].reshape(1920,1080),raw[2073600:].reshape(2,960,540)
 finally:
  proc.stdout.close();code=proc.wait()
 assert code==0
def frame(timestamp):
 h,m,t=timestamp.replace(',','.').split(':')
 return round(24*(float(t)+60*int(m)+3600*int(h)))
def textplan(p,v):
 assert p.read_bytes()==m.subtitle(v)
 cards=p.read_text(encoding="utf-8-sig").strip().split('\n\n')
 ref=[(a+60,z+60,t.replace('|',' ').strip()) for a,z,n,who,t in s.track if t]
 actual=[]
 for j,text in enumerate(cards,1):
  index,times,*lines=text.splitlines()
  assert int(index)==j
  a,z=map(frame,times.split(' --> '))
  actual.append((a,z,' '.join(lines)))
 assert len(ref)==71 and s.order==s.lines and len(s.lines)==40
 if m.revision(v):
  assert ref.pop(44)==(2197,2235,'Sitter hemma och tänker.')
  assert len(ref)==70 and ref[43][2]=='Vadå?' and ref[44][0]==2243
  if new(v):
   assert ref[60]==(3020,3062,oldform)
   ref[60]=(3020,3062,newform)
   assert p.read_bytes()==(folder/'Kostymbyxorna-004.srt').read_bytes()
  else:assert p.read_bytes()==(QA/'manus-v07/Kostymbyxorna-004.srt').read_bytes()
 assert ref==actual
 track=np.full(3476,-1,'int32')
 for start,stop,t in ref:track[start:stop]=start-60
 for i,j in [(3302,3319),(3342,3347),(3378,3400)]:
  assert (track[i:j]==-1).all() and track[i-1]!=-1 and track[j]!=-1
 assert (track[3267:3269]!=-1).all() and track[3268]==3268-60
 return track
@lru_cache(75)
def glyph(start,revised=False):
 location=folder if revised and start==2960 else QA.parents[1]/'kod/prov'
 t=cv.imread(str(location/f't{start}.png'),-1)
 if s.data[13]['start']<=start<s.data[13]['end']:
  t=np.roll(t,-76,axis=0);t[-76:]=0
 g=np.uint8((t[:,:,3]>=250)&(t[:,:,2]>=238)&(t[:,:,0]>=207))
 center=cv.erode(g,np.ones((3,3),'uint8'))
 v,u=np.nonzero(g)
 assert len(v)>240
 return g,cv.resize(center,(540,220),interpolation=cv.INTER_NEAREST),[int(u.min()),int(v.min()),int(u.max()),int(v.max())]
def tc(k):
 ts=k/24
 return '%02d:%06.3f'%(ts//60,ts%60)
def inspect(v,p=None,dest=None):
 p=Path(p) if p else m.path(v)
 tag=dest or v
 out=QA/'kontroll'/('film-'+tag+'.json')
 fm=QA/'kontroll'/('rutor-'+tag+'.npz')
 details=m.verify(p)
 assert details['color_space']=='bt709' and details['pix_fmt']=='yuv420p'
 track=textplan(p.with_suffix('.srt'),v)
 params=dict(version=v,fil=os.path.relpath(p),sha256=sha(p),srt=sha(p.with_suffix('.srt')),stream=details,repliker=len(s.lines)-int(m.revision(v)),kort=71-int(m.revision(v)))
 t0=time.monotonic()
 fringe=[];errors=[];blacks=[];crcs=[];cardstat=[];motion=[];old=None;limit=[]
 for k,(raw,y,uv) in enumerate(dec(p)):
  crcs.append(zlib.crc32(raw))
  if k>=3464 or cv.mean(y)[0]<18:
   mn,mx,_,_=cv.minMaxLoc(y);lo,hi,_,_=cv.minMaxLoc(uv.reshape(-1,540))
   if (mn,mx)==(16,16) and lo>=127 and hi<=129:
    blacks.append(k)
    if lo!=128 or hi!=128:fringe.append([k,int(np.count_nonzero(uv!=128)),lo,hi])
   else:errors.append([k,'svart',mn,mx,lo,hi])
  # Kontrollera varje bokstavskärna i textkorten efter komprimering samt ljus utanför.
  if track[k]!=-1:
   mask,sub,bb=glyph(int(track[k]),new(v))
   value,variance=cv.meanStdDev(y[:440],mask=mask)
   blue,red=[cv.mean(c[:220],mask=sub)[0] for c in uv]
   value=float(value[0,0]);sigma=float(variance[0,0])
   nmiss=cv.countNonZero(cv.bitwise_and(cv.compare(y[:440],192,cv.CMP_LT),mask))
   if value<218 or blue>127 or red<128 or nmiss>.012*cv.countNonZero(mask):errors.append([k,'titel',value,blue,red,nmiss])
   cardstat.append([k,value,sigma,blue,red,nmiss])
   limit.append(bb)
  else:
   # Kurens lysrör når in i textområdet i bild 1 och 13.
   # Vitt tryck har luminans samt sin bestämda krominans, till skillnad från det gula håret.
   lit=cv.resize(y[:440],(540,220),interpolation=cv.INTER_AREA)
   pale=(lit>215)&(uv[0,:220]>109)&(uv[0,:220]<132)&(uv[1,:220]>122)&(uv[1,:220]<145)
   if (60<=k<202 or 2966<=k<3012):
    if np.count_nonzero(lit[92:96,56:487]>182)<1450:errors.append([k,'lysror dolt'])
    pale[88:101,:]=False
   if k<3464 and cv.countNonZero(np.uint8(pale))>158:errors.append([k,'möjlig text utanför tid'])
  if old is not None:
   delta=cv.absdiff(y,old)
   row=[cv.mean(delta)[0],cv.mean(delta[440:])[0],cv.countNonZero(cv.compare(delta[440:],32,cv.CMP_GE)),cv.minMaxLoc(delta[440:])[1]]
   motion.append(row)
  else:motion.append([0]*4)
  old=y
  if k%750==0:print(tag,k,'av 3476',round(time.monotonic()-t0,1),len(errors),flush=True)
 assert len(crcs)==3476
 assert blacks==list(range(3464,3476)),blacks
 np.savez_compressed(fm,ruta=np.uint32(crcs),text=np.float32(cardstat),delta=np.float32(motion))
 cuts=m.CUT[1:-1]
 top=np.argsort(np.asarray(motion)[:,1])[::-1][:42]
 top=[int(k) for k in top if int(k) not in cuts and int(k)!=3464][:12]
 lim=np.array(limit)
 params.update(kroma_svart=fringe,svarta=blacks,textgrans=[int(q) for q in (*lim[:,:2].min(0),*lim[:,2:].max(0))],textrutor=len(cardstat),
   minYmaxCbminCr=[float(f) for f in (np.min(np.array(cardstat)[:,1]),np.max(np.array(cardstat)[:,3]),np.min(np.array(cardstat)[:,4]))],
   luckor=[17,5,22],topp_rorelse=[[int(k),tc(k),round(motion[k][1],3)] for k in top],avvikelser=errors,sekunder=round(time.monotonic()-t0,2))
 if v!='v00' and (QA/'kontroll/rutor-v00.npz').exists():
  ref=np.load(QA/'kontroll/rutor-v00.npz')['ruta']
  take=m.manifest(v)
  params['oforandrade']=[j for j,(a,z) in enumerate(zip(m.CUT,m.CUT[1:])) if np.array_equal(ref[a:z],crcs[a:z])]
  assert all(j in params['oforandrade'] for j,c in enumerate(take) if c.startswith('prov/v00/'))
 out.write_text(json.dumps(params,ensure_ascii=False,indent=2)+'\n')
 print(tag,params['minYmaxCbminCr'],params['topp_rorelse'][:6],len(errors),errors[:3],params['sekunder'])
 return params
def duel(name):
 d=QA/'prov'/name
 meta=json.loads((d/'tid.json').read_text())
 a,z=meta['start'],meta['out']
 paths=[m.path(meta[f]) for f in 'AB']
 data=[];prev=[None,None]
 for k,raw in enumerate(zip(*(dec(p,a,z) for p in paths)),a):
  y1=raw[0][1];y2=raw[1][1]
  # Skillnader i luma i hela originalbilden samt var ändringen syns och dess rörelse.
  diff=cv.absdiff(y1,y2)
  mask=cv.compare(diff,16,cv.CMP_GE)
  metrics=[k,cv.mean(diff)[0],cv.countNonZero(mask),*cv.boundingRect(mask)]
  for i,y in enumerate([y1,y2]):
   delta=cv.absdiff(y,prev[i] if prev[i] is not None else y)
   delta=delta[440:]
   metrics.extend([cv.mean(delta)[0],cv.minMaxLoc(delta)[1],cv.countNonZero(cv.compare(delta,32,cv.CMP_GE))])
   prev[i]=y
  data.append(metrics)
 assert len(data)==z-a
 sheet=QA/'kontroll'/('steg-'+name+'.csv')
 np.savetxt(sheet,np.array(data),fmt=['%d','%.5f']+['%d']*5+['%.5f','%d','%d']*2,delimiter=',',header='ruta,diff_y,antal,x,y,b,h,steg_A,max_A,over32_A,steg_B,max_B,over32_B',comments='')
 x=np.array(data);q=x[x[:,2]>0,0].astype(int)
 print(name,'stegade',len(data),'rutor per version. Första och sista med minst 16 steg i luma',q[0] if q.size else '-',q[-1] if q.size else '-','Störst vid',list(map(int,x[np.argsort(-x[:,1])[:5],0])),flush=True)
if __name__=='__main__':
 for name in sys.argv[1:]:
  if name.startswith('v'):inspect(name)
  else:duel(name)

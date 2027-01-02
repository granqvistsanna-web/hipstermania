"""Frivillig, fristående guide till de insamlade effektljuden. Inget muxas med bilden."""
from ljudprov_v02 import *
import math
fps=24
stride=sr//fps
assert stride==2000
stop=3464*stride
total=3476*stride
def contour(k,n,keys):
 # Exakt bildplacerad mjuk gain, linjär interpolation i dB mellan punkter.
 line=np.array(keys,dtype='f')
 t=np.arange(n,dtype='f')/stride+k
 g=np.interp(t,line[:,0],line[:,1])
 return (10.**(g/20)).astype('f')[:,None]
def sheet(t):
 # Flera olika överlapp. Inga hopp eller exakt sammanfallande regntransienter.
 mix=np.zeros((stop,2),'f');fade_frames=58
 start=0
 for n,off in enumerate([0,105,14,68,23]):
  if start>=stop:break
  q=t[off*stride:].copy()
  q=q[:stop-start]
  if n:
   a=np.linspace(0,np.pi/2,fade_frames*stride,dtype='f')[:,None]
   assert len(q)>len(a)
   mix[start:start+len(a)]*=np.cos(a)
   q[:len(a)]*=np.sin(a)
  mix[start:start+len(q)]+=q
  if start+len(q)==stop:break
  start+=len(q)-fade_frames*stride
 assert start+len(q)==stop
 env=[(0,-7.3),(53,-6.4),(65,-1.7),(204,-1.7),(486,-1.7),(561,-.8),
      (698,-1.8),(708,-6.3),(753,-6.3),(766,-1.9),(1190,-1.8),(1350,-2.5),
      (1634,-1.4),(1765,-1.4),(1773,-6.9),(1812,-6.9),(1820,-1.6),(2012,-1.6),
      (2036,.7),(2055,.6),(2078,-1.5),(2185,-2.1),(2221,-.4),(2242,-1.1),(2400,-1.5),
      (2476,-2.1),(2611,-1.6),(2728,-.4),(2777,-1.7),(2937,-1.7),(2944,-6.3),(2964,-6.4),
      (2971,-2.),(3066,-2.9),(3103,-4.5),(3244,-4.2),(3260,-5.7),(3319,-6.7),
      (3399,-5.2),(3440,-5.3)]
 mix*=contour(0,len(mix),env)
 return fade(mix,80,138)
def sketch(d):
 bed=np.zeros((total,2),'f');bed[:stop]=sheet(d[4])
 events=[]
 def event(i,name,k,of,frames,level,pan,edge,keys=()):
  n0=nsec(of)
  part=d[i][n0:n0+frames*stride].copy()
  assert part.shape==(frames*stride,2),(i,part.shape,frames)
  if keys:part*=contour(k,len(part),keys)
  part=fade(part,*edge)
  put(bed,part,k/24,level,pan)
  events.append([i,name,k,k+frames,of,level,pan])
 # Första sammanhängande noslyftets topp är ruta 30.
 event(1,'Våt gata',0,4.68,134,-13,0,(148,2150),[(48,0),(66,-7)])
 event(2,'Halsband vid lyftet',22,.743,8,-9,.25,(30,32))
 event(3,'Hundpust',24,0,12,-10.5,.25,(8,22))
 # Ett enda påtagligare regn under pausen. Plasttaket hörs hela tiden.
 event(5,'Under taket',1991,1.3,112,-.2,0,(1200,1390),[(2011,-6),(2031,0),(2061,0),(2088,-5)])
 # Inget av vagnen får höras före slutet på ”så mycket”.
 event(6,'Hjul',2939,.04,132,-10.2,.22,(147,815),[(2957,0),(2981,-3.3),(3021,-6)])
 event(8,'Kort inbromsning',2941,.28,110,-6.7,.18,(124,738),[(2959,0),(2971,-4.1),(2986,-7.3)])
 assert np.max(np.abs(bed[stop:]))==0
 assert not [q for q in events if q[0] in (6,7,8,9) and q[2]<2939]
 # Fristående förlyssning med marginal till rösterna. Skydda de höga
 # regndropparnas transienter utan kompressor.
 bed*=min(amp(-5.3-db(abs(bed).max())),amp(-32.8-db(rms(bed))))
 return bed,events
if __name__=='__main__':
 file=Path('Kostymbyxorna-004-effektskiss-v01.wav')
 x,events=sketch(tracks())
 if not file.exists():write(file,x)
 y=fbytes(file)
 assert np.max(np.abs(x-y))<.000002 and not np.any(y[stop:])
 report=dict(fil=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest(),stereo=2,hz=sr,samples=len(y),steg=stride,sluttystnad=len(y)-stop,topp=db(abs(y).max()),rms=db(rms(y)),lager=events)
 Path('Effektskiss-v01.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
 print(report)

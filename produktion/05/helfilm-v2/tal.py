"""Artikulation på källklockan. Fonemen är tidsankare, inte en transkription."""
from tider import *
guide=json.load(open('fonem.json'))
groups={'A':'aɑæɐ','E':'ɛeəɜ','I':'ɪij','O':'ɔoɒ','U':'ʉʊuʏywøœɨ','B':'bmp','F':'fv','S':'szʃʂx','L':'lnɾtd'}
shapes={'A':[8.4,9,.29,.85],'E':[5.95,9.5,.51,.54],'I':[3.5,10,.65,.16],'U':[4.9,4.35,.14,.12],'O':[6.85,5.48,.15,.41],'B':[0,7,0,0],'F':[1.25,8,1,.04],'S':[1.9,9,.95,0],'L':[2.9,8,.55,.42],'T':[3.4,7.6,.33,.15]}
# Korrigeringar mot svenska ljud och hörbara ordslut.
fix={488:'B',511:'B',557:'U',717:'O',1267:'L',1751:'A',1895:'I',2151:'B',2282:'U',2888:'F',2899:'U',2900:'L',2940:'I',3105:'L',3108:'S',3111:'A'}
rms=voice.reshape(-1,2000).std(1)
result={}
for row in clips:
 n=row['n']
 if n in [31,32,33]:continue # gemensamt anslag och låsta former i spel.js
 a=row['voice_frame'];b=round(row['end_sample_exclusive']/2000)
 while b>a+1 and rms[b-1]<.004:b-=1
 points={}
 for f,p in guide[str(n)]:
  g=next((k for k,s in groups.items() if p[0] in s),'T')
  i=round(f)
  if points.get(i)!='B':points[i]=g
 points.update({k:v for k,v in fix.items() if a<=k<b})
 if n==2:points={f:'B' for f in range(a,b)}
 if not points:continue
 keys=sorted(points)
 for f in range(max(a-1,0),b+2):
  # Förbered nästa form och bevara särskilt anslagen hos p, b och m.
  i=min(keys,key=lambda k:abs(k-f-.24))
  g=points[i]
  w=np.array([np.exp(-.5*((k-f-.24)/.93)**2) for k in keys])
  blend=np.average([shapes[points[k]] for k in keys],axis=0,weights=w) if w.sum()>1e-10 else shapes[g]
  h,width,d,l=.46*np.array(shapes[g])+.54*np.array(blend)
  if g=='B' and i==f or points.get(f+1)=='B' and (f not in points or points[f]=='B'):h,width,d,l=shapes['B']
  elif g=='F' and i==f:h,width,d,l=shapes['F']
  amp=.54*rms[f]+.19*rms[f-1]+.27*rms[f+1]
  h*=min(1.13,.64+amp*4.3)*min(1,.08+amp*154)
  if f<a:h*=.37
  if f>=b:h*=.36 if f==b else 0
  if n==39 and 3110<=f<=3112:h=6.9
  result[str(f)]=[row['role'][0],*[round(float(x),2) for x in (h,width,d,l)]]
Path('mun.json').write_text(json.dumps(result,separators=(',',':')))

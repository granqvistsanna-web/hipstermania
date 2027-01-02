"""Ta ut varje figur i samma ljus och skala som i seriens sista tvåbild.

Ritprogrammet för 003 använder sina egna modulnamn och en arbetsmapp.
Kör det separat. Enbart källskikt, inga publicerade filmer skrivs här.
"""
from pathlib import Path
import numpy as np
import sys
import cv2 as cv
from common import p

keep_open='--oppna-ogon' in sys.argv[2:]
work=Path(sys.argv[1]).absolute()
work.mkdir(exist_ok=True,parents=True)
sys.path.insert(0,str(p/'Balkongen'))
sys.argv[1:]=[str(work)]
from ansikte import f,b,film
import kvall

ref=b.picture(3433)
assert b.state.pose==0 and b.state.tick==3233
assert f.rects[f.shots[f.shot(3433)]]==(83,42,918)
def actor(j,g='side',eyebrow=0,mouth='flat'):
 return f.painted(b.cast,j,False,g,eyebrow,mouth)
# Figurerna har passerat polished, den automatiska halsskuggan och
# det varma kantljuset, men ännu inte beskurits eller fått miljökorn.
er,ea=actor(0)
ir,ia=actor(1,'side',.6)
extra={}
for name,g in [('ned',('shut','side')),('vila','blink')]:
 extra['e'+name]=actor(0,g)[0][406:516,315:550].copy()
# Läs Balkongens ordinarie reglage. Komplettera anropet i arbetsmappen
# med en följd av absoluta inställningar, en per ruta. Då ritar originalet
# mellanlägena för pupill, ögonlock, fräknar och mun i ett enda penseldrag.
import json,subprocess,ansikte
def ramp(t,l,r):
 v=min(1.,max(0.,(t-l)/(r-l)))
 return v*v*(3.-2.*v)
def expression(k):
 look=ramp(k,22,25)
 brow=.6*(1.-ramp(k,25,36))
 smile=ramp(k,43,56)
 return dict(look=-.79+.265*look,down=.24+.79*look,blink=0 if keep_open else ramp(k,35,40),
             brow=3.1*brow,intent=.85*brow,smile=2.40*smile,mouth=[0,7.3-.50*smile,0,0])
source=(ansikte.rig/'rita.cjs').read_text()
mark='c.reset();c.lineJoin'
assert source.count(mark)==1
source=source.replace(mark,"if(g==='axel')Object.assign(p,job.frames[h])\n    "+mark)
source=source.replace("'./ansikte.json'",json.dumps(str(ansikte.rig/'ansikte.json')))
source=source.replace('__dirname',json.dumps(str(ansikte.rig)))
runner=work/'axel.cjs'
runner.write_text(source)
job=json.loads(ansikte.job.read_text())
steps=range(22,57)
ansikte.poses.extend(('axel',k,'flat') for k in steps)
job.update(poses=ansikte.poses,frames={k:expression(k) for k in steps})
path=ansikte.directory/'axel.json'
path.write_text(json.dumps(job))
subprocess.run(['node',runner,path],check=True)
extra['eyes']=np.stack([actor(1,'axel',k)[0][295:551,186:383].copy() for k in steps])
# Låt skummet och skärmarna ligga på precis samma ställe. Ta bara ut
# de båda bubbelstråken ur den obrutna klockan för Kvällsljus.
room=f.interior(False,0,'bothlit','lit').copy()
crops=[(82,1408,1549),(893,1453,1568)]
liquid=[[] for _ in crops]
for k in range(72):
 image=room.copy()
 kvall.sparkle(image,(3234+k)/24)
 for (l,t,u),part in zip(crops,liquid):part.append(image[t:u,l:l+88].copy())
np.savez(work/'lager.npz',er=er,ea=ea,ir=ir,ia=ia,room=room,grain=f.grain,
         fall=f.vmap[:,:,0],flow=f.m.lean,pint0=liquid[0],pint1=liquid[1],**extra)
print('Tvåbilden, ansikten, miljö och spår klara',flush=True)

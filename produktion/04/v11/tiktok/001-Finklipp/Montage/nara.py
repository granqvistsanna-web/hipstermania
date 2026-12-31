"""Placera hela figurerna på samma avstånd i parkameran. Ledpunkter i 1280 × 720."""
import numpy as np, cv2 as cv
from functools import lru_cache
from math import sin,cos,radians
from spel import ease,gate,key
@lru_cache(maxsize=1)
def restingarm():
 # Emmas fria hand får vila mot kjolen framför innerarmen i stället för att
 # hamna hand i hand med Ingrid. Axeln, överarmen och ölarmen sitter kvar.
 y,x=np.mgrid[384:639,454:601].astype('float32')
 v=np.clip((y-395.)/156.,0,1);v=v*v*(3-2*v)
 xx=x+v*35.7
 yy=y+v*3.4
 edge=np.interp(yy,[384,405,455,492,497,506,542,575,606,627],[503,506,515,525,526,527,531,530,530,532])
 alpha=np.clip((xx-edge+.9)/2,0,1)
 alpha*=np.clip((yy-392)/15,0,1)
 skirt=np.clip((y-497)/2,0,1)*np.clip((622+.03*(527-x)-y)/2,0,1)*np.clip((537-x)/1.9,0,1)
 return xx,yy,alpha.astype('float32')[:,:,None],skirt.astype('float32')[:,:,None]
def settle(z):
 sx,sy,coef,skirt=restingarm()
 arm=cv.remap(z,sx,sy,cv.INTER_CUBIC)
 # Återskapa den smala ytan av kjolen mellan handens kant och bakgrunden.
 base=z[384:639,454:601]
 yy,xx=np.mgrid[384:639,454:601]
 cloth=z[384:639,407:554]
 rear=np.where(((xx>503)&(yy>491))[:,:,None],cloth*skirt+z[0,0]*(1.-skirt),base)
 skin=arm.astype('float32')
 rel=np.clip((skin[:,:,2]-skin[:,:,1]+10.)/36.,0.,1.)
 v=coef*np.where((yy<538)|(xx>532),1.,rel)[:,:,None]
 skin[:,:,1]=np.where((yy>=538)&(xx<532),np.minimum(skin[:,:,1],skin[:,:,0]*.47+skin[:,:,2]*.49),skin[:,:,1])
 # Den gamla ärmen lämnar plats åt skjortans ytterkant när handleden faller in.
 base[:]=np.round(rear+v*(skin-rear)).astype('uint8')
 return z

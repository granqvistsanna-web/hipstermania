from functools import lru_cache
import numpy as np, cv2 as cv
@lru_cache(maxsize=6)
def lamp(h,w,dir):
 y,x=np.indices((h,w),dtype='float32')
 l=.6 if dir==0 else x/w if dir==1 else 1-x/w
 shade=.79+.13*l-.11*np.clip((y-h*.344)/(h*.244),0,1)
 return shade,np.clip((h*.58-y)/(h*.25),0,1)
def paintlight(c,a,k):
 # 002:s sidoljus och papperskant. Varmare färg från vänster på Emma.
 h,w=a.shape
 if k=='T04':return c*np.float32([.85,.78,.88])+np.float32([19,2,5])
 em=k.startswith('Emma') or k in ['T05','T06','T07','T12','T13','T16','T20','T24','T25','T34','T35','T42','T44']
 ing=k.startswith('Ingrid') or k in ['T00','T01','T02','T03','T08','T14','T15','T17','T18','T19','T22','T29','T32','T33','T36','T43']
 wide=w>800
 shade,fall=lamp(h,w,0 if wide else -1 if em else 1)
 b,g,r=cv.split(c)
 skin=np.clip((r-g-46)/31,0,1)*np.clip((r-147)/61,0,1)
 gold=np.clip((g-b-42)/35,0,1)*np.clip((r-172)/42,0,1) if ing or wide else 0
 # Bevara köns röda lampor och låt det svala ljuset falla på jackor och skuggor.
 r=r*(shade+.014*skin+.045*gold)+gold*4+3
 g=g*(shade*.965-.016*skin)+gold*37+1.5
 b=b*(shade+.085-.194*skin-.075*gold)+9-gold*6
 edge=np.roll(a,(2,1 if em else -1),axis=(0,1));edge[:2]=0;edge[:,0]=edge[:,-1]=0
 rim=edge*fall*(.48 if em else .4)
 if k=='T34':
  # Rensa den rödbruna glorian på axeln längs den frilagda kanten.
  rim[265:480]*=.24
 return cv.merge([b+(98-b)*rim,g+(154-g)*rim,r+(254-r)*rim])
@lru_cache(maxsize=5)
def field(h,w,kind):
 y,x=np.indices((h,w),dtype='float32');x/=w;y/=h
 # Svaga ljuskäglor från lokala lampor. Håll ansikten fria från mörka kanter.
 def bloom(u,v,rx,ry):return np.exp(-((x-u)/rx)**2-((y-v)/ry)**2)
 edge=np.clip((np.sqrt(((x-.5)*.8)**2+(y-.44)**2)-.20)/.49,0,1)
 intensity=.844-.28*edge-.166*y*y
 amber=bloom(.42,.255,.46,.213)
 cool=bloom(.93,.53,.44,.49)
 red=bloom(.09,.47,.42,.42)
 lift=np.dstack((4+9*cool+3*amber,1+6*cool+15*amber,1+30*amber+8*red))
 if kind=='street':intensity+=.035;lift*=.49
 return cv.merge([intensity]*3),lift.astype('float32')
def room(im,j):
 gain,lift=field(*im.shape[:2],'street' if j>=5180 else 'inside')
 return cv.convertScaleAbs(cv.add(cv.multiply(im,gain,dtype=cv.CV_32F),lift))
@lru_cache(maxsize=4)
def finalfield(h,w,kind):
 y,x=np.indices((h,w),dtype='float32');x/=w;y/=h
 edge=np.clip((np.sqrt(((x-.5)*.89)**2+(y-.46)**2)-.26)/.455,0,1)
 s=1-.205*edge-.124*np.clip((y-.62)*2.65,0,1)
 if kind=='insert':s=1-(1-s)*.62
 return cv.merge([s]*3)
def finish(z,j):
 if j>=5517 or j<60:return z
 l=finalfield(*z.shape[:2],'insert' if j>=5324 or 1627<=j<1658 or 434<=j<476 else 'stage')
 return cv.multiply(z,l,dtype=cv.CV_8U)

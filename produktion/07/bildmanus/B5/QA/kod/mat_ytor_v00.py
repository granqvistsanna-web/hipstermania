"""Jämför B5-papper, råtagningar och masker. Bara mätning, skriver inga original."""
from film import *
def badge(im,x=412,y=372):
 region=im[y:y+170,x:x+130,:3]
 bi=cv.inRange(region,(128,145,151),(255,255,255))
 cc=cv.findContours(bi,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_NONE)[0]
 c=max(cc,key=cv.contourArea)
 (u,v0),(w,h),ang=cv.fitEllipse(c)
 return float(x+u),float(y+v0),float(w),float(h),float(ang)
def parts():
 for e in [True,False]:
  layer,x,y,z=a.orig(e)
  print(e,layer.shape,x,y,z)
  rough=cv.resize(layer,(720 if e else 640,1280),interpolation=cv.INTER_AREA)
  if e:print('märke',badge(rough))
  m=rough[:,:,3]
  it=cv.erode(np.uint8(m>100),np.ones((7,7),'uint8'))
  print(int(it.sum()),'halvgenomskinliga inre',int(np.count_nonzero((m<236)&(it>0))))
  p=rough[:1000,:,:3].copy()
  over(p*0,rough)
  h=np.zeros_like(p)+56
  over(h,rough)
  cv.imwrite(str(out('kontroll/ursprung-'+('E' if e else 'I')+'.png')),h)
  cv.imwrite(str(out('kontroll/alfa-'+('E' if e else 'I')+'.png')),m)
 for code in ('B','B2','B3','D','D2','D3'):
  trs,anchors=a.tracks(code)
  print(code,'huvud',np.round(np.linalg.norm(np.diff(trs[:,0,:,2],axis=0),axis=-1).max(),2),'hand',np.round(np.linalg.norm(np.diff(trs[:,1,:,2],axis=0),axis=-1).max(),2))
  if not code.startswith('B'):continue
  rows=[]
  for j,im in a.read(code):
   rows.append(badge(im))
  data=np.float32(rows)
  print(' Min',np.round(data.min(0),2),'max',np.round(data.max(0),2),'steg',np.round(np.max(np.abs(np.diff(data[:,:4],axis=0)),axis=0),2))
  np.save(out('kontroll/'+code+'-marke-v00.npy'),data)
if __name__=='__main__':parts()

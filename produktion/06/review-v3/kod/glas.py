from film import *
# Project both painted rims and outer hinge through the same cut and head tracks.
p=np.float64([[x,y] for cx,cy in [(66,69),(174,62)] for x,y in [(cx+55*np.cos(a),cy+55*np.sin(a)) for a in np.arange(0,6.29,.05)]]+[[5,66]])
d=[]
for n in range(length):
 idx=shot(n);name=reactions.get(shots[idx],shots[idx]);age=n-starts[idx];n=source(n);t=n/24
 if name not in ['Emma','E','Pek','Hand','Par','Nära','Axel','Du','Intill','Skratt']:continue
 if name in ['Axel','Du','Intill','Skratt']:
  k=min(95,age+4) if name=='Axel' else min(95,63+age if name=='Du' else 95)
  x,y,r,*_=m.lean[k];z=2.49 if name=='Axel' else 2.68 if name in ['Intill','Du'] else 2.94
  q=(p-[117.5,83])@cv.getRotationMatrix2D((0,0),-r,.65)[:,:2].T+[x,y]
  xp=540+(q[:,0]-(650 if name=='Axel' else 685))*z
 else:
  rect=rects[name] or (0,0,1080)
  if name=='Pek':rect=(63,204,549)
  if name=='Hand':rect=(32,295,513)
  if name in ('Pek','Hand'):
   x,y,r=m.point[min(32,max(0,5+n-round(65.16*24)))] if name=='Pek' else (477,521,0)
   q=((p-[117.5,83])@cv.getRotationMatrix2D((0,0),-r,1.10)[:,:2].T+[x,y])*.9
  elif resting(t):
   q=(p-[117,83])@cv.getRotationMatrix2D((0,0),3,1)[:,:2].T+[426,507]
  else:
   r=acting(n,0)[3]
   q=(p+[312,387]-[339,594])@cv.getRotationMatrix2D((0,0),-r,1)[:,:2].T+[339,594]
  xp=(q[:,0]-35-rect[0])*1080/rect[2]
 d.append((min(xp.min(),1080-xp.max()),n,name))
print('Checked',len(d),'min margin',min(d))
for k in sorted(set(r[-1] for r in d)):print(min(r for r in d if r[-1]==k))

"""Mät den obrutna kroppstagningen A vid nos, halsband och golv.
Avskilj originalets två separata pappersfigurer utan att måla om någon av dem.
"""
from film import *
from pathlib import Path
src=QA.parent/'prov/Resenar.png'
folder=QA/'prov/Ide-hund-v01'
def split():
 im=cv.imread(str(src),-1)
 assert im.shape==(1672,941,4)
 pieces,labels,st,cent=cv.connectedComponentsWithStats(np.uint8(im[:,:,3]>91))
 idx=1+int(np.argmax(st[1:,4]));other=1+int(np.argsort(st[1:,4])[-2])
 assert 355<st[other,2]<375 and st[other,3]<499
 h=cv.distanceTransform(np.uint8(labels!=other),cv.DIST_L2,5)
 p=cv.distanceTransform(np.uint8(labels!=idx),cv.DIST_L2,5)
 fig,hund=im.copy(),im.copy()
 fig[h<p]=0;hund[h>=p]=0
 assert np.array_equal(np.maximum(fig,hund),im)
 return fig,hund
def anchors(q):
 y,x=np.ogrid[:q.shape[0],:q.shape[1]]
 b,g,r=cv.split(q[:,:,:3].astype('f'))
 ii=(q.shape[-1]==4)
 if ii:base=q[:,:,3]>220
 else:base=g-np.maximum(r,b)<42
 h,w=q.shape[:2]
 # Separera nosens mörka textur från halsbandet.
 nose=base&(r<91)&(g<82)&(x>w*.65)&(y<h*.47)
 mouth=base&(r>92)&(r<176)&(g<102)&(r>g*1.35)&(y>h*.29)&(y<h*.66)&(x>w*.33)
 full=np.nonzero(base)
 bounds=np.array([full[1].min(),full[0].min(),full[1].max(),full[0].max()])
 def group(mask):
  cnt,classes,s,c=cv.connectedComponentsWithStats(np.uint8(mask))
  j=int(np.argmax(s[1:,4]))+1
  py,px=np.nonzero(classes==j)
  return [*c[j],np.percentile(px,3),np.percentile(px,97),len(px)]
 return np.float32([*bounds,*group(nose),*group(mouth)])
def main():
 fig,dog=split();folder.mkdir(exist_ok=True)
 cv.imwrite(str(out(folder/'resenar.png')),fig)
 cv.imwrite(str(out(folder/'hund.png')),dog)
 ref=anchors(dog[1050:1650,450:]);print('Original',ref)
 frames=[]
 for j,q in a.read('A'):
  # I tagningen fyller den avbildade hunden nästan hela ytan, i motsats till B5.
  r=anchors(q)
  if j%5==0:print(j,r.round(2),flush=True)
  frames.append(r)
 np.savez(out('kontroll/spar-A-v01.npz'),original=ref,A=np.float32(frames))
if __name__=='__main__':main()
